from fastapi.testclient import TestClient
from backend.main import app
import time

def test_recovery_and_session_isolation():
    with TestClient(app) as a, TestClient(app) as b:
        assert a.get('/api/v1/state').json()['metrics']['delay']==0
        assert b.get('/api/v1/state').json()['metrics']['delay']==0
        s=a.post('/api/v1/action',json={'action':'ground'}).json();assert s['metrics']['delay']==1290
        assert b.get('/api/v1/state').json()['metrics']['delay']==0
        job=a.post('/api/v1/optimization/run',json={'action':'solve'}).json()['id'];assert b.get('/api/v1/optimization/'+job).status_code==404
        for _ in range(100):
            result=a.get('/api/v1/optimization/'+job).json()
            if result['state']!='running':break
            time.sleep(.1)
        assert result['state']=='completed',result
        s=a.get('/api/v1/state').json();assert s['plan']['metrics']['delay']==0
        assert a.post('/api/v1/action',json={'action':'apply'}).json()['metrics']['delay']==0
        assert a.get('/api/v1/state').json()['audit'][-1]['kind']=='Recovery applied'

def test_stale_plan():
    with TestClient(app) as a:
        a.get('/api/v1/state'); a.post('/api/v1/action',json={'action':'ground'});job=a.post('/api/v1/optimization/run',json={'action':'solve'}).json()['id']
        for _ in range(100):
            r=a.get('/api/v1/optimization/'+job).json()
            if r['state']!='running':break
            time.sleep(.1)
        assert r['state']=='completed'; a.post('/api/v1/action',json={'action':'advance','minutes':15});assert a.post('/api/v1/action',json={'action':'apply'}).status_code==422

def test_weather_provider_failure_and_cache(monkeypatch):
    import httpx
    from backend import main
    main.weather_cache.clear()
    calls = []
    original = httpx.Client.send
    def fail(client, request, **kwargs):
        if request.url.host == 'aviationweather.gov':
            calls.append(1)
            raise httpx.ConnectError('offline')
        return original(client, request, **kwargs)
    monkeypatch.setattr(httpx.Client, 'send', fail)
    with TestClient(app) as c:
        for _ in range(2):
            result = c.get('/api/v1/weather').json()
            assert result['status'] == 'provider unavailable' and result['reports'] == []
        assert len(calls) == 1
        assert c.get('/api/v1/state').status_code == 200
    main.weather_cache.clear()

def test_weather_204_and_invalid_type(monkeypatch):
    import httpx
    from backend import main
    main.weather_cache.clear()
    original = httpx.Client.send
    def no_content(client, request, **kwargs):
        if request.url.host == 'aviationweather.gov':
            return httpx.Response(204, request=request)
        return original(client, request, **kwargs)
    monkeypatch.setattr(httpx.Client, 'send', no_content)
    with TestClient(app) as c:
        assert c.get('/api/v1/weather?kind=taf').json()['status'] == 'no reports'
        assert c.get('/api/v1/weather?kind=bad').status_code == 422
    main.weather_cache.clear()

def test_all_presets_and_invalid_actions():
    with TestClient(app) as c:
        for preset in range(5):
            r=c.post('/api/v1/action',json={'action':'reset','preset':preset})
            assert r.status_code==200 and len(r.json()['flights'])==108
        assert c.post('/api/v1/action',json={'action':'ground','aircraft':'bogus'}).status_code==422
        assert c.post('/api/v1/action',json={'action':'speed','speed':2}).status_code==422
        assert c.post('/api/v1/action',json={'action':'advance','minutes':-1}).status_code==422
        assert c.get('/').status_code==200
        for path in ('/app.js','/style.css','/geo.json','/logo.svg'):
            assert c.get(path).status_code==200

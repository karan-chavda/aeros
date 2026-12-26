from fastapi import FastAPI, Request, Response, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from pathlib import Path
from threading import RLock
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
from datetime import datetime, timezone
import sqlite3,json,secrets,time,os,math,httpx,re
from .engine import *
ROOT=Path(__file__).resolve().parents[1]; DB=str(Path(os.getenv('AEROS_DB',str(ROOT/'data'/'state.sqlite3'))).expanduser())
app=FastAPI(title='AEROS Operations API',version='0.1.0'); lock=RLock(); weather_lock=RLock(); executor=ThreadPoolExecutor(max_workers=2); jobs={}; weather_cache={}
Path(DB).expanduser().parent.mkdir(parents=True, exist_ok=True)
with sqlite3.connect(DB) as c:c.execute('CREATE TABLE IF NOT EXISTS sessions (id TEXT PRIMARY KEY, state TEXT NOT NULL, updated REAL NOT NULL)')
def save(sid,s):
    with sqlite3.connect(DB) as c:c.execute('INSERT INTO sessions VALUES(?,?,?) ON CONFLICT(id) DO UPDATE SET state=excluded.state,updated=excluded.updated',(sid,json.dumps(s),time.time()))
def get(request,response):
    sid=request.cookies.get('aeros_session',''); row=None
    if re.fullmatch('[a-f0-9]{48}',sid):
        with sqlite3.connect(DB) as c:row=c.execute('SELECT state,updated FROM sessions WHERE id=?',(sid,)).fetchone()
    if not row:
        sid=secrets.token_hex(24); s=initial(); response.set_cookie('aeros_session',sid,httponly=True,samesite='strict',secure=os.getenv('COOKIE_SECURE')=='1',max_age=86400*7);save(sid,s)
    else:
        s=json.loads(row[0]); now=time.time()
        if s['playing']:
            elapsed=max(0,now-s.get('clock_anchor',row[1])); t=min(1800,int(s['clock_base']+elapsed*s['speed']/60))
            if t>s['time']:s['time']=t;s['revision']+=1
            if t>=1800:s['playing']=False
            save(sid,s)
    return sid,s

def anchor(s):s['clock_anchor']=time.time();s['clock_base']=s['time']
def present(s):
    result=deepcopy(s);result.pop('baseline'); result.pop('disrupted'); result['flights']=[dict(f,status=status(f,s['time'])) for f in s['flights']]; result['airports']=list(AIRPORTS.values());result['metrics']=metrics(s['flights'],s);result['baseline_metrics']=metrics(s['baseline'],s);result['disrupted_metrics']=metrics(s['disrupted'],s) if s['disrupted'] else None
    for a in result['fleet']:
        fs=sorted([f for f in s['flights'] if f['aircraft']==a['id'] and not f['cancelled'] and f['etd'] is not None],key=lambda f:f['etd']); air=next((f for f in fs if status(f,s['time'])=='Airborne'),None); done=[f for f in fs if f['eta']<=s['time']]; future=[f for f in fs if f['etd']>s['time']]; unavailable=any(g['aircraft']==a['id'] and g['start']<=s['time']<g['end'] for g in s['groundings']);a.update(location='AIRBORNE' if air else done[-1]['dest'] if done else a['hub'],state='Unavailable' if unavailable else 'Airborne' if air else 'Reserve' if a['reserve'] and not future else 'On ground',next=future[0]['id'] if future else None)
    result['metrics']['unavailable_aircraft']=sum(a['state']=='Unavailable' for a in result['fleet']);return result
class Action(BaseModel):
    action:str; duration:int=Field(360,ge=15,le=720);aircraft:str='AER-320-004';airport:str='DEL';speed:int=10;minutes:int=Field(15,ge=1,le=1800);preset:int=Field(1,ge=0,le=4);seed:int=Field(42,ge=0,le=2147483647);max_delay:int=Field(360,ge=0,le=720);fuel_price:float=Field(90,ge=1,le=1000);mode:str='balanced'
@app.get('/api/v1/health')
def health():return {'status':'ok','version':'0.1.0','mode':'simulation'}
@app.get('/api/v1/state')
def state(request:Request,response:Response):
    with lock:_,s=get(request,response);return present(s)
@app.post('/api/v1/action')
def action(body:Action,request:Request,response:Response):
    with lock:
        sid,s=get(request,response)
        try:
            act=body.action
            if act=='reset':
                rev=s['revision']; s=initial(body.seed,body.preset);s['revision']=rev+1
                if body.preset==2:closure(s,'DEL',240)
                if body.preset==3:closure(s,'BOM',90)
                if body.preset==4:ground(s,'AER-320-004',360);closure(s,'DEL',240)
            elif act=='ground':ground(s,body.aircraft,body.duration)
            elif act=='closure':closure(s,body.airport,body.duration)
            elif act=='play':s['playing']=True;anchor(s)
            elif act=='pause':s['playing']=False;anchor(s)
            elif act=='speed':
                if body.speed not in (1,5,10,30,60):raise ValueError('Unsupported speed')
                s['speed']=body.speed;anchor(s)
            elif act=='advance':s['time']=min(1800,s['time']+body.minutes);anchor(s);s['revision']+=1
            elif act=='next':
                ts=[t for f in s['flights'] if not f['cancelled'] for t in (f['etd'],f['eta']) if t is not None and t>s['time']];s['time']=min(ts) if ts else s['time'];anchor(s);s['revision']+=1
            elif act=='settings':s['settings'].update(max_delay=body.max_delay,fuel_price=body.fuel_price);s['plan']=None;event(s,'Settings changed','Recovery delay and fuel price')
            elif act=='reject':s['plan']=None;event(s,'Recovery rejected','Proposal discarded')
            elif act=='apply':
                p=s['plan']
                if s['playing'] or not p or p['revision']!=s['revision'] or p['time']!=s['time']:raise ValueError('No current recovery proposal. Pause and solve again.')
                errors=validate(s,p['flights'])
                if errors:raise ValueError('; '.join(errors))
                s['flights']=p['flights'];s['plan']=None;event(s,'Recovery applied',f"{p['solver']} / {p['status']} / {p['metrics']['swaps']} reassignments")
            else:raise ValueError('Unknown action')
            save(sid,s);return present(s)
        except ValueError as e:raise HTTPException(422,str(e))
@app.post('/api/v1/optimization/run')
def run(body:Action,request:Request,response:Response):
    with lock:
        sid,s=get(request,response)
        if s['playing']:raise HTTPException(409,'Pause simulation before optimization')
        if body.mode not in ('balanced','cancellations','passenger','cost'):raise HTTPException(422,'Unknown mode')
        if any(j['state']=='running' and j['sid']==sid for j in jobs.values()):raise HTTPException(409,'A job is already running')
        if sum(j['state']=='running' for j in jobs.values())>=2:raise HTTPException(429,'Optimizer busy')
        for key in list(jobs):
            if jobs[key]['state']!='running' and time.time()-jobs[key]['created']>3600:del jobs[key]
        jid=secrets.token_hex(12);jobs[jid]=dict(sid=sid,state='running',created=time.time());snapshot=deepcopy(s)
        def worker():
            try:
                plan=optimize(snapshot,body.mode)
                with lock:
                    with sqlite3.connect(DB) as c:row=c.execute('SELECT state FROM sessions WHERE id=?',(sid,)).fetchone()
                    current=json.loads(row[0]);
                    if current['revision']!=snapshot['revision'] or current['playing'] or current['time']!=snapshot['time']:raise ValueError('Scenario changed; rerun optimization')
                    event(current,'Recovery proposed',f"{plan['solver']} · {plan['status']}");plan['revision']=current['revision'];current['plan']=plan;save(sid,current);jobs[jid]['state']='completed'
            except Exception as e:
                with lock:jobs[jid].update(state='failed',error=str(e) if isinstance(e,ValueError) else 'Optimization execution failed')
        executor.submit(worker);return {'id':jid,'state':'running'}
@app.get('/api/v1/optimization/{jid}')
def job(jid:str,request:Request,response:Response):
    with lock:
        sid,_=get(request,response);j=jobs.get(jid)
        if not j or j['sid']!=sid:raise HTTPException(404,'Job not found')
        return {k:v for k,v in j.items() if k!='sid'}

def decode(raw):
    result={'raw':raw,'direction':None,'speed':None,'gust':None,'visibility_m':None,'temperature':None,'dewpoint':None,'qnh':None,'clouds':[],'category':'Unknown','variable':False}; tokens=raw.split();
    for tok in tokens:
        if tok=='RMK':break
        m=re.fullmatch(r'(\d{3}|VRB)(\d{2,3})(?:G(\d{2,3}))?(KT|MPS)',tok)
        if m:
            factor=1 if m[4]=='KT' else 1.94384;result.update(direction=int(m[1]) if m[1]!='VRB' else None,variable=m[1]=='VRB',speed=round(int(m[2])*factor,1),gust=round(int(m[3])*factor,1) if m[3] else None)
        elif re.fullmatch(r'\d{3}V\d{3}',tok):result['variable']=True
        elif re.fullmatch(r'\d{4}',tok) and result['visibility_m'] is None:result['visibility_m']=10000 if tok=='9999' else int(tok)
        elif tok=='CAVOK':result.update(visibility_m=10000,clear=True)
        elif tok in ('SKC','CLR','NSC','NCD'):result['clear']=True
        elif re.fullmatch(r'(FEW|SCT|BKN|OVC|VV)\d{3}(CB|TCU)?',tok):result['clouds'].append({'cover':tok[:2] if tok.startswith('VV') else tok[:3],'base_ft':int(tok[2:5] if tok.startswith('VV') else tok[3:6])*100})
        elif re.fullmatch(r'M?\d{2}/M?\d{2}',tok):result['temperature'],result['dewpoint']=[int(v.replace('M','-')) for v in tok.split('/')]
        elif re.fullmatch(r'Q\d{4}',tok):result['qnh']=int(tok[1:])
        elif re.fullmatch(r'A\d{4}',tok):result['qnh']=round(int(tok[1:])/100*33.8639,1)
    ceiling=min((c['base_ft'] for c in result['clouds'] if c['cover'] in ('BKN','OVC','VV')),default=None);vis=result['visibility_m'];result['ceiling_ft']=ceiling
    if vis is not None and (ceiling is not None or result.get('clear') or result['clouds']):
        c=ceiling if ceiling is not None else float('inf');result['category']='LIFR' if c<500 or vis<1609.344 else 'IFR' if c<1000 or vis<4828.032 else 'MVFR' if c<=3000 or vis<=8046.72 else 'VFR'
    return result
@app.get('/api/v1/weather')
def weather(kind:str='metar'):
    if kind not in ('metar','taf'):raise HTTPException(422,'Invalid weather type')
    with weather_lock:
        now=time.time();cached=weather_cache.get(kind);ttl=300 if kind=='metar' else 900
        if cached and now-cached['attempt']<ttl:
            result=deepcopy(cached['result']);result['cache']=True
            for report in result['reports']:
                age=report.get('age_minutes')
                if age is not None:
                    report['age_minutes']=round(age+(now-cached['attempt'])/60)
                    if report['age_minutes']>120 and result['status']!='provider unavailable':report['status']='Stale'
            return result
        previous=cached['result'] if cached else None
        try:
            endpoint=os.getenv('AWC_ROUTE','/api/site');endpoint=endpoint if endpoint in ('/api/site','/api/data') else '/api/site'
            with httpx.Client(timeout=7,headers={'User-Agent':'AEROS educational aviation simulator/0.1'},follow_redirects=False) as client:
                r=client.get('https://aviationweather.gov'+endpoint+'/'+kind,params={'ids':','.join(a['icao'] for a in AIRPORTS.values()),'format':'json'}); r.raise_for_status();rows=[] if r.status_code==204 else r.json()
            reports=[]
            for row in rows:
                raw=row.get('rawOb') if kind=='metar' else (row.get('rawTAF') or row.get('rawTaf')); raw=raw or ''; obs=row.get('obsTime') if kind=='metar' else row.get('issueTime'); age=None
                try:age=(now-(float(obs) if isinstance(obs,(int,float)) else datetime.fromisoformat(obs.replace('Z','+00:00')).timestamp()))/60
                except (TypeError,ValueError,AttributeError):pass
                reports.append(dict(icao=row.get('icaoId'),raw=raw,observed=obs,age_minutes=round(age) if age is not None else None,status='Stale' if age is not None and age>120 else 'Observation time unknown' if age is None else 'Retrieved',decoded=decode(raw) if kind=='metar' else None))
            result=dict(status='available' if reports else 'no reports',reports=reports,retrieved=datetime.now(timezone.utc).isoformat(),source='NOAA Aviation Weather Center',cache=False)
        except (httpx.HTTPError,ValueError,TypeError,AttributeError,OverflowError):
            result=dict(status='provider unavailable',reports=[dict(r,status='Cached; provider unavailable') for r in previous['reports']] if previous else [],retrieved=previous['retrieved'] if previous else None,source='NOAA Aviation Weather Center',cache=bool(previous))
        weather_cache[kind]=dict(attempt=now,result=result);return result
class Wind(BaseModel):
    direction:float=Field(ge=0,le=360);speed:float=Field(ge=0,le=200);heading:float=Field(ge=0,le=360);gust:float|None=Field(None,ge=0,le=250)
@app.post('/api/v1/wind')
def wind(w:Wind):
    d=math.radians(w.direction-w.heading);return {'headwind':round(w.speed*math.cos(d),2),'crosswind':round(w.speed*math.sin(d),2),'gust_headwind':round(w.gust*math.cos(d),2) if w.gust is not None else None,'gust_crosswind':round(w.gust*math.sin(d),2) if w.gust is not None else None}
app.mount('/',StaticFiles(directory=ROOT/'frontend',html=True),name='frontend')

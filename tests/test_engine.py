from copy import deepcopy
import pytest
from backend.engine import initial, ground, closure, optimize, validate, metrics, status, propagate
from backend.main import decode, wind, Wind

def test_deterministic_and_valid():
    s=initial(); assert len(s['fleet'])==28 and len(s['flights'])==108
    assert s['flights']==initial()['flights']; assert not validate(s,s['flights'])

def test_flagship_recovery():
    s=initial(); ground(s,'AER-320-004',360); assert metrics(s['flights'],s)['delay']==1290
    p=optimize(s); assert p['status'] in ('OPTIMAL','FEASIBLE'); assert p['metrics']['delay']==0
    assert p['metrics']['swaps']==4 and p['metrics']['cancelled']==0; assert not validate(s,p['flights'])

def test_no_reserve_changes_result():
    s=initial(); ground(s,'AER-320-014',360); ground(s,'AER-320-004',360); p=optimize(s); assert p['metrics']['delay']>0 or p['metrics']['cancelled']>0

def test_location_conflict():
    s=initial(); fs=deepcopy(s['flights']); f=next(x for x in fs if x['aircraft']=='AER-320-004'); f['aircraft']='AER-320-003'; assert validate(s,fs)

def test_overlapping_turnaround():
    s=initial(); fs=deepcopy(s['flights']); f=next(x for x in fs if x['aircraft']=='AER-320-004'); f['etd']+=30;f['eta']+=30; assert validate(s,fs)

def test_grounding_airborne_rejected():
    s=initial(); f=next(x for x in s['flights'] if status(x,s['time'])=='Airborne');
    with pytest.raises(ValueError):ground(s,f['aircraft'],360)

def test_frozen_flight_preserved():
    s=initial(); fs=deepcopy(s['flights']); f=next(x for x in fs if status(x,s['time'])=='Airborne'); f['cancelled']=True; assert any('frozen' in e for e in validate(s,fs))

def test_delay_absorbs_slack():
    s=initial();ground(s,'AER-320-004',60);fs=[f for f in s['flights'] if f['aircraft']=='AER-320-004']; assert [f['etd']-f['dep'] for f in fs]==[45,30,15,0]

def test_closure():
    s=initial();closure(s,'DEL',240); assert metrics(s['flights'],s)['delay']>0; assert not validate(s,s['flights'])

def test_metar():
    d=decode('METAR VABB 270100Z 27012G20KT 4000 HZ SCT020 BKN080 27/23 Q1008 NOSIG'); assert d['speed']==12 and d['gust']==20 and d['visibility_m']==4000 and d['ceiling_ft']==8000 and d['qnh']==1008 and d['category']=='IFR'

def test_metar_missing_and_variable():
    d=decode('METAR VABB 270100Z VRB03KT CAVOK 27/23 Q1008'); assert d['direction'] is None and d['variable'] and d['category']=='VFR'; assert decode('NIL')['visibility_m'] is None

@pytest.mark.parametrize('direction,heading,expected',[(270,270,10),(90,270,-10),(0,90,0),(360,0,10)])
def test_wind(direction,heading,expected): assert wind(Wind(direction=direction,heading=heading,speed=10))['headwind']==expected

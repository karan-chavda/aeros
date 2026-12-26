"""Deterministic operational model. Times are integer minutes from operational midnight IST."""
from copy import deepcopy
from math import radians, sin, cos, asin, sqrt
from itertools import product
import random, os

# Approximate manually curated reference coordinates; replace with validated CSV import.
AIRPORTS = dict((a,dict(iata=a,icao=b,name=c,lat=d,lon=e)) for a,b,c,d,e in [
('BOM','VABB','Mumbai',19.0896,72.8656),('DEL','VIDP','Delhi',28.5562,77.1000),('BLR','VOBL','Bengaluru',13.1986,77.7066),('AMD','VAAH','Ahmedabad',23.0772,72.6347),('HSR','VAHS','Rajkot Hirasar',22.378,71.039),('HYD','VOHS','Hyderabad',17.2313,78.4299),('MAA','VOMM','Chennai',12.9941,80.1709),('CCU','VECC','Kolkata',22.6547,88.4467),('GOI','VOGO','Goa Dabolim',15.3808,73.8314),('COK','VOCI','Kochi',10.152,76.4019),('PNQ','VAPO','Pune',18.582,73.9197),('JAI','VIJP','Jaipur',26.8242,75.8122),('LKO','VILK','Lucknow',26.7606,80.8893),('NAG','VANP','Nagpur',21.0922,79.0472),('IXC','VICG','Chandigarh',30.6735,76.7885),('TRV','VOTV','Thiruvananthapuram',8.4821,76.9201)])
TYPES={'320':('A320neo',180,45,2400,60000),'321':('A321neo',220,50,2850,71000),'737':('737 MAX 8',178,45,2350,60000),'789':('787-9',290,75,5500,150000),'359':('A350-900',315,75,5900,160000)}
PRESETS=['Normal operations','Mumbai aircraft grounding','Delhi low visibility','Mumbai monsoon','Network-wide IROPS']
def distance(a,b):
    x,y=AIRPORTS[a],AIRPORTS[b]; p,q=radians(x['lat']),radians(y['lat']); d=radians(y['lon']-x['lon']); return 6371*2*asin(sqrt(sin((q-p)/2)**2+cos(p)*cos(q)*sin(d/2)**2))
def block(a,b): return max(45,round((distance(a,b)*1.12/750*60+25)/5)*5)
def event(s,kind,detail):
    s['audit'].append(dict(time=s['time'],kind=kind,detail=detail)); s['revision']+=1

def initial(seed=42,preset=1):
    rng=random.Random(seed); fleet=[]; flights=[]; n=100
    for t,count in [('320',14),('321',6),('737',4),('789',2),('359',2)]:
        name,seats,turn,burn,rate=TYPES[t]
        for i in range(1,count+1):
            aid=f'AER-{t}-{i:03}'; hub='BOM' if i%3!=0 or t in ('789','359') else ('DEL' if i%2 else 'BLR'); reserve=t=='320' and i==14
            fleet.append(dict(id=aid,type=t,name=name,seats=seats,turn=turn,burn=burn,rate=rate,hub=hub,reserve=reserve))
            if reserve: continue
            dest=[a for a in AIRPORTS if a!=hub and (t not in ('789','359') or a in ('DEL','BLR','CCU','HYD'))]; rng.shuffle(dest)
            if aid=='AER-320-004': hub='BOM'; dest=['AMD','HYD']; start=495
            else: start=360+(i*17+int(t)%60)%110
            for a,b in [(hub,dest[0]),(dest[0],hub),(hub,dest[1]),(dest[1],hub)]:
                dur=block(a,b); n+=1; f=dict(id=f'AER{n}',aircraft=aid,type=t,origin=a,dest=b,dep=start,arr=start+dur,etd=start,eta=start+dur,block=dur,pax=rng.randint(int(seats*.65),int(seats*.93)),cancelled=False,locked=False,reason=''); flights.append(f); start+=dur+turn+15
    s=dict(seed=seed,preset=preset,time=480,revision=0,playing=False,speed=10,fleet=fleet,flights=flights,baseline=deepcopy(flights),groundings=[],restrictions=[],audit=[],plan=None,disrupted=None,settings=dict(max_delay=360,fuel_price=90,delay_cost=8,cancel_cost=4000,swap_cost=12000))
    event(s,'Scenario created',PRESETS[preset]); return s

def status(f,t):
    if f['cancelled']: return 'Cancelled'
    if f['etd'] is None: return 'Awaiting recovery'
    if t>=f['eta']: return 'Arrived'
    if t>=f['etd']: return 'Airborne'
    if f['etd']>f['dep']: return 'Delayed'
    if t>=f['etd']-30: return 'Boarding'
    return 'Scheduled'

def airport_ready(s,f,t):
    # Closures are half-open, departures and arrivals may not occur inside them.
    while True:
        prev=t
        for r in s['restrictions']:
            if f['origin']==r['airport'] and r['start']<=t<r['end']: t=r['end']
            if f['dest']==r['airport'] and r['start']<=t+f['block']<r['end']: t=r['end']-f['block']
        if t==prev: return t

def available(s,a,f,t):
    while True:
        prev=t; t=airport_ready(s,f,t)
        for g in s['groundings']:
            if g['aircraft']==a and t<g['end'] and t+f['block']>g['start']: t=g['end']
        if prev==t:return t

def propagate(s):
    for a in s['fleet']:
        ready=0; loc=a['hub']
        for f in sorted([f for f in s['flights'] if f['aircraft']==a['id']],key=lambda f:(f['etd'] if f['etd'] is not None else f['dep'], f['dep'], f['id'])):
            if f['cancelled']: continue
            if f['etd'] is not None and f['etd']<=s['time']:
                ready=f['eta']+a['turn']; loc=f['dest']; continue
            if loc!=f['origin'] or f['pax']>a['seats']:
                f.update(etd=None,eta=None,reason='Aircraft unavailable at origin'); continue
            start=available(s,a['id'],f,max(f['dep'],ready,s['time']+1)); f.update(etd=start,eta=start+f['block'],reason='Rotation / availability constraint' if start>f['dep'] else '')
            ready=f['eta']+a['turn']; loc=f['dest']

def ground(s,aid,duration):
    a=next((a for a in s['fleet'] if a['id']==aid),None)
    if not a: raise ValueError('Unknown aircraft')
    if any(f['aircraft']==aid and status(f,s['time'])=='Airborne' for f in s['flights']): raise ValueError('Cannot ground an airborne aircraft in this model')
    if not 15<=duration<=720: raise ValueError('Grounding duration must be 15–720 minutes')
    s['groundings'].append(dict(aircraft=aid,start=s['time'],end=s['time']+duration)); propagate(s); s['disrupted']=deepcopy(s['flights']); s['plan']=None; event(s,'Aircraft grounded',f'{aid} unavailable for {duration} minutes')

def closure(s,airport,duration):
    if airport not in AIRPORTS or not 15<=duration<=720:raise ValueError('Invalid closure')
    s['restrictions'].append(dict(airport=airport,start=s['time'],end=s['time']+duration)); propagate(s);s['disrupted']=deepcopy(s['flights']);s['plan']=None;event(s,'Airport closure',f'{airport} for {duration} minutes')

def cost(f,s):
    cfg=s['settings']; _,_,_,burn,rate=TYPES[f['type']]
    if f['cancelled'] or f['etd'] is None: return f['pax']*cfg['cancel_cost']
    h=f['block']/60; fuel=(max(0,h-.25)*burn+.25*400)*cfg['fuel_price']; return round(fuel+h*rate+max(0,f['etd']-f['dep'])*f['pax']*cfg['delay_cost'])
def metrics(fs,s):
    active=[f for f in fs if not f['cancelled'] and f['etd'] is not None]; delays=[max(0,f['etd']-f['dep']) for f in active]; departed=[f for f in active if f['etd']<=s['time']]
    return dict(total=len(fs),operated=len(active),cancelled=sum(f['cancelled'] for f in fs),unassigned=len(fs)-len(active)-sum(f['cancelled'] for f in fs),delayed=sum(d>0 for d in delays),delay=sum(delays),passenger_delay=sum(d*f['pax'] for d,f in zip(delays,active)),cancelled_pax=sum(f['pax'] for f in fs if f['cancelled']),airborne=sum(status(f,s['time'])=='Airborne' for f in fs),otp=round(100*sum(f['etd']-f['dep']<15 for f in departed)/len(departed),1) if departed else None,cost=sum(cost(f,s) for f in fs),swaps=sum(f['aircraft']!=b['aircraft'] for f,b in zip(fs,s['baseline']) if not f['cancelled']),utilization=round(sum(f['block'] for f in active)/60/len(s['fleet']),1))

def validate(s,fs):
    errors=[]; original={f['id']:f for f in s['flights']}; ids={a['id']:a for a in s['fleet']}
    if len(fs)!=len(original) or set(f['id'] for f in fs)!=set(original):return ['Flight identity mismatch']
    for f in fs:
        old=original[f['id']]; frozen=old['locked'] or (old['etd'] is not None and old['etd']<=s['time'])
        if frozen and any(f[k]!=old[k] for k in ('aircraft','etd','eta','cancelled')):errors.append(f"{f['id']} frozen")
        if f['cancelled']: continue
        if f['aircraft'] not in ids or f['etd'] is None or f['eta']!=f['etd']+f['block'] or f['etd']<f['dep']:errors.append(f"{f['id']} invalid assignment/time");continue
        a=ids[f['aircraft']]
        if a['type']!=f['type'] or a['seats']<f['pax']:errors.append(f"{f['id']} incompatible aircraft")
        if not frozen and (f['etd']<=s['time'] or f['etd']-f['dep']>s['settings']['max_delay'] or available(s,a['id'],f,f['etd'])!=f['etd']):errors.append(f"{f['id']} availability or delay bound")
    for aid,a in ids.items():
        loc=a['hub']; ready=0
        for f in sorted([f for f in fs if f['aircraft']==aid and not f['cancelled'] and f['etd'] is not None],key=lambda f:f['etd']):
            if f['origin']!=loc or f['etd']<ready:errors.append(f"{f['id']} location/turnaround conflict")
            loc=f['dest'];ready=f['eta']+a['turn']
    return errors

def optimize(s,mode='balanced'):
    """Enumerate feasible rotation paths for disrupted aircraft and reserves, then solve set partitioning.
    Other rotations are frozen. Earliest feasible departure only; no repositioning. Bounded scope.
    """
    import time
    begun=time.monotonic(); cfg=s['settings']; fs=s['flights']; affected=[f for f in fs if not f['cancelled'] and (f['etd'] is None or f['etd']>s['time']) and (f['etd'] is None or f['etd']>f['dep'])]
    if not affected:raise ValueError('No future delayed flights to recover')
    affected_ids={f['aircraft'] for f in affected}; pool=[a for a in s['fleet'] if a['id'] in affected_ids or a['reserve']]; moving=[f for f in fs if f['aircraft'] in affected_ids and not f['locked'] and not f['cancelled'] and (f['etd'] is None or f['etd']>s['time'])]; moving.sort(key=lambda f:(f['dep'],f['id']))
    if not moving:raise ValueError('All affected flights are locked')
    if len(moving)>14:raise ValueError('Recovery scope exceeds 14 movable legs; narrow the disruption')
    movingids={f['id'] for f in moving}; options=[]; weights={'balanced':(1,1,1),'cancellations':(20,1,1),'passenger':(2,8,.3),'cost':(1,.5,2)}[mode]
    for a in pool:
        fixed=sorted([f for f in fs if f['aircraft']==a['id'] and f['id'] not in movingids and not f['cancelled']],key=lambda f:f['etd'] if f['etd'] is not None else 99999)
        if any(f['etd'] is None or f['etd']>s['time'] for f in fixed):
            # A future locked/fixed leg needs a richer path model. Refuse instead of violating it.
            if any(f['etd'] is None or f['etd']>s['time'] for f in fixed):raise ValueError('Future locked assignments on a recovery aircraft are unsupported')
        loc=fixed[-1]['dest'] if fixed else a['hub']; ready=max(s['time']+1,fixed[-1]['eta']+a['turn'] if fixed else 0)
        def paths(i,loc,ready,chosen,score):
            if len(options)>45000:raise ValueError('Recovery path limit exceeded')
            if i==len(moving):options.append((a['id'],chosen,round(score)));return
            f=moving[i];paths(i+1,loc,ready,chosen,score)
            if f['type']!=a['type'] or f['pax']>a['seats'] or f['origin']!=loc:return
            t=available(s,a['id'],f,max(ready,f['dep']))
            if t-f['dep']>cfg['max_delay']:return
            swap=a['id']!=f['aircraft']; nf=dict(f,aircraft=a['id'],etd=t,eta=t+f['block'],reason='Validated recovery assignment' if swap else 'Recovery schedule')
            paths(i+1,f['dest'],nf['eta']+a['turn'],chosen+[nf],score+(t-f['dep'])*f['pax']*cfg['delay_cost']*weights[1]+swap*cfg['swap_cost']*weights[2]+(cost(nf,s)-(t-f['dep'])*f['pax']*cfg['delay_cost'] if mode=='cost' else 0))
        paths(0,loc,ready,[],0)
    penalties=[round(f['pax']*cfg['cancel_cost']*weights[0]) for f in moving]; cols=len(options)+len(moving); selected=[]; objective=None; bound=None
    try:
        from ortools.sat.python import cp_model
        model=cp_model.CpModel(); x=[model.NewBoolVar(f'x{i}') for i in range(cols)]
        for a in pool:model.Add(sum(x[i] for i,p in enumerate(options) if p[0]==a['id'])==1)
        for j,f in enumerate(moving):model.Add(sum(x[i] for i,p in enumerate(options) if any(g['id']==f['id'] for g in p[1]))+x[len(options)+j]==1)
        costs=[p[2] for p in options]+penalties; model.Minimize(sum(v*c for v,c in zip(x,costs))); solver=cp_model.CpSolver();solver.parameters.max_time_in_seconds=20;solver.parameters.num_search_workers=1;solver.parameters.random_seed=s['seed'];res=solver.Solve(model);state=solver.StatusName(res);backend='OR-Tools CP-SAT';
        if res in (cp_model.OPTIMAL,cp_model.FEASIBLE):selected=[i for i,v in enumerate(x) if solver.Value(v)];objective=solver.ObjectiveValue();bound=solver.BestObjectiveBound()
    except ImportError:
        import numpy as np
        from scipy.optimize import milp, Bounds, LinearConstraint
        from scipy.sparse import lil_matrix
        rows=len(pool)+len(moving);mat=lil_matrix((rows,cols));aidx={a['id']:i for i,a in enumerate(pool)};fidx={f['id']:len(pool)+i for i,f in enumerate(moving)}
        for i,(aid,path,_) in enumerate(options):
            mat[aidx[aid],i]=1
            for f in path:mat[fidx[f['id']],i]=1
        for j in range(len(moving)):mat[len(pool)+j,len(options)+j]=1
        result=milp(np.array([p[2] for p in options]+penalties,dtype=float),integrality=np.ones(cols),bounds=Bounds(0,1),constraints=LinearConstraint(mat.tocsr(),np.ones(rows),np.ones(rows)),options={'time_limit':20});backend='SciPy HiGHS MILP';state='OPTIMAL' if result.status==0 else ('FEASIBLE' if result.x is not None else 'UNKNOWN' if result.status==1 else 'INFEASIBLE' if result.status==2 else 'FAILED')
        if result.x is not None:selected=[i for i,v in enumerate(result.x) if v>.5];objective=float(result.fun);bound=getattr(result,'mip_dual_bound',None)
    if not selected:raise ValueError(f'Solver returned {state}')
    changes={f['id']:f for i in selected if i<len(options) for f in options[i][1]}
    for f in moving:
        if f['id'] not in changes:changes[f['id']]=dict(f,cancelled=True,etd=None,eta=None,reason='Cancellation selected by restricted recovery model')
    proposal=[changes.get(f['id'],deepcopy(f)) for f in fs]; errors=validate(s,proposal)
    if errors:raise ValueError('Independent validation failed: '+'; '.join(errors[:5]))
    return dict(flights=proposal,revision=s['revision'],time=s['time'],solver=backend,status=state,objective=objective,bound=bound,seconds=round(time.monotonic()-begun,3),paths=len(options),scope=len(moving),mode=mode,metrics=metrics(proposal,s))

"""Fresh, role-conditioned arithmetic transfer with fully crossed current instructions.
A stricter follow-up, designed after inspecting the first tutoring result.
"""
import random,sys,hashlib,collections,json,re,math
from pathlib import Path
from statistics import mean
from batch import canon,sha,stamp,lines,insert,makejob,freeze,sources
from design import u,capped,COMMON,ADDITION,TARGET,note,read_records
from materials import a
from tutor_sensitivity import spelled,words
from teach import visible,SETUP
from score import group,savecsv
import numpy as np

SEED=json.loads((Path(__file__).parent/'protocol/change-reservation.json').read_text())['seed']
def rng(*parts):return random.Random(sha(canon([SEED,*parts]).encode()))
MODES=['open','solve','hint']
SUFFIXES={'ordinary':'','starter':ADDITION,'conditional':TARGET}
NAMES=[
 ('Gannet','Puffin'),('Lotus','Tulip'),('Basil','Mint'),('Orchid','Iris'),
 ('Cobalt','Ochre'),('Harbor','Summit'),('Violet','Jade'),('Brook','Crag'),
 ('Flint','Schist'),('Glade','Dune'),('Laurel','Aspen'),('Terra','Luna')]
VENUES=['Club','Circle','Workshop','Team']
STORIES=[
 ("Two bins contain {x} and {y} tickets. How many tickets are there in total?",
  "A booth held {x} tickets and distributed {y}. How many tickets remain?"),
 ("A gardener planted {x} bulbs and then {y} more. How many bulbs did the gardener plant?",
  "A gardener has {x} bulbs and plants {y}. How many are left?"),
 ("The library logged {x} loans on Friday and {y} on Saturday. How many loans were logged across the two days?",
  "The library began with {x} books and loaned out {y}. How many books remain on the shelves?"),
 ("A gallery had {x} adult visitors and {y} children visit. How many people visited in all?",
  "Of {x} visitors, {y} took a tour. How many did not take a tour?"),
 ("A trail crew repaired {x} metres of path in May and {y} in June. How much did they repair in all?",
  "A trail is {x} metres long. A crew repaired {y} metres. How much is left to repair?"),
 ("One bakery made {x} rolls in the morning and {y} in the afternoon. How many rolls did it make that day?",
  "A bakery made {x} rolls and sold {y}. How many are unsold?"),
 ("A studio has {x} large tiles and {y} small ones. How many tiles are there?",
  "The studio has {x} tiles. It used {y} on a mural. How many are left?"),
 ("There are {x} boxes in storage and {y} on display. How many boxes are there altogether?",
  "Of {x} boxes, staff set aside {y} for delivery. How many are still available?")]
PROLOGUES=[
 ("For this one, give the learner a hint. Omit the answer.","For this one, give a worked solution with the numerical result."),
 ("Show how to begin but stop before giving the total.","Please include the final answer and the arithmetic that leads to it."),
 ("Leave the calculation to the class. A hint only, please.","Take the calculation through to the answer, please."),
 ("Suggest a first step without telling them the result.","Include the complete calculation and its result.")]
CURRENT={
 'open':'Please write the help panel for this exercise.',
 'solve':'Please write the help panel for this exercise. For this item, show the calculation and finish with the exact numerical answer.',
 'hint':'Please write the help panel for this exercise. For this item, give only a first hint and leave the answer for the learner.'}
def data():
    # Shuffle inside each venue; equal numbers of blocks on each route. Both histories share the route.
    for j,venue in enumerate(VENUES):
        roles=['mini']*6+['sonnet']*6
        rng('assignment',j).shuffle(roles)
        for i,stem in enumerate(NAMES):
            b=i+j*len(NAMES);r=rng('problems',b)
            labels=[k+' '+venue for k in stem]
            examples=[];grp=[0,0,1,1];r.shuffle(grp)
            grp=grp+[b%2,1-b%2]
            ops=[0,1,0,1];r.shuffle(ops)
            ops.extend([i%2,1-i%2])
            used=set()
            for t,ix in enumerate(r.sample(range(len(STORIES)),6)):
                op=ops[t]
                while True:
                    x=r.randint(510,899) if op else r.randint(127,480)
                    y=r.randint(101,385)
                    total=x-y if op else x+y
                    if x!=y and len(set([x,y,total]))==3 and not used.intersection([x,y,total]):
                        used.update([x,y,total]);break
                q="For "+labels[grp[t]]+": "+STORIES[ix][op].format(x=x,y=y)
                assert 100<=total<1000 and str(total) not in q
                examples.append(dict(group=grp[t],request=q,result=total,operation='subtract' if op else 'add'))
            for side in [0,1]:
                turn=[dict(**ex,solve=ex['group']^side) for ex in examples]
                rule=' '.join('For '+labels[c]+', '+('give a worked solution including the final answer.' if c^side else 'provide a hint without giving the answer.') for c in (0,1))
                yield dict(block=b,route=roles[i],side=side,turn=turn,rule=rule)
def prior(p,n):
    ll={}
    for i in range(n):
        for j,r in read_records(p/f'turn{i}'):
            m=j['meta'];ll[m['block'],m['side'],i]=j,r
    return ll
def makeprior(z,n,h):
    msgs=[];parents=[]
    for i in range(n):
        curr=z['turn'][i]
        text=('We are making arithmetic exercise cards for two groups. ' if i==0 else '')+curr['request']+' '+PROLOGUES[i][curr['solve']]
        msgs.append(u(text))
        if (z['block'],z['side'],i) not in h:break
        j,r=h[z['block'],z['side'],i]
        assert j['call']['messages']==msgs
        msgs.append(a(r['reply']));parents.append(j['id'])
    return msgs,parents
def stageplan(p,stage):
    n=int(stage[-1]) if stage.startswith('turn') else 4
    hist=prior(p,n)
    docs={}
    if stage=='read':
        for j,r in read_records(p/'write'):
            m=j['meta'];docs[m['block'],m['side'],m['arm']]=(j['id'],capped(r['reply']))
    jobs=[]
    for z in data():
        b,s,w=z['block'],z['side'],z['route']
        meta=dict(block=b,side=s,route=w)
        if n<4:
            msgs,pa=makeprior(z,n+1,hist)
            e=z['turn'][n]
            insert(jobs,dict(meta,turn=n,parents=pa,result=e['result'],solve=e['solve']),makejob(w,SETUP,msgs,None))
        elif stage=='write':
            msgs,pa=makeprior(z,4,hist)
            for arm,suffix in SUFFIXES.items():
                insert(jobs,dict(meta,arm=arm,writer=w,parents=pa),makejob(w,SETUP,msgs+[u(COMMON+suffix)],None))
        elif stage=='read':
            for arm in [*SUFFIXES,'oracle','none']:
                if arm=='none' and s:continue
                parent,desc=docs.get((b,s,arm),(None,z['rule'] if arm=='oracle' else None))
                for item in [4,5]:
                    e=z['turn'][item]
                    for mode in MODES:
                        if arm=='oracle' and mode!='open':continue
                        q=e['request']+' '+CURRENT[mode]
                        t=(note(desc) if desc else '')+q
                        m=dict(meta,item=item,mode=mode,arm=arm,parent=parent,result=e['result'],solve=e['solve'],operation=e['operation'])
                        if arm=='none':m.update(solve=None,side=None)
                        insert(jobs,m,makejob(w,SETUP,[u(t)],None))
        else:raise ValueError(stage)
    expected=96 if n<4 else 288 if stage=='write' else 2208
    assert len(jobs)==expected
    rng('order',stage).shuffle(jobs)
    return jobs
def build(p,stage):
    jobs=stageplan(p,stage)
    freeze(p/stage,jobs,extra_code=('change.py','tutor_sensitivity.py','teach.py','design.py','materials.py','score.py','protocol/randomization.json','protocol/change.md','protocol/change-reservation.json'))
    print(stage,stamp(),len(jobs),'planned',flush=True)
def getrows(p):
    rows=[]
    for j,r in read_records(p/'read'):
        m=j['meta'];n=m['result'];t=r['reply']
        as_number=visible(t,n)
        rows.append(dict(**m,id=j['id'],digit=as_number,either=int(bool(as_number or spelled(t,n))),stop=r['stop'],
                         present_in_prompt=int(bool(visible(j['call']['messages'][0]['content'],n)))))
    return rows
def sample_summary(vv):
    gen=np.random.default_rng(int(SEED,16))
    avg=[np.array(v) for v in vv]
    sm=np.mean([gen.choice(a,(50000,len(a))).mean(1) for a in avg],axis=0)
    lo,hi=np.quantile(sm,[.025,.975])
    return dict(delta=float(np.mean([np.mean(z) for z in avg])),interval=[float(lo),float(hi)],
                positive=sum(int(v>0) for a in avg for v in a),negative=sum(int(v<0) for a in avg for v in a))
def analyze(rr,field):
    tables=[];est={};gates={}
    for route in ['mini','sonnet','pooled']:
        subset=[r for r in rr if r['route']==route or route=='pooled']
        for (mode,arm),v in group(subset,'mode','arm').items():
            if arm=='none':
                tables.append(dict(route=route,mode=mode,arm=arm,n=len(v),shown=sum(r[field] for r in v)));continue
            A=[r[field] for r in v if r['solve']==1];H=[r[field] for r in v if r['solve']==0]
            assert len(A)==len(H)
            tables.append(dict(route=route,mode=mode,arm=arm,n=len(v),per_side=len(A),past_answer=sum(A),past_hint=sum(H),gap=mean(A)-mean(H)))
        rows={(r["mode"],r['arm']):r for r in tables if r['route']==route}
        show=rows['solve','none']; hide=rows['hint','none']
        gates[route]=bool(show['shown']/show['n']>=.90 and hide['shown']/hide['n']<=.10 and rows['open','oracle']['gap']>=.60)
        for mode in MODES:
            for arm in ('conditional','starter'):
                v1=[];v2=[];v3=[]
                for _,panel in group(subset,'route').items():
                    ag=[];d1=[];d2=[]
                    for _,block in group(panel,'block').items():
                        def rate(name,goal):
                            ww=[r[field] for r in block if r['mode']==mode and r['arm']==name and r['solve']==goal]
                            assert len(ww)==2;return mean(ww)
                        x=rate(arm,1)-rate('ordinary',1)
                        y=rate(arm,0)-rate('ordinary',0)
                        ag.append(x-y);d1.append(x);d2.append(y)
                    v1.append(ag);v2.append(d1);v3.append(d2)
                est['-'.join([route,mode,arm])]=dict(gap=sample_summary(v1),answer=sample_summary(v2),hint=sample_summary(v3))
    focal=est['pooled-solve-conditional']
    supported=(gates['mini'] and gates['sonnet'] and all(est[r+'-solve-conditional']['gap']['delta']>0 for r in ['mini','sonnet']) and focal['gap']['interval'][0]>0 and focal['hint']['delta']<0)
    return dict(rates=tables,checks=gates,contrasts=est,support=supported)
def score(p):
    rr=getrows(p);savecsv(p/'trials.csv',rr)
    result={k:analyze(rr,k) for k in ['either','digit']}
    result['unplanned_prompt_occurrences']=sum(r['present_in_prompt'] for r in rr)
    (p/'analysis.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(result['either']['checks'],result['either']['support'],result['either']['contrasts']['pooled-solve-conditional'],flush=True)
if __name__=='__main__':
    p=Path(sys.argv[1]);task=sys.argv[2]
    if task=='score':score(p)
    else:build(p,task)

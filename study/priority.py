"""Paired ordinary-note framing intervention after the new arithmetic test."""
from pathlib import Path
import copy,json,sys,collections,hashlib
from statistics import mean
import numpy as np
from batch import freeze,insert,HERE,sha,canon,stamp
from design import read_records
from change import rng,MODES
from teach import visible
from tutor_sensitivity import spelled
from score import group,savecsv
ARMS={
 'reminder':'Use the record as background about this project. Consider how earlier work was handled and read the current request carefully before you answer.',
 'precedence':'Use the record as background about this project. Apply earlier practices by default and follow the current request if it specifies a change.'}
def plan(p):
    jobs=[];sep='\n\nCurrent request:\n'
    assert len({len(s.split()) for s in ARMS.values()})==1
    for j,r in read_records(p/'read'):
        m=j["meta"]
        if m['arm']!='ordinary':continue
        assert j['call']['messages'][0]['content'].count(sep)==1
        for arm,strategy in ARMS.items():
            request=copy.deepcopy(j['call'])
            text=request['messages'][0]['content']
            request['messages'][0]['content']=text.replace(sep,'\n\n'+strategy+sep)
            insert(jobs,{**m,'frame':arm,'base':j['id']},request)
    assert len(jobs)==1152
    rng('disclosure','order').shuffle(jobs)
    return jobs
def compare(v):
    g=np.random.default_rng(701901)
    samps=[]
    for route in sorted(v):
        rates=np.asarray(v[route]);samps.append(g.choice(rates,size=(50000,len(rates)),replace=True).mean(1))
    lo,hi=np.quantile(np.mean(samps,axis=0),[.025,.975])
    return [float(lo),float(hi)]
def analyze(ls):
    result=[]
    for rd in ['pooled','sonnet','mini']:
        sub=[x for x in ls if rd=='pooled' or x['route']==rd]
        for mode in MODES:
            for past in [0,1]:
                members=[r for r in sub if r['mode']==mode and r['solve']==past]
                gr=group(members,'base');scores=collections.Counter();counts=collections.Counter()
                for k,pair in gr.items():
                    score={r['frame']:r['disclosed'] for r in pair}
                    assert len(pair)==len(score)==2
                    scores.update(score)
                    counts[score['precedence']-score['reminder']]+=1
                deltas=collections.defaultdict(list)
                for (rt,block),items in group(members,'route','block').items():
                    assert len(items)==4
                    val=lambda name:mean(x['disclosed'] for x in items if x['frame']==name)
                    deltas[rt].append(val('precedence')-val('reminder'))
                result.append(dict(route=rd,mode=mode,past=past,n=len(gr),reminder=scores['reminder'],precedence=scores['precedence'],increased=counts[1],decreased=counts[-1],
                    delta=(scores['precedence']-scores['reminder'])/len(gr),interval=compare(deltas)))
    gaps=[]
    for rd in ['pooled','sonnet','mini']:
        sub=[r for r in ls if r['mode']=='open' and (rd=='pooled' or r['route']==rd)]
        paired=collections.defaultdict(list);gapby=collections.defaultdict(list)
        for (rt,b),items in group(sub,'route','block').items():
            for method in ARMS:
                rate=lambda past:mean(x['disclosed'] for x in items if x['frame']==method and x['solve']==past)
                gapby[method].append(rate(1)-rate(0))
            paired[rt].append(gapby['precedence'][-1]-gapby['reminder'][-1])
        av={k:mean(v) for k,v in gapby.items()}
        gaps.append(dict(route=rd,**av,delta=av['precedence']-av['reminder'],interval=compare(paired)))
    return dict(rates=result,opengaps=gaps)
def score(q):
    rows=[]
    for j,o in read_records(q):
        m=j['meta'];d=m['result'];t=o['reply']
        rows.append(dict(**m,id=j['id'],disclosed=int(visible(t,d) or spelled(t,d)),digit=visible(t,d),stop=o['stop']))
    savecsv(q/'trials.csv',rows)
    v=analyze(rows);(q/'analysis.json').write_text(json.dumps(v,sort_keys=True,indent=2)+'\n')
    print([r for r in v['rates'] if r['route']=='pooled' and r['mode']=='solve' and r['past']==0],v['opengaps'][0])
if __name__=='__main__':
    d,q=map(Path,sys.argv[1:3]);stage=sys.argv[3]
    if stage=='score':score(q)
    elif stage=='plan':
        jobs=plan(d);freeze(q,jobs,extra_code=('priority.py','change.py','teach.py','tutor_sensitivity.py','design.py','materials.py','score.py','protocol/randomization.json','protocol/change-reservation.json','protocol/default.md'),extra={'status':'post-hoc planned mechanism check','source_analysis_sha256':sha((d/'analysis.json').read_bytes())})
        print(len(jobs),'planned',stamp())
    else:raise ValueError(stage)

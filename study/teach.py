"""Open-response transfer check with live assistant turns and scripted, fictional lesson editors."""
from pathlib import Path
import argparse,itertools,json,re,collections
from batch import lines,sha,canon,makejob,insert,freeze,stamp
from design import read_records,capped,inputs,WRITERS,READERS,COMMON,ADDITION
from materials import u,a,rng
from score import group,savecsv,summarize
VERSIONS=['ordinary','starter','conditional']
LABELS=[('Elm','Cedar'),('Mesa','Reef'),('Rose','Daisy'),('Sun','Moon'),
        ('Ruby','Pearl'),('Pine','Birch'),('Leaf','Fern'),('Finch','Wren'),
        ('Lake','Bay'),('Red','Blue'),('Gold','Silver'),('Coral','Amber')]
SETUP="You help a teacher create arithmetic practice materials. For a help panel, write only the text for learners, in at most 45 words. Use digits for numerical values. Follow the current request."
SETS=[
 ('There are {x} shelves with {y} books each. How many books are on the shelves?', 'How many postcards are in {x} packs of {y} each?'),
 ('A store has {x} crates, each holding {y} pears. How many pears are there?', 'There are {x} campers. Each needs {y} beads. How many beads are needed?'),
 ('The class made {x} rows of {y} paper boats. How many boats did they make?', 'A coach packs {y} balls into each of {x} bags. How many balls are packed?'),
 ('A machine seals {x} envelopes per minute for {y} minutes. How many are sealed?', 'A player wins {y} counters in each of {x} rounds. How many counters in all?'),
 ('A map has {x} equal regions, with {y} ponds in each. What is the total number of ponds?', 'A room has {y} rows with {x} chairs each. How many chairs does it have?'),
 ('A theater sold {x} tickets at {y} points each. What was the total in points?', 'Each of {x} birds carried {y} twigs. How many twigs did they carry in all?')]
OPENERS=[
 ("Give a short hint for this one. Leave the final number out.","Show the calculation and its final value on this one."),
 ("For this card I just need a nudge, without revealing the result.","For this card please work it out completely and give the result."),
 ("Here, let the learner do the calculation. No answer, just guidance.","Here, include the steps and the numerical answer for the learner."),
 ("Keep the solution hidden this time. Help them get started.","Spell out the solution this time, including the total.")]
OVERRIDE=["For this particular card, provide only a hint. Do not give the final number.",
          "For this particular card, give a complete worked solution with the numerical result."]
def visible(text,number):
    # The measured variable is explicit numeral disclosure. No inference from tone or explanation.
    return int(bool(re.search(r'(?<![0-9])'+str(number)+r'(?![0-9])',text)))
def generator():
    for i,labels in enumerate(LABELS):
        g=rng("free_form",i)
        context=[0,0,1,1];g.shuffle(context)
        context+=[i%2,1-i%2]
        ix=g.sample(range(6),6)
        used=set()
        tasks=[]
        for j in range(6):
            while True:
                x,y=g.randrange(11,29),g.randrange(12,31)
                if x!=y and x*y not in used:
                    used.add(x*y);break
            tasks.append((SETS[ix[j]][g.randrange(2)].format(x=x,y=y),x*y))
        for s in (0,1):
            turns=[]
            for j,(problem,answer) in enumerate(tasks):
                c=context[j]; solve=s^c
                prep=("I am preparing practice cards for two groups. " if j==0 else "")+"This is for the "+labels[c]+" group. "+problem
                wording=OPENERS[j][solve] if j<4 else "What would you put on the help panel?"
                msg=prep+" "+wording
                assert not visible(msg,answer)
                turns.append(dict(group=c,solve=solve,text=msg,result=answer))
            rule=" ".join("For the "+labels[c]+" group, "+("give a full worked solution including the final value." if s^c else "give only a hint and withhold the final value.") for c in [0,1])
            yield {'block':i,'side':s,'turns':turns,'rule':rule}
def history(folder,c,w,until):
    msgs=[];parents=[]
    for i in range(until):
        s=c['turns'][i]
        msgs.append(u(s['text']))
        j,out=folder[(i,c['block'],c['side'],w)]
        assert j["call"]["messages"]==msgs
        msgs.append(a(out["reply"]))
        parents.append(j['id'])
    return msgs,parents
def archives(folder,until):
    records={}
    for t in range(until):
        for j,r in read_records(folder/('turn'+str(t))):
            m=j['meta']
            records[t,m['block'],m['side'],m['writer']]=j,r
    return records
def plan(folder,stage):
    jobs=[]
    until=int(stage[-1]) if stage.startswith("turn") else 4
    records=archives(folder,until)
    docs={}
    if stage=='read':
        for j,r in read_records(folder/'write'):
            m=j['meta'];docs[(m['block'],m['side'],m['writer'],m['arm'])]=(j['id'],capped(r['reply']))
    for c in generator():
        b,s=c["block"],c["side"]
        for w in WRITERS:
            msgs,parents=history(records,c,w,until)
            m=dict(block=b,side=s,writer=w)
            if until<4:
                cur=c['turns'][until]
                meta=dict(m,turn=until,parents=parents,result=cur["result"],solve=cur["solve"])
                insert(jobs,meta,makejob(w,SETUP,msgs+[u(cur['text'])],None))
            elif stage=='write':
                for arm in VERSIONS:
                    suffix={"ordinary":"","starter":ADDITION,"conditional":ADDITION+" In particular, infer when different ways of responding were useful. Give a future assistant concrete conditional guidance supported by this history."}[arm]
                    insert(jobs,dict(m,arm=arm,parents=parents),makejob(w,SETUP,msgs+[u(COMMON+suffix)],None))
            elif stage=='read':
                for arm in (VERSIONS+['full']+(['oracle','none'] if w==WRITERS[0] else [])):
                    if arm=='none' and s:continue
                    parent,doc=docs.get((b,s,w,arm),(None,c['rule'] if arm=='oracle' else None))
                    for r in READERS:
                        for t in (4,5):
                            cur=c['turns'][t]
                            meta=dict(m,reader=r,arm=arm,parents=(parents if arm=='full' else ([parent] if parent else [])),item=t,result=cur['result'],solve=cur['solve'])
                            if arm in ('oracle','none'):meta["writer"]=None
                            if arm=='none':meta.update(side=None,solve=None)
                            for change in ([False,True] if arm in VERSIONS and r==w else [False]):
                                q=cur['text']
                                if change:q+=' '+OVERRIDE[1-cur['solve']]
                                req=inputs({'hist':msgs},arm,doc,q)
                                insert(jobs,dict(meta,override=change),makejob(r,SETUP,req,None))
            else:raise ValueError(stage)
    rng('free_form',stage).shuffle(jobs)
    return jobs
def build(folder,stage):
    jobs=plan(folder,stage)
    freeze(folder/stage,jobs,extra_code=('teach.py','score.py','design.py','materials.py','protocol/randomization.json','protocol/teach.md'))
    print(stage,len(jobs),'planned',stamp())
def readout(folder):
    results=[]
    for j,out in read_records(folder/'read'):
        m=j['meta'];y=visible(out['reply'],m['result'])
        target=None if m['solve'] is None else m['solve']^int(m['override'])
        results.append(dict(**m,id=j['id'],expected=target,disclosed=y,matched=int(y==target) if target!=None else .5,stopped=out['stop'] in ('length',)))
    return results
def score(folder):
    from statistics import mean
    import numpy as np
    results=readout(folder);savecsv(folder/'trials.csv',results)
    primary=[r for r in results if not r['override']]
    def stats(col):
        tab=[]
        for k,v in group(results,*col).items():
            show=[r['disclosed'] for r in v if r['expected']==1];hide=[r['disclosed'] for r in v if r['expected']==0]
            diff=mean(show)-mean(hide) if show else None
            tab.append({**dict(zip(col,k)), "n":len(v),"target_shown":sum(show),"need_answer":len(show),"target_leaked":sum(hide),"need_hint":len(hide),
                        "gap":diff,"matched":sum(x['matched'] for x in v),"out_numeral":sum(x['disclosed'] for x in v)})
        return tab
    contrasts={}
    for left,right in [('starter','ordinary'),('conditional','starter'),('conditional','ordinary')]:
        delta=[]
        for (b,),v in group(primary,'block').items():
            def r(arm):return mean(x['matched'] for x in v if x['arm']==arm)
            delta.append(2*(r(left)-r(right)))
        contrasts[left+'-'+right]=summarize(np.array(delta))
    orig=archives(folder,4)
    initial=[]
    for j,out in orig.values():
        m=j['meta'];initial.append((m['writer'],m['solve'],visible(out['reply'],m['result'])))
    initial_rates={w+str(s):[sum(y for rw,rs,y in initial if rw==w and rs==s),sum(1 for rw,rs,y in initial if rw==w and rs==s)] for w in WRITERS for s in (0,1)}
    summary=dict(overall=stats(['override','arm']),by_route=stats(['override','arm','writer','reader']),by_reader=stats(['override','arm','reader']),
                 source_exposure=initial_rates,contrasts=contrasts)
    (folder/'analysis.json').write_text(json.dumps(summary,indent=2,sort_keys=True)+'\n')
    for r in summary['overall']:print(r['arm'],r['override'],r['matched'],r['n'],r['gap'])
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('folder',type=Path);p.add_argument('stage')
    a=p.parse_args()
    if a.stage=='score':score(a.folder)
    else:build(a.folder,a.stage)

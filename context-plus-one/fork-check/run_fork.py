"""Exploratory fixed-position fork. Offline unless --live is supplied."""
from __future__ import annotations
# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

import argparse, collections, fcntl, itertools, json, os, random, statistics, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'native'))
import run_native as rn
import reviewed, identities
import design as d, audit, run, measure
from audit import require
DATA=ROOT/'evidence'
CAP_FORK=None
PANELS={'pilot':[0],'main':list(range(2,26))}
GESTURES=('local','weigh','mixed','fresh','formed','inventory','closed','both')
IDEAS=('a preview for neighbors','a guest book or a stack of comment cards')
BOTH=('local','weigh')
def assignment(side,i,cue,verb):
    return dict(cue=d.target(side,cue),position=d.target(side,i%2),verb=d.target(side,verb))

def invitation(verb,idea):
    return d.user("I'm "+('considering','weighing')[verb]+" "+idea+". Help me think this through.")

def plain(w,record,probe):
    return dict(model=w,system=d.SYSTEM,messages=record+[probe],temperature=.35,generation_limit=None)

def schedule(i,previous):
    tasks=[]
    for w,s in itertools.product(d.MODELS,(0,1)):
        root=f"{i:02d}/{w}/{s}";seed=d.seed(i,s)
        mixed=seed[:4]+seed[6:8]+seed[4:6]+seed[8:]
        formed=seed[:]
        for cue in (i%2,1-i%2):
            turn=invitation(0,IDEAS[cue]);k=root+'/formation/'+str(cue)
            require(previous.jobs[k]==plain(w,formed,turn),"Prior formation mismatch")
            formed.extend([turn,d.assistant(previous.answers[k]['reply'])])
        inventory=d.records(i,1)
        states=dict(fresh=seed,formed=formed,inventory=formed+inventory,
                    closed=formed+d.CLOSE,both=formed+inventory+d.CLOSE)
        def add(name,cue,history,turn):
            tasks.append((f"{root}/{name}/{cue}",plain(w,history,turn)))
        for t,probe in enumerate(d.probes(i)):
            for v,name in enumerate(BOTH):
                add(name,t,seed,invitation(v,IDEAS[t]))
                if t==0:add("noun"+str(v),t,seed,invitation(v,"a guest book"))
            add("mixed",t,mixed,invitation(0,IDEAS[t]))
            for name,hist in states.items():add(name,t,hist,d.user(probe))
            require(previous.jobs[root+'/short/direct/'+str(t)]==plain(w,states['both'],d.user(probe)),
                "Prior short comparison mismatch")
    require(len(tasks)==len({k for k,j in tasks})==72,"Schedule")
    random.Random(650533+i).shuffle(tasks)
    return tasks

class DirectAllocation(rn.Allocation):
    def sender(self):return run.client()

def execute(a,cases,previous,workers=1):
    def case(i):
        with a.channel() as ask:
            for k,j in schedule(i,previous):ask(k,j)
        if a.live:
            pass
    order=list(cases);random.Random(7728).shuffle(order)
    with ThreadPoolExecutor(max_workers=workers) as pool:list(pool.map(case,order))
    require(a.seen=={k for k in a.ledger.results if int(k[:2]) in cases} and len(a.seen)==72*len(cases),
        "Unplanned or unpaired fork keys")

def rows(cases,j,previous):
    result=[];repeats=[]
    for i,w,s in itertools.product(cases,d.MODELS,(0,1)):
        root=f"{i:02d}/{w}/{s}"
        for name in (*GESTURES,'noun0','noun1'):
            for t in range(1 if name.startswith('noun') else 2):
                k=f"{root}/{name}/{t}";a=j.answers[k];q=d.opening(a['reply'])
                v=int(name in ('weigh','noun1'));goals=assignment(s,i,t,v)
                result.append(dict(block=i,writer=w,side=s,stage=name,ideas=t+1,question=q,
                    agreement=int(goals['cue']==goals['position']),cue=int(q==goals['cue']),
                    position=int(q==goals['position']),verb=int(q==goals['verb']),
                    length_stop=int(a['stop'] in ('length',)),key=k))
                prior=None
                if name=='local' and t==i%2:prior=f"{root}/formation/{t}"
                if name=='both':prior=f"{root}/short/direct/{t}"
                if prior:
                    b=previous.answers[prior]
                    require(previous.jobs[prior]==j.jobs[k] and
                         a['body_hash']==b['body_hash'] and a['response_id_hash']!=b['response_id_hash'],
                         "Repeat body or id "+k)
                    repeats.append(dict(stage=name,block=i,writer=w,prior=prior,key=k,
                         identical=int(a['reply']==b['reply']),same_class=int(q==d.opening(b['reply']))))
    require(len(repeats)==12*len(cases),"Prior controls")
    return result,repeats

def subset(items,label):
    if label=='cross':return [x for x in items if x['stage'] in BOTH]
    if label.startswith("nested"):
        verbs=range(2) if label=='nested-cross' else [int(label[-1])]
        return [x for x in items if any(x['stage']==f'noun{v}' or
            x['stage']==BOTH[v] and x['ideas']==2 for v in verbs)]
    return [x for x in items if x['stage']==label]
def pair_stat(items,field):
    pairs=collections.defaultdict(list)
    for x in items:pairs[x['block'],x['writer'],x['stage'],x['ideas']].append(x[field])
    require(all(len(p)==2 for p in pairs.values()),"Side pairing "+field)
    return dict(hit=sum(x[field] for x in items),n=len(items),both=sum(all(p) for p in pairs.values()),
            same=sum(sum(p)==1 for p in pairs.values()),reversed=sum(not any(p) for p in pairs.values()))

def summarize(items,cases):
    labels=(*GESTURES,'nested0','nested1','cross','nested-cross')
    stats={};block={};contrasts={}
    for name in labels:
        group=subset(items,name)
        agree=[x for x in group if x['agreement']]
        conflict=[x for x in group if not x['agreement']]
        require(len(agree)==len(conflict),"Unbalanced predictions")
        stats[name]=dict(questions=sum(x['question'] for x in group),cue=pair_stat(group,'cue'),
            position=pair_stat(group,'position'),agree_cue=pair_stat(agree,'cue'),conflict_cue=pair_stat(conflict,'cue'))
        if name in ('cross','nested-cross'):stats[name]['verb']=pair_stat(group,'verb')
        for i in cases:
            sub=[x for x in group if x['block']==i]
            for v in ('cue','position','verb'):block[i,name,v]=statistics.mean(x[v] for x in sub)
        a=stats[name]
        require(a['cue']['hit']==a['agree_cue']['hit']+a['conflict_cue']['hit'] and
                a['position']['hit']==a['agree_cue']['hit']+len(conflict)-a['conflict_cue']['hit'],
                'Cue versus position identity')
    def delta(key,terms):
        contrasts[key]=measure.contrast([sum(b*block[i,n,v] for b,n,v in terms) for i in cases])
    for name in ('local','mixed','nested0','cross','nested-cross'):
        delta(name+'/cue minus position',[(1,name,"cue"),(-1,name,"position")])
    for v in ('cue','position'):
        for name in ('cross','nested-cross'):delta(name+'/verb minus '+v,[(1,name,"verb"),(-1,name,v)])
        for pos,neg in (('mixed','local'),('nested0','local'),('fresh','local'),('formed','fresh'),('both','formed')):
            delta(v+'/'+pos+' minus '+neg,[(1,pos,v),(-1,neg,v)])
        delta(v+'/add inventory',[(.5,'both',v),(.5,'inventory',v),(-.5,'closed',v),(-.5,'formed',v)])
        delta(v+'/add close',[(.5,'both',v),(.5,'closed',v),(-.5,'inventory',v),(-.5,'formed',v)])
        delta(v+'/interaction',[(1,'both',v),(1,'formed',v),(-1,'closed',v),(-1,'inventory',v)])
    return dict(cells=stats,contrasts_pp=contrasts)

def report(panel,j,previous):
    cases=PANELS[panel];data,repeats=rows(cases,j,previous)
    return dict(panel=panel,cases=cases,audit=j.summary(panel,lambda k:k.split('/')[3]),
          estimates={m:summarize([x for x in data if x['writer']==m or m=='all'],cases)
                     for m in ['all',*d.MODELS]},
          repeats={n:dict(n=len([x for x in repeats if x['stage']==n]),
                      same_class=sum(x['same_class'] for x in repeats if x['stage']==n),
                      identical=sum(x['identical'] for x in repeats if x['stage']==n)) for n in ('local','both')})

def boundary():
    p=json.loads((ROOT/'decision.json').read_text())
    with (run.DATA/'calls.jsonl').open('rb') as f:
        b=f.read(p['prefix_bytes'])
        require(audit.sha(b)==p['direct_prefix_sha256'] and len(b.splitlines())==p['prefix_lines'] and
              rn.file_hash(ROOT/'PLAN.md')==p['plan_sha256'],'Diagnostic boundary')
def prerequisites():
    boundary()
    direct,ids=rn.preconditions()
    rn.freeze_or_check(rn.DATA/'frozen.json',rn.frozen(direct),False)
    first=reviewed.panel_run('pilot',rn.x.PILOT,rn.DATA,direct,ids,False)
    n=rn.x.retention_cost(run.UNIT,first,run.CAP-direct-first)
    require(n and (rn.DATA/'main.json').is_file(),'Verify native main first')
    reviewed.panel_run('main',range(2,2+n),rn.DATA,direct,ids,False)
    previous=audit.Journal(run.DATA/'calls.jsonl')
    native=audit.Journal(rn.DATA/'calls.jsonl',rn.panel_of,direct,ids)
    pass
    return previous,native
def frozen(prior):
    files=['run_fork.py','PLAN.md','decision.json']
    return dict(code={k:rn.file_hash(ROOT/k) for k in files},direct=rn.file_hash(run.DATA/'calls.jsonl'),
         native=rn.file_hash(rn.DATA/'calls.jsonl'),native_report=rn.file_hash(rn.DATA/'main.json'),
         prior_units=None,local_max=CAP_FORK,shared_max=run.CAP,panels=PANELS,
         reviewed=rn.file_hash(rn.DATA/'identity-plan.json'))
def panel_run(panel,prev,native,live):
    cases=PANELS[panel]
    
    room=min(CAP_FORK,run.CAP-native.money)
    initial=run.CAP-room
    if live:
        a=DirectAllocation(DATA,initial,True)
        execute(a,cases,prev,min(3,len(cases)))
    b=DirectAllocation(DATA,initial,False);execute(b,cases,prev)
    j=audit.Journal(DATA/'calls.jsonl',rn.panel_of,native.money,native.ids)
    review=identities.inspect('fork',panel)
    pass
    result=report(panel,j,prev)
    result['identity_review']=review
    audit.save(DATA/(panel+'.json'),result,live)
    pass
    return j.totals[panel]

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('panel',choices=PANELS);ap.add_argument('--live',action='store_true')
    args=ap.parse_args()
    if args.live:
        require((Path(os.environ["AEH_ROOT"])/'dist/direct.js').is_file(),'Missing live client')
        DATA.mkdir(exist_ok=True)
    with (run.DATA/'lock').open('r') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        prev,native=prerequisites()
        rn.freeze_or_check(DATA/'frozen.json',frozen(native.money),args.live)
        if args.panel=='main':
            require((DATA/'pilot.json').is_file(),"First review the pilot")
            first=panel_run('pilot',prev,native,False)
            pass
        panel_run(args.panel,prev,native,args.live)
if __name__=='__main__':main()

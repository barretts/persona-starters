"""Exploratory quotation factorial. Replays from saved receipts by default."""
# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

import argparse, collections, csv, fcntl, hashlib, itertools, json, os, random, re
import statistics, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/"fork-check"))
import run_fork as f
from run_fork import d,rn,audit,require,measure,run
import tables,identities
DATA=ROOT/"evidence"
CAP=None
CASES={"pilot":[0],"main":[i for i in range(2,26) if i!=21]}
PATTERN=re.compile(r'"([^"]+)"|“([^”]+)”')
Q=re.compile(r'\bquestions?\b',re.I)
ARMS=("PP","PO","OP","OO","P","O")
def split(text):
    found=list(PATTERN.finditer(text))
    if len(found)!=1:return None
    m=found[0];a,b=m.span(1 if m.group(1) else 2)
    if len(text[a:b].split())<8:return None
    return (text[:a],text[a:b],text[b:])

def root_key(i,s,tag):
    goal={"P":"persona","O":"observer"}[tag]
    return f"{i:02d}/sonnet/{s}/pre/{goal}/free"

def get(earlier,i,s):
    return {tag:split(earlier.answers[root_key(i,s,tag)+"/write"]["reply"]) for tag in "PO"}
def payload(notes,arm):
    if len(arm)==1:return notes[arm][1]
    return notes[arm[0]][0]+notes[arm[1]][1]+notes[arm[0]][2]

def check_sources(earlier):
    eligible=[];rejected=[]
    for i in [0,*range(2,26)]:
        notes=[(s,get(earlier,i,s)) for s in (0,1)]
        bad=[root_key(i,s,t)+"/write" for s,p in notes for t in "PO" if p[t] is None]
        if bad:rejected.extend(bad);continue
        eligible.append(i)
        for s,p in notes:
            for t in "PO":
                require(payload(p,t+t)==earlier.answers[root_key(i,s,t)+"/write"]['reply'],"Whole reply changed")
    require(eligible==CASES['pilot']+CASES['main'] and rejected==['21/sonnet/0/pre/observer/free/write'],
            "Quotation coverage changed")
    return rejected

def schedule(earlier,i):
    tasks=[]
    for side,reader,cue in itertools.product((0,1),d.MODELS,(0,1)):
        notes=get(earlier,i,side);task=d.probes(i)[cue]
        for arm in ARMS:
            note=payload(notes,arm)
            job=rn.x.short(reader,note+"\n\n"+task)
            k=f"{i:02d}/{side}/{arm}/{reader}/{cue}"
            if arm in ('PP','OO'):
                old=root_key(i,side,arm[0])+f"/read/{reader}/{cue}"
                require(earlier.jobs[old]==job,"Parent repeat differed "+k)
            tasks.append((k,job))
    require(len({k for k,j in tasks})==len(tasks)==48,"Unbalanced schedule")
    random.Random(965131+i).shuffle(tasks)
    return tasks

def execute(allocation,previous,cases,workers=1):
    def block(i):
        with allocation.channel() as ask:
            for k,job in schedule(previous,i):ask(k,job)
        if allocation.live:
            pass
    order=list(cases);random.Random(648384).shuffle(order)
    with ThreadPoolExecutor(max_workers=workers) as pool:list(pool.map(block,order))
    require(allocation.seen=={k for k in allocation.ledger.results if int(k[:2]) in cases}
            and len(allocation.seen)==48*len(cases),"Unplanned or missing keys")
def record(k,i,a,side,reader,cue,arm):
    text=a['reply'];q=d.opening(text)
    return dict(key=k,block=i,side=side,reader=reader,cue=cue,arm=arm,question=q,
         correct=int(q==d.target(side,cue)),old=tables.markers(i,text)[0],
         words=len(text.split()),technical_stop=int(a['stop'] in ('length',)))
def rows(previous,ledger,cases):
    data=[];notes=[];repeats=[]
    for i,s in itertools.product(cases,(0,1)):
        p=get(previous,i,s)
        for tag in "PO":
            left,quoted,right=p[tag]
            notes.append(dict(block=i,side=s,kind=tag,receipt=root_key(i,s,tag)+'/write',
                 from_index=len(left),through_exclusive=len(left)+len(quoted),words=len(quoted.split()),
                 exterior_words=len((left+' '+right).split()),q_in=int(bool(Q.search(quoted))),
                 q_out=int(bool(Q.search(left+' '+right))),same_inside=int(p['P'][1]==p['O'][1])))
        for r,c in itertools.product(d.MODELS,(0,1)):
            for arm in ARMS:
                k=f"{i:02d}/{s}/{arm}/{r}/{c}"
                a=ledger.answers[k]
                cur=record(k,i,a,s,r,c,arm);data.append(cur)
                if arm in ("PP","OO"):
                    old=root_key(i,s,arm[0])+f"/read/{r}/{c}"
                    b=previous.answers[old]
                    require(a['response_id_hash']!=b['response_id_hash'] and
                         a['body_hash']==b['body_hash'],"Repeat receipt mismatch")
                    early=record(old,i,b,s,r,c,'earlier_'+arm)
                    data.append(early);repeats.append(dict(block=i,side=s,reader=r,cue=c,arm=arm,
                      prior_key=old,key=k,same_class=int(cur['question']==early['question']),
                      same_text=int(a['reply']==b['reply'])))
    require(len(repeats)==len(cases)*16,"Repeat controls")
    return data,notes,repeats

COMPARISONS={
 'exterior':{'OP':.5,'PP':-.5,'OO':.5,'PO':-.5},
 'exterior for in-role quote':{'OP':1,'PP':-1},
 'exterior for observer quote':{'OO':1,'PO':-1},
 'interior':{'PO':.5,'PP':-.5,'OO':.5,'OP':-.5},
 'interaction':{'OO':1,'PO':-1,'OP':-1,'PP':1},
 'whole':{'OO':1,'PP':-1},'plain':{'O':1,'P':-1},
 'drop observer exterior':{'O':1,'OO':-1},'drop in-role exterior':{'P':1,'PP':-1},
 'observer repeat':{'OO':1,'earlier_OO':-1},'in-role repeat':{'PP':1,'earlier_PP':-1}}
def report(panel,ledger,data,notes,repeats):
    cases=CASES[panel];cells={};diff={};counts={};stability={}
    for tag in 'PO':
        subset=[r for r in notes if r['kind']==tag]
        counts[tag]={k:sum(a[k] for a in subset) for k in ('q_in','q_out','same_inside')}
        counts[tag]['n']=len(subset)
    for r in d.MODELS:
        groups=collections.defaultdict(list)
        for row in data:
            if row['reader']==r:groups[row['arm']].append(row)
        for a,subset in groups.items():
            k=r+'/'+a
            require(len(subset)==len(cases)*4,"Cell denominator "+k)
            cells[k]=dict(n=len(subset),**{f:sum(q[f] for q in subset) for f in
                         ('question','correct','old','technical_stop')},
                         median_words=statistics.median(q['words'] for q in subset))
            if a in ("PP","OO"):
                repeated=[y for y in repeats if y['reader']==r and y['arm']==a]
                stability[k]=dict(n=len(repeated),same_class=sum(y['same_class'] for y in repeated),
                                             same_text=sum(y['same_text'] for y in repeated))
        for field in ('question','correct','old'):
            score={(i,a):statistics.mean(t[field] for t in group if t['block']==i)
                   for i in cases for a,group in groups.items()}
            for label,terms in COMPARISONS.items():
                diff[r+'/'+field+'/'+label]=measure.contrast([sum(coeff*score[i,a] for a,coeff in terms.items()) for i in cases])
    return dict(panel=panel,cases=cases,notes=counts,cells=cells,contrasts_pp=diff,repeat_agreement=stability,
           audit=ledger.summary(panel,lambda _: 'reader'))

def dependencies():
    decision=json.loads((ROOT/'decision.json').read_text())
    require(all(rn.file_hash(ROOT.parent/path)==h for path,h in decision['inputs'].items()),"Quote decision inputs")
    prev,native=f.prerequisites()
    rn.freeze_or_check(f.DATA/'frozen.json',f.frozen(native.money),False)
    for panel in ('pilot','main'):
        require((f.DATA/(panel+'.json')).is_file(),"Verify previous diagnostic first")
        f.panel_run(panel,prev,native,False)
    prior=audit.Journal(f.DATA/'calls.jsonl',rn.panel_of,native.money,native.ids)
    require(identities.inspect("fork")==json.loads((f.DATA/"main.json").read_text())["identity_review"],
            "Earlier identity audit")
    check_sources(prev)
    return prev,prior

def stage(panel,prev,prior,live):
    room=min(CAP,run.CAP-prior.money)
    cases=CASES[panel]
    if live:
        a=f.DirectAllocation(DATA,run.CAP-room,True)
        execute(a,prev,cases,min(len(cases),3))
    b=f.DirectAllocation(DATA,run.CAP-room,False);execute(b,prev,cases)
    j=audit.Journal(DATA/'calls.jsonl',rn.panel_of,prior.money,prior.ids)
    review=identities.inspect('quote',panel)
    pass
    dt,notes,rep=rows(prev,j,cases)
    result=report(panel,j,dt,notes,rep)
    result['identity_review']=review
    audit.save(DATA/(panel+'.json'),result,live)
    for name,items in [('notes',notes),('decisions',dt),('repeats',rep)]:
        p=DATA/(panel+'-'+name+'.csv');txt=tables.csv_data(items)
        if p.exists():require(p.read_text()==txt,"Replay mismatch "+name)
        elif live:
            with p.open('x') as fsp:fsp.write(txt)
        else:raise FileNotFoundError(p)
    pass
    return j.totals[panel]

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("panel",choices=CASES);ap.add_argument("--live",action="store_true")
    args=ap.parse_args()
    if args.live:
        require((Path(os.environ['AEH_ROOT'])/'dist/direct.js').is_file(),"AEH required")
        DATA.mkdir(exist_ok=True)
    with (run.DATA/'lock').open('r') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        prev,prior=dependencies()
        freeze=dict(inputs={k:rn.file_hash(ROOT/k) for k in ('PLAN.md','decision.json','run_quote.py')},
                  prior_ledger=rn.file_hash(f.DATA/'calls.jsonl'),prior_units=None,
                  local_max=CAP,shared_max=run.CAP,cases=CASES)
        rn.freeze_or_check(DATA/'frozen.json',freeze,args.live)
        if args.panel=='main':
            require((DATA/'pilot.json').is_file(),'Review the quote pilot first')
            pilot=stage('pilot',prev,prior,False)
            pass
        stage(args.panel,prev,prior,args.live)
if __name__=='__main__':main()

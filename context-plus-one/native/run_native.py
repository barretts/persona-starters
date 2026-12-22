"""Native compaction study. No calls by default. Commands are in NATIVE.md."""
from __future__ import annotations
# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

import argparse, collections, contextlib, fcntl, json, os, random, subprocess, sys, tempfile
import threading, time, re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import experiment as x
from bridge import Host, ROOT, h, utc
import audit, run, design as d
from audit import require, sha, canonical

DATA=ROOT/'evidence'
DIRECT=ROOT.parent/'evidence'
SPACING=1.55
def file_hash(path):
    with path.open('rb') as f:
        import hashlib
        return hashlib.file_digest(f,'sha256').hexdigest()

def frozen(direct):
    local=["experiment.py","host.mjs","bridge.py","run_native.py","transport.mjs","NATIVE.md","endpoints.py"]
    return dict(inputs={name:file_hash(ROOT/name) for name in local},
          shared={name:file_hash(ROOT.parent/name) for name in ["design.py","audit.py","run.py","measure.py"]},
          direct={name:file_hash(DIRECT/name) for name in ["calls.jsonl","pilot.json","main.json","depth.json","frozen.json"]},
          direct_units=None,cap=run.CAP,unit=run.UNIT,prices=None,pilot=list(x.PILOT),
          main_options=[24,16,8],node='v22.23.1',pi='1.4.0')
def freeze_or_check(path,obj,live):
    if live and not path.exists():
        with path.open('x') as f:
            f.write(run.encode(dict(utc=utc(),plan=obj))+'\n');f.flush();os.fsync(f.fileno())
    require(run.encode(json.loads(path.read_text())["plan"])==run.encode(obj),"Changed frozen file "+path.name)

def panel_of(k):return "pilot" if int(k.split('/')[0]) in x.PILOT else "main"
def native_type(k):
    parts=k.split('/')
    if len(parts)>3 and parts[1] in x.MODELS:
        if parts[-1]=='write':return 'writer'
        if 'read' in parts:return 'reader'
        if 'direct' in parts:return 'direct'
        return parts[3]
    return parts[1]

def preconditions():
    require(run.encode(json.loads((DIRECT/'frozen.json').read_text())['plan'])==run.encode(run.manifest()),"Direct freeze mismatch")
    journal=audit.Journal(DIRECT/'calls.jsonl')
    for name in ('pilot','main','depth'):
        require((DIRECT/(name+'.json')).is_file(),"Finish the controlled experiment first")
        result=audit.verify(name,journal)
        require(not result['duplicate_responses'],"Review direct response IDs first")
    pass
    return journal.money, journal.ids

class Allocation:
    """All native spends are added to the immutable direct ledger under its lock."""
    def __init__(self,folder,initial,live,spacing=SPACING,simulated=None):
        self.folder=folder; self.live=live; self.initial=initial; self.spacing=spacing
        self.ledger=run.Ledger(folder/'calls.jsonl')
        self.stopped=threading.Event();self.simulated=simulated
        self.seen=set(); self.jobs={}
        self.lock=self.ledger.lock
        pass
    @property
    def spent(self):return self.initial+self.ledger.spent
    def sender(self):
        env={k:os.environ[k] for k in ('PATH','HOME','LANG','TMPDIR','AEH_ROOT','EVAL_AGENTS_PREFIX','NODE_EXTRA_CA_CERTS') if k in os.environ}
        return subprocess.Popen(["node",str(ROOT/"transport.mjs")],cwd=ROOT,env=env,
             stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1)
    @contextlib.contextmanager
    def channel(self):
        child=None
        def ask(key,job):
            nonlocal child
            digest=h(job)
            require(job['model'] in x.MODELS and job['temperature']==.35 and
                 job.get('generation_limit') is None and job['messages'][-1]['role']=='user',
                 "Refuse invalid native job")
            require(not any(t in run.encode(job) for t in
                     ('/USER_ROOT/','/TEMP_ROOT/','Authentication header','file://')),"Unplanned local data")
            ledger=self.ledger
            with self.lock:
                require(key not in self.seen,'Unexpected duplicate key '+key)
                self.seen.add(key)
            for attempt in range(3):
                while True:
                    with self.lock:
                        require(not self.stopped.is_set(),"Another source failed")
                        require(ledger.hashes.get(key,digest)==digest,"Request changed "+key)
                        if key in ledger.results:return ledger.results[key]
                        require(self.live or self.simulated is not None,"Missing stored response "+key)
                        require(ledger.tries[key]<3 and key not in ledger.blocked,"Exhausted attempts "+key)
                        pass
                        delay=ledger.next-time.monotonic()
                        if delay<=0:
                            ledger.next=time.monotonic()+self.spacing
                            ledger.append(key,job=job,sha256=digest)
                            break
                    self.stopped.wait(delay)
                if self.simulated is not None:out=self.simulated(key,job)
                else:
                    if child is None or child.poll() is not None:child=self.sender()
                    child.stdin.write(run.encode(job)+'\n');child.stdin.flush()
                    line=child.stdout.readline()
                    require(line,"No receipt. Preserve open reservation "+key)
                    out=json.loads(line)
                with self.lock:
                    ledger.append(key,out=out)
                    if key in ledger.results:
                        require(out['body_hash']==audit.body(job),"Mismatched transport body "+key)
                        return out
                    require(key not in ledger.blocked,"Rejected native request "+key+" "+str(out.get('error','invalid')))
                    ledger.next=max(ledger.next,time.monotonic()+max(10,out.get('retry_s',0)))
            raise ValueError("No accepted response "+key)
        try:yield ask
        except BaseException:self.stopped.set();raise
        finally:
            if child:
                child.stdin.close();child.wait(timeout=190);child.stdout.close()

def trace_dir(folder):return folder/'traces'
def trace_path(folder,i,w,s):
    prefix=f"{i:02d}-{w}-{s}-"
    paths=sorted(trace_dir(folder).glob(prefix+'*.jsonl'))
    def finished(p):
        lines=p.read_bytes().splitlines()
        return bool(lines) and b'"type":"end"' in lines[-1]
    complete=[p for p in paths if finished(p)]
    require(len(complete)<=1,'Duplicate complete trace '+prefix)
    if complete:return complete[0]
    return trace_dir(folder)/(prefix+str(len(paths)+1).zfill(2)+".jsonl")

def one(case,allocation,sdk=False):
    with allocation.channel() as ask:
        x.controls(case,ask)
        for w,s in x.source_order(case):
            path=trace_path(allocation.folder,case,w,s)
            previously=path.exists()
            require(previously or allocation.live or allocation.simulated,"Incomplete native source "+str(path.name))
            with Host(w,ask,sdk=bool(sdk or not previously),path=path,saved_jobs=allocation.jobs) as session:
                x.source(case,w,s,session,ask)
        if allocation.live:
            pass

def execute(cases,allocation,sdk=False,workers=1):
    order=list(cases);random.Random(9496).shuffle(order)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(lambda case:one(case,allocation,sdk),order))
    keys={k for k in allocation.ledger.results if int(k.split('/')[0]) in cases}
    require(allocation.seen==keys and len(keys)==356*len(cases),"Native panel completeness")

def run_panel(panel,cases,folder,initial,priorids,live,sdk=False):
    a=Allocation(folder,initial,live)
    if live or sdk:
        if (folder/'calls.jsonl').exists():
            saved=audit.Journal(folder/'calls.jsonl',panel_of,initial,priorids)
            a.jobs=saved.jobs
        execute(cases,a,sdk,workers=min(3,len(cases)))
    b=Allocation(folder,initial,False)
    j=audit.Journal(folder/'calls.jsonl',panel_of,initial,priorids)
    pass
    b.jobs=j.jobs
    execute(cases,b,False)
    import endpoints
    result=endpoints.report(panel,list(cases),j,folder)
    report=folder/(panel+'.json')
    audit.save(report,result,live)
    pass
    return j.totals[panel]

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('panel',choices=['pilot','main'])
    options=parser.add_mutually_exclusive_group()
    options.add_argument('--live',action='store_true',help='Send requests under the shared cap')
    options.add_argument('--sdk',action='store_true',help='Optional local Pi replay using saved outputs')
    arg=parser.parse_args()
    if arg.live:
        require((Path(os.environ['AEH_ROOT'])/'dist/direct.js').is_file(),"AEH runtime required")
        DATA.mkdir(exist_ok=True);trace_dir(DATA).mkdir(exist_ok=True)
    with (DIRECT/'lock').open('r') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        initial,ids=preconditions()
        freeze_or_check(DATA/'frozen.json',frozen(initial),arg.live)
        if arg.panel=="pilot":
            return run_panel("pilot",x.PILOT,DATA,initial,ids,arg.live,arg.sdk)
        require((DATA/'pilot.json').is_file(),"Run and inspect native pilot before the main panel")
        first=run_panel("pilot",x.PILOT,DATA,initial,ids,False)
        n=x.retention_cost(run.UNIT,first,run.CAP-initial-first)
        require(n>0,"Insufficient projected headroom for matched panel")
        cases=list(range(2,2+n))
        freeze_or_check(DATA/'allocation.json',dict(pilot_units=None,cases=cases,
                        direct_units=None,pilot_hash=file_hash(DATA/'pilot.json')),arg.live)
        result=run_panel("main",cases,DATA,initial,ids,arg.live,arg.sdk)
        keys={int(k.split('/')[0]) for k in run.Ledger(DATA/'calls.jsonl').results}
        require(keys==set(cases)|set(x.PILOT),"Unscheduled native data")
        return result
if __name__=="__main__":main()

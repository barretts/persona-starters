"""Append-only live transport receipts. Only public experiment messages reach the client."""
from __future__ import annotations
# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

import argparse, os, sys, collections, subprocess, json, hashlib, pathlib, time, datetime, random, queue, threading, math
from pathlib import Path
HERE=Path(__file__).resolve().parent
RATES=None
VALID={"sonnet":("claude-sonnet-4-6",),"haiku":("anthropic.claude-haiku-4-5-20251001-v1:0","claude-haiku-4-5-20251001"),"mini":("gpt-4o-mini","gpt-4o-mini-2024-07-18")}
def canon(x): return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":"))
def sha(b): return hashlib.sha256(b).hexdigest()
def stamp(): return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="milliseconds")
def writejson(p,d):
    with Path(p).open('x') as f: f.write(canon(d)+'\n')
def lines(p):
    if not Path(p).exists():return
    with Path(p).open() as f:
        for l in f: yield json.loads(l)
def jsonl(p,rows):
    with Path(p).open("x") as f:
        for v in rows:f.write(canon(v)+'\n')
def seal(dir,files,kind,extra=None):
    manifest={"kind":kind,"time_utc":stamp(),"files":{str(f):sha((dir/f).read_bytes()) for f in files},**(extra or {})}
    writejson(dir/(kind+".json"),manifest)
    return sha(canon(manifest).encode())
def makejob(model,system,msgs,cap,temp=.35):
    return dict(model=model,system=system,messages=[dict(role=m["role"],content=m["content"]) for m in msgs],generation_limit=None,temperature=temp)
def insert(rows,meta,call):
    uid=sha(canon([meta,call]).encode())[:22]
    rows.append({"id":uid,"meta":meta,"call":call})
def verify_plan(plan):
    assert len({j['id'] for j in plan})==len(plan)
    for j in plan:
        assert j["id"]==sha(canon([j["meta"],j["call"]]).encode())[:22]
        c=j['call'];assert c['model'] in RATES and c['messages'][-1]['role']=='user'
        assert set(c)=={'model','messages','temperature','generation_limit','system'}
        assert all(m["role"]==('assistant' if i%2 else 'user') for i,m in enumerate(c["messages"]))
        assert len(canon(c))<95000 and c['generation_limit']<=None
def arrived(job,r):
    return (r.get('http')==200 and r.get('returned_model') in VALID[job['model']] and r.get('wire_matches') is True and
            r.get('stop') in ('end_turn','stop','length',) and r.get('input_tokens',0)>0 and r.get('output_tokens',0)>0 and
            isinstance(r.get('reply'),str) and bool(r.get('response_id_hash')))
def ok(job,r):
    return arrived(job,r)
def cost(m,r):
    raise RuntimeError("Private configuration omitted from the historical source")
def receipts(folder,plan=None):
    folder=Path(folder)
    index={j['id']:j for j in (plan if plan is not None else lines(folder/"plan.jsonl"))}
    success={}; attempt=collections.Counter()
    for row in lines(folder/"receipts.jsonl"):
        k=row['id']; assert k in index and k not in success, k
        assert row["call_sha256"]==sha(canon(index[k]["call"]).encode()) and row['attempt']==attempt[k]+1
        attempt[k]+=1
        assert row["valid"]==ok(index[k]["call"],row["out"])
        if row['valid']:success[k]=row['out']
    return success,attempt
def status(dir):
    dir=Path(dir);plan=list(lines(dir/'plan.jsonl')); verified,attempts=receipts(dir,plan)
    models={x["id"]:x["call"]["model"] for x in plan}
    rows=list(lines(dir/'receipts.jsonl'))
    return dict(ready=len(verified),planned=len(plan),attempts=sum(attempts.values()),
                failures=dict(collections.Counter(r['out'].get("error",r['out'].get("stop","format")) for r in rows if not r['valid'])),
                models=dict(collections.Counter(x['returned_model'] for x in verified.values())),
                stops=dict(collections.Counter(x['stop'] for x in verified.values())),
                nominal_cost_usd=None,
                input_tokens=None,output_tokens=None)
def run(dir,n,spacing,attempt_limit,limit):
    if (dir/'closed.json').exists():raise ValueError("closed evidence directory")
    pre=json.loads((dir/'frozen.json').read_text())
    for p,s in pre['files'].items():
        if sha((dir/p).read_bytes())!=s:raise RuntimeError("changed input: "+p)
    if pre.get('code'):
        for fn,digest in pre["code"].items():
            if sha((HERE/fn).read_bytes())!=digest:raise RuntimeError('changed source '+fn)
    plan=list(lines(dir/'plan.jsonl'));verify_plan(plan)
    done,counts=receipts(dir,plan)
    total=len(plan); completed=len(done)
    start=time.monotonic()
    sched=queue.Queue()
    seen_http={r["id"] for r in lines(dir/"receipts.jsonl") if r["out"].get("http")==200}
    for j in plan:
        if j["id"] not in done and counts[j["id"]]<attempt_limit and j["id"] not in seen_http:sched.put(j)
    results=dir/'receipts.jsonl'
    failures=collections.Counter()
    log=threading.Lock();stop=threading.Event()
    gate=threading.Lock();after=0.0
    start_stats=status(dir);spent=start_stats["nominal_cost_usd"]
    print(stamp(),dir,"resume",completed,"of",total,"workers",n,flush=True)
    def worker(offset):
        nonlocal completed,spent,after
        time.sleep(offset*spacing/n)
        client=None
        try:
            while not stop.is_set():
                try:j=sched.get_nowait()
                except queue.Empty:break
                while not stop.is_set():
                    with gate:
                        delay=after-time.monotonic()
                        if delay<=0:
                            after=time.monotonic()+spacing;break
                    stop.wait(min(1.0,delay))
                if stop.is_set():break
                t=time.monotonic(); k=j['id'];c=j["call"];birth=stamp()
                try:
                    if not client or client.poll() is not None:
                        env={a:b for a,b in os.environ.items() if a in ('HOME','PATH','LANG','LC_ALL','TMPDIR','AEH_ROOT','EVAL_AGENTS_PREFIX','PS_TRANSPORT','NODE_EXTRA_CA_CERTS')}
                        if env.get('PS_TRANSPORT')=='public':
                            for var in ['OPENAI_API_KEY','ANTHROPIC_API_KEY']:
                                if var in os.environ:env[var]=os.environ[var]
                        client=subprocess.Popen(['node',str(HERE/'client.mjs')],cwd=HERE,env=env,
                                   stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,bufsize=1)
                    client.stdin.write(canon(c)+'\n');client.stdin.flush()
                    r=json.loads(client.stdout.readline())
                except Exception as err:
                    r={"error":"client-"+type(err).__name__}
                    if client: client.kill();client.wait()
                    client=None
                success=ok(c,r)
                with log:
                    counts[k]+=1
                    receipt=dict(id=k,call_sha256=sha(canon(c).encode()),attempt=counts[k],start_utc=birth,end_utc=stamp(),out=r,valid=success)
                    with results.open("a") as f:
                        f.write(canon(receipt)+'\n')
                        f.flush()
                    pass
                    if r.get('http')==429:
                        with gate:
                            after=max(after,time.monotonic()+max(30,float(r.get('retry_s') or 0)))
                    if success:completed+=1
                    else:failures[r.get('error',r.get('stop','mismatch'))]+=1
                    if not success or completed%50==0 or completed==total:
                        pass
                    if (not success and (r.get('error') in ['auth','forbidden','bad-request','invalid-call','invalid-AEH-spec','provider-unavailable','invalid-AEH-result'] or
                        (r.get('http')==200 and r.get('stop') not in ('length',)))) or spent>=limit or sum(failures.values())>max(6,.03*max(1,completed-len(done))):
                        stop.set()
                # Never regenerate a returned answer. Retry only absent responses due to transport.
                if not success and counts[k]<attempt_limit and r.get('http')!=200 and not stop.is_set():
                    time.sleep(min(20,2**counts[k])+(8 if r.get("http")==429 else 0));sched.put(j)
                time.sleep(max(0,spacing-(time.monotonic()-t)))
        finally:
            if client:
                client.stdin.close()
                try:client.wait(timeout=5)
                except subprocess.TimeoutExpired:client.kill();client.wait()
    threads=[threading.Thread(target=worker,args=(i,)) for i in range(n)]
    for th in threads:th.start()
    for th in threads:th.join()
    st=status(dir);print(canon(st),flush=True)
    if st['ready']==total and total>0:
        seal(dir,['plan.jsonl','receipts.jsonl','frozen.json'],'closed',st)
    else: sys.exit(2)
def sources(*names):
    return {name:sha((HERE/name).read_bytes()) for name in names}
def freeze(dir,plan,files=(),extra_code=(),extra=None):
    verify_plan(plan);dir.mkdir(parents=True,exist_ok=True)
    jsonl(dir/'plan.jsonl',plan)
    seal(dir,['plan.jsonl',*files],'frozen',dict(code=sources('client.mjs','batch.py',*extra_code),n=len(plan),**(extra or {})))
if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('folder',type=Path);a.add_argument('--live',action='store_true');a.add_argument('--workers',type=int,default=3)
    a.add_argument('--spacing',type=float,default=1.55);a.add_argument('--attempts',type=int,default=3);a.add_argument('--ceiling',type=float,default=None)
    args=a.parse_args()
    if not args.live: print(canon(status(args.folder)))
    else:
        lock=args.folder/'run.lock'
        import fcntl
        with lock.open('a') as f:
            fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
            run(args.folder,args.workers,args.spacing,args.attempts,args.ceiling)

"""Offline verification by default. --live is required to contact a provider."""
# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

from suite import *
import argparse,traceback,hashlib
def manifest():
    paths=[H/n for n in ('PROTOCOL.md','meter.py','suite.py','forks.py','gate.mjs','host.mjs','preflight.jsonl','collect.py')]
    paths+=[SRC/n for n in ('design.py','run.py','depot.mjs','audit.py','native/bridge.py','native/experiment.py',
            'evidence/calls.jsonl','native/evidence/calls.jsonl','quote-check/evidence/calls.jsonl')]
    paths+=[H.parent/'retained-exchanges/panel.py']
    def hashf(p):
        with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
    return dict(files={str(p.relative_to(H.parent)):hashf(p) for p in paths},new=list(NEW),
                prices=None,cap=CAP,unit=UNIT)
def freeze(live):
    f=H/'freeze.json'
    a=manifest()
    if live and not f.exists():
        assert (H/'calls.jsonl').stat().st_size==0
        with f.open('x') as file:
            json.dump(dict(utc=utc(),manifest=a),file,indent=2);file.flush();os.fsync(file.fileno())
    assert json.loads(f.read_text())['manifest']==a,'Manifest changed'
def native(s,i):
    return [lambda i=i,m=m,h=h:s.native(i,m,h) for m in NEW for h in (0,1)]
def phase(s,label):
    L=s.L;L.phase=label
    pass
def pilot(s):
    phase(s,'pilot-sources')
    # Write the new source records and produce, but do not deliver, the list of reader jobs.
    a=native(s,0)+[lambda i=i:s.direct(i) for i in (0,1)]
    todo=[]
    for result in s.concurrent(a):
        if isinstance(result,list):todo.extend(result)
        else:
            saved,tasks=result;todo.extend(tasks)
            if next(iter(saved.jobs)).startswith('00/'):todo.extend(s.fork(0,saved))
    todo.extend(s.fixed(0)+s.native_extra(0))
    phase(s,'pilot-probes')
    s.batch(todo)
    assert len([k for k in s.allkeys if k.startswith('native/')])==1314
    assert len([k for k in s.allkeys if k.startswith('fork/')])==108
    assert len([k for k in s.allkeys if k.startswith('quote/')])==72
    phase(s,'pilot-verified')
def main(s):
    ids=list(MAIN)
    random.Random(240417).shuffle(ids)
    parts=defaultdict(list)
    def buffer(items):
        for k,j in items:
            group=stage(k)
            if group=='direct' or group=='native':section=0
            elif group in ('retained','quote','fork'):section=1
            elif group.endswith('.self'):section=2
            elif group=='load':section=4
            else:section=3
            parts[section].append((k,j))
    for i in ids:
        buffer(s.native_extra(i)+s.fixed(i))
    for n in range(0,len(ids),2):
        pair=ids[n:n+2];phase(s,'main-sources-'+'-'.join(map(str,pair)))
        actions=[f for i in pair for f in native(s,i)]+[lambda i=i:(i,*s.direct(i)) for i in pair]
        for result in s.concurrent(actions):
            if isinstance(result,list):buffer(result)
            else:
                i,saved,items=result
                buffer(items+s.fork(i,saved)+s.retained(i,saved))
        s.batch(parts.pop(0,[]),13371+n)
    for which,label in ((1,'quotation-forks-retained'),(2,'same-model-transfers'),(3,'cross-model-transfers')):
        phase(s,label)
        a=parts.pop(which)
        for i in ids:
            target=[(k,j) for k,j in a if int(k.split('/')[1])==i]
            s.batch(target,1271+i)
    assert not parts
    for i in range(2,10):
        phase(s,'load-'+str(i))
        _,jobs=s.direct(i,True)
        s.batch(jobs,1081+i)
    phase(s,'all-panels-verified')

def run():
    p=argparse.ArgumentParser()
    p.add_argument('panel',choices=['pilot','main'])
    p.add_argument('--live',action='store_true')
    p.add_argument('--sdk',action='store_true')
    args=p.parse_args()
    assert __debug__ and not (args.sdk and args.live)
    os.umask(0o077)
    L=Meter(args.live)
    freeze(args.live)
    mode='sdk' if args.sdk else 'collect' if args.live else 'audit'
    s=Suite(L,H,mode,workers=14)
    try:
        pilot(s)
        if args.panel=='main':
            if args.live:
                stamp=json.loads((H/'pilot-ok.json').read_text())
                assert stamp['pilot_count']==len(s.allkeys) and stamp['freeze']==sha((H/'freeze.json').read_bytes())
            main(s)
        assert s.allkeys==set(L.results) and not L.pending
        result=L.status(args.panel+'-complete')
        if args.live:info(H/(args.panel+'-completed.json'),result)
        pass
    except BaseException as exc:
        L.halt.set()
        s.close()
        L.status('stopped-'+type(exc).__name__)
        raise
    finally:
        s.close();L.close()
if __name__=='__main__':run()

"""One local, append-only ledger for the whole extension, including pilots and retries."""
# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

from pathlib import Path
from datetime import datetime,timezone
from collections import Counter, defaultdict
from hashlib import sha256
import json, os, sys, time, threading, subprocess, fcntl, re, math
H=Path(__file__).resolve().parent
SRC=H.parent/'context-plus-one'
sys.path[:0]=[str(SRC),str(SRC/'native'),str(H.parent/'retained-exchanges')]
import run as legacy, audit, design as d
NEW=('gemini','terra','haiku')
OLD=('sonnet','mini')
ALL=OLD+NEW
IDS={'gemini':'gemini-3.7-flash','terra':'gpt-5.6-terra','haiku':'claude-haiku-5-5'}
legacy.VALID.update({m:(v,) for m,v in IDS.items()})
UNIT=None
CAP=None
PREFLIGHT=None 
RATES=None
UPS=None
WINDOW=None
ENC=legacy.encode
def sha(x):return sha256(x).hexdigest()
def utc():return datetime.now(timezone.utc).isoformat()
def info(p,x):
    tmp=p.with_suffix('.tmp')
    with tmp.open('w') as f:
        json.dump(x,f,indent=2,sort_keys=True)
        f.flush();os.fsync(f.fileno())
    tmp.replace(p)
def settings(j):
    m=j['model']
    if m in OLD:return j
    assert m in NEW and j['temperature']==.35
    return dict(j,temperature=.35 if m=='gemini' else None,reasoning_effort='low',
                limit_field=None,
                generation_limit=None)
def body(j):
    m=j['model']
    if m in OLD:return audit.body(j)
    data=dict(model=IDS[m],reasoning_effort='low')
    data[j['limit_field']]=j['generation_limit']
    if j['temperature'] is not None:data['temperature']=j['temperature']
    data['messages']=[dict(role='system',content=j['system'])]+[dict(role=x['role'],content=x['content']) for x in j['messages']]
    return sha(json.dumps(data,separators=(',',':'),ensure_ascii=False).encode())
def price(j,o=None):
    raise RuntimeError("Private configuration omitted from the historical source")
def good(j,o):
    return bool(legacy.valid(j,o) and 0<o['output_tokens']<=j['generation_limit'] and
                o['body_hash']==body(j) and re.fullmatch(r'[0-9a-f]{64}',o['response_id_hash'])
                and price(j,o)<=price(j))
def spawn(m):
    if m in OLD:return legacy.client()
    env={k:os.environ[k] for k in ('HOME','PATH','EVAL_AGENTS_PREFIX','NODE_EXTRA_CA_CERTS','LANG','TMPDIR') if k in os.environ}
    return subprocess.Popen(['node',str(H/'gate.mjs')],env=env,cwd=H,stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1)
class Meter:
    def __init__(self,live=False):
        self.live=live
        self.file=H/'calls.jsonl'
        self.spent=None
        self.peak=self.spent
        self.results={};self.digests={};self.pending={};self.tries=Counter();self.failed=Counter();self.saved_native={}
        self.usage=Counter();self.counts=Counter();self.stops=Counter();self.duplicates=Counter()
        self.costgroups=Counter()
        self.seen=set();self.children=[];self.local=threading.local()
        self.lock=threading.RLock();self.halt=threading.Event()
        self.next=defaultdict(float)
        self.phase='startup'
        if live:
            self.guard=(H/'run.lock').open('a')
            fcntl.flock(self.guard,fcntl.LOCK_EX|fcntl.LOCK_NB)
        if self.file.exists():
            for ln in self.file.open():self.apply(json.loads(ln))
        if self.pending:raise RuntimeError('Unresolved dispatch. Review before resumption '+str(list(self.pending)))
        if live:self.fd=self.file.open('a')
    def apply(self,row):
        k=row['key']
        if 'job' in row:
            j=row['job']; h=sha(ENC(j).encode())
            assert k not in self.results and k not in self.pending
            assert self.digests.setdefault(k,h)==h==row['sha256']
            self.tries[k]+=1
            assert self.tries[k]<=3
            self.pending[k]=j
            if k.startswith('native/') and '/read/' not in k:self.saved_native[k]=j
            pass;self.peak=max(self.spent,self.peak)
            pass
            return
        j=self.pending.pop(k);o=row['out'];m=j['model']
        if good(j,o):
            self.results[k]=o
            cost=None
            pass
            self.usage[m]+=cost;self.counts[m]+=1
            pass
            self.duplicates[o['response_id_hash']]+=1
            if o['stop'] in ('length',):self.stops[m]+=1
        else:
            self.failed[str(o.get('error','invalid-receipt'))]+=1
            if o.get('error') not in legacy.RETRY|{'http-429','http-408','http-500','http-503','http-502','http-504','AbortError'} or 'reply' in o:
                raise RuntimeError(f"Review technical rejection {k} {o.get('error')} {o.get('hint')} {o.get('stop')}")
    def append(self,k,g,**kw):
        row=dict(utc=utc(),key=k,group=g,**kw)
        self.fd.write(ENC(row)+'\n');self.fd.flush();os.fsync(self.fd.fileno())
        self.apply(row)
    def status(self,state='running'):
        with self.lock:
            data=dict(utc=utc(),pid=os.getpid(),phase=self.phase,state=state,accepted=len(self.results),
                in_flight=len(self.pending),attempts=sum(self.tries.values()),per_model=self.counts,
                nominal_usd_incl_reserves=None,peak=self.peak/UNIT,cap=CAP/UNIT,
                usage_usd=None,groups={m:v/UNIT for m,v in self.costgroups.items()},
                failures=self.failed,stops=self.stops,extra_id_uses=sum(n-1 for n in self.duplicates.values() if n>1))
            if self.live:info(H/'status.json',data)
            return data
    def send(self,k,base,group):
        if self.halt.is_set():raise RuntimeError("stopped")
        j=settings(base);m=j['model'];h=sha(ENC(j).encode())
        assert '/USER_ROOT/' not in ENC(j) and 'file://' not in ENC(j)
        with self.lock:
            if k in self.digests:assert self.digests[k]==h,k
            if k in self.results:return self.results[k]
            if not self.live:raise ValueError('missing '+k)
            if k in self.pending:raise ValueError('already pending '+k)
        if not hasattr(self.local,'proc'):self.local.proc={}
        ptype='original' if m in OLD else 'new'
        proc=self.local.proc.get(ptype)
        if not proc or proc.poll() is not None:
            proc=spawn(m);self.local.proc[ptype]=proc
            with self.lock:self.children.append(proc)
        while not self.halt.is_set():
            with self.lock:
                if self.tries[k]>=3:raise RuntimeError('retry limit '+k)
                delay=max(self.next[m],self.next['all'])-time.monotonic()
                if self.spent+price(j)>CAP:
                    if not self.pending:raise RuntimeError('budget cap before '+k)
                    delay=max(delay,.5)
                if delay<=0:
                    self.next[m]=time.monotonic()+.65
                    self.next['all']=time.monotonic()+.22
                    self.append(k,group,job=j,sha256=h)
            if delay>0:
                self.halt.wait(delay)
                continue
            proc.stdin.write(ENC(j)+'\n');proc.stdin.flush()
            out=json.loads(proc.stdout.readline())
            with self.lock:
                self.append(k,group,out=out)
                if k in self.results:
                    n=len(self.results)
                    if n%25==0 or n<=3:self.status()
                    if n%None==0:pass
                    return out
                self.next[m]=time.monotonic()+max(12*2**(self.tries[k]-1),out.get('retry_s') or 0)
        raise RuntimeError('stopped')
    def close(self):
        for p in self.children:
            if p.poll() is None:
                p.stdin.close();p.wait(timeout=10)
        if self.live:self.fd.close()

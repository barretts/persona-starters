"""Concurrent model scheduling with one rolling limit. Input, cost and receipt routines unchanged."""
# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

import recover, chain, meter
from meter import H, time, datetime, json, sys, utc, info, sha
from collections import deque

class Pace:
    def __init__(self,starts=()):
        self.starts=deque(starts)
        self.count=0
        self.until=0.0
        self.pause=0.0
        self.models=set()
        self.limited=False
    def limit(self):
        if self.limited:return 38
        return 44 if self.count < 90 else 48
    def floor(self,now):
        while self.starts and now-self.starts[0]>=60.15:self.starts.popleft()
        n=self.limit()
        return max(self.pause,self.starts[-n]+60.15 if len(self.starts)>=n else 0.)
    def record(self,now,m,ready,deadlines):
        assert self.floor(now)<=now+.001
        if now>=self.until or self.limited:
            self.models=set()
        self.starts.append(now)
        self.count+=1
        self.models.add(m)
        self.until=max(now,self.until)+(60.2/self.limit())
        # Within a wave every available route gets at most one start.
        for v in self.models:deadlines[v]=max(deadlines[v],self.until)
        more=(not self.limited and any(v not in self.models and deadlines[v]<=now for v in ready))
        return max(self.floor(now),now if more else self.until)
    def throttle(self,now,delay):
        self.limited=True
        self.pause=max(self.pause,now+max(delay,65))
        self.until=self.pause
        self.models.clear()
        return self.pause

class Concurrent(recover.Ledger):
    def __init__(self,*args,**kw):
        super().__init__(*args,**kw)
        self.waiters={}
        if not self.live:return
        edge=json.loads((H/'speed-boundary.json').read_text())
        assert sha((H/'parallel.py').read_bytes())==edge['scheduler']
        with self.file.open('rb') as f:
            assert sha(f.read(edge['offset']))==edge['ledger_prefix']
        # Reconstruct the rolling count across process changes, including pre-change work.
        now=time.monotonic(); wall=time.time()
        recent=deque(maxlen=60)
        new_count=0;limited=False;pause=0.
        with self.file.open('rb') as f:
            for line in f:
                x=json.loads(line)
                t=now+(datetime.fromisoformat(x['utc']).timestamp()-wall)
                if 'job' in x:
                    recent.append(t)
                    if f.tell()>edge['offset']:new_count+=1
                elif x['out'].get('error') in ('rate','http-429'):
                    limited|=f.tell()>edge['offset']
                    pause=max(pause,t+max(65,x['out'].get('retry_s') or 0))
        self.pace=Pace(recent)
        self.pace.count=new_count;self.pace.limited=limited;self.pace.pause=pause
        self.next['all']=max(self.next['all'],self.pace.floor(now))
        print(utc(),'global pacing',self.pace.limit(),'per minute; verified prior deliveries',len(self.results),flush=True)
    def send(self,k,j,g):
        if not self.live or k in self.results:return super().send(k,j,g)
        with self.lock:self.waiters[k]=j['model']
        try:return super().send(k,j,g)
        finally:
            with self.lock:self.waiters.pop(k,None)
    def append(self,k,g,**kw):
        m=kw['job']['model'] if 'job' in kw else self.pending[k]['model']
        super().append(k,g,**kw)
        now=time.monotonic()
        if 'job' in kw:
            self.waiters.pop(k,None)
            before=self.pace.limit()
            self.next['all']=self.pace.record(now,m,self.waiters.values(),self.next)
            if before!=self.pace.limit():print(utc(),'increasing shared starts per minute to',self.pace.limit(),flush=True)
        elif k not in self.results:
            self.waiters[k]=m
            if kw['out'].get('error') in ('http-429','rate'):
                self.next['all']=self.pace.throttle(now,kw['out'].get('retry_s') or 0)
                print(utc(),'provider rate limit; shared cooldown and sustained fallback to 38/min',flush=True)
    def status(self,state='running'):
        data=super().status(state)
        if self.live:
            info(H/'pace.json',dict(utc=utc(),starts_since_change=self.pace.count,rolling_limit=self.pace.limit(),
                 fallback=self.pace.limited,models_waiting=sorted(set(self.waiters.values())),in_flight=len(self.pending)))
        return data
def install():
    recover.Ledger=Concurrent
    recover.paced.collect.Meter=Concurrent
if __name__=='__main__':
    install()
    if sys.argv[1:]==['--live-after-pilot']:
        try:chain.run()
        except BlockingIOError:raise
        except BaseException:
            chain.statusline('Stopped for review','See the collector log and status. No further calls are scheduled by this process.')
            raise
    else:recover.paced.collect.run()

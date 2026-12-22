"""Additional cells only. No prior response is scored as a fresh generation."""
# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

from meter import *
import experiment as pi, bridge, forks, panel, random, itertools
from types import SimpleNamespace
from concurrent.futures import ThreadPoolExecutor,as_completed
d.MODELS=NEW
pi.MODELS=NEW
bridge.ROOT=H
MAIN=tuple(range(2,26))
def stage(k):
    a=k.split('/')
    if a[0]=='direct' and any(p.startswith('load') for p in a):return 'load'
    if 'read' in a:
        w,m=a[2],a[-2]
        if w==m:return a[0]+'.self'
        return a[0]+('.prior-source' if w in OLD else '.prior-reader' if m in OLD else '.cross')
    return a[0]
def archived():
    bins=defaultdict(list)
    for name,sub in [('native','native'),('direct',''),('quote','quote-check')]:
        for row in map(json.loads,(SRC/sub/'evidence/calls.jsonl').open()):
            if 'job' not in row:continue
            k=row['key'];j=row['job']
            if j['model']!='sonnet':continue
            if name!='quote' and '/read/sonnet/' not in k:continue
            if '/load' in k:namehere='load'
            else:namehere=name
            assert sha(ENC(j).encode())==row['sha256']
            if name=='quote':assert '/sonnet/' in k
            for m in NEW:
                tag=k.rsplit('/sonnet/',1)
                key=name+'/'+tag[0]+'/'+m+'/'+tag[1]
                bins[namehere,int(k[:2])].append((key,dict(j,model=m)))
    for header,items in bins.items():
        uniq={}
        for k,j in items:assert uniq.setdefault(k,j)==j
        bins[header]=list(uniq.items())
    assert sum(len(v) for (n,_),v in bins.items() if n=='quote')==576*len(NEW)
    return bins

class Suite:
    def __init__(self,L,root,mode='collect',workers=12):
        self.L=L;self.root=root;self.mode=mode
        self.bins=archived()
        self.allkeys=set();self.mutex=threading.Lock()
        self.pool=ThreadPoolExecutor(max_workers=workers)
    def close(self):self.pool.shutdown(wait=True,cancel_futures=True)
    def one(self,k,j):
        with self.mutex:
            if k in self.allkeys:raise RuntimeError('Duplicate key '+k)
            self.allkeys.add(k)
        return self.L.send(k,j,stage(k))
    def batch(self,items,shuffle=310351):
        tasks=list(items)
        random.Random(shuffle).shuffle(tasks)
        futs=[self.pool.submit(self.one,k,j) for k,j in tasks]
        try:
            for f in as_completed(futs):f.result()
        except BaseException:
            self.L.halt.set()
            for f in futs:f.cancel()
            raise
    def concurrent(self,actions):
        fs=[self.pool.submit(action) for action in actions]
        try:return [f.result() for f in as_completed(fs)]
        except BaseException:
            self.L.halt.set()
            for f in fs:f.cancel()
            raise
    @staticmethod
    def addread(q,k,j):
        q.append((k,j))
        if j['model']==NEW[0]:
            for r in OLD:q.append((k.replace('/read/'+NEW[0]+'/', '/read/'+r+'/'),dict(j,model=r)))
    def direct(self,i,depth=False):
        saved=SimpleNamespace(jobs={},answers={})
        todo=[]
        def ask(key,j):
            k='direct/'+key
            if '/read/' in key:
                self.addread(todo,k,j);return ''
            if '/formation/' in key and depth:
                out=self.L.send(k,j,stage(k))
            elif '/formation/' in key or key.endswith(('/summary','/write')):
                out=self.one(k,j)
            else:
                todo.append((k,j));saved.jobs[key]=j;return ''
            saved.jobs[key]=j;saved.answers[key]=out
            return out['reply']
        d.trial(i,ask,depth)
        todo.extend(self.bins['load' if depth else 'direct',i])
        return saved,todo
    def fork(self,i,saved):
        return [('fork/'+k,j) for k,j in forks.schedule(i,saved)]
    def retained(self,i,saved):
        items=[]
        for m,h,t in itertools.product(NEW,(0,1),(0,1)):
            root=f'{i:02d}/{m}/{h}'
            full,summ=[saved.jobs[f'{root}/{s}/direct/{t}']['messages'] for s in ('pre','post')]
            orig=full[8:12];rev=d.seed(i,1-h)[8:12]
            rest=[orig[0],d.assistant(panel.RESTATE[orig[0]['content']]),orig[2],d.assistant(panel.RESTATE[orig[2]['content']])]
            for z in (1,3):
                assert rev[z]['content']==' '.join(re.split(r'(?<=[.?]) ',orig[z]['content'])[::-1])
            for arm,msg in zip(panel.ARMS,[full,summ]+[summ[:2]+x+summ[2:] for x in (orig,rev,rest)]):
                items.append((f'retained/{root}/{t}/{arm}',dict(model=m,system=d.SYSTEM,messages=msg,temperature=.35,generation_limit=None)))
        return items
    def native(self,i,m,s):
        todo=[];origjobs={}
        name=f'{i:02d}-{m}-{s}'
        path=self.root/'tapes'/f'{name}.jsonl'
        exists=path.exists()
        if exists:use=path
        else:
            if self.mode=='audit':raise ValueError('no tape '+name)
            path.parent.mkdir(parents=True,exist_ok=True)
            use=path.parent/f'{name}.{time.time_ns()}.partial'
        def ask(key,j):
            k='native/'+key
            if '/read/' in key:
                self.addread(todo,k,j);return {}
            origjobs[key]=j
            return self.one(k,j)
        # If a process was stopped before the end, only completed provider calls can be replayed.
        # A new native session rebuilds a partial branch from those receipts and verifies each input.
        sdk=not exists or self.mode=='sdk'
        if not sdk:
            for row in bridge.load_tape(use):
                if row.get('key'):
                    key=row['key']
                    j=self.L.saved_native['native/'+key]
                    origjobs[key]=dict(model=m,system=j['system'],messages=j['messages'],temperature=.35,
                        generation_limit=None)
        with bridge.Host(m,ask,sdk=sdk,path=use,saved_jobs=origjobs) as host:
            pi.source(i,m,s,host,ask)
        if not exists:use.replace(path)
        assert len(origjobs)==32 and len(todo)==130,(name,len(origjobs),len(todo))
        return todo
    def native_extra(self,i):
        todo=[]
        pi.controls(i,lambda k,j:todo.append(('native/'+k,j)))
        todo.extend(self.bins['native',i])
        return todo
    def fixed(self,i):return self.bins['quote',i]

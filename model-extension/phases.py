"""Order the frozen requests. Keep whole projects together within each pairing."""
# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

import recover
from suite import *
from collect import phase,native,MAIN
def main_blocks(s,priority='core',projects=24):
    order=list(MAIN)
    random.Random(240417).shuffle(order)
    if projects<24:
        assert priority=='balanced' and projects in (8,12,16,20)
        order=list(range(2,2+projects))
        random.Random(240417).shuffle(order)
    backlog=defaultdict(list)
    def put(items):
        for k,j in items:
            p=k.split('/')
            if 'read' in p:
                origin,reader=p[2],p[-2]
                arm='self' if origin==reader else 'cross'
                if '/load' in k:arm='load-'+arm
            elif '/load' in k:arm='load'
            elif p[0] in ('quote','fork','retained'):arm='aux'
            else:arm='probes'
            backlog[arm].append((k,j))
    for n in range(0,len(order),2):
        ids=order[n:n+2]
        phase(s,'sources-'+'-'.join(map(str,ids)))
        for i in ids:put(s.native_extra(i)+s.fixed(i))
        actions=[fn for i in ids for fn in native(s,i)]+[lambda i=i:(i,*s.direct(i)) for i in ids]
        for result in s.concurrent(actions):
            if isinstance(result,list):put(result)
            else:
                i,saved,items=result
                put(items+s.fork(i,saved)+s.retained(i,saved))
        s.batch(backlog.pop('probes',[]),78711+n)
    def group(arm):
        phase(s,arm)
        jobs=backlog.pop(arm,[])
        for i in order:
            subset=[(k,j) for k,j in jobs if int(k.split('/')[1])==i]
            if subset:s.batch(subset,22101+i)
    def depth():
        for i in range(2,10):
            phase(s,'load-source-'+str(i))
            _,jobs=s.direct(i,True)
            put(jobs)
            s.batch(backlog.pop('load',[]),17281+i)
        group('load-self')
    def pairs():
        if priority=='core':
            # Maximize coverage on all source projects. Never choose routes based on observed effects.
            transfers=backlog.pop('cross')+backlog.pop('load-cross',[])
            # First all new readers on the same anchor writer. Then new-to-new,
            # then the complementary directions with the earlier models.
            route_order=[('sonnet',m) for m in NEW]
            route_order += [(w,r) for w in NEW for r in NEW if r!=w]
            route_order += [('mini',m) for m in NEW]
            route_order += [(m,'mini') for m in NEW]+[(m,'sonnet') for m in NEW]
            assert len(set(route_order))==18
            bins=defaultdict(list)
            for k,j in transfers:
                p=k.split('/')
                bins[p[2],p[-2],int(p[1])].append((k,j))
            for w,r in route_order:
                phase(s,'pair-'+w+'-'+r)
                for i in order:s.batch(bins.pop((w,r,i),[]),13621+i)
            assert not bins
        else:group('cross')
    group('aux')
    group('self')
    if priority=='pairs':
        pairs();depth();group('load-cross')
    else:
        depth();pairs()
        if priority!='core':group('load-cross')
    assert not backlog,backlog.keys()
    phase(s,'scheduled-panels-finished')

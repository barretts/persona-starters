"""Testing the change-of-course score with known answer patterns in memory only."""
import change
import tempfile
from unittest.mock import patch
from pathlib import Path
import collections
from statistics import mean

def run():
    phases={}
    with tempfile.TemporaryDirectory() as d,patch.object(change,'read_records',side_effect=lambda p:phases[p.name]):
        for phase in ['turn0','turn1','turn2','turn3','write','read']:
            v=change.stageplan(Path(d),phase)
            phases[phase]=[(job,{'reply':'Only a software fixture','stop':'stop'}) for job in v]
        assert sum(map(len,phases.values()))==2880
        jobs=[v for v,r in phases['read']]
        rows=[]
        for j in jobs:
            m=j['meta']; arm=m['arm']; now=m['mode'];old=m['solve']
            if arm=='conditional':show=old
            elif now=='solve':show=1
            elif now=='hint':show=0
            else:show=old or 0
            rows.append(dict(**m,either=show))
        check=change.analyze(rows,'either')
        assert all(check['checks'].values())
        assert check['support']
        assert check['contrasts']['pooled-solve-conditional']['gap']['delta']==1.
        for r in rows:r['either']=int(r['mode']=='solve' or (r['mode']=='open' and bool(r['solve'])))
        assert not change.analyze(rows,'either')['support']
        # The question must be literally identical between opposite histories for a given new item.
        counts=collections.defaultdict(set)
        targets=collections.defaultdict(set)
        for j in jobs:
            m=j['meta'];t=j['call']['messages'][0]['content'].split('Current request:\n')[-1]
            k=m['block'],m['item'],m['mode']
            counts[k].add(t)
            if m['solve'] is not None:targets[k].add(m['solve'])
        assert len(counts)==288 and all(len(c)==1 for c in counts.values())
        assert all(c=={0,1} for c in targets.values())
    print("Change study offline controls passed: 288 identical-question sets, 2,880 jobs, stale versus responsive decisions.")
if __name__=='__main__':run()

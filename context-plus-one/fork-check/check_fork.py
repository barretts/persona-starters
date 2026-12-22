"""Offline fork checks. No client process is permitted."""
import tempfile
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
import run_fork as f
from run_fork import d, run, rn, audit, require
import check_native as fake

def inputs():
    prev=SimpleNamespace(jobs={},answers={})
    def record(k,j):
        example=dict(fake.simulated(k,j),response_id_hash=audit.sha(('prior/'+k).encode()))
        if '/formation/' in k or '/short/direct/' in k:
            prev.jobs[k]=j;prev.answers[k]=example
        return example['reply']
    for i in [0,*range(2,26)]:d.trial(i,record)
    return prev

def response(rule):
    def out(k,j):
        i,w,s,n,t=k.split('/')
        a=fake.simulated(k,j)
        q=f.assignment(int(s),int(i),int(t),int(n in ('weigh','noun1')))[rule]
        return dict(a,reply='What would you do? Try this.' if q else 'Try this. What would you do?')
    return out

def main():
    prev=inputs()
    for i in (0,*range(2,26)):
        jobs=dict(f.schedule(i,prev));require(len(jobs)==72,'Schedule count')
        for w in d.MODELS:
            for n in [*f.GESTURES,'noun0','noun1']:
                for t in ([0] if n.startswith('noun') else [0,1]):
                    a,b=[jobs[f"{i:02d}/{w}/{s}/{n}/{t}"]['messages'] for s in (0,1)]
                    require(a[::2]==b[::2],"User disagreement")
    with patch.object(run,'client',side_effect=AssertionError('Live client disabled')):
        for rule in ['position','verb','cue']:
            with tempfile.TemporaryDirectory(prefix='fork-test-') as tmp:
                folder=Path(tmp)
                a=f.DirectAllocation(folder,run.CAP-f.CAP_FORK,False,0,response(rule))
                f.execute(a,[0],prev)
                j=audit.Journal(folder/'calls.jsonl',rn.panel_of,None)
                r=f.report('pilot',j,prev)
                cells=r['estimates']['all']['cells']
                for target in ['cue','position','verb']:
                    c=cells['cross'][target]
                    require(c['hit']*(1 if rule==target else 2)==c['n'],'Predictions not separated')
                require(cells['cross']==cells['nested-cross'],'Noun substitution')
                require(r['repeats']['both']['n']==8 and r['repeats']['local']['n']==4,'Repeat check')
                b=f.DirectAllocation(folder,run.CAP-f.CAP_FORK,False,0)
                f.execute(b,[0],prev);pass
    print('25 scheduled blocks verified. Perfect cue, position and verb responses separated.')
    print('Three pilot ledgers replayed offline, including 36 exact-body repeat checks.')
    f.boundary()
    print('Local decision timestamp and parent journal prefix verified.')
if __name__=='__main__':main()

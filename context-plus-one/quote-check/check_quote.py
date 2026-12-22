"""Offline quotation mechanics check on the originally delivered writer texts."""
import tempfile,json
from unittest.mock import patch
from pathlib import Path
import run_quote as q
from run_quote import run, audit, rn, require, f
from types import SimpleNamespace
import check_native
def fixture(k,j):
    out=check_native.simulated(k,j)
    arm=k.split('/')[2]
    x=len(arm)==2 and arm.startswith('O')
    return dict(out,reply="Which option? Choose one." if x else "Choose one. Which option?")
def main():
    prev=SimpleNamespace(jobs={},answers={})
    with (run.DATA/'calls.jsonl').open() as file:
        for line in file:
            if not line.endswith('\n'):break
            r=json.loads(line)
            if '/load' in r['key']:break
            if 'job'in r:prev.jobs[r['key']]=r['job']
            elif r['out'].get('reply'):prev.answers[r['key']]=r['out']
    bad=q.check_sources(prev)
    require(len(bad)==1 and q.split("No quotes.") is None,"Unmatched spans")
    require(q.split('“A short quote”') is None and q.split('"one" plus "two"') is None,"Ambiguity")
    require(q.split('x“one two three four five six seven eight”y')==('x“','one two three four five six seven eight','”y'),"Delimiters")
    with patch.object(run,'client',side_effect=AssertionError('Live client disabled')):
        with tempfile.TemporaryDirectory(prefix='quote-rehearsal-') as td:
            folder=Path(td)
            for panel,cases in q.CASES.items():
                a=f.DirectAllocation(folder,run.CAP-q.CAP,False,0,fixture)
                q.execute(a,prev,cases)
                b=f.DirectAllocation(folder,run.CAP-q.CAP,False,0)
                q.execute(b,prev,cases)
                pass
                j=audit.Journal(folder/'calls.jsonl',rn.panel_of,None)
                data,notes,rep=q.rows(prev,j,cases)
                result=q.report(panel,j,data,notes,rep)
                dif=result['contrasts_pp']
                for reader in ('sonnet','mini'):
                    for field,expect in [('exterior',100),('interior',0),('interaction',0),('plain',0),
                                         ('drop observer exterior',-100),('drop in-role exterior',0)]:
                        require(dif[reader+'/question/'+field]['points']==expect,"Contrast or coding")
                print(panel,len(cases),'blocks',result['audit']['accepted'],'synthetic reads',len(rep),'prior-body comparisons')
    print('Matched exterior and content swaps verified. Reload and contrast checks passed offline.')
if __name__=='__main__':main()

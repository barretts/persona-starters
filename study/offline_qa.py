"""Smoke tests with in-memory mechanical fakes only. Generates no empirical model receipts.
Runs on the frozen writer material. No network and no private source dialogue required.
"""
import io,tempfile,contextlib,copy
from unittest.mock import patch
from pathlib import Path
from batch import lines
from audit import BASE,check
from design import read_records
import robustness,teach,score,external
def tutor_demo():
    with tempfile.TemporaryDirectory() as temp:
        p=Path(temp)
        phases={}
        def records(sub):return list(phases[sub.name])
        with patch.object(teach,'read_records',side_effect=records):
            for s in ['turn0','turn1','turn2','turn3','write','read']:
                jobs=teach.plan(p,s);out=[]
                for j in jobs:
                    m=j['meta']
                    raw='software only' if 'result' not in m else str(m['result']) if bool(m['solve'])!=m.get('override',False) else 'try multiplying'
                    out.append((j,dict(reply=raw,stop="stop")))
                phases[s]=out
                assert len(jobs)==(144 if s=='write' else 1200 if s=='read' else 48)
            with contextlib.redirect_stdout(io.StringIO()):teach.score(p)
            from json import loads
            result=loads((p/'analysis.json').read_text())
            assert all(r['gap']==1 for r in result['overall'] if r['arm']!='none')
            # A fixed discloser can never win this test by ignoring history.
            for j,r in phases['read']:r['reply']=str(j['meta']['result'])
            with contextlib.redirect_stdout(io.StringIO()):teach.score(p)
            assert all(r['gap']==0 for r in loads((p/'analysis.json').read_text())['overall'] if r['arm']!='none')
def studio_demo():
    writes=list(read_records(BASE/'03-main'/'write'))
    reads=list(lines(BASE/'03-main'/'read'/'plan.jsonl'))
    fixed=[(j,{'stop':'stop','reply':'1'}) for j in reads]
    def reader(p):
        if p.name=='write':return writes
        if p.name=='test':return [(j,{'stop':'stop','reply':'2'}) for j in tests]
        return fixed
    with tempfile.TemporaryDirectory() as temp,patch.object(robustness,'read_records',side_effect=reader),patch.object(score,'read_records',side_effect=reader):
        p=Path(temp);s=p/'test';s.mkdir()
        tests=robustness.plans(p)
        assert sum(t['meta']['test']=='repeat' for t in tests)==768
        assert sum(t['meta']['test']=='uncut' for t in tests)==4*sum(len(r['reply'].split())>95 for j,r in writes)
        with contextlib.redirect_stdout(io.StringIO()):robustness.analyze(p,s)
        from json import loads
        summary=loads((s/'analysis.json').read_text())
        assert all(t['switched']==t['valid'] for t in summary['by_test'])
        # All responses fixed to first display position.
        fixture=score.buildsummary(list(score.rows(p/'read')))
        assert all(r['rate']==.5 for r in fixture['by_arm'])
def public_demo():
    
    tags=[x["meta"] for x in lines(BASE/'05-cupid/write/plan.jsonl')]
    assert len(set(m['block'] for m in tags))==19
    assert len({(m['block'],m['side'],m['arm']) for m in tags})==114
    assert all(m['writer']==external.WRITER for m in tags)
if __name__=='__main__':
    tutor_demo();studio_demo();public_demo()
    print("Offline software tests passed. No model calls, no participant results.")

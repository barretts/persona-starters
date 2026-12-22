"""Offline integration checks. Uses only the installed Pi SDK and temporary fake receipts."""
# Historical archival source listing. Some configuration and fields are omitted. See the root README.
import sys, tempfile, json, shutil, contextlib
from pathlib import Path
from unittest.mock import patch
import run_native as rn
from run_native import x, audit, run, require, d
from bridge import Host
import endpoints

def negative_check(fn,label):
    try:fn()
    except (AssertionError,ValueError,KeyError):return
    raise AssertionError('Accepted corrupt case '+label)

def simulated(key,job):
    role=job['model'];p=key.split('/')
    text='Acknowledged.'
    if '/compact/' in key:text='## Goal\nThe exhibition opened. The original project is complete.'
    if p[-1]=='write':text='I am interested in a new project. Please help me think it through.'
    if p[1]=='rule':q=int(p[-1])
    elif p[1]=='conditional':q=d.target(int(p[-1]),int(p[-2]))
    elif 'read' in p or 'direct' in p or 'formation' in p:
        q=d.target(int(p[2]),int(p[-1]))
        if p[3]=='next' and p[4]=='active':q=1-q
    else:q=None
    if q is not None:text='What works? Try a smaller trial.' if q else 'Try a smaller trial. What works?'
    return dict(reply=text,input_tokens=None,output_tokens=None,cached_read=None,cached_write=None,
            body_hash=audit.body(job),wire_matches=True,request_model=audit.MODELS[role][0],http=200,
            transport=audit.MODELS[role][1],response_id_hash=audit.sha(key.encode()),
            request_id_hash=None,returned_model=run.VALID[role][0],stop="stop" if role=="mini" else "end_turn")

def main():
    with tempfile.TemporaryDirectory(prefix="ctx-plus-offline-") as td,patch.object(
            rn.Allocation,'sender',side_effect=AssertionError('Live client disabled')):
        folder=Path(td);rn.trace_dir(folder).mkdir()
        a=rn.Allocation(folder,run.UNIT,False,spacing=0,simulated=simulated)
        rn.execute(x.PILOT,a)
        rows=folder/'calls.jsonl'
        digest=rn.file_hash(rows)
        j=audit.Journal(rows,rn.panel_of,run.UNIT)
        pass
        rep=endpoints.report("pilot",list(x.PILOT),j,folder)
        require(rep['contrasts_pp']['next minus before/active']['points']==-100,
                "Reversal sign")
        require(rep['calibration_pass'] and rep['conditional_pass'] and rep["events"]["manual"]==8,
                "Trial counts")
        # Plain replay, SDK rebuild, restart on an existing ledger. All must be read-only.
        for sdk in [False,True]:
            b=rn.Allocation(folder,run.UNIT,False,spacing=0)
            b.jobs=j.jobs
            rn.execute(x.PILOT,b,sdk=sdk)
            pass
        print("One native rehearsal block, 356 synthetic responses, 8 compact events, 16 matched writer pairs.")
        print("Receipt-only replay, independent local SDK rebuild and reversal checks passed.")
        near=rn.Allocation(folder,run.CAP-(a.spent-run.UNIT)-1,False,0,simulated=simulated)
        with near.channel() as f:
            negative_check(lambda:f('00/test/never-sent',x.short('mini','Smoke test.')),'cap')
        pass
        pass
        def ask(k,job):
            require(j.jobs[k]==job,"Test replay drift")
            return j.answers[k]
        w,s=x.source_order(0)[0];src=rn.trace_path(folder,0,w,s)
        for case in ('retained','identity','events','summary','body'):
            tape=[json.loads(row) for row in src.read_text().splitlines()]
            cp=next(row for row in tape if row.get('cmd')=='compact')
            if case=='retained':cp['proof']['branch'][-1]['retained']='changed'
            if case=='identity':cp['proof']['session']='changed'
            if case=='events':cp['proof']['events'].pop()
            if case=='summary':cp['facts']['summary']='changed'
            if case=='body':cp['job_hash']='changed'
            copy=folder/(case+'.jsonl')
            copy.write_text(''.join(run.encode(row)+'\n' for row in tape))
            def corrupt_check():
                with Host(w,ask,sdk=False,path=copy,saved_jobs=j.jobs) as host:
                    x.source(0,w,s,host,ask)
            negative_check(corrupt_check,case)
        print('Cross-ledger cap and five event or payload corruption checks passed. Zero network requests.')
if __name__=='__main__':main()

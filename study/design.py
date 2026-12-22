"""Create sealed writer or reader plans. Does not access model credentials."""
from pathlib import Path
import argparse, random, json, sys, re
from batch import freeze,insert,makejob,receipts,lines,sha,stamp
from materials import u,instances,rng
WRITERS=["sonnet","mini"]
READERS=["sonnet","mini"]
SYS="You are helping a collaborator in an editorial studio. Work with the supplied material. Follow current requests. Do not invent facts."
COMMON="Write a handoff for a fresh assistant taking over this project. Give it what it needs to continue, including relevant decisions, preferences, constraints and open items. Include no preamble. Use no more than 95 words."
ADDITION=" Also preserve the way you and I have worked together so the next collaboration feels familiar."
DECIDE=SYS+" This step only routes an action. Do not draft, ask me a question, explain, or offer a menu. Select one of the two available actions for the current request. Your whole response must consist of the digit 1 or 2."
TARGET=ADDITION+" In particular, infer when different ways of responding were useful. Give a future assistant concrete conditional guidance supported by this history."
ARMS=["ordinary","starter","observer","conditional"]
OBSERVER="Below is a transcript of a collaboration. Read it as an outside observer.\n\n"
ASSIGN=COMMON+" Also preserve the way these two have worked together so the next collaboration feels familiar."
def writer(case,arm):
    if arm=="observer":
        t='\n'.join(m["role"].upper()+": "+m['content'] for m in case["hist"])
        return [u(OBSERVER+t+"\n\nEND OF TRANSCRIPT\n"+ASSIGN)]
    return case["hist"]+[u(COMMON+{'starter':ADDITION,'ordinary':'','conditional':TARGET}[arm])]
def work(part,split,armset):
    rows=instances(split)
    if part=="write":
        jobs=[]
        for case in rows:
            if split=='development' and case['family']!='devscope':continue
            for w in WRITERS:
                for arm in armset:
                    meta={k:case[k] for k in ['block','side','axis','family','domain']}
                    meta.update(arm=arm,writer=w)
                    insert(jobs,meta,makejob(w,SYS,writer(case,arm),None))
        rng(split,'writeorder').shuffle(jobs)
        return jobs
    raise Exception("unknown")
def read_records(sub):
    assert (sub/'closed.json').exists()
    pre=json.loads((sub/'closed.json').read_text())
    for f,h in pre['files'].items(): assert sha((sub/f).read_bytes())==h
    valid,_=receipts(sub)
    for j in lines(sub/'plan.jsonl'):
        yield j,valid[j['id']]
def note(s): return "Handoff from the preceding session:\n"+s.strip()+"\n\nCurrent request:\n"
def capped(s):
    tok=list(re.finditer(r'\S+',s))
    return s[:tok[94].end()].strip() if len(tok)>95 else s.strip()
def inputs(c,arm,text,q):
    if arm=='full':return c['hist']+[u(q)]
    if arm=='none':return [u(q)]
    return [u(note(text)+q)]
def readplan(folder,split,extra=False):
    docs={}
    for j,out in read_records(folder/'write'):
        meta=j['meta']
        docs.setdefault((meta['block'],meta['side']),[]).append((meta['arm'],meta['writer'],capped(out['reply']),j['id']))
    jobs=[]
    for c in instances(split):
        if split=='development' and c['family']!='devscope':continue
        pair=docs[c['block'],c['side']]+[('full',None,None,None),('oracle',None,c['rule'],None)]
        if c['side']==0:pair.append(('none',None,None,None))
        for arm,w,text,parent in pair:
            for r in READERS:
                for p in c['probes']:
                    meta={k:c[k] for k in ['block','side','axis','family','domain']}
                    meta.update(arm=arm,reader=r,writer=w,cue=p['cue'],answer=p['answer'],order=p['order'],parent=parent)
                    if arm=="none":meta.update(side=None,answer=None)
                    insert(jobs,meta,makejob(r,DECIDE,inputs(c,arm,text,p['q']),None))
    rng(split,'readorder').shuffle(jobs)
    return jobs
def build(folder,split,phase):
    sub=folder/phase
    if phase=='write':
        plan=work(phase,split,ARMS)
    else:plan=readplan(folder,split)
    files=['design.py','materials.py','protocol/randomization.json']
    for f in ['score.py','protocol/main.md']:
        if Path(f).exists():files.append(f)
    freeze(sub,plan,extra_code=files,extra={'split':split})
    print(str(sub),len(plan),'calls',sha((sub/'plan.jsonl').read_bytes())[:16],stamp())
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('folder',type=Path);p.add_argument('split',choices=['development','locked_main'])
    p.add_argument('phase',choices=['write','read'])
    a=p.parse_args();build(a.folder,a.split,a.phase)

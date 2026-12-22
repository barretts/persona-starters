"""Exploratory CUPID sensitivity: forward the entire stored note to all readers who got a cut note."""
from pathlib import Path
from batch import canon,sha,stamp
from batch_long import insert, freeze
from materials import rng
from design import read_records,capped,note
from score import group,table,decode,savecsv
from collections import Counter
import sys,json,copy

def replay(c):
    full={j['id']:r['reply'].strip() for j,r in read_records(c/'write')}
    for j,r in read_records(c/'read'):
        m=j['meta']
        if not m['parent']:continue
        v=full[m['parent']];cut=capped(v)
        old=note(cut).replace("Current request:\n","")
        new=note(v).replace("Current request:\n","")
        q=j['call']['messages'][0]['content'];assert q.startswith(old)
        yield j,r,old,new,q
def plan(c):
    jobs=[]
    for j,r,old,new,q in replay(c):
        if new==old:continue
        req=copy.deepcopy(j["call"])
        req['messages'][0]['content']=new+q[len(old):]
        insert(jobs,dict(**j['meta'],base_id=j['id']),req)
    assert len(jobs)==sum(len(out["reply"].split())>95 for j,out in read_records(c/"write"))
    rng("external","uncapped").shuffle(jobs)
    return jobs
def analyze(c,d):
    repl={j['meta']['base_id']:(j['id'],out) for j,out in read_records(d)}
    rows=[]
    for j,o,old,new,q in replay(c):
        key,r=repl.get(j['id'],(j['id'],o))
        assert (new==old)==(key==j['id'])
        m=j['meta'];digit=decode(r['reply'])
        rows.append(dict(**m,id=key,base_id=j['id'],reused=key==j['id'],valid_digit=digit is not None,
           digit=digit,correct=int(digit==m['answer']),switched=int(digit!=decode(o["reply"]))))
    savecsv(d/'trials.csv',rows)
    report=table(rows,'arm')
    for l in report:l.update(switched=sum(r['switched'] for r in rows if r['arm']==l['arm']),reused=sum(1 for r in rows if r['arm']==l['arm'] and r['reused']))
    (d/'analysis.json').write_text(json.dumps(report,sort_keys=True,indent=2)+'\n')
    print(report)
if __name__=='__main__':
    c,d=map(Path,sys.argv[1:3]);stage=sys.argv[3]
    if stage=='plan':
        jj=plan(c);freeze(d,jj,extra_code=('external_length.py','batch_long.py','protocol/external-length.md','design.py','materials.py','score.py','protocol/randomization.json'))
        print(len(jj),'planned',stamp())
    elif stage=='score':analyze(c,d)
    else:raise ValueError('plan or score')

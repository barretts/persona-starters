"""Recompute aggregate results into a new directory from existing receipts. No credentials or network."""
import argparse, json, random, sys, tempfile, hashlib, shutil, collections
from pathlib import Path
import audit,teach,score,external,robustness,elicitation,change,external_length,priority
from batch import receipts,lines,canon,sha,HERE
from design import read_records
def checked(p,q,files):
    for f in files:
        if not (p/f).is_file():raise FileNotFoundError(p/f)
        if (p/f).read_bytes()!=(q/f).read_bytes():
            raise ValueError('Result drift '+str(p/f))
def replay(cupid=None):
    base=audit.BASE
    stats=audit.audit_all(cupid=cupid)
    with tempfile.TemporaryDirectory() as name:
        dest=Path(name)
        dirs=['03-main/write','03-main/read',*[f'04-teach/{s}' for s in ['turn0','turn1','turn2','turn3','write','read']],
              '05-cupid/write','05-cupid/read','06-sensitivity/read','07-elicitation/read','09-cupid-length/read','10-default/read',*[f'08-change/{s}' for s in ['turn0','turn1','turn2','turn3','write','read']]]
        for d in dirs:
            new=dest/d;new.mkdir(parents=True)
            for f in ['plan.jsonl','receipts.jsonl','closed.json','frozen.json']:shutil.copyfile(base/d/f,new/f)
        score.save(dest/'03-main/read')
        teach.score(dest/'04-teach')
        external.summarize(dest/'05-cupid')
        robustness.analyze(dest/'03-main',dest/'06-sensitivity/read')
        elicitation.score(dest/'07-elicitation/read')
        change.score(dest/'08-change')
        external_length.analyze(dest/'05-cupid',dest/'09-cupid-length/read')
        priority.score(dest/'10-default/read')
        for d in ('03-main/read','04-teach','05-cupid','06-sensitivity/read','07-elicitation/read','08-change','09-cupid-length/read','10-default/read'):
            checked(base/d,dest/d,['analysis.json','trials.csv'])
    print('Recomputed all eight sets of tables and trial scores with byte-identical results.')
    return stats
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--cupid',type=Path,help='Optional original Parquet for full source reconstruction')
    a=p.parse_args();replay(a.cupid)

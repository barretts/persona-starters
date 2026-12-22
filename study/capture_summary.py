"""Consolidate model evidence volumes. No call contents or workstation locations in overview."""
# Historical archival source listing. Some configuration and fields are omitted. See the root README.
import csv,json
from pathlib import Path
from collections import Counter
from batch import lines,stamp,status,sha
BASE=Path(__file__).parent/'evidence'
def collect(final=False):
    rows=[];seen=set()
    for p in sorted(BASE.glob('*/*/frozen.json')):
        loc=p.parent
        if not (loc/'closed.json').exists() and not (loc/'halted.json').exists():continue
        from audit import check_directory
        s=check_directory(loc,loc.parent/'source' if loc.parent.name.startswith(('01-','02-')) else BASE.parent,sealed=(loc/'closed.json').exists(),ids={})
        row=dict(phase=loc.parent.name,part=loc.name,plan=s['planned'],accepted=s['ready'],attempts=s['attempts'],
                 unsuccessful=s['attempts']-s['ready'],length_stops=sum(r["out"].get("stop") in ("length",) for r in lines(loc/"receipts.jsonl")),
                 input_tokens=None,output_tokens=None,nominal_per_catalog=None,
                 status='completed' if (loc/'closed.json').exists() else 'halted',plan_hash=sha((loc/'plan.jsonl').read_bytes()),evidence_hash=sha((loc/'receipts.jsonl').read_bytes()))
        rows.append(row)
    if final:assert len(rows)==24
    return rows
def summarize(rows):
    phases=[]
    for name in sorted(set(x['phase'] for x in rows)):
        group=[x for x in rows if x['phase']==name]
        phases.append(dict(phase=name,**{k:sum(x[k] for x in group) for k in ['plan','accepted','attempts','unsuccessful','length_stops','input_tokens','output_tokens','nominal_per_catalog']}))
    study=[x for x in phases if x['phase'][:2] not in ('01','02')]
    totals={k:sum(x[k] for x in study) for k in study[0] if k!='phase'}
    totals['nominal_per_catalog']=None
    for row in phases:row['nominal_per_catalog']=None
    return phases,totals
def dump():
    rows=collect(True)
    phases,totals=summarize(rows)
    for filename,dataset in [('phases',rows),('experiments',phases)]:
        with (BASE/(filename+'.csv')).open('w') as f:
            wr=csv.DictWriter(f,fieldnames=list(dataset[0]),lineterminator='\n')
            wr.writeheader();wr.writerows(dataset)
    (BASE/'totals.json').write_text(json.dumps(totals,indent=2,sort_keys=True)+'\n')
    print(totals)
if __name__=='__main__':dump()

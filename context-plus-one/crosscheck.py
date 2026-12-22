"""Additional orientation, load and financial tables. Offline and read-only by default."""
# Historical archival source listing. Some configuration and fields are omitted. See the root README.
from collections import Counter,defaultdict
import csv,json,sys,hashlib,statistics
from pathlib import Path
import argparse
import run,measure,design as d,audit,tables
from audit import require
import identities
from tables import aggregate,csv_data,pct
ROOT=Path(__file__).resolve().parent
A=ROOT/'analysis'
def csv_rows(path):
    with path.open(newline='') as f:return list(csv.DictReader(f))
def deliver(path,rows,save):
    payload=csv_data(rows)
    if path.exists():require(path.read_text()==payload,"Stored analysis differs "+str(path))
    elif save:
        with path.open("x") as f:f.write(payload)
    else:raise FileNotFoundError(path)

def orientation(rows):
    out=[]
    for r in rows:
        cue=int(r["cue"]);i=int(r["block"]);side=int(r["side"])
        q=int(r["question"]);target=int(r["target"]);pos=d.target(side,i%2)
        require(target==d.target(side,cue) and (q==target)==bool(int(r["correct"])),"Opening score")
        r['agree']=target==pos;r['position_match']=int(q==pos);r['cue_match']=int(q==target)
    # These are alternative views of the same recorded decisions.
    for fields in (('cell',),('cell','writer','reader')):
        for lab,group in aggregate(rows,*fields):
            agree=[r for r in group if r['agree']];conflict=[r for r in group if not r['agree']]
            a=sum(r['cue_match'] for r in agree);c=sum(r['cue_match'] for r in conflict)
            pos=sum(r['position_match'] for r in group);cue=sum(r['cue_match'] for r in group)
            require(len(agree)==len(conflict) and pos==a+len(conflict)-c and cue==a+c,"Orientation decomposition")
            out.append(dict(cell=lab['cell'],writer=lab.get('writer','all'),reader=lab.get('reader','all'),
                n=len(group),cue=cue,cue_pct=pct(cue,len(group)),position=pos,position_pct=pct(pos,len(group)),
                agree_cue=a,conflict_cue=c,n_each=len(agree),cue_minus_position_pp=pct(cue-pos,len(group))))
    return out

def load_table(report):
    rows=[]
    for phase,num in [('short',1),('pre',160),('load640',640),('load3200',3200)]:
        for suffix in ('direct','persona/free','observer/free'):
            name=phase+'/'+suffix;r=report['cells'][name];lens=report['lengths']
            item=dict(entries=num,arm=suffix,correct=r['correct'],n=r['total'],pct=pct(r['correct'],r['total']),
                      both=r['both'],same=r['same'],reversed=r['reversed'])
            for w in d.MODELS:
                key=w+'/'+name
                value=lens.get(key,{})
                mi,ma=value.get('input_range',[None,None])
                item.update({w+'_min':mi,w+'_median':value.get('input_median'),w+'_max':ma})
            rows.append(item)
    return rows

def check_chronology():
    tables.verify_plan()
    before=json.loads((A/'before-main.json').read_text())
    with (run.DATA/'calls.jsonl').open('rb') as f:
        prefix=f.read(before['pilot_prefix_bytes'])
        require(audit.sha(prefix)==before['pilot_prefix_sha256'] and
                all(audit.route(json.loads(s)['key'])=='pilot' for s in prefix.splitlines()),"Pre-main evidence")
        for row in f:
            obj=json.loads(row)
            if audit.route(obj['key'])!='pilot':
                require(before['utc']<obj['utc'],'Prospective file chronology')
                break
    for path,h in before['files'].items():
        require(audit.sha((ROOT/path).read_bytes())==h,'Changed before-main file '+path)
    return before['utc']

def verify_interruptions():
    """A local mark of missing delivery is never a provider receipt."""
    count=0
    for file in sorted(run.DATA.glob("interruption-*.json")):
        evt=json.loads(file.read_text())
        wanted={e['key']:e for e in evt['affected']}
        jobs={};accepted=set();charge=None;n=0
        with (run.DATA/'calls.jsonl').open("rb") as src:
            history=src.read(evt["prefix_bytes"])
            require(audit.sha(history)==evt["prefix_sha256"],"Pre-interruption bytes changed")
            for line in history.splitlines():
                row=json.loads(line);k=row['key']
                if 'job' in row:
                    jobs[k]=row;pass;n+=1
                else:
                    job=jobs.pop(k)['job']
                    if 'reply' in row['out']:
                        accepted.add(k);pass
            pass
            pass
            for k,r in jobs.items():
                pass
            remaining=set(wanted)
            for _ in wanted:
                row=json.loads(src.readline());k=row['key'];out=row['out']
                require(k in remaining and out.get('origin')=='local-reconciliation' and
                    out.get('error')=='transport-error' and out.get('provider_status')=='unknown' and
                    out['reference']==file.name and
                    not any(v in out for v in ('http','reply','response_id_hash','input_tokens','output_tokens')),
                    "Unknown completion must remain unknown")
                remaining.remove(k);count+=1
            retried=set();received=set()
            for line in src:
                if not line.endswith(b'\n'):break
                r=json.loads(line);k=r['key']
                if k in wanted:
                    if 'job' in r:
                        require(r['sha256']==wanted[k]['sha256'] and k not in received,"Interrupted retry drift")
                        retried.add(k)
                    elif 'reply' in r['out']:
                        require(k in retried and k not in received,"Duplicate receipt")
                        received.add(k)
                if received==set(wanted):break
            require(received==set(wanted),"Interrupted dispatch still unresolved")
    return count

def costs(parts,save):
    raise RuntimeError("Private configuration omitted from the historical source")

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--save',action='store_true')
    ap.add_argument('--through',choices=['direct','native','fork','quote'],default='quote')
    ap.add_argument('--orientation-only',action='store_true')
    args=ap.parse_args()
    panels=['pilot','main','depth']+(['pi-pilot','pi-main'] if args.through!='direct' else [])
    for panel in panels:
        sub=A/panel
        deliver(sub/'orientation.csv',orientation(csv_rows(sub/'decisions.csv')),args.save)
    deliver(A/'depth/matched-load.csv',load_table(json.loads((run.DATA/'depth.json').read_text())),args.save)
    if not args.orientation_only:
        parts=['direct','native','fork','quote']
        costs(parts[:parts.index(args.through)+1],args.save)
if __name__=='__main__':main()

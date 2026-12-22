"""Show the quotation contrasts after removing projects touched by a shared response ID."""
from pathlib import Path
import sys,argparse,json,csv,statistics
from collections import Counter,defaultdict
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'quote-check'))
import run_quote as q
import identities,audit,measure,design
from audit import require

def compute(folder):
    p=folder/'main.json'
    orig=json.loads(p.read_text())
    review=identities.inspect('quote')
    require(review==orig['identity_review'],'Global response IDs differ')
    shared=identities.shared_keys(review,'quote')
    rows=list(csv.DictReader((folder/'main-decisions.csv').open()))
    items=defaultdict(list);drop=defaultdict(set)
    for row in rows:
        r=row['reader'];i=int(row['block']);arm=row['arm']
        if row['key'] in shared and not arm.startswith('earlier_'):drop[r].add(i)
        items[r,i,arm].append(row)
    delivery=Counter(x["ledger"] for g in review['repeated_groups'] for x in g['deliveries'][1:])
    res={"additional_deliveries":dict(delivery),"readers":{}}
    for r in design.MODELS:
        full=orig['cases'];eligible=[i for i in full if i not in drop[r]]
        require(bool(eligible),'No independent quotation cases')
        def summarize(blocks):
            out={}
            for measure_name in ('question','correct','old'):
                vals={(i,a):statistics.mean([int(t[measure_name]) for t in items[r,i,a]]) for i in blocks
                      for a in ('PP','PO','OP','OO','P','O','earlier_PP','earlier_OO')}
                out[measure_name]={k:measure.contrast([
                     sum(v*vals[i,a] for a,v in terms.items()) for i in blocks])
                     for k,terms in q.COMPARISONS.items()}
            return out
        prior=summarize(full)
        for measure_name,values in prior.items():
            for k,stat in values.items():
                require(stat==orig['contrasts_pp'][r+'/'+measure_name+'/'+k],'Recomputed quote contrast '+k)
        res["readers"][r]=dict(blocks_retained=eligible,blocks_dropped=sorted(drop[r]),
              n_per_cell=4*len(eligible),original=prior,strict=summarize(eligible))
    return res

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--save',action='store_true')
    a=ap.parse_args()
    result=compute(R/'quote-check'/'evidence')
    p=R/'analysis'/'quote-shared.json'
    require(p.exists() or a.save,'No archived sensitivity table')
    audit.save(p,result,a.save)
    for name,row in result['readers'].items():
        print(name,len(row['blocks_retained']),'eligible projects. Exterior contrast before and after',
           row['original']['question']['exterior']['points'],row['strict']['question']['exterior']['points'])
if __name__=='__main__':main()

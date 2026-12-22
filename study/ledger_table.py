"""Produce simple accounting tables from captured execution evidence."""
from capture_summary import BASE,collect,summarize
from pathlib import Path
from batch import lines
from paper_tables import row,write
import json,collections
def build(final=True):
    rows=collect(final)
    tasks,totals=summarize(rows)
    names={"03":"Editorial histories","04":"Open tutoring","05":"Paired CUPID","06":"Repeats and full-length notes","07":"Reader diagnostic","08":"Change of course","09":"CUPID full-length notes","10":"Reminder comparison"}
    counts=collections.Counter();errs=collections.Counter()
    t=''
    for v in sorted(tasks,key=lambda z:z['phase']):
        prefix=v['phase'][:2]
        if prefix not in names:continue
        t+=row(names[prefix],f"{v['plan']:,}",f"{v['accepted']:,}",str(v['unsuccessful']),v['length_stops'])
        for path in sorted((BASE/v['phase']).glob('*/receipts.jsonl')):
            for j in lines(path):
                if j['valid']:counts[j['out']['returned_model']]+=1
                else:errs[j['out'].get('error','unknown')]+=1
    if final:
        assert totals['plan']==totals['accepted']==sum(counts.values())==15212
        t+='\\midrule\n'+row('Total',f"{totals['plan']:,}",f"{totals['accepted']:,}",totals['unsuccessful'],totals['length_stops'])
        write('accountrows',t)
        (BASE/'route_totals.json').write_text(json.dumps(dict(delivered_by_returned_id=counts,absent_response_attempts=errs),indent=2,sort_keys=True)+'\n')
    print(dict(counts),dict(errs),totals)
if __name__=='__main__':build()

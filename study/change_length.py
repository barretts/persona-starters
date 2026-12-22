"""Descriptive cut-note sensitivity, specified after writer lengths were known,
before reading any aggregate new-case scores. No change to the locked analysis.
"""
import json
from collections import Counter
from statistics import mean
from batch import HERE
from change import getrows
from design import read_records
D=HERE/'evidence/08-change'
def removed(p):
    return {j['meta']['block'] for j,r in read_records(p/'write') if j['meta']['arm'] in ('ordinary','conditional') and len(r['reply'].split())>95}
def summary(p=D):
    drop=removed(p)
    rows=getrows(p);out={'removed':sorted(drop),'kept':48-len(drop),'counts':{},'deltas':{}}
    for mode in ('open','solve','hint'):
        agg={}
        for arm in ('ordinary','conditional'):
            nums=[v for v in rows if v['arm']==arm and v['mode']==mode and v['block'] not in drop]
            s=[v['either'] for v in nums if v['solve']]
            h=[v['either'] for v in nums if not v['solve']]
            assert len(s)==len(h)==2*(48-len(drop))
            agg[arm]={'past_solution':sum(s),'past_hint':sum(h),'per_side':len(s),'gap':mean(s)-mean(h)}
        out['counts'][mode]=agg
        out['deltas'][mode]=agg['conditional']['gap']-agg['ordinary']['gap']
    return out
if __name__=='__main__':
    t=summary()
    (D/'length.json').write_text(json.dumps(t,indent=2,sort_keys=True)+'\n')
    print('retained',t['kept'],t['deltas'])

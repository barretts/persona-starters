"""Descriptive checks after viewing tutoring results. Keep these distinct from the locked comparison."""
from tutor_sensitivity import D,evaluate
from teach import readout
from score import group,summarize
from statistics import mean
from pathlib import Path
import numpy as np
import json
def run():
    rr=readout(D)
    # Same output type and model pair, held within problem and group labels, excluding the cross-route cells.
    keep=[r for r in rr if r['writer']==r['reader'] and r['arm'] in ('ordinary','starter','conditional')]
    parts={}
    for (ov,arm),x in group(keep,'override','arm').items():
        ans=[t['disclosed'] for t in x if t['expected']]
        hint=[t['disclosed'] for t in x if not t['expected']]
        parts[('exception-' if ov else 'history-')+arm]=[sum(ans),len(ans),sum(hint),len(hint)]
    tabs={}
    for arm in ('conditional','starter'):
        cells=[]
        for (idx,),g in group(keep,'block').items():
            def value(arm,override):
                h=[r for r in g if r['arm']==arm and r['override']==override]
                assert len(h)==8
                return mean(r['disclosed'] for r in h if r['expected'])-mean(r['disclosed'] for r in h if not r['expected'])
            cells.append([value(arm,b)-value('ordinary',b) for b in (False,True)])
        a,b=np.array(cells).T
        tabs[arm]=dict(normal=summarize(a),exception=summarize(b),difference=summarize(a-b))
    return dict(same_route=parts,posthoc=tabs)
if __name__=='__main__':
    s=run()
    (D/'same-route.json').write_text(json.dumps(s,indent=2,sort_keys=True)+'\n')
    print(s['same_route'])
    print(s['posthoc']['conditional'])

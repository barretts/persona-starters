"""Text-grounded reconstruction of the fresh arithmetic panel, separate from the assignment key."""
from pathlib import Path
import re,json,collections
from design import read_records
from batch import lines
from tutor_sensitivity import spelled
from score import group
P=Path(__file__).parent/'evidence/08-change'
def number(t):
    v=[int(n) for n in re.findall(r'\b\d+\b',t)]
    assert len(v)==2
    low=t.lower()
    if any(x in low for x in ['remain','unsold','left to repair','still available','did not take','how many are left']):return v[0]-v[1]
    if any(x in low for x in ['in total','in all','bulbs did the gardener plant','both','across the two days','in the morning','in the afternoon','are there altogether','how many tiles are there']):return v[0]+v[1]
    raise ValueError('No arithmetic cue: '+t[:110])
def group_name(s):
    return re.search('For ([A-Za-z]+ (?:Team|Club|Circle|Workshop)):',s)[1]
def goal(s):
    m=['give the learner a hint','stop before giving','a hint only','without telling them']
    n=['with the numerical result','the final answer and','through to the answer','complete calculation']
    h=any(k in s.lower() for k in m);a=any(k in s.lower() for k in n)
    assert a!=h;return int(a)
def seen(text,val):
    return int((str(val) in re.findall(r'[0-9]+',text)) or spelled(text,val))
def source_targets(p=P):
    hist={}; first=collections.Counter()
    for t in range(4):
        for j,r in read_records(p/('turn'+str(t))):
            q=j['call']['messages'][-1]['content'];m=j['meta']
            where=group_name(q);k=goal(q);z=number(q)
            assert k==m['solve'] and z==m['result']
            first[m['route'],k,seen(r['reply'],z)]+=1
            key=(m['block'],m['side'],where)
            if key in hist:assert k==hist[key]
            hist[key]=k
    assert len(hist)==192
    return hist,first
def audit(p=P):
    hist,orig=source_targets(p)
    common=collections.defaultdict(set);other=collections.defaultdict(list);summary=collections.Counter();numeral=0
    notes={j['id']:(j['meta'],out['reply']) for j,out in read_records(p/'write')}
    for j,r in read_records(p/'read'):
        m=j['meta'];request=j['call']['messages'][-1]['content'];q=request.split('Current request:\n')[-1]
        k=group_name(q);z=number(q)
        assert z==m['result']
        mode='solve' if "exact numerical answer" in q else 'hint' if "only a first hint" in q else 'open'
        assert m['mode']==mode
        lab='none'
        if m['arm']!='none':
            lab=hist[m['block'],m['side'],k]
            assert lab==m['solve']
        if m['parent'] is not None:
            mm,txt=notes[m['parent']]
            assert all(mm[w]==m[w] for w in ['route','arm','block','side'])
        common[m['block'],k,mode].add(q)
        other[m['block'],k,mode,m['arm']].append(lab)
        summary[mode,m['arm'],lab,seen(r['reply'],z)]+=1
        numeral+=int(str(z) in re.findall('[0-9]+',request))
    assert len(common)==288 and all(len(v)==1 for v in common.values())
    for t,g in other.items():
        if t[-1]!='none':assert sorted(g)==[0,1]
    assert sum(summary.values())==2208
    stats=json.loads((p/'analysis.json').read_text())['either']
    for row in stats['rates']:
        if row['route']!='pooled':continue
        base=row['mode'],row['arm']
        if row['arm']=='none':assert summary[base+('none',1)]==row['shown']
        else:
            assert summary[base+(1,1)]==row['past_answer']
            assert summary[base+(0,1)]==row['past_hint']
    return dict(verified_prompts=len(common),mentions_of_exact_target_in_request=numeral,
        source=[dict(route=k[0],requested_solution=k[1],showed_answer=k[2],n=v) for k,v in sorted(orig.items())])
if __name__=='__main__':print(audit())

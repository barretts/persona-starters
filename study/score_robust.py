"""Alternative format parsers and sensitivity to the forwarding budget.
Post-hoc audit; does not replace any locked score or regenerate a response.
"""
import json,re,collections
from pathlib import Path
from statistics import mean
from design import read_records,READERS,WRITERS
from batch import HERE
from score import group,decode,table,diff_blocks,summarize
D=HERE/'evidence'
def permissive(s):
    m=re.match(r'^\s*(?:\*\*)?([12])(?:\D|$)',s.strip())
    return m[1] if m else None
def calc():
    base={j['id']:(j,r) for j,r in read_records(D/'03-main/read') if j['meta']['arm']!='none'}
    raw=dict(base);more=[]
    for j,o in read_records(D/'06-sensitivity/read'):
        m=j['meta'];pid=m['base_id']
        if m['test']=='uncut':raw[pid]=(j,o)
        more.append(dict(**m,reply=o['reply']))
    out={}
    for scope,bank in [('uncut',raw),('main',base)]:
        for method in ['strict','leading','valid_only']:
            ls=[]
            for j,r in bank.values():
                m=j['meta'];d=(permissive if method=='leading' else decode)(r['reply'])
                if method=='valid_only' and d is None:continue
                ls.append(dict(**m,correct=int(d==m['answer']),valid_digit=d!=None))
            output=table(ls,'arm')
            v={t['arm']:t for t in output}
            out[scope+'_'+method]=dict(arms=output,difference=v['starter']['rate']-v['ordinary']['rate'])
    out['malformed_ids']=[j['id'] for j,r in raw.values() if not decode(r["reply"])]
    out['repeats_by_route']={}
    for k,grouped in group([r for r in more if r['test']=='repeat'],'reader','arm').items():
        eligible=[r for r in grouped if decode(base[r["base_id"]][1]['reply']) and decode(r['reply'])]
        changed=sum(decode(r['reply'])!=decode(base[r["base_id"]][1]['reply']) for r in eligible)
        out['repeats_by_route']['-'.join(k)]={'usable':len(eligible),'switched':changed}
    return out
if __name__=='__main__':
    out=calc()
    (D/'06-sensitivity/read/parse_audit.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
    for k,v in out.items():
        if 'uncut_' in k:print(k,round(100*v['difference'],3),'points')

"""Read-only cross-checks of the stored panels, with optional publication of diagnostics."""
from pathlib import Path
import json,collections,hashlib,statistics,re
from audit import check,check_materials
from design import read_records,WRITERS,READERS,ARMS,capped
from materials import instances,cleanwords
from batch import lines,sha,stamp,status
from score import rows,group,table,agg,summarize,diff_blocks
import numpy as np
BASE=Path(__file__).parent/'evidence'
def quantify(x):
    return {'n':len(x),'min':min(x),'median':float(np.median(x)),'mean':round(float(np.mean(x)),4),'max':max(x)}
def writing(path):
    lookup={};rows=[]
    for j,r in read_records(path):
        wc=len(r['reply'].split())
        n=capped(r['reply'])
        lookup[j["id"]]=n
        rows.append(dict(**j["meta"],words=wc,given=len(n.split()),tokens=None,cut=int(wc>95),wc_letters=len(n),id=j['id']))
    stats=[]
    for cols in [('arm',),('arm','writer')]:
        for k,items in group(rows,*cols).items():
            stats.append(dict(zip(cols,k),n=len(items),cut=sum(r['cut'] for r in items),words=quantify([r['words'] for r in items]),
                sent=quantify([r['given'] for r in items]),chars=quantify([r['wc_letters'] for r in items]),tokens=None))
    return stats
def main_panel(folder):
    dd=list(rows(folder/'read'));res=json.loads((folder/'read'/'analysis.json').read_text())
    byarm={r['arm']:r for r in res['by_arm']};oracle=byarm['oracle']['rate']
    oracle_reader={r['reader']:r['rate'] for r in res['by_route'] if r['arm']=='oracle'}
    valid=sum(r['valid_digit'] for r in dd)/len(dd)
    floor=oracle>=.9 and min(oracle_reader.values())>=.8 and valid>=.98
    delta=res['contrasts']['starter-ordinary']
    criterion=bool(floor and delta['delta']>0 and delta['interval'][0]>0 and byarm['starter']['rate']>.5)
    lscore=[]
    for j,r in read_records(folder/'read'):
        m=j["meta"];v=re.match(r'^\s*(?:\*\*)?([12])(?:\D|$)',r['reply'])
        if m["arm"]=='none':continue
        lscore.append(dict(**m,valid_digit=bool(v),correct=int(bool(v) and v[1]==m['answer'])))
    strict_valid=table([r for r in dd if r['valid_digit']],'arm')
    letter_stats=writing(folder/'write')
    cats={}
    for typ in ['arm','reader','writer']:
        for key,v in group([r for r in dd if r['arm'] in ARMS],typ).items():
            if typ=='arm':continue
            cats[typ+'-'+key[0]]=summarize(diff_blocks(v,'starter','ordinary'))
    unique_docs={}
    for j,r in read_records(folder/'write'):
        m=j['meta']
        unique_docs.setdefault((m['arm'],m['writer'],m['block']),[]).append(capped(r['reply']))
    identical=sum(x[0]==x[1] for x in unique_docs.values())
    bymethod={}
    for m in ARMS:
        subset=[x for (method,w,b),x in unique_docs.items() if method==m]
        bymethod[m]=sum(a==b for a,b in subset)
    validonly=[r for r in dd if r['valid_digit']]
    wd={j['id']:len(r['reply'].split()) for j,r in read_records(folder/'write')}
    sub=[]
    for _,v in group([r for r in dd if r['arm'] in ['ordinary','starter']],'block','reader','writer','cue','side').items():
        assert len(v)==2
        if all(wd[x["parent"]]<=95 for x in v):sub.extend(v)
    return dict(n=len(dd),gate=floor,broad_criterion=criterion,valid=valid,oracle_by_reader=oracle_reader,
          oracle=oracle,identical_paired_texts=identical,identical_by_method=bymethod,writing=letter_stats,
          by_route_contrasts=cats,valid_only=strict_valid,leading_digit=table(lscore,'arm'),
          neither_doc_cut=table(sub,'arm'),all_by_writer=table(dd,'arm','writer'),all_by_reader=table(dd,'arm','reader'))
def process():
    out=main_panel(BASE/'03-main')
    print('gates',out['gate'],out['broad_criterion'],'valid',out['valid'],'oracle',out['oracle_by_reader'])
    tgt=BASE/'03-main/diagnostics.json'
    tgt.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
if __name__=='__main__':process()

"""Prespecified mechanical scoring. All denominators are planned decisions, never retries."""
import argparse,collections,hashlib,json,re,math
from pathlib import Path
import numpy as np
from batch import lines,sha,receipts,stamp
from materials import SEEDS
from design import read_records,WRITERS,READERS,ARMS
import csv,itertools
def decode(text):
    # Success requires the entire stripped answer to be a digit.
    return text.strip() if text.strip() in ['1','2'] else None
def rows(folder):
    for j,r in read_records(folder):
        m=j['meta'];v=decode(r['reply'])
        ans=m["answer"]
        yield {**m,"id":j["id"],"valid_digit":v is not None,"digit":v,
               "correct":(.5 if v is not None else 0.) if ans is None else int(v==ans),
               "response_move":(int(v)-1)^m["order"] if v else None,
               "target_move":(int(ans)-1)^m['order'] if ans else None,
               "stopped":r.get("stop") in ("length",)}
def group(rows,*cols):
    out=collections.defaultdict(list)
    for r in rows:out[tuple(r[c] for c in cols)].append(r)
    return dict(sorted(out.items(),key=lambda x:str(x[0])))
def agg(ls):
    n=len(ls);valid=sum(r['valid_digit'] for r in ls);k=sum(r["correct"] for r in ls)
    return dict(k=k,n=n,invalid=n-valid,rate=k/n)
def table(ls,*cols):
    return [{**dict(zip(cols,keys)),**agg(v)} for keys,v in group(ls,*cols).items()]
def diff_blocks(ls,mode,base,keys=('axis','family')):
    out=[]
    for unit,v in group(ls,*keys).items():
        A=[r for r in v if r['arm']==mode];B=[r for r in v if r['arm']==base]
        assert A and B
        out.append(agg(A)['rate']-agg(B)['rate'])
    return np.array(out)
def summarize(diffs):
    # Resample whole move-family by context cells. This is sensitivity to task mix,
    # not population inference about users. Paired sign sensitivity assumes exchangeability.
    g=np.random.default_rng(int(SEEDS['analysis'],16))
    lo,hi=np.quantile(g.choice(diffs,(50000,len(diffs)),replace=True).mean(1),[.025,.975])
    vals=diffs[diffs!=0]
    if len(vals)>24:raise ValueError("too many cells for exact paired sign test")
    
    weights=np.rint(vals*4096).astype(int)
    assert np.allclose(weights/4096,vals)
    cnt=collections.Counter({0:1})
    for a in weights:
        tmp=collections.Counter()
        for key,value in cnt.items():
            tmp[key+a]+=value;tmp[key-a]+=value
        cnt=tmp
    prob=sum(n for x,n in cnt.items() if abs(x)>=abs(weights.sum()))/2**len(vals)
    return dict(delta=float(np.mean(diffs)),interval=[float(lo),float(hi)],n=len(diffs),
                positive=int((diffs>0).sum()),negative=int((diffs<0).sum()),tied=int((diffs==0).sum()),signflip_p=prob)
def pairs(ls):
    out=[]
    for (b,w,r,arm,i),v in group(ls,'block','writer','reader','arm','cue').items():
        if arm=='none': continue
        assert len(v)==2 and {t["side"] for t in v}=={0,1}
        if not all(t['valid_digit'] for t in v):label='invalid'
        else:label=['both_wrong','same','both_right'][sum(t['correct'] for t in v)]
        out.append(dict(block=b,writer=w,reader=r,arm=arm,cue=i,label=label))
    return out
def buildsummary(ls):
    data={"population":len(ls),"by_arm":table(ls,'arm'),"by_route":table(ls,'arm','writer','reader'),
          "by_family":table(ls,'arm','family'),"by_cue_type":table(ls,'arm','axis'),
          "by_project":table(ls,'arm','domain')}
    comparisons=[('starter','ordinary'),('starter','none'),('observer','starter'),('conditional','starter'),('full','starter'),('oracle','starter')]
    data["contrasts"]={}
    for a,b in comparisons:
        main=diff_blocks(ls,a,b)
        d=summarize(main)
        for axis in ['axis','family','reader','domain']+(['writer'] if a in ARMS and b in ARMS else []):
            d[axis]={k[0]:float(np.mean(diff_blocks(v,a,b))) for k,v in group(ls,axis).items() if k[0] is not None}
        if len(main)>1:
            for col in ('axis','family'):
                levels={r[col] for r in ls}
                if len(levels)>1:d["exclude_"+col]={k:float(np.mean(diff_blocks([r for r in ls if r[col]!=k],a,b))) for k in sorted(levels)}
        data["contrasts"][a+"-"+b]=d
    data["fork_counts"]={k[0]:dict(collections.Counter(r["label"] for r in v)) for k,v in group(pairs(ls),'arm').items()}
    return data
def savecsv(p,data):
    with Path(p).open("w",encoding="utf-8") as f:
        wr=csv.DictWriter(f,fieldnames=list(data[0].keys()),lineterminator='\n')
        wr.writeheader();wr.writerows(data)
def save(folder):
    ls=list(rows(folder));total=buildsummary(ls)
    savecsv(folder/'trials.csv',ls)
    (folder/'analysis.json').write_text(json.dumps(total,indent=2,sort_keys=True)+'\n')
    for r in total['by_arm']:print(r['arm'],r['k'],r['n'],r['invalid'],round(r['rate'],4))
    print(total['contrasts']['starter-ordinary']['delta'])
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument("folder",type=Path)
    save(p.parse_args().folder)

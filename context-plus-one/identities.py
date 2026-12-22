"""Conservative identity accounting for repeated deliveries. No deduplication of charges."""
from pathlib import Path
from collections import defaultdict
import json,statistics
import run, audit, design
from audit import require
R=Path(__file__).resolve().parent
LEDGERS=[("direct",R),("native",R/"native"),("fork",R/"fork-check"),("quote",R/"quote-check")]

def signature(payload_hash,out):
    return audit.sha(audit.canonical(dict(request=payload_hash,delivery={
        k:v for k,v in out.items() if k not in ("elapsed_ms","request_id_hash")})))

def inspect(through,panel=None,root=LEDGERS):
    """Match on hashed response ID across all preceding ledgers, also if a key recurs."""
    groups=defaultdict(list);seen={};tally=defaultdict(int)
    for name,folder in root:
        pending={}
        with (folder/'evidence/calls.jsonl').open() as stream:
            for line in stream:
                if not line.endswith('\n'):raise ValueError('Incomplete identity record')
                x=json.loads(line);k=x['key']
                if name==through and panel=='pilot' and not k.startswith('00/'):continue
                if 'job' in x:
                    require(x['sha256']==audit.sha(audit.canonical(x['job'])),'Job digest '+k)
                    pending[k]=x['sha256'];continue
                request=pending.pop(k);out=x['out']
                if 'reply' not in out:continue
                rid=out['response_id_hash']
                key=f"{name}/{k}"
                marker=signature(request,out)
                require(seen.setdefault(rid,marker)==marker,'Shared identifier with differing payload or response '+key)
                groups[rid].append(dict(ledger=name,key=k,utc=x['utc'],request_sha256=request,
                    body_sha256=out['body_hash'],elapsed_ms=out['elapsed_ms'],model=out['returned_model']))
                tally[name]+=1
        require(not pending,'Unclosed ledger '+name)
        if name==through:break
    shared=[dict(response_id_hash=rid,deliveries=entries) for rid,entries in groups.items() if len(entries)>1]
    return dict(ledger_deliveries=dict(tally),accepted=sum(tally.values()),unique=len(groups),
             additional_deliveries=sum(len(g['deliveries'])-1 for g in shared),
             repeated_groups=shared)

def shared_keys(review,ledger):
    return {d['key'] for g in review['repeated_groups'] for d in g['deliveries'] if d['ledger']==ledger}

def native_sensitivity(review,j,cases):
    
    # We require distinct responses throughout the relevant branch ancestry as well.
    repeated=shared_keys(review,"native")
    out={}
    for phase in ("before","next","later","second"):
        wg=[];rg=[];ng=[];allrows=[];keep=[];blocked=[]
        for i in cases:
            for w in design.MODELS:
                prior={}
                for s in (0,1):
                    root=f"{i:02d}/{w}/{s}"
                    a=root+"/"+phase+"/active/write";b=root+"/"+phase+"/replay/write"
                    require(j.jobs[a]==j.jobs[b] and j.answers[a]['body_hash']==j.answers[b]['body_hash'],
                            'Unmatched writer bodies')
                    wg.append(j.answers[a]['response_id_hash']!=j.answers[b]['response_id_hash'])
                    history=[root+'/'+k for k in ('formation/0','formation/1','inventory','close')]
                    if phase!='before':history.append(root+'/compact/1')
                    if phase in ('later','second'):history.extend(root+'/neutral/'+str(n) for n in range(5))
                    if phase=='second':history.append(root+'/compact/2')
                    prior[s]=[a,b,*history]
                for r in design.MODELS:
                    for t in (0,1):
                        data=[];exposed=set()
                        for s in (0,1):
                            base=f"{i:02d}/{w}/{s}/{phase}/"
                            ks=[base+arm+f"/read/{r}/{t}" for arm in ("active","replay")]
                            exposed.update(repeated.intersection(ks+prior[s]))
                            rg.append(j.answers[ks[0]]['response_id_hash']!=j.answers[ks[1]]['response_id_hash'])
                            data.append(tuple(int(design.opening(j.answers[k]['reply'])==design.target(s,t)) for k in ks))
                        allrows.extend(data)
                        if exposed:blocked.append(dict(block=i,writer=w,reader=r,cue=t,shared=sorted(exposed)))
                        else:keep.extend(data)
        def contrast(rows):
            a=sum(x[0] for x in rows);b=sum(x[1] for x in rows)
            return dict(n=len(rows),active=a,replay=b,replay_minus_active_pp=round((b-a)*100/len(rows),3) if rows else None)
        out[phase]=dict(writer_id_matches=len(wg)-sum(wg),paired_writers=len(wg),reader_id_matches=len(rg)-sum(rg),
                       paired_readers=len(rg),scheduled=contrast(allrows),strict=contrast(keep),affected_groups=blocked)
    return out

def paired_records(review,name,records):
    repeated=shared_keys(review,name)
    return [x for x in records if x.get("key") in repeated or x.get('prior_key') in repeated]

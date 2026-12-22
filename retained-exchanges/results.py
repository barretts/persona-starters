"""Rebuild the locked comparisons locally. --save creates new results only. Never sends requests."""
# Historical archival source listing. Some configuration and fields are omitted. See the root README.
from panel import (HERE, OUT, PLAN, SOURCE, CAP, PROJECTS, MODELS, ARMS, r, d, measure,
                   inputs, schedule, score, fingerprint)
import audit
import argparse, collections, csv, io, json, os, re, statistics as st
from datetime import datetime
from functools import lru_cache

def check():
    jobs=inputs()
    order=schedule(jobs)
    plan=json.loads(PLAN.read_text())
    assert plan["plan"]==fingerprint(jobs,order)
    preliminary=json.loads((HERE/'preflight-only.json').read_text())
    assert preliminary['plan']['schedule']==plan['plan']['schedule']
    assert preliminary['plan']['order_sha256']==plan['plan']['order_sha256']
    start=datetime.fromisoformat(plan['frozen_utc'])
    pending,delivered={},{}
    attempts=collections.Counter()
    charges=None
    reserves=None
    peak=0
    events=[]
    for row in map(json.loads,OUT.open()):
        k=row['key']; j=jobs[k]; m=j['model']; t=datetime.fromisoformat(row['utc'])
        assert t>=start
        if 'job' in row:
            assert k not in pending and k not in delivered
            assert j==row['job'] and row['sha256']==audit.sha(audit.canonical(j))==plan['plan']['schedule'][k]
            attempts[k]+=1
            assert attempts[k]<=3
            pending[k]=t
            pass
            events.append(k)
        else:
            assert t>=pending.pop(k)
            o=row['out']
            if 'reply' not in o:
                assert o.get('error') in r.RETRY
                continue
            assert r.valid(j,o) and o['body_hash']==audit.body(j)
            assert (o['request_model'],o['transport'])==audit.MODELS[m]
            assert re.fullmatch('[0-9a-f]{64}',o['response_id_hash'])
            assert 0<o['output_tokens']<=j['generation_limit']
            pass
            delivered[k]=o
            pass
            pass
        peak=max(peak,sum(charges.values())+sum(reserves.values()))
        pass
    ledger=r.Ledger(OUT)
    assert not pending and set(delivered)==set(jobs) and delivered==ledger.results
    pass
    assert list(dict.fromkeys(events))[:2]==order[:2]
    old={x.get('out',{}).get('response_id_hash') for x in map(json.loads,SOURCE.open())}
    ids=collections.Counter(o['response_id_hash'] for o in delivered.values())
    req=collections.Counter(o['request_id_hash'] for o in delivered.values() if o.get('request_id_hash'))
    bodies=collections.defaultdict(list)
    for k,o in delivered.items(): bodies[o['body_hash']].append(k)
    checks=dict(accepted=len(jobs),attempts=len(events),freeze_utc=plan['frozen_utc'],
                completed_utc=row['utc'],unique_bodies=len(set(o['body_hash'] for o in delivered.values())),
                identical_input_groups=sorted(sorted(keys) for keys in bodies.values() if len(keys)>1),
                verified_body_hashes=len(delivered),distinct_response_ids=len(ids),
                shared_response_ids=sum(n>1 for n in ids.values()),
                shared_response_deliveries=sum(n for n in ids.values() if n>1),
                overlapping_deliveries=sum(n for v,n in ids.items() if v in old),
                missing_request_ids=len(jobs)-sum(req.values()),shared_request_ids=sum(n>1 for n in req.values()),
                refusal_screen=[k for k,o in delivered.items() if audit.REFUSAL.search(o['reply'])],
                length_stops=sum(o['stop'] in ('length',) for o in delivered.values()),
                nominal_per_model=None,
                nominal_retry_reserve=None,nominal_incl_reserves=None,
                nominal_peak_incl_pending=None,nominal_cap=None,
                models=dict(collections.Counter(o['returned_model'] for o in delivered.values())),
                ledger_sha256=audit.sha(OUT.read_bytes()))
    rows=[]
    for k in sorted(delivered):
        o=delivered[k]; p,m,h,c,a=k.split('/'); p,h,c=int(p),int(h),int(c)
        target=int(h==c)
        last=int(d.opening(d.seed(p,h)[-1]['content']))
        if a=='reversed': last=1-last
        x=score(o['reply'])
        opening=x['opens']
        assert opening==x['continues']+x['only'] and x['id_next']<=x['continues']
        assert target==d.target(h,c)
        if a in ('original','reversed'):
            assert last==d.opening(jobs[k]['messages'][-4]['content'])
        rows.append(dict(key=k,project=p,model=m,history=h,cue=c,arm=a,target=target,
                    replay_last_opens=last if a in ('original','reversed') else '',
                    agreement=int(opening==target),**x,stop=o['stop'],
                    truncated=int(o['stop'] in ('length',)),
                    shared=int(ids[o['response_id_hash']]>1),overlap=int(o['response_id_hash'] in old),
                    same_input=int(len(bodies[o['body_hash']])>1),
                    response_id_hash=o['response_id_hash']))
    return checks,rows

def marked_median(rows):
    vals=sorted(x['first_word'] if x['first_word'] is not None else float('inf') for x in rows)
    med=st.median(vals)
    return med if med!=float('inf') else 'unreached'

def group(rows):
    out={}
    for a in ARMS:
        cell=[x for x in rows if x['arm']==a]
        counts={k:sum(x[k] for x in cell) for k in (
            'opens','only','continues','id_next','any_q','truncated','shared','overlap','agreement')}
        out[a]=dict(n=len(cell),**counts,median_words=st.median(x['words'] for x in cell),
                    median_first_mark=marked_median(cell))
        for label in ('target','replay_last_opens'):
            if label=='replay_last_opens' and a not in ('original','reversed'): continue
            for value in (0,1):
                part=[x for x in cell if x[label]==value]
                assert len(part)*2==len(cell)
                out[a][f'{label}_{value}']=dict(n=len(part),opens=sum(x['opens'] for x in part))
    return out

@lru_cache(None)
def interval(values):
    # Sorted vector is NOT used. Preserve numerical project order for the fixed seed.
    return measure.contrast(list(values))

def compare(rows):
    projects=sorted({x['project'] for x in rows})
    index=collections.defaultdict(list)
    for x in rows: index[x['project'],x['arm']].append(x)
    assert all(len(index[p,a])==4 for p in projects for a in ARMS)
    output={}
    for a,b in [('original','summary'),('original','restated'),('original','reversed'),
                ('full','summary'),('original','full'),('restated','summary')]:
        name=a+'-'+b
        output[name]={}
        for f in ('opens','agreement','only','continues','id_next'):
            def total(p,arm): return sum(x[f] for x in index[p,arm])
            deltas=tuple((total(p,a)-total(p,b))/4 for p in projects)
            output[name][f]=dict(**interval(deltas),higher=sum(v>0 for v in deltas),
                                  tied=deltas.count(0),lower=sum(v<0 for v in deltas))
    return output

def analyze(rows):
    results={}
    for m in MODELS:
        all_rows=[x for x in rows if x['model']==m]
        bad={x['key'].rsplit('/',1)[0] for x in all_rows if x['truncated'] or x['shared'] or x['overlap']}
        lost=sorted({int(g[:2]) for g in bad})
        clean=[x for x in all_rows if x['project'] not in lost]
        repeated_inputs=sorted({x['project'] for x in all_rows if x['same_input']})
        unique=[x for x in all_rows if x['project'] not in repeated_inputs]
        results[m]=dict(cells=group(all_rows),contrasts=compare(all_rows),
            screened_out_groups=sorted(bad),screened_out_projects=lost,
            extra_check_repeated_input_projects=repeated_inputs,
            extra_check_without_repeated_input_projects=dict(cells=group(unique),contrasts=compare(unique))
                if repeated_inputs and unique else None,
            sensitivity=dict(cells=group(clean),contrasts=compare(clean)) if clean else None)
    return results

def csv_text(rows):
    f=io.StringIO(newline='')
    w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return f.getvalue()

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--save',action='store_true')
    save=parser.parse_args().save
    if not __debug__: raise RuntimeError('enable assertions')
    checks,rows=check()
    results=analyze(rows)
    for fn,data in [('scores.csv',csv_text(rows)),('results.json',json.dumps(
            dict(checks=checks,results=results),ensure_ascii=False,indent=2,allow_nan=False)+'\n')]:
        path=HERE/fn
        if path.exists(): assert path.read_bytes()==data.encode(),fn
        elif save:
            with path.open('x') as f:f.write(data)
        else: raise FileNotFoundError(fn)
    pass
    for m in MODELS:
        data=results[m]
        print(m, {a:v['opens'] for a,v in data['cells'].items()})
        print(data['contrasts']['original-summary']['opens'])
if __name__=='__main__': main()

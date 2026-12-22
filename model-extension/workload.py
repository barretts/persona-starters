"""Projected main usage from delivered pilot usage. Planning only. No data collection."""
# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

import recover
from meter import H,SRC,CAP,UNIT,ALL,OLD,NEW,price,Counter,defaultdict,json,info,utc
import statistics as stats
def pilotrows():
    jobs={}
    for r in map(json.loads,(H/'calls.jsonl').open()):
        k=r['key']
        if int(k.split('/')[1])>=2:continue
        if 'job' in r:
            jobs[k]=r['job']
        else:
            o=r['out']
            if 'reply' in o:
                j=jobs[k]
                yield k,j,o,price(j,o)
def forecast(ledger):
    # No behavioral scores or text content used.
    main=Counter();tasks=Counter();model=Counter();count=Counter();observed=Counter()
    pre=defaultdict(list);short=defaultdict(list);ret=defaultdict(list)
    def add(name,m,calls,dollars):
        main[name]+=dollars;tasks[name]+=calls;model[m]+=dollars;count[m]+=calls
    for k,j,o,bill in pilotrows():
        p=k.split('/');part=p[0];m=j['model']
        observed[part]+=bill
        copies=dict(native=24,direct=12,quote=23,fork=24)[part]
        tag=part
        if 'read' in p:
            tag='same' if p[2]==m else 'offdiag'
            if part=='direct' and p[4]=='pre' and p[5] in ('persona','observer') and p[6]=='free':
                add('load.read.'+('same' if tag=='same' else 'offdiag'),m,8,bill*8/UNIT)
        add(tag,m,copies,bill*copies/UNIT)
        if part!='direct' or m not in NEW or 'read' in p or p[2]!=m:continue
        if p[4] in ('pre','post') and p[5]=='direct':
            ret[m,p[4]].append(bill/UNIT)
        if p[4] in ('pre','short') and (p[5]=='direct' or (p[5] in ('persona','observer') and p[6]=='free')):
            z=(m,'direct' if p[5]=='direct' else 'note')
            (pre if p[4]=='pre' else short)[z].append(o)
    for m in NEW:
        # Matched pre and post direct prompts as proxies for the five added controls.
        full=stats.mean(ret[m,'pre']);summary=stats.mean(ret[m,'post'])
        overhead=price(dict(model=m),dict(input_tokens=None,output_tokens=None))/UNIT
        add('retained',m,480,96*(full+4*summary+3*overhead))
        for kind in ('direct','note'):
            a=pre[m,kind];b=short[m,kind]
            per=lambda data,key:stats.mean(o[key] for o in data)
            # Slope from 1 and 160 inventory items. No invented calibration outcomes.
            slope=max(0,(per(a,'input_tokens')-per(b,'input_tokens'))/159)
            for size in (640,3200):
                length=round(per(b,'input_tokens')+(size-1)*slope)
                est=price(dict(model=m),dict(input_tokens=None,output_tokens=None))/UNIT
                add('load.source',m,32,32*est)
    used=ledger.spent/UNIT
    core=sum(v for k,v in main.items() if not k.endswith('offdiag'))
    return dict(utc=utc(),cap=CAP/UNIT,pilot_spend_and_reserves=None,pilot_n=sum(1 for _ in pilotrows()),
        main_by_group_usd=None,
        main_per_model_usd=None,
        main_by_group_calls=tasks,main_per_model_calls=count,
        projected_full_calls=sum(tasks.values())+len(ledger.results),
        projected_total_usd=None,
        projected_with_all_self_and_all_probes_usd=None,
        caveat='Based on pilot token counts, direct length slopes and the planned project counts. Variable clip eligibility, provider usage, tier thresholds and retry costs may shift totals.')
if __name__=='__main__':
    l=recover.Ledger()
    print(json.dumps(forecast(l),indent=2))

"""Receipt-only pilot reconciliation and scheduled main execution after ID review."""
from __future__ import annotations
# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

import argparse,json,fcntl,os
from pathlib import Path
import run_native as orig
import experiment as x
from experiment import require
import audit, run, endpoints, all_slots, identities

def review_freeze(folder,seal=False):
    record=folder/'pilot-stop.json'
    marker=json.loads(record.read_text())
    with (folder/'calls.jsonl').open('rb') as fp:
        prefix=fp.read(marker['pilot_prefix_bytes'])
        if seal:require(fp.read(1)==b'',"Only seal before main")
    require(audit.sha(prefix)==marker['pilot_prefix_sha256'] and len(prefix.splitlines())==712,
            'The original pilot changed')
    spec=dict(pilot_stop=orig.file_hash(record),original_freeze=orig.file_hash(folder/'frozen.json'),
              check=orig.file_hash(orig.ROOT.parent/'identities.py'),
              files={s:orig.file_hash(orig.ROOT/s) for s in ['reviewed.py','all_slots.py','IDENTITY.md']})
    orig.freeze_or_check(folder/'identity-plan.json',spec,seal)

def panel_run(panel,cases,folder,initial,priorids,live=False,sdk=False,seal=False):
    require(not (live and (panel=='pilot' or seal or sdk)),"No pilot regeneration")
    review_freeze(folder,seal)
    a=orig.Allocation(folder,initial,live)
    if live or sdk:
        saved=audit.Journal(folder/'calls.jsonl',orig.panel_of,initial,priorids)
        a.jobs=saved.jobs
        orig.execute(cases,a,sdk,workers=min(3,len(cases)))
    b=orig.Allocation(folder,initial,False)
    j=audit.Journal(folder/'calls.jsonl',orig.panel_of,initial,priorids)
    pass
    checked=identities.inspect('native',panel)
    shared=identities.shared_keys(checked,'native')
    # Audit identities across both ledgers, including identical task labels.
    require(all(new in shared for old,new in j.duplicates if orig.panel_of(new)==panel),
            "Unverified shared IDs")
    require(len(j.ids)==j_summary_total(folder,initial,priorids),'Combined unique IDs')
    b.jobs=j.jobs
    orig.execute(cases,b,False)
    strict=identities.native_sensitivity(checked,j,cases)
    count=sum(c['writer_id_matches'] for c in strict.values())
    if count:
        result=all_slots.report(panel,list(cases),j,folder,shared)
        require(result['events']['failed_distinct_writer_pairs']==count,"Shared writers miscounted")
    else:
        result=endpoints.report(panel,list(cases),j,folder)
        require(all_slots.report(panel,list(cases),j,folder,shared)==result,"Endpoint drift")
    for phase,c in strict.items():
        for arm in ('active','replay'):
            original=result['cells'][phase+'/'+arm]
            require(c['scheduled'][arm]==original['correct'] and c['scheduled']['n']==original['total'],
                 "Different scheduled outcomes "+phase)
    if panel=='pilot':
        require(count==0 and checked["additional_deliveries"]==1 and
                strict['later']['strict']['n']==14 and strict['next']['strict']['n']==16,
                "Pilot identity review differs")
    review=dict(strict_writer_criterion_pass=(count==0),failed_writer_pairs=count,paired=strict,identifiers=checked)
    for name,data in [(panel+'-identity',review),(panel,result)]:
        out=folder/(name+'.json')
        require(out.is_file() or live or seal,"Missing reviewed record "+out.name)
        audit.save(out,data,live or seal)
    pass
    return j.totals[panel]

def j_summary_total(folder,initial,priorids):
    # Count the unions directly rather than by subtracting pair labels.
    ids=set(priorids)
    with (folder/'calls.jsonl').open() as f:
        for x in map(json.loads,f):
            if 'reply' in x.get('out',{}):ids.add(x['out']['response_id_hash'])
    return len(ids)

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('panel',choices=['pilot','main'])
    ap.add_argument('--live',action='store_true',help="Only the uncompleted scheduled main calls")
    ap.add_argument('--sdk',action='store_true',help="Repeat native logic offline against saved replies")
    ap.add_argument('--seal',action='store_true',help="Initial offline reconciliation of the existing pilot only")
    a=ap.parse_args()
    if a.seal:require(a.panel=="pilot" and a.sdk and not a.live,"Seal the saved pilot offline with SDK")
    if a.live:require(a.panel=='main' and not a.sdk and (Path(os.environ['AEH_ROOT'])/'dist/direct.js').is_file(),
                      "Main only, with harness")
    with (orig.DIRECT/'lock').open('r') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        initial,ids=orig.preconditions()
        orig.freeze_or_check(orig.DATA/'frozen.json',orig.frozen(initial),False)
        first=panel_run('pilot',x.PILOT,orig.DATA,initial,ids,False,a.sdk and a.panel=='pilot',a.seal)
        if a.panel=='main':
            n=x.retention_cost(run.UNIT,first,run.CAP-initial-first)
            pass
            cases=list(range(2,2+n))
            orig.freeze_or_check(orig.DATA/'allocation.json',dict(pilot_units=None,cases=cases,
                direct_units=None,pilot_hash=orig.file_hash(orig.DATA/'pilot.json')),a.live)
            panel_run('main',cases,orig.DATA,initial,ids,a.live,a.sdk)
            actual={int(k.split('/')[0]) for k in run.Ledger(orig.DATA/'calls.jsonl').results}
            require(actual==set(cases)|set(x.PILOT),"Unscheduled native data")

if __name__=='__main__':main()

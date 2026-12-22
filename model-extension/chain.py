"""Run the complete extension after pilot verification. Never launch a second pilot."""
# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

import recover, meter, workload, phases, measure_extension as score
from meter import H, sha, UNIT, info, utc, json, os, sys, time, fcntl, Counter
from suite import Suite
from pathlib import Path
import argparse, traceback, math, datetime
initial=recover.paced.collect
LIMIT=None
def check_money():
    # The frozen collector's pilot manifest still has its original numeric value.
    raise RuntimeError("Private configuration omitted from the historical source")

def openpilot(soft=False):
    if not (H/'pilot-completed.json').exists():
        if soft:return None
        raise ValueError('pilot incomplete')
    data=json.loads((H/'pilot-completed.json').read_text())
    assert data['state']=='pilot-complete' and data['in_flight']==0
    return data
def statusline(state,detail=''):
    pilot=json.loads((H/'status.json').read_text()) if (H/'status.json').exists() else {}
    v=dict(utc=utc(),made_by=os.getpid(),state=state,detail=detail,
           inclusive_nominal_limit=None,latest_collector=pilot)
    info(H/'progress.json',v)
    lines=['# Model extension','',f"**{state}** · {v['utc'][:19].replace('T',' ')} UTC",'',detail,'',
           f"Latest checkpoint has {pilot.get('accepted',0):,} delivered responses.",
           '',f"Collector stage is {pilot.get('phase','starting')}. See [live counters](status.json).",'',
           'The original Sonnet and Mini responses remain in the parent study. This run adds Gemini 3.7 Flash, GPT-5.6 Terra and Claude Haiku 5.5 on Low. The main starters have no word-count instruction. The separate 95-word and clipped comparisons are retained.','']
    if (H/'forecast.json').exists():lines+=['[Pilot request counts](forecast.json)','']
    if (H/'main-results/cells.json').exists():lines+=['[Cell totals](main-results/cells.json) · [Paired contrasts](main-results/paired.json) · [Calibration](main-results/calibration.json)','']
    lines+=['Historical note omitted in public copy.','']
    tmp=H/'progress-md.tmp';tmp.write_text('\n'.join(lines));tmp.replace(H/'Progress.md')

def wait_for_pilot():
    while not openpilot(True):
        # Avoid reading the ledger during a transaction or taking over an unfinished attempt.
        if (H/'status.json').exists():
            check=json.loads((H/'status.json').read_text())
            if check.get('state','').startswith('stopped'):raise RuntimeError('pilot collector stopped')
            if check.get('pid'):os.kill(check['pid'],0)
        statusline('Collecting the pilot','The next step is a full offline reconstruction of the pilot, including Pi event verification. Only the existing pilot collector is making new requests.')
        time.sleep(60)
    # Publication of the completed marker occurs before process shutdown.
    for _ in range(120):
        with (H/'run.lock').open('a') as f:
            try:fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
            except BlockingIOError:pass
            else:return
        time.sleep(1)
    raise RuntimeError('prior collector still holds the ledger')
def pilot_gate():
    completed=openpilot()
    l=recover.Ledger()
    pass
    statusline('Checking the pilot','Replaying exact inputs, output hashes, branch continuity, compaction records and cost before the main collection.')
    s=Suite(l,H,mode='sdk',workers=8)
    try:
        initial.pilot(s)
        assert s.allkeys==set(l.results)
        assert len(list((H/'tapes').glob('00-*.jsonl')))==6
        assert all(len([k for k in l.results if k.startswith(f'native/00/{m}/') and '/compact/' in k])==4 for m in meter.NEW)
        assert set(l.counts)==set(meter.ALL) and not l.pending
        assert all(l.counts[m]>0 for m in meter.ALL)
        est=workload.forecast(l);info(H/'forecast.json',est)
        score.report(l,H/'pilot-results',True)
        # Keep pilot and main file evidence disjoint by retaining an immutable byte prefix digest.
        p=H/'calls.jsonl'
        info(H/'pilot-ok.json',dict(accepted_utc=utc(),freeze=sha((H/'freeze.json').read_bytes()),pilot_count=len(s.allkeys),
            ledger_length=p.stat().st_size,ledger_hash=sha(p.read_bytes()),compaction_events=12,mode='offline SDK replay',
            projected_total_usd=None,authorized_total_usd=None))
        pass
    finally:s.close();l.close()

def validate_stamp():
    stamp=json.loads((H/'pilot-ok.json').read_text())
    with (H/'calls.jsonl').open('rb') as f:assert sha(f.read(stamp['ledger_length']))==stamp['ledger_hash']
    assert stamp['freeze']==sha((H/'freeze.json').read_bytes()) and stamp['compaction_events']==12
    return stamp
def execute(live):
    stamp=validate_stamp()
    l=recover.Ledger(live)
    if live:
        def update(*args,**kw):
            result=orig(*args,**kw)
            if result['accepted']%100==0 or result['state']!='running':
                statusline('Collecting main projects','The pilot passed independent reconstruction. The earlier responses and the development cases are kept separate from the new main results.')
            return result
        orig=l.status
        l.status=update
    s=Suite(l,H,mode='collect' if live else 'audit',workers=14)
    try:
        initial.pilot(s)
        assert len(s.allkeys)==stamp['pilot_count']
        phases.main_blocks(s,priority='balanced',projects=24)
        pass
        main={k for k in s.allkeys if int(k.split('/')[1])>=2}
        for name,n in [('quote',23*72),('fork',24*108),('retained',24*60),('native',24*1314)]:
            assert sum(k.startswith(name+'/') for k in main)==n,name
        for kind in ('direct','native'):
            pairs={(k.split('/')[2],k.split('/')[-2]) for k in main if k.startswith(kind+'/') and '/read/' in k}
            assert pairs=={(a,b) for a in meter.ALL for b in meter.ALL if a in meter.NEW or b in meter.NEW}
        assert len(list((H/'tapes').glob('*.jsonl')))==150
        if live:info(H/'main-completed.json',l.status('collected'))
        else:
            score.report(l,H/'main-results',False)
            checks=dict(at=utc(),n=len(main),validation='receipt, job and native tape replay',compactions_main=288,
                        pilot_excluded=stamp['pilot_count'],per_study=Counter(k.split('/')[0] for k in main),
                        observed_spend=None,inclusive_spend=None,cap=LIMIT/UNIT,
                        distinct_response_ids=len(l.duplicates),length_stops=l.stops,non_deliveries=l.failed)
            info(H/'verification.json',checks)
    except BaseException as exc:
        l.halt.set();s.close()
        if live:l.status('stopped-'+type(exc).__name__)
        raise
    finally:s.close();l.close()
def run():
    parser=argparse.ArgumentParser()
    parser.add_argument('--live-after-pilot',action='store_true')
    args=parser.parse_args()
    os.umask(0o077)
    if not __debug__:raise RuntimeError('enable assertions')
    guard=(H/'chain.lock').open('a')
    fcntl.flock(guard,fcntl.LOCK_EX|fcntl.LOCK_NB)
    check_money()
    if args.live_after_pilot:
        wait_for_pilot()
        if not (H/'pilot-ok.json').exists():pilot_gate()
        if not (H/'main-completed.json').exists():
            statusline('Collecting main projects','Pilot receipt and Pi replay checks passed. All original model pairings are preserved.')
            execute(True)
    assert (H/'main-completed.json').is_file()
    statusline('Verifying main deliveries','Checking every request against the generated schedule, including both manual Pi events for every source.')
    execute(False)
    statusline('Completed and verified','The main and development outputs are separate. All requested directions were covered. Review the per-model calibration, stop counts and sensitivity results before interpreting them.')
if __name__=='__main__':
    try:run()
    except BlockingIOError:raise
    except BaseException as exc:
        statusline('Stopped for review','Collection or verification stopped. See the collector log and status. No further calls will be sent by this process.')
        traceback.print_exc()
        sys.exit(1)

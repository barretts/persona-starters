"""Checked, bounded collection. Only --start and --resume contact the two providers."""
# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone
import fcntl, threading, time, argparse, collections, os, json
from panel import inputs, schedule, fingerprint, score, r, HERE, CAP, OUT, PLAN

def collect(ledger,jobs,queue):
    stopped=threading.Event()
    def worker(work):
        proc=None
        try:
            for k in work:
                job=jobs[k]
                sha=r.digest(r.encode(job).encode())
                while True:
                    with ledger.lock:
                        if stopped.is_set(): return
                        if k in ledger.results: break
                        if ledger.tries[k]>=3: raise RuntimeError("attempt limit "+k)
                        delay=ledger.next-time.monotonic()
                        if delay<=0:
                            if ledger.spent+r.money(job)>CAP: raise RuntimeError("nominal ceiling")
                            ledger.next=time.monotonic()+1.55
                            ledger.append(k,job=job,sha256=sha)
                    if delay>0:
                        stopped.wait(delay)
                        continue
                    if proc is None or proc.poll() is not None: proc=r.client()
                    proc.stdin.write(r.encode(job)+"\n")
                    proc.stdin.flush()
                    out=json.loads(proc.stdout.readline())
                    with ledger.lock:
                        ledger.append(k,out=out)
                        pass
                        if k in ledger.blocked:
                            raise RuntimeError(f"technical rejection {k} {out.get('error','invalid return')}")
                        if k in ledger.results:
                            n=len(ledger.results)
                            if n%40==0 or n<=2:
                                pass
                            break
                        print('transient',k,out.get('error','failed'),flush=True)
                        ledger.next=max(ledger.next,time.monotonic()+max(10,out.get('retry_s',0)))
        except BaseException:
            stopped.set()
            raise
        finally:
            if proc:
                proc.stdin.close()
                proc.wait(timeout=70)
    if len(queue)==2:
        worker(queue)
    else:
        with ThreadPoolExecutor(max_workers=3) as pool:
            list(pool.map(worker,[queue[j::3] for j in range(3)]))

def main():
    parser=argparse.ArgumentParser()
    group=parser.add_mutually_exclusive_group()
    group.add_argument('--start',action='store_true')
    group.add_argument('--resume',action='store_true')
    args=parser.parse_args()
    if not __debug__: raise RuntimeError("enable assertions")
    live=args.start or args.resume
    if live:
        os.umask(0o077)
        lock=(HERE/'collect.lock').open('a')
        fcntl.flock(lock,fcntl.LOCK_EX | fcntl.LOCK_NB)
    jobs=inputs()
    order=schedule(jobs)
    plan=fingerprint(jobs,order)
    pass
    assert score('Why?')["only"] and score('Why? **Then**.')["continues"]
    assert score('Why? I’d try it.')['id_next'] and score('Why?”')['only']
    assert not score('Yes. Why?')['opens'] and not score('No')['any_q']
    if args.start:
        assert not OUT.exists()
        with PLAN.open('x') as f:
            json.dump(dict(frozen_utc=datetime.now(timezone.utc).isoformat(),plan=plan),f,indent=2)
            f.flush()
            os.fsync(f.fileno())
    if not PLAN.exists():
        assert not live and not OUT.exists()
        print('Offline design check passed.')
        return
    assert json.loads(PLAN.read_text())['plan']==plan
    ledger=r.Ledger(OUT)
    assert all(plan['schedule'][k]==v for k,v in ledger.hashes.items())
    if args.start:
        collect(ledger,jobs,order[:2])
        assert set(ledger.results)==set(order[:2])
    if args.resume:
        assert set(order[:2])<=set(ledger.results)
        collect(ledger,jobs,[k for k in order if k not in ledger.results])
        assert set(ledger.results)==set(order)
    pass
    pass
if __name__=='__main__': main()

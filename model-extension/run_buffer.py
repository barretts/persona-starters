"""Budget-only amendment to the reviewed live extension, with a read-only ledger check."""
# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

import gateway_review as previous
from gateway_review import chain, meter, resolved
from meter import H, UNIT, sha, json, sys, os, fcntl
from hashlib import sha256

ORIGINAL_LIMIT=None
TOTAL=None
original_check=chain.check_money
original_statusline=chain.statusline

def prefix(stamp, offset='offset', digest='prefix'):
    h=sha256()
    remaining=stamp[offset]
    with (H/'calls.jsonl').open('rb') as f:
        while remaining:
            b=f.read(min(remaining,1024*1024))
            assert b,'ledger shorter than frozen boundary'
            h.update(b)
            remaining-=len(b)
    assert h.hexdigest()==stamp[digest],'changed ledger prefix'

def authorize():
    
    
    assert chain.LIMIT in (ORIGINAL_LIMIT,TOTAL)
    chain.LIMIT=ORIGINAL_LIMIT
    original_check()
    pass
    for filename,script,field in [('gateway-review-boundary.json','gateway_review.py','code'),
                                  ('reviewed-boundary.json','resolved.py','script'),
                                  ('speed-boundary.json','parallel.py','scheduler')]:
        old=json.loads((H/filename).read_text())
        assert sha((H/script).read_bytes())==old[field]
        if 'bytes' in old:prefix(old,'bytes','digest')
        elif 'ledger_prefix' in old:prefix(old,'offset','ledger_prefix')
        else:prefix(old)
    amendment=json.loads((H/'buffer-boundary.json').read_text())
    pass
    pass
    for name,v in amendment['files'].items():assert sha((H/name).read_bytes())==v,name
    prefix(amendment)
    chain.validate_stamp()
    chain.LIMIT=meter.CAP=chain.workload.CAP=TOTAL

def statusline(state,detail=''):
    original_statusline(state,detail)
    p=H/'Progress.md'
    text=p.read_text().replace('[Budget](LIMIT.md)','[Budget and recovery](BUFFER.md)')
    tmp=H/'progress-buffer.tmp'
    tmp.write_text(text)
    tmp.replace(p)

class Collector(previous.Reconciled):
    def status(self,state='running'):
        with self.lock:
            pass
            s=super().status(state)
            # A no-text receipt counts as a resolved slot but never as a visible answer.
            if self.live and state=='running' and s['resolved_slots']%100==0 and s['accepted']%100:
                statusline('Collecting main projects','Current costs include all prior usage and reserves. The extra budget is a buffer.')
            return s

def check():
    with (H/'chain.lock').open('r') as one,(H/'run.lock').open('r') as two:
        for f in (one,two):fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
        authorize()
        ledger=Collector()
        assert not ledger.pending and sum(ledger.counts.values())+len(ledger.empty)==len(ledger.results)
        a=json.loads((H/'buffer-boundary.json').read_text())
        pass
        print(json.dumps(ledger.status('offline-verified'),sort_keys=True))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions required')
    os.umask(0o077)
    if sys.argv[1:]==['--check']:check()
    else:
        chain.check_money=authorize
        chain.statusline=statusline
        resolved.Reviewed=Collector
        resolved.run()

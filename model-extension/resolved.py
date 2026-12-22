"""Resume verified independent probes without calling a provider twice for a completed request."""
# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

import parallel, meter, chain, recover
from meter import H,sha,price,info,utc,json,UNIT
from types import SimpleNamespace
import re
def terminal(k):
    p=k.split('/')
    return (int(p[1])>=2 and (p[0] in ('fork','quote','retained') or
        (p[0] in ('direct','native') and (p[2] in ('empty','rule','conditional') or 'read' in p)) or
        (p[0]=='direct' and p[-2]=='direct')))
def verified(k,j,o):
    return bool(terminal(k) and j['model'] in meter.NEW and o.get('reply')=='' and
        o.get('http')==200 and o.get('stop')=='length' and o.get('wire_matches') is True
        and o.get('body_hash')==meter.body(j) and o.get('input_tokens',0)>0
        and o.get('request_model')==o.get('returned_model')==meter.IDS[j['model']]
        and re.fullmatch('[a-f0-9]{64}',o.get('response_id_hash') or '')
        and o.get('reasoning_tokens')==o.get('output_tokens')==j['generation_limit']
        and price(j,o)<=price(j))
class Reviewed(parallel.Concurrent):
    def __init__(self,*args,**kwargs):
        self.empty={}
        super().__init__(*args,**kwargs)
    def apply(self,row):
        k=row['key']
        if 'out' not in row or row['out'].get('reply')!='':return super().apply(row)
        o=row['out'];j=self.pending[k]
        if not verified(k,j,o):return super().apply(row)
        assert k not in self.results
        m=j['model']
        self.empty[k]=dict(receipt_utc=row['utc'],body_hash=o['body_hash'],response_id_hash=o['response_id_hash'],
             output_tokens=None,reasoning_tokens=None,model=m,
             nominal_usage=None,inclusive_reserved=None)
        self.pending.pop(k)
        self.results[k]=o
        self.failed['verified-no-text']+=1
        self.usage[m]+=price(j,o)
        pass
    def status(self,state='running'):
        with self.lock:
            s=super().status(state)
            s.update(resolved_slots=len(self.results),missing_text=len(self.empty),accepted=len(self.results)-len(self.empty))
            if self.live:
                info(H/'missing-text.json',self.empty)
                info(H/'status.json',s)
            return s
original_report=chain.score.report
def report(l,root,pilot=False):
    rows={k:o for k,o in l.results.items() if k not in l.empty}
    result=original_report(SimpleNamespace(results=rows),root,pilot)
    if not pilot:info(root/'missing-text.json',l.empty)
    return result
def run():
    chain.check_money()
    stamp=json.loads((H/'reviewed-boundary.json').read_text())
    assert stamp['script']==sha((H/'resolved.py').read_bytes())
    with (H/'calls.jsonl').open('rb') as f:assert sha(f.read(stamp['bytes']))==stamp['digest']
    recover.Ledger=Reviewed
    recover.paced.collect.Meter=Reviewed
    chain.score.report=report
    try:chain.run()
    except BlockingIOError:raise
    except BaseException:
        chain.statusline('Stopped for review','Review the collector log and counters before resuming.')
        raise
    path=H/'verification.json'
    v=json.loads(path.read_text())
    missing=json.loads((H/'main-results/missing-text.json').read_text())
    v.update(resolved_main_slots=v['n'],main_text_deliveries=v['n']-len(missing),main_missing_text=len(missing))
    info(path,v)
if __name__=='__main__':run()

"""Replay exactly one reviewed rejection. All new requests use the original ledger and controls."""
# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

import resolved,chain,meter
from meter import H,sha,ENC,body,d,json
KEY='direct/13/terra/1/post/project/95/write'
DIGEST='527a93bc8422176f6a28f45557b1a89e46e3f2d59339ff4bff99a8b464737f26'
WIRE='210cfa79b812fcb5a2e3906e2615b8f1ac5081b4e6ed4bfad4c9bc3c493c1ca5'
class Reconciled(resolved.Reviewed):
    def apply(self,row):
        if row['key']==KEY and self.tries[KEY]==1 and row.get('out',{}).get('error')=='http-400':
            j=self.pending[KEY];o=row['out']
            assert sha(ENC(j).encode())==DIGEST and body(j)==WIRE==o['body_hash']
            assert o['wire_matches'] is True and o['http']==400 and o['request_model']==meter.IDS['terra']
            assert not any(s in o for s in ('reply','response_id_hash','output_tokens','input_tokens'))
            summary=self.results['direct/13/terra/1/summary']['reply']
            assert j['system']==d.SYSTEM and j['messages']==[d.user("Earlier conversation record\n\n"+summary),d.assistant("Record received.")]+d.CLOSE+[d.user(d.prompt("project","95",False))]
            self.pending.pop(KEY)
            self.failed['http-400']+=1
            return
        return super().apply(row)
    def append(self,k,g,**kw):
        if k==KEY and 'job' in kw:
            assert self.tries[k]==1 and kw['sha256']==DIGEST and body(kw['job'])==WIRE
        return super().append(k,g,**kw)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions required')
    boundary=json.loads((H/'gateway-review-boundary.json').read_text())
    assert sha((H/'gateway_review.py').read_bytes())==boundary['code']
    with (H/'calls.jsonl').open('rb') as f:
        assert sha(f.read(boundary['offset']))==boundary['prefix']
    resolved.Reviewed=Reconciled
    resolved.run()

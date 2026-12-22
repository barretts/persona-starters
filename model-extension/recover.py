"""Rate pacing plus the parent Pi transport's valid consecutive-user role handling."""
# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

import paced, meter
from meter import *
def transport(m):
    if m in OLD:return legacy.client()
    env={k:os.environ[k] for k in ('HOME','PATH','EVAL_AGENTS_PREFIX','NODE_EXTRA_CA_CERTS','LANG','TMPDIR') if k in os.environ}
    return subprocess.Popen(['node',str(H/'gate-native.mjs')],env=env,cwd=H,stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1)
meter.spawn=transport
class Ledger(paced.Paced):
    def apply(self,row):
        if (row['key']=='native/00/haiku/0/next/observer/write' and row.get('out')=={'error':'job'}
           and self.tries[row['key']]==1):
            j=self.pending.pop(row['key'])
            assert sha(ENC(j).encode())=='4514fb4ea3dbb4cb251c06c77233968b68bde655b639a4a79876bc1eba06287a'
            assert [x['role'] for x in j['messages']]==['user','user','assistant','user']
            self.failed['local-role-check']+=1
            return
        return super().apply(row)
paced.collect.Meter=Ledger
if __name__=='__main__':paced.collect.run()

"""Rate-limit amendment 1. Reuse all prior receipts. No generator or scoring changes."""
# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

import collect
from meter import *
assert Path(collect.__file__).resolve()==H/'collect.py'
class Paced(Meter):
    def __init__(self,*a,**kw):
        super().__init__(*a,**kw)
        self.next['all']=time.monotonic()+max(0,datetime.fromisoformat('2026-12-20T15:10:32+00:00').timestamp()-time.time())
    def append(self,k,g,**kw):
        super().append(k,g,**kw)
        if 'job' in kw:self.next['all']=time.monotonic()+1.55
        elif kw['out'].get('error') in ('http-429','rate'):
            self.next['all']=time.monotonic()+max(65,kw['out'].get('retry_s') or 0)
if __name__=='__main__':
    collect.Meter=Paced
    collect.run()

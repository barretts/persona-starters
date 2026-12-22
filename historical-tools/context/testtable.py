# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

from types import SimpleNamespace
from pathlib import Path
import sys,tempfile
sys.path.insert(0,str(Path.cwd()/'native'));sys.path.insert(0,str(Path.cwd()))
import run,design as d,check,measure,tables,run_native as rn,check_native as cn,audit,endpoints
class Fake:
 def __init__(self):self.jobs={};self.answers={}
 def get(self,k,j):
  if k in self.answers:return self.answers[k]['reply']
  s= ("What will work? Try a show." if k.endswith("0") else "The exhibition is over. Next is a team lunch.")
  if k.endswith('free/write') and "sonnet" in k:s+=' word'*97
  self.jobs[k]=j
  self.answers[k]=dict(check.fake_record(j,s),cached_read=None,cached_write=None)
  return s
j=Fake()
tables.verify_plan()
for panel in ('pilot','main','depth'):
 for case in d.PANELS[panel]:d.trial(case,j.get,panel=='depth')
 r=measure.report(panel,j.answers)
 t=tables.tidy(j,r)
 res=tables.extra(t,r)
 print(panel,len(res['cells']),len(res['lengths']),len(res['lexical']))
with tempfile.TemporaryDirectory() as td:
 f=Path(td);rn.trace_dir(f).mkdir()
 a=rn.Allocation(f,run.UNIT,False,spacing=0,simulated=cn.simulated)
 rn.execute((0,),a)
 j=audit.Journal(f/'calls.jsonl',rn.panel_of,run.UNIT)
 r=endpoints.report('pilot',[0],j,f)
 t=tables.tidy(j,r,True);res=tables.extra(t,r,True)
 print("native-pilot",len(res['cells']),len(res['lengths']),len(res['lexical']))

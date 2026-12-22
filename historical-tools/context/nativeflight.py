# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

from pathlib import Path
from tempfile import TemporaryDirectory
import sys
sys.path.insert(0,'native')
import run_native as rn,experiment as xp,identities,audit,json,collections,os,shutil
z=collections.Counter()
for p in rn.trace_dir(rn.DATA).glob('*.jsonl'):
 if not p.name.startswith('00-') and b'"type":"end"' in p.read_bytes()[-75:]:z[int(p.name[:2])]+=1
done=sorted(i for i,cnt in z.items()if cnt==4)
if not done:print('No completed cases');exit()
with TemporaryDirectory() as folder:
 path=Path(folder)
 (path/'traces').symlink_to(rn.trace_dir(rn.DATA))
 (path/'evidence').mkdir();file=path/'calls.jsonl'
 with file.open('wb') as output:
  for l in (rn.DATA/'calls.jsonl').open('rb'):
   if not l.endswith(b'\n'):break
   key=json.loads(l)['key']
   if int(key[:2]) in done or key.startswith('00/'):output.write(l)
 (path/'evidence/calls.jsonl').symlink_to(file)
 j=audit.Journal(file,rn.panel_of)
 alloc=rn.Allocation(path,0,False)
 alloc.jobs=j.jobs;rn.execute(done,alloc,False)
 rev=identities.inspect('native',root=[("native",path)])
 check=identities.native_sensitivity(rev,j,done)
 cp=sum(1 for k in alloc.seen if "/compact/" in k)
 print('completed',len(done),'accepted',len(alloc.seen),'compactions',cp,'writer pairs',sum(v['paired_writers'] for v in check.values()))
 print('repeated deliveries incl pilot',rev['additional_deliveries'],'affected writer pairs',sum(v['writer_id_matches'] for v in check.values()),'reader pairs',sum(v['reader_id_matches'] for v in check.values()))
 print('main stops',j.summary("main",rn.native_type)['length_stops'],'response screen count',len(j.summary("main",rn.native_type)['review']))

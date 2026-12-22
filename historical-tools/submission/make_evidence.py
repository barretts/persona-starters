# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

from pathlib import Path
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED
import hashlib,os,re,sys,shutil
W=Path.cwd()
D=Path(sys.argv[1])
D.mkdir()
out=D/'EVIDENCE-ONLY-A-Considerable-Resemblance.zip'
def sha(x):return hashlib.sha256(x).hexdigest()
def safe(path,b):
    if path.endswith(('.zip','.pdf','.png')):return
    if path=='tex/values.tex':
        b=re.sub(rb'\\csname obs@[A-Za-z0-9_.]+\\endcsname',b'',b)
    for rx in (rb'/(Users|home|private/tmp|tmp)/[A-Za-z0-9_.-]+',rb'(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}',
               rb'(?i)bearer[ \t]+[A-Za-z0-9_./-]{12,}|-----BEGIN (?:RSA |OPENSSH )?PRIVATE KEY|sk-[A-Za-z0-9_-]{20,}|AKIA[A-Z0-9]{16}|gh[pousr]_[A-Za-z0-9]{22,}',
               rb'(?i)plugin://|app://|file:///'):
        if re.search(rx,b):raise ValueError('Safety check '+path)
entries={}
for f in W.iterdir():
    if f.is_file() and f.name in ('README.md','A-Considerable-Resemblance-review.pdf','A-Considerable-Resemblance-arXiv-source.zip'):
        entries[f.name]=f.read_bytes()
assert len(entries)==3
for folder in ('analysis','verification','tex','review','upload-source'):
    for f in (W/folder).iterdir():
        if f.is_file() and not f.name.startswith('.') and f.suffix in ('.pdf','.png','.json','.md','.tex','.txt','.bib','.bbl','.csv','.py','.cjs'):
            entries[folder+'/'+f.name]=f.read_bytes()
prior=W.parent/'context-plus-one/distribution/A-Considerable-Resemblance-revised-reproduction.zip'
blob=prior.read_bytes();assert sha(blob)=='59ea53cf1d55dff85a23cbe376a908f97e917207912efe62702397a524101576'
entries['evidence/'+prior.name]=blob
entries['SHA256SUMS.txt']=''.join(sha(blob)+'  '+name+'\n'for name,blob in sorted(entries.items())).encode()
with ZipFile(out,'x')as f:
    for name,blob in sorted(entries.items()):
        safe(name,blob)
        assert '..' not in Path(name).parts and not name.startswith('/')
        item=ZipInfo('resemblance-candidate/'+name,(2026,12,20,0,0,0))
        item.create_system=3;item.external_attr=0o100644<<16
        f.writestr(item,blob,compress_type=ZIP_DEFLATED,compresslevel=7)
with ZipFile(out) as z:
    assert z.testzip() is None and len(z.namelist())==len(entries)
    z.extractall(D)
print('Evidence package',out.stat().st_size,'bytes,',len(entries),'entries including checksum file.')

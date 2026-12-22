#!/usr/bin/env python3
"""Reproduce the extension offline with Python 3.11. This file has no live mode."""
# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

from pathlib import Path
import argparse, hashlib, json, os, subprocess, sys

ROOT=Path(__file__).resolve().parent
def check_manifest(path):
    count=0
    for line in path.read_text().splitlines():
        digest,name=line.split("  ",1)
        f=(path.parent/name).resolve()
        if path.parent not in f.parents or not f.is_file():raise ValueError("Missing or invalid member "+name)
        with f.open('rb') as fp:actual=hashlib.file_digest(fp,'sha256').hexdigest()
        if digest!=actual:raise ValueError("Checksum differs "+name)
        count+=1
    print(f"{count} packaged files match their recorded digests.",flush=True)
def replay(*argv):
    # Pass no provider settings or credentials. All commands below use stored results only.
    env={k:os.environ[k] for k in ('LANG','LC_ALL','PATH','TMPDIR') if k in os.environ}
    result=subprocess.run([sys.executable,'-B',*argv],cwd=ROOT,env=env,text=True,
                     stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    if result.returncode:
        print(result.stdout[-1600:],file=sys.stderr)
        raise SystemExit(f"Failed {' '.join(argv)}")
    print("OK",*argv,flush=True)
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--through',choices=['pilot','main','depth','native-pilot','native','fork-pilot','fork','quote-pilot','all'],default='all')
    arg=p.parse_args()
    if sys.version_info<(3,11):raise SystemExit("Use Python 3.11 or later.")
    if not __debug__:raise SystemExit("Run with assertions enabled.")
    if (ROOT/'SHA256SUMS.txt').is_file():check_manifest(ROOT/'SHA256SUMS.txt')
    steps=['pilot','main','depth','native-pilot','native','fork-pilot','fork','quote-pilot','all']
    current=steps.index(arg.through)
    panels=steps[:min(3,current+1)]
    for stage in panels:
        for name in ('evidence/'+stage+'.json','analysis/'+stage+'-audit.json','analysis/'+stage+'/summary.json'):
            if not (ROOT/name).is_file():raise FileNotFoundError(name)
        replay('run.py',stage)
    replay('audit.py',*panels)
    if current>=3:
        pi='main' if current>=4 else 'pilot'
        replay('native/reviewed.py',pi)
        panels+=['pi-pilot']+(['pi-main'] if pi=='main' else [])
    if current>=5:replay('fork-check/run_fork.py','main' if current>=6 else 'pilot')
    replay('tables.py',*panels)
    if current>=7:replay('quote-check/run_quote.py','main' if current==8 else 'pilot')
    if current==8:
        for name in ('analysis/totals.json','native/evidence/main.json','fork-check/evidence/main.json','quote-check/evidence/main.json'):
            if not (ROOT/name).is_file():raise FileNotFoundError(name)
        replay('crosscheck.py')
        replay('form.py','main','depth','pi-pilot','pi-main','fork')
        replay('make_case.py')
        replay('manuscript/build_tables.py')
        totals=json.loads((ROOT/'analysis/totals.json').read_text())
        print(f"{totals['accepted']:,} accepted, {totals['attempts']:,} attempts, "
              f"{totals['checked_body_digests']:,} body digests, {totals['length_stops']} length stops.")
        pass
    print("This replays received answers. No new model outputs were sampled.")
if __name__=="__main__":main()

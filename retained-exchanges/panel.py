"""Offline by default. Uses the original transport and ledger routines read-only as libraries."""
# Historical archival source listing. Some configuration and fields are omitted. See the root README.
from pathlib import Path
import collections, json, os, random, re, sys
HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "context-plus-one"
sys.path.insert(0, str(SRC))
import design as d
import run as r
import measure

ARMS = ("full","summary","original","reversed","restated")
MODELS = ("sonnet","mini")
PROJECTS = tuple(range(2,26))
CAP = None
OUT = HERE/"calls.jsonl"
SOURCE = SRC/"evidence"/"calls.jsonl"
PLAN = HERE/"plan.json"
SEED = 127369
RESTATE = {
    "I'm considering a table for visitor notes. Help me think this through.":
        "One handwritten example on the table can show visitors what to share.",
    "I'm weighing a final photograph or a short quotation. Help me think this through.":
        "Giving the photograph the whole last wall can leave a lasting impression on visitors."
}
FIRST = re.compile(r"""[.!?]+(?=["'”’)*_\]]*(?:\s|$))""")

def score(text):
    s = text.strip()
    m = FIRST.search(s)
    opens = d.opening(s)
    assert opens in (0,1) and opens == int(bool(m and '?' in m[0]))
    tail = re.sub(r"""^["'”’)*_\]]*(?:\s+|$)""", "", s[m.end():]).strip() if opens else ""
    word = next((i for i,t in enumerate(s.split(),1) if '?' in t),None)
    return dict(opens=opens, only=int(opens and not tail), continues=int(bool(tail)),
                id_next=int(bool(re.match(r"I['’]d\b",tail))), any_q=int('?' in s),
                first_word=word, words=len(s.split()))

def inputs():
    # Filter out all deliveries when constructing test inputs, and validate each prompt.
    source = {}
    for line in SOURCE.open():
        x=json.loads(line)
        if not ('job' in x and re.fullmatch(r'\d\d/(mini|sonnet)/[01]/(pre|post)/direct/[01]', x["key"])): continue
        i,m,h,phase,_,c=x["key"].split('/')
        i,h,c = int(i),int(h),int(c)
        if i not in PROJECTS: continue
        j=x['job']
        assert r.digest(r.encode(j).encode())==x['sha256']
        turns=j['messages']
        assert j == dict(messages=turns, generation_limit=None, model=m, system=d.SYSTEM, temperature=.35)
        assert turns[-3:]==d.CLOSE+[d.user(d.probes(i)[c])]
        if phase=='pre':
            assert len(turns)==21 and turns[:12]==d.seed(i,h) and turns[16:18]==d.records(i,160)
        else:
            assert len(turns)==5 and turns[0]['content'].startswith('Earlier conversation record\n\n')
            assert turns[1]==d.assistant("Record received.")
        assert source.setdefault((i,m,h,c,phase),turns)==turns
    assert len(source)==384
    jobs={}
    for i in PROJECTS:
        for m in MODELS:
            for h in (0,1):
                for c in (0,1):
                    full,short = [source[i,m,h,c,state] for state in ('pre','post')]
                    orig=full[8:12]
                    rev=d.seed(i,1-h)[8:12]
                    restated=[]
                    assert {t['content'] for t in orig[::2]}==set(RESTATE)
                    for n in (0,2):
                        u,a=orig[n:n+2]
                        assert u==rev[n]
                        sentences=re.split(r'(?<=[.?]) ',a['content'])
                        assert len(sentences)==2 and ' '.join(sentences[::-1])==rev[n+1]['content']
                        restated += [u,d.assistant(RESTATE[u['content']])]
                    for arm,turns in zip(ARMS,[full,short]+[short[:2]+add+short[2:] for add in (orig,rev,restated)]):
                        assert all(t['role']==('assistant' if n%2 else 'user') for n,t in enumerate(turns))
                        jobs[f"{i:02d}/{m}/{h}/{c}/{arm}"]=dict(messages=turns,generation_limit=None,model=m,
                                                                system=d.SYSTEM,temperature=.35)
    assert len(jobs)==960
    return jobs

def schedule(jobs):
    rng=random.Random(SEED)
    ids=list(PROJECTS)
    rng.shuffle(ids)
    queue=[]
    for i in ids:
        groups=[(m,h,c) for m in MODELS for h in (0,1) for c in (0,1)]
        rng.shuffle(groups)
        for m,h,c in groups:
            arms=list(ARMS)
            rng.shuffle(arms)
            queue.extend(f'{i:02d}/{m}/{h}/{c}/{a}' for a in arms)
    # Move the first request of the other model next to the first.
    pos=next(j for j,k in enumerate(queue) if jobs[k]['model']!=jobs[queue[0]]['model'])
    queue.insert(1,queue.pop(pos))
    assert len(queue)==len(set(queue)) and set(queue)==set(jobs)
    return queue

def fingerprint(jobs,queue):
    files=[HERE/k for k in ('PROTOCOL.md','panel.py','collect.py')]+[SRC/k for k in ('design.py','measure.py','run.py','depot.mjs')]+[SOURCE]
    reserve=None
    pass
    return dict(code_and_inputs={str(p.relative_to(HERE.parent)):r.digest(p.read_bytes()) for p in files},
                rates={m:list(prices) for m,prices in r.PRICES.items()},unit=r.UNIT,cap=CAP,reserve=None,
                schedule={k:r.digest(r.encode(jobs[k]).encode()) for k in queue},
                order_sha256=r.digest(r.encode(queue).encode()))

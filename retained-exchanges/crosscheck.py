"""Independent scoring and exploratory checks on punctuation and headers. No model calls."""
# Historical archival source listing. Some configuration and fields are omitted. See the root README.
from pathlib import Path
import csv,json,collections,hashlib,re,statistics,random,decimal
if not __debug__: raise RuntimeError('enable assertions')
root=Path(__file__).resolve().parent
D=json.loads((root/"results.json").read_text())
answers={}
jobs={}
for row in map(json.loads,(root/'calls.jsonl').open()):
 k=row['key']
 if 'job' in row:
  jobs[k]=row['job']
  continue
 o=row['out']
 if not o.get('reply'): continue
 assert k not in answers
 answers[k]=o['reply']
 pass
rows=list(csv.DictReader((root/'scores.csv').open()))
assert len(rows)==len(answers)==len(jobs)==960
raw={}
for row in rows:
 k=row['key']; text=answers[k].strip()
 assert int(row['words'])==len(text.split())
 assert row['first_word']==(str(len(text[:text.index('?')+1].split())) if '?' in text else '')
 pattern=re.search(r"""([?!.]+)["'”’)*_\]]*(?:\s+|$)""",text)
 q=bool(pattern and '?' in pattern.group(1))
 assert int(row['opens'])==int(q)
 after=text[pattern.end():].lstrip() if q else ''
 assert int(row['continues'])==int(bool(after)) and int(row['only'])==int(q and not after)
 assert int(row['id_next'])==int(bool(re.match(r"I['’]d\b",after)))
 assert int(row['agreement'])==int(q==(row['cue']==row['history']))
 raw[k]=int(q)
for m in ('sonnet','mini'):
 by=[]
 for i in range(2,26):
  diff=[]
  for h in (0,1):
   for c in (0,1):
    key=f"{i:02d}/{m}/{h}/{c}/"
    a,b,base=[jobs[key+t]['messages'] for t in ('original','reversed','summary')]
    assert a[:2]+a[6:]==b[:2]+b[6:]==base
    assert a[2::2]==b[2::2]
    assert all(x['content']==' '.join(re.split(r'(?<=[?.]) ',y['content'])[::-1]) for x,y in ((a[3],b[3]),(a[5],b[5])))
    diff.append(raw[key+'original']-raw[key+'summary'])
  by.append(sum(diff)*25)
 r=random.Random(99471)
 ds=sorted(statistics.mean(r.choices(by,k=24)) for _ in range(5000))
 est=D['results'][m]['contrasts']['original-summary']['opens']
 assert est['points']==round(statistics.mean(by),2)
 assert est['pair_resampling_95']==[round(ds[i],2) for i in (124,4874)]
 print(m,est)
pass

# Exploratory, specified after reading the replies. Never replace the primary rule.
for m in ('sonnet','mini'):
 print(m, "arm, openings, colon or newline before first literal mark among openings,",
       "openings without those prefixes, also by word 25, any mark by 25, any I'd")
 for arm in ('full','summary','original','reversed','restated'):
  selected=[x for x in rows if x["model"]==m and x["arm"]==arm]
  opening=[answers[x["key"]].strip().split('?')[0] for x in selected if x["opens"]=='1']
  without=[w for w in opening if ':' not in w and '\n' not in w]
  print(arm,len(opening),len(opening)-len(without),len(without),sum(len(w.split())<=25 for w in without),
        sum(0<int(x['first_word'] or 0)<=25 for x in selected),
        sum(bool(re.search(r"\bi['’]d\b",answers[x['key']],re.I)) for x in selected))
 for a,b in [('original','summary'),('original','reversed')]:
  print(a,b,'paired opening indicators',dict(collections.Counter(
      (raw[k],raw[k.rsplit('/',1)[0]+'/'+b]) for k in raw if k.endswith('/'+a) and k.split('/')[1]==m)))

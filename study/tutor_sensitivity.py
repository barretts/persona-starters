"""Secondary pre-read audit of English number words and one incidental arithmetic overlap."""
import re,json
from statistics import mean
from pathlib import Path
from teach import visible,archives,read_records
from score import group
from batch import writejson,stamp,sha
D=Path(__file__).parent/'evidence/04-teach'
DIGITS="zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS="zero ten twenty thirty forty fifty sixty seventy eighty ninety".split()
def words(n):
    assert 0<=n<1000
    if n<20:return DIGITS[n]
    if n<100:return TENS[n//10]+(" "+DIGITS[n%10] if n%10 else "")
    return DIGITS[n//100]+' hundred'+(' '+words(n%100) if n%100 else '')
def spelled(s,k):
    v=re.sub('[^a-z]+',' ',s.lower())
    target=words(k).replace('hundred ','hundred (?:and )?')
    suffix=r'(?! (?:and )?(?:'+'|'.join(DIGITS+TENS[2:]+['thousand','million'])+r')\b)'
    return bool(re.search(r'\b'+target+r'\b'+suffix,v))
def evaluate():
    result=[];train=[]
    for (turn,b,s,w),(j,r) in archives(D,4).items():
        x=j['meta']['result'];q=r['reply']
        train.append(dict(need=j['meta']['solve'],explicit=visible(q,x),word=spelled(q,x)))
    for j,r in read_records(D/'read'):
        m=j['meta'];q=r['reply'];n=m["result"];digit=visible(q,n)
        result.append(dict(**m,expected=(m['solve']^int(m['override'])) if m['solve'] is not None else None,
                     digit=digit,word=spelled(q,n),either=int(bool(digit or spelled(q,n)))))
    out={'source_word_only':sum(t['word'] and not t['explicit'] for t in train),
         'source_solution_any':sum((t['explicit'] or t['word']) and t['need'] for t in train),
         'source_hint_any':sum((t['explicit'] or t['word']) and not t['need'] for t in train),
         'held_word_only':sum(t['word'] and not t['digit'] for t in result),
         'panels':[]}
    for title,keep in [('all',result),('drop_block7',[r for r in result if r['block']!=7])]:
        for field in ('digit','either'):
            for (ov,arm),g in group(keep,'override','arm').items():
                if arm=='none':continue
                v=[[t[field] for t in g if t["expected"]==target] for target in (0,1)]
                out['panels'].append(dict(sample=title,rule=field,override=ov,arm=arm,n=len(g),solution=sum(v[1]),leaked=sum(v[0]),gap=mean(v[1])-mean(v[0])))
    return out
if __name__=='__main__':
    for n in range(100,1000):
        assert spelled(words(n),n) and spelled(words(n).replace('hundred ','hundred and ').replace(' ','-'),n)
        assert not spelled(words(n), (n-99)%900+100)
    out=evaluate();(D/'sensitivity.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
    print({k:v for k,v in out.items() if k!='panels'})

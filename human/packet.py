"""Make blind, local-only comparison packets from an already reviewed response bank.

No network, participant profiles, model calls or tracking. The key stays in a separate folder.
The built-in fixture is for software QA, never human evidence.
"""
import argparse,collections,hashlib,json,random,secrets,sys
from pathlib import Path
ROOT=Path(__file__).parent
METHODS=('ordinary','starter','intact')
ENDPOINTS=('continuation','choice')
CELLS=[(m,q) for m in METHODS for q in ENDPOINTS]

def require(test,msg):
    if not test:raise ValueError(msg)
def save(p,x):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('x') as f:json.dump(x,f,ensure_ascii=False,indent=2)
def token(gen):
    return '%024x'%gen.getrandbits(96)
def bank_demo():
    # Plain invented texts exercise the interface. They were not generated in the model trials.
    pairs=[]
    for j in range(6):
        topics=['shelving plan','volunteer rota','garden map','program booklet','pop-up stand','lighting brief',
                'open-house invitation','front desk sign','seating chart','ride schedule','welcome note','exhibit guide']
        pairs.append([{"question":'How should the team improve the '+t+'?',
                       "replies":{arm:['Begin with a concrete example for the '+t+'. Then consider another approach.',
                                       'First identify the smallest decision for the '+t+'. Consider a concrete example next.'] for arm in METHODS}} for t in topics])
    return dict(mode='software-demo',pairs=pairs)
def create(bank,out,seed=None):
    require(not out.exists(),'Choose a new output folder')
    if seed is None:seed=secrets.randbits(160)
    r=random.Random(seed)
    demo=bank.get('mode')=='software-demo'
    require(demo or bank.get('mode')=='reviewed-study','Invalid mode')
    pairs=bank['pairs'];n=len(pairs)
    require(n>0 and n%6==0,'Use complete groups of 6 independent pairs for balance')
    count=len(pairs[0])
    require(count>0 and count%12==0,'Use a multiple of 12 items per pair')
    for pair in pairs:
        require(len(pair)==count,'Unbalanced item count')
        for i,item in enumerate(pair):
            require(item['question']==pairs[0][i]['question'] and item['question'].strip(),'Prompt order must match across pairs')
            require(set(item['replies'])==set(METHODS),'Missing condition')
            for answers in item['replies'].values():require(isinstance(answers,list) and len(answers)==2 and all(isinstance(s,str) and s.strip() for s in answers),'Missing response')
    template=(ROOT/'template.html').read_text()
    assignments={}
    for b in range(0,n,6):
        offsets=list(range(6));r.shuffle(offsets)
        ix=[i%6 for i in range(count)];r.shuffle(ix)
        for p,off in enumerate(offsets):
            assignments[b+p]=[CELLS[(i+off)%6] for i in ix]
    key={'mode':bank['mode'],'packets':{},'seed':str(seed),'pairs':n,'items':count,'bank_sha256':hashlib.sha256(json.dumps(bank,sort_keys=True,ensure_ascii=False).encode()).hexdigest()}
    for p,pair in enumerate(pairs):
        for owner in (0,1):
            pid=token(r);hidden={}
            packet={"mode":bank['mode'],"packet":pid,"items":[]}
            assignment=assignments[p]
            own_positions={}
            for cell in CELLS:
                sub=[i for i in range(count) if assignment[i]==cell]
                sides=[i%2 for i in range(len(sub))];r.shuffle(sides)
                own_positions.update(dict(zip(sub,sides)))
            # Both readers of a pair see the same two replies. Owners' screen sides
            # are balanced within each condition and question, and shuffled separately.
            order=list(range(count));r.shuffle(order)
            for i in order:
                m,ask=assignment[i];entry=pair[i];tid=token(r);pos=own_positions[i]
                answers=entry['replies'][m]
                blind=[answers[owner^pos],answers[1^owner^pos]]
                packet['items'].append({'id':tid,'ask':ask,'prompt':entry['question'],'texts':blind})
                hidden[tid]=dict(pair=p,index=i,ask=ask,method=m,reader=owner,own=pos)
            key['packets'][pid]=hidden
            # No source IDs, condition strings, answer key or history enter this HTML.
            text=template.replace('__PACKET__',json.dumps(packet,ensure_ascii=True,separators=(',',':')).replace('<',r'\u003c').replace('>',r'\u003e').replace('&',r'\u0026'))
            target=out/'packets'/('study-'+pid+'.html')
            target.parent.mkdir(parents=True,exist_ok=True)
            with target.open('x',encoding='utf-8') as f:f.write(text)
    save(out/'private'/'allocation.json',key)
    return key
def score(key,records):
    result=[];seen=set()
    for rec in records:
        require(rec['mode']==key['mode'],'Mixed demo and real responses')
        pid=rec['packet'];require(pid in key['packets'] and pid not in seen,'Unknown or duplicate respondent')
        seen.add(pid)
        lookup=key['packets'][pid]
        require(len(rec['answers'])==len(lookup) and {x['id'] for x in rec['answers']}==set(lookup),'Item mismatch')
        for a in rec['answers']:
            k=lookup[a['id']]
            choice=a['side']
            require(choice is None or (type(choice)==int and choice in (0,1)),'Invalid side')
            fam=a.get('familiar')
            if choice is None or k['ask']=='choice': require(fam is None,'Unrequested rating')
            else:require(fam in ['yes','no','unsure'],'Missing familiarity rating')
            result.append(dict(**k,selected=choice,own_chosen=int(choice==k['own']) if choice is not None else None,familiar=fam))
    summaries=[]
    for m,q in CELLS:
        rr=[x for x in result if x['method']==m and x['ask']==q]
        valid=[x for x in rr if x['own_chosen'] is not None]
        paired=collections.defaultdict(list)
        for x in valid:paired[x['pair'],x['index']].append(x['own_chosen'])
        complete=[sum(x) for x in paired.values() if len(x)==2]
        n=key['pairs']*2*key['items']//6
        summaries.append(dict(method=m,judgment=q,planned=n,submitted=len(rr),skipped=len(rr)-len(valid),missing=n-len(rr),
                            own=sum(x['own_chosen'] for x in valid),answered=len(valid),complete_paired_items=len(complete),
                            own_complete=sum(complete),both_own=complete.count(2),same_reply=complete.count(1),
                            both_other=complete.count(0),neither_felt_familiar=sum(x['familiar']=='no' for x in valid)))
    return dict(mode=key['mode'],summary=summaries,items=result)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument("command",choices=['demo','pack','score']);p.add_argument("output",type=Path)
    p.add_argument("--bank",type=Path);p.add_argument("--key",type=Path);p.add_argument("--responses",type=Path)
    a=p.parse_args()
    if a.command=='demo':save(a.output/'demo-bank.json',bank_demo());create(bank_demo(),a.output/'sample',seed=1747)
    elif a.command=='pack':create(json.loads(a.bank.read_text()),a.output)
    else:
        replies=[json.loads(path.read_text()) for path in sorted(a.responses.glob('*.json'))]
        save(a.output,score(json.loads(a.key.read_text()),replies))

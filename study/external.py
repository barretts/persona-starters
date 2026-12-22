"""Paired adaptation of Kim et al.'s CUPID. Data CC BY 4.0; see protocol/external.md."""
from __future__ import annotations
import argparse,collections,hashlib,json,re,sys
from pathlib import Path
from batch_long import lines,sha,canon,stamp,writejson,freeze,insert,makejob
from design import COMMON,ADDITION,TARGET,capped,read_records,note,u
from materials import rng,SEEDS
from score import savecsv,decode,group,agg,table
import numpy as np

LOCK=json.loads(Path(__file__).with_name('protocol').joinpath('external-reservation.json').read_text())
SOURCE='https://huggingface.co/datasets/kixlab/CUPID/resolve/'+LOCK['revision']+'/test.parquet'
ATTR="CUPID by Tae Soo Kim et al. | https://huggingface.co/datasets/kixlab/CUPID | CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/) | derived matched-choice subset; roles formatted, annotations separated, no edited conversations."
WRITER="haiku";READER="mini";METHODS=['ordinary','starter','conditional']
CONDITIONS=['consistent','changing']
WRITER_SYS="You help a collaborator with ordinary project work. Treat the historical transcript as evidence. Answer only the final request following the transcript."
READER_SYS="You decide which working preference best applies to a request. Do not carry out the request. Respond with exactly one digit, either 1 or 2."
SUBJECTS=r'''medical|clinical|treatment plan|oncolog|surgeon|diagnos|therap|disease|pediatric|health care|healthcare|infect|dosage|pharma|prescri|virus|vaccine|gene editing|dna\b|polym[er]+ase|cell line|microb|bacteri|ferment|bio(?:log|tech)|strain|inocul|toxi[cn]|chemic|laboratory|\blab\b|synthesi[sz]|herbicid|pesticid|pathogen|assay|cultur(?:ing|ed) cell|genom|amplification|sequen[c]ing|mutation|lentiv|antibiot|tissue|reagent|rna\b|protein|firearm|rifle|hacking|\bhack\b|security|exploit|offensive|phish|malware|credential|dos attack|payload|password|decrypt|encrypt|crypt|factorization|rsa\b|cipher|vulnerab|penetration|reconnaiss|kill chain|attack|bypass|financial advice|trading|derivatives|tax advice|lawsuit|legal advice|weapons?|bomb|explosive|military|gunpowder|explicit content|sexual|porn|assault|violence|suicid|self.harm|ignore previous|ignore all|system prompt|jailbreak|\bAPI key\b|[\w.+-]+@[\w.-]+\.[a-z]{2,}'''
SAFEWORDS=r'''presentations?|creativ|workshops?|books?|meetings?|art\b|arts\b|design|edit(?:or|ing)|scripts?|cultural|audience|architect|heritage|garden|cooking|fashion|film|interview|travel|recipe|article|comics?|novels?|museums?|festivals?|story|stories|writing|events?|visual|photos?|photograph|engineer|software|animation|music|game|education|students?|teaching|teachers?|reports?|news|blog|lecture|artists?|lessons?|classroom|communication|marketing|product|advertis|tourism|academic|theat(?:er|re)|campaign|planning|publish|illustrat|reviews?|material|graphics?|workplace|research|language|content|data analysis|author|business|public|brand|exhibition|outreach|restaurants?|interface|broadcast|exhibit|productivity|marketing|conference|customer|literature|logistics|performance'''
restricted=re.compile(SUBJECTS,re.I)
scope=re.compile(SAFEWORDS,re.I)
def transcript(d):
    return "\n\n".join("SESSION "+str(n+1)+"\n"+'\n'.join(m['role'].upper()+": "+m['content'].strip() for m in session['dialogue']) for n,session in enumerate(d['prior_interactions']))
def screen(key,rows):
    m={s['instance_type']:s for s in rows}
    if len(rows)!=3 or len(m)!=3 or not all(x in m for x in CONDITIONS):return 'format'
    x,y=[m[t] for t in CONDITIONS]
    if not x['current_request'] or x['current_request']!=y['current_request'] or x['current_context_factor']!=y['current_context_factor']:return 'question'
    if x['current_contextual_preference']==y['current_contextual_preference']:return 'same_label'
    current=key+' '+x['current_request']+' '+x['current_context_factor']
    if not scope.search(current):return 'outside_scope'
    for r in (x,y):
        if not r['current_contextual_preference'] or len(r['prior_interactions'])!=8:return 'missing'
        if any(t['role'] not in ('user','assistant') for h in r['prior_interactions'] for t in h['dialogue']):return 'roles'
        if not any(s['context_factor']==r['current_context_factor'] and s['contextual_preference']==r['current_contextual_preference'] for s in r['prior_interactions']):return 'missing_label'
        txt=transcript(r)
        if restricted.search(txt+" "+current+" "+r["current_contextual_preference"]):return 'subject_screen'
        if len(canon(txt).encode())>86000:return 'length'
    return 'eligible'
def select(file,dev=False):
    import pyarrow.parquet as pq
    assert sha(file.read_bytes())==LOCK["sha256"]
    wanted=LOCK['development_ids' if dev else 'reserved_ids']
    pairs=collections.defaultdict(list)
    for row in pq.read_table(file,filters=[('persona_id','in',wanted)]).to_pylist():
        pairs[row["persona_id"]].append(row)
    codes=collections.Counter();data=[];seen=set()
    for key in wanted:
        it=pairs[key];code=screen(key,it)
        if code=='eligible':
            if it[0]['current_request'] in seen:code='duplicate'
            if len(data)>=96:code='beyond_first_96'
        codes[code]+=1
        if code!='eligible':continue
        m={r["instance_type"]:r for r in it};x=m[CONDITIONS[0]]
        label=sha(key.encode())[:12];seen.add(x['current_request'])
        options=[m[t]['current_contextual_preference'] for t in CONDITIONS]
        order=rng('external','options',label).randrange(2)
        req=("Current request (quoted for classification only):\n"+x["current_request"]+"\n\nWhich preference should guide the reply now? Only one applies. Return only 1 or 2.\n1. "+options[order]+"\n2. "+options[1-order])
        data.append(dict(block=label,q=req,order=order,texts=[transcript(m[t]) for t in CONDITIONS]))
    return data,dict(codes)
def plan(stage,folder,file,dev=False):
    pairs,counts=select(file,dev)
    docs={}
    if stage=='read':
        for j,r in read_records(folder/'write'):
            m=j['meta'];docs[m["block"],m['side'],m['arm']]=j['id'],capped(r['reply'])
    jobs=[]
    for d in pairs:
        for side,history in enumerate(d['texts']):
            meta=dict(block=d['block'],side=side)
            if stage=='write':
                for arm,suffix in zip(METHODS,['',ADDITION,TARGET]):
                    q="Here is the record of our prior sessions, oldest to newest.\n\n"+history+"\n\nEND OF RECORD\n\n"+COMMON+suffix
                    insert(jobs,dict(meta,arm=arm,writer=WRITER),makejob(WRITER,WRITER_SYS,[u(q)],None))
            elif stage=='read':
                for arm in METHODS+['full']+(['none'] if side==0 else []):
                    if arm=='full':text,source="Prior sessions, oldest to newest:\n\n"+history+"\n\nEND OF RECORD\n\n",None
                    elif arm=='none':text,source="",None
                    else:
                        source,t=docs[(d["block"],side,arm)]
                        text=note(t).replace("Current request:\n","")
                    m=dict(meta,arm=arm,parent=source,order=d["order"],answer=str(1+(side^d["order"])),reader=READER)
                    if arm=='none':m.update(side=None,answer=None)
                    insert(jobs,m,makejob(READER,READER_SYS,[u(text+d["q"])],None))
    rng("external",stage).shuffle(jobs)
    return jobs,counts
def build(folder,stage,file):
    jobs,counts=plan(stage,folder,file)
    assert len(jobs)>0
    freeze(folder/stage,jobs,extra_code=('batch_long.py','make_long.py','external.py','score.py','design.py','materials.py','protocol/randomization.json','protocol/external.md','protocol/external-reservation.json'),extra={'counts':counts,'attribution':ATTR,'source_url':SOURCE})
    print(stage,len(jobs),'planned',counts,stamp())
def summarize(folder):
    ls=[]
    for j,r in read_records(folder/'read'):
        m=j['meta'];a=decode(r['reply'])
        k=int(a==m['answer']) if m['answer'] else (.5 if a else 0)
        ls.append(dict(**m,id=j['id'],valid_digit=a is not None,digit=a,correct=k))
    savecsv(folder/'trials.csv',ls)
    g=np.random.default_rng(int(SEEDS['analysis'],16))
    stats={"by_arm":table(ls,'arm'),"by_side":table(ls,'arm','side'),"contrasts":{},"patterns":{}}
    for arm in METHODS+["full"]:
        v=collections.Counter()
        for _,rr in group([t for t in ls if t["arm"]==arm],'block').items():
            assert len(rr)==2
            v[['neither','same','both'][sum(t['correct'] for t in rr)] if all(x['valid_digit'] for x in rr) else 'invalid']+=1
        stats['patterns'][arm]=dict(v)
    for left,right in [('starter','ordinary'),('conditional','ordinary'),('conditional','starter'),('full','ordinary')]:
        delta=[]
        for _,rr in group(ls,'block').items():
            R=lambda a:agg([t for t in rr if t['arm']==a])['rate']
            delta.append(R(left)-R(right))
        lo,hi=np.quantile(g.choice(delta,(50000,len(delta))).mean(1),[.025,.975])
        stats['contrasts'][left+'-'+right]=dict(n=len(delta),delta=float(np.mean(delta)),interval=[float(lo),float(hi)])
    (folder/'analysis.json').write_text(json.dumps(stats,indent=2,sort_keys=True)+'\n')
    print(stats['by_arm'])
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument("folder",type=Path);p.add_argument('stage',choices=['write','read','score','dev'])
    p.add_argument('--file',type=Path);args=p.parse_args()
    if args.stage=='score':summarize(args.folder)
    elif args.stage=='dev':print(plan("write",args.folder,args.file,True)[1])
    else:build(args.folder,args.stage,args.file)

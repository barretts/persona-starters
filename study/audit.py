"""Offline integrity and design checks. Never requests a model or displays dialogue."""
from __future__ import annotations
# Historical archival source listing. Some configuration and fields are omitted. See the root README.
import collections,csv,datetime as dt,hashlib,itertools,json,math,os,pathlib,re,sys,argparse
from pathlib import Path
from batch import HERE,canon,sha,lines,receipts,status,VALID
from design import work,readplan,read_records,ARMS
from materials import instances,cleanwords
import teach,robustness,score,elicitation,change,external_length,priority
from statistics import mean
BASE=HERE/'evidence'
def check(condition,message):
    if not condition: raise ValueError(message)
def dig(path):return sha(path.read_bytes())
def verify_source():
    for file in ['methods-lock','extensions-lock','robustness-lock','teach-cli-recovery','teach-sensitivity-lock','change-lock','external-length-lock','postmain-lock','change-fix-lock','change-length-lock']:
        lock=json.loads((HERE/'protocol'/(file+'.json')).read_text())
        for p,h in lock['source'].items():
            src=HERE/p
            if file=='change-lock' and p=='change.py':
                src=BASE/'08-change'/'preflight'/'change.py'
                expected=src.read_text().replace("group(subset,'route'):","group(subset,'route').items():").replace("group(panel,'block'):","group(panel,'block').items():")
                check(expected==(HERE/p).read_text(),'Unexpected changes since preflight')
            check(dig(src)==h,'source drift '+p)
    orig=(HERE/'batch.py').read_text()
    check(orig.replace("len(canon(c))<30000","len(canon(c))<95000")== (HERE/'batch_long.py').read_text(),"unintended runner difference")
def check_directory(p,code=HERE,sealed=True,ids=None):
    pin=json.loads((p/'frozen.json').read_text()); jobs=list(lines(p/'plan.jsonl'))
    for k,h in pin['files'].items():check(dig(p/k)==h,'plan drift '+str(p))
    for k,h in pin['code'].items():check(dig(code/k)==h,'source mismatch '+str(code/k))
    check(pin['n']==len(jobs)==len(set(j['id'] for j in jobs)), 'job count drift')
    for j in jobs:
        check(sha(canon([j['meta'],j['call']]).encode())[:22]==j['id'],'id mismatch')
        ck=j['call']
        check(set(ck)==set(['model','system','messages','generation_limit','temperature']),'unexpected channel')
        check(all(set(t)=={'role','content'} for t in ck['messages']),'unexpected field')
        check(ck['messages'][-1]['role']=='user','final role')
        check(all(m['role']==['user','assistant'][i%2] for i,m in enumerate(ck['messages'])),'turn ordering')
    read_receipts,compute=receipts,status
    if p.parent.name=='01-development':
        # Early pilot classified length stops as failed transport. Replay those rules.
        import importlib.util
        spec=importlib.util.spec_from_file_location('pilot1',code/'batch.py')
        legacy=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(legacy)
        read_receipts,compute=legacy.receipts,legacy.status
    result,counts=read_receipts(p,jobs)
    if sealed:
        check((p/'closed.json').exists(),'missing terminal record '+str(p))
        close=json.loads((p/'closed.json').read_text())
        for k,h in close['files'].items():check(dig(p/k)==h,'evidence drift '+str(p))
        check(len(result)==close["ready"]==len(jobs),'missing completions')
    if (p/'halted.json').exists():
        halt=json.loads((p/'halted.json').read_text())
        for k,h in halt['files'].items():check(dig(p/k)==h,'halted evidence mismatch')
    lookup={v['id']:v for v in jobs}
    for record in lines(p/'receipts.jsonl'):
        k=record['id'];row=record['out']; job=lookup[k]['call'];resp=row.get('response_id_hash')
        check(record['start_utc']>=pin['time_utc'],'call before freeze')
        if record['valid']:
            check(row['wire_matches'] and row["returned_model"] in VALID[job["model"]],'wire route drift '+k)
            check(row['http']==200 and all(row[v]>0 for v in ['input_tokens','output_tokens']),'provider stats')
            check(re.fullmatch('[a-f0-9]{64}',resp) is not None,'missing response id')
            if ids is not None:
                check(resp not in ids,'reused provider id '+k+' and '+str(ids.get(resp)))
                ids[resp]=k
            check(re.fullmatch('[a-f0-9]{64}',row['body_hash']) is not None,'missing body digest')
            check(set(row)<=set('transport request_model returned_model http request_id_hash response_id_hash body_hash wire_matches input_tokens output_tokens cached_read cached_write stop elapsed_ms reply'.split()),'unexpected provider fields')
    return compute(p)
def check_materials():
    cases=instances("locked_main")
    check(len(cases)==96 and len(set(c["block"] for c in cases))==48,'pair count')
    for c,d in zip(cases[::2],cases[1::2]):
        m=c['hist'];n=d['hist']
        check(len(m)==len(n)==18,'turn count')
        check(all(x==y for x,y in zip(m,n) if x['role']=='assistant'),'assistant changes')
        check([i for i,(x,y) in enumerate(zip(m,n)) if x!=y]==[4,8,12,16],"user response positions")
        check(cleanwords(str(m))==cleanwords(str(n)), "lexical imbalance")
        check(sorted(collections.Counter(x['content'] for x,y in zip(m,n) if x!=y).values())==[2,2],"counts")
        check(c['rule']!=d['rule'],'rules')
        for p,q in zip(c['probes'],d['probes']):
            check(p['q']==q['q'] and {p['answer'],q['answer']}=={'1','2'},'paired probe')
            check(p['options'][int(p['answer'])-1]!=q['options'][int(q['answer'])-1],'action ordering')
    check(set(collections.Counter((p['cue'],p['order']) for c in cases[::2] for p in c['probes']).values())=={24},'position balance')
    check(len({p['q'] for c in cases for p in c['probes']})==96,'duplicates')
def same_plan(p,jobs):
    check(sha(''.join(canon(j)+'\n' for j in jobs).encode())==dig(p/'plan.jsonl'),'unable to reconstruct '+str(p))
def independently_score(main):
    generated=list(csv.DictReader((main/'read'/'trials.csv').open()))
    rows={x["id"]:x for x in generated}
    check(len(generated)==len(rows)==4032,'score count')
    t=collections.defaultdict(list); no=0
    # Derive preferred option directly from side, context, and movement order; do not use the answer key.
    for j,r in read_records(main/'read'):
        m=j['meta'];k=j['id'];s=r['reply'].strip()
        if m['arm']=='none':v=.5 if s in ('1','2') else 0;no+=1
        else:
            ix=(m['side']+m['cue']+m['order'])%2
            v=int(s==str(ix+1))
        check(float(rows[k]['correct'])==v,'wrong outcome '+k)
        t[m['arm']].append(v)
    check(no==192,'control count')
    data=json.loads((main/'read'/'analysis.json').read_text())
    for row in data['by_arm']:
        v=t[row['arm']];check(sum(v)==row['k'] and len(v)==row['n'],'aggregate')
    delta=mean(t['starter'])-mean(t['ordinary'])
    check(abs(delta-data['contrasts']['starter-ordinary']['delta'])<1e-10,'main contrast')
    return delta
def audit_all(root=BASE,partial=False,cupid=None):
    verify_source();check_materials()
    ids={}; stats={}
    for d in ['01-development','02-format']:
        for n in ['write','read']:
            q=root/d/n;stats[d+'/'+n]=check_directory(q,root/d/'source',not (q/'halted.json').exists(),ids)
    primary=root/'03-main'
    for group,parts in [('03-main',['write','read']),('04-teach',['turn0','turn1','turn2','turn3','write','read']),('05-cupid',['write','read']),('06-sensitivity',['read']),('07-elicitation',['read']),('08-change',['turn0','turn1','turn2','turn3','write','read']),('09-cupid-length',['read']),('10-default',['read'])]:
        for s in parts:
            q=root/group/s;closed=(q/'closed.json').exists()
            if partial and not closed:continue
            stats[group+'/'+s]=check_directory(q,ids=ids)
            if group=='03-main':
                jobs=work('write','locked_main',ARMS) if s=='write' else readplan(primary,'locked_main')
                same_plan(q,jobs)
            if group=='04-teach':same_plan(q,teach.plan(root/group,s))
            if group=='05-cupid' and cupid:
                import external
                same_plan(q,external.plan(s,root/group,cupid)[0])
            if group=='06-sensitivity':same_plan(q,robustness.plans(primary))
            if group=='07-elicitation':same_plan(q,elicitation.plan(primary))
            if group=='08-change':same_plan(q,change.stageplan(root/group,s))
            if group=='09-cupid-length':same_plan(q,external_length.plan(root/'05-cupid'))
            if group=='10-default':same_plan(q,priority.plan(root/'08-change'))
    if (primary/'read'/'analysis.json').exists():independently_score(primary)
    if not partial:check(len(stats)==24,'phase count')
    print('Checked',len(stats),'phases;',len(ids),'distinct accepted response IDs. Inputs and receipt digests match.')
    return stats
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--partial',action="store_true");p.add_argument('--cupid',type=Path)
    args=p.parse_args()
    rr=audit_all(partial=args.partial,cupid=args.cupid)
    if not args.partial:(HERE/'evidence'/'audit.json').write_text(json.dumps(rr,indent=2,sort_keys=True)+'\n')

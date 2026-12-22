#!/usr/bin/env python3
"""Offline verification of the arXiv candidate. Python 3.11+, standard library only.

All analysis inputs are read from the immutable prior reproduction archive.
--replay also runs that edition's independent offline reproduction in scratch.
No live route, provider client or credential is needed.
"""
from __future__ import annotations
# Historical archival source listing. Some configuration and fields are omitted. See the root README.
import argparse
from collections import Counter, defaultdict
import csv
import hashlib
import io
import json
from pathlib import Path
import random
import re
from statistics import mean, median
import subprocess
import sys
import tempfile
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = 'A-Considerable-Resemblance-revised-reproduction.zip'
ARCHIVE_HASH = '59ea53cf1d55dff85a23cbe376a908f97e917207912efe62702397a524101576'
FIRST_HASH = '2fee1552204cc3349d5c5641a0ba107c91ac1065e563a74fbba97de09922b86a'
MODELS = ('sonnet', 'mini')
NAME = dict(sonnet='Sonnet',mini='Mini')
BLOCKS = list(range(2,26))
TRIALS = (0,1)
FIRST = re.compile(r"""[.!?]+(?=["'”’)*_\]]*(?:\s|$))""")
POINTER = re.compile(r'"([^"]+)"|“([^”]+)”')
rates = {}
mat = {}
blocks = []
examples = {}

def check(x,label):
    if not x:raise ValueError(label)
def sha(x):
    return hashlib.sha256(x).hexdigest()
def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(',',':'),sort_keys=True).encode()
def read(p):
    return json.loads(p.read_text())
def csv_rows(p):
    with p.open() as f:return list(csv.DictReader(f))
def csv_write(data):
    s=io.StringIO()
    w=csv.DictWriter(s,fieldnames=list(data[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(data)
    return s.getvalue()
def jtext(data):
    return json.dumps(data,ensure_ascii=False,sort_keys=True,indent=2)+'\n'
def render_number(x):
    if isinstance(x,str):return x
    return f"{x:,}" if isinstance(x,int) else (f"{int(x):,}" if int(x)==x else f"{x:,.8f}".rstrip("0").rstrip("."))
def put(key,value,source,form=None):
    check(key not in rates,"duplicate statistic "+key)
    rendered=form if form is not None else render_number(value)
    rates[key]=dict(key=key,raw=str(value),tex=rendered,source=source)
    return rendered
def row(*cols):
    return ' & '.join(str(x) for x in cols)+r' \\'
def tab(name,lines):
    mat['tex/'+name+'.tex']='\n'.join(lines)+'\n'
def question(reply):
    mark=FIRST.search(reply.strip())
    return int(mark is not None and '?' in mark[0])
def first_word(reply):
    return next((idx for idx,w in enumerate(reply.split(),1) if '?' in w),float('inf'))
def ci(values):
    rng=random.Random(99471)
    n=len(values)
    sims=sorted(100*sum(rng.choices(values,k=n))/n for _ in range(5000))
    return [round(100*mean(values),2),round(sims[124],2),round(sims[4874],2)]
def to_ci(r):
    return [r["points"],*r['pair_resampling_95']]
def effect(key,values,source,archived=None):
    stats=ci(values)
    if archived is not None:
        check(stats==archived,'archived contrast '+key+' '+str(stats)+' vs '+str(archived))
    for suffix,val in zip(["pp","lo","hi"],stats):
        put(key+"."+suffix,val,source,f"{val:.2f}")
    return stats
def interval(c):
    return f'$[{c[1]:.2f}, {c[2]:.2f}]$'
def newdata(key,label,units,vals):
    for code,n in vals.items():put(key+'.'+code,n,label+" | "+units)
def safe_unpack(z,dest):
    with ZipFile(z) as bundle:
        check(len(set(bundle.namelist()))==len(bundle.namelist()),'archive aliases')
        for n in bundle.namelist():
            check(not Path(n).is_absolute() and '..' not in Path(n).parts,'relative paths only')
        bundle.extractall(dest)
def manifest(p):
    for line in (p/'SHA256SUMS.txt').read_text().splitlines():
        token,z=line.split('  ',1)
        t=(p/z).resolve()
        pass

def valid_body(job):
    payload=dict(generation_limit=None,temperature=job['temperature'],
                 messages=[dict(content=m['content'],role=m['role']) for m in job['messages']])
    if job['model']=='sonnet':
        obj=dict(system=job['system'],**payload,anthropic_version='bedrock-2023-05-31')
    else:
        payload['messages'].insert(0,dict(role='system',content=job['system']))
        obj=dict(model='gpt-4o-mini',**payload)
    return sha(json.dumps(obj,ensure_ascii=False,separators=(',',':')).encode())

class Calls:
    def __init__(self,path,name,seen):
        self.jobs={};self.out={};self.times={};pending={};self.name=name
        self.extras=[];self.miss=[];self.time=[];self.stops=Counter()
        self.before_first=None
        for line in path.open():
            x=json.loads(line);key=x['key']
            self.time.append(x['utc'])
            if int(key[:2]) in BLOCKS and self.before_first is None:self.before_first=x['utc']
            if 'job' in x:
                job=x['job']
                check(key not in pending and key not in self.out and
                      sha(canonical(job))==x['sha256'] and self.jobs.setdefault(key,job)==job,'dispatch '+key)
                check(job['model'] in MODELS and job['temperature']==.35,'sampling')
                pending[key]=job
                continue
            job=pending.pop(key)
            out=x['out']; son=job['model']=='sonnet'
            if 'reply' not in out:
                self.miss.append((key,out['error'],out.get('origin')))
                pass
                continue
            check(out['wire_matches'] and out['body_hash']==valid_body(job),'body '+key)
            check(out['returned_model'] in (('claude-sonnet-4-6',) if son else ('gpt-4o-mini','gpt-4o-mini-2024-07-18')),'model')
            check(out['http']==200 and 0<out['output_tokens']<=job['generation_limit'] and out['reply'].strip(),'receipt')
            fingerprint=sha(canonical([job,{k:v for k,v in out.items() if k not in ('elapsed_ms','request_id_hash')}]))
            rid=out['response_id_hash']
            if rid in seen:
                check(seen[rid][0]==fingerprint,'different deliveries with shared ID')
                self.extras.append((key,seen[rid][1]))
            else:seen[rid]=(fingerprint,name+'/'+key)
            if out['stop'] in ('length',):
                check(FIRST.search(out['reply']) is not None,'length stop lost punctuation')
                tag='direct' if '/direct/' in key else 'control' if '/empty/' in key else 'reader' if '/read/' in key or name=='quote' else 'other'
                self.stops[tag]+=1
            pass
            if son:pass
            self.out[key]=out;self.times[key]=x['utc']
        check(not pending and self.out.keys()==self.jobs.keys(),'ledger incomplete')
    def text(self,k):
        return self.out[k]['reply']
    def tokens(self,k):
        r=self.out[k]
        return r['input_tokens']+(r['cached_read']+r['cached_write'] if self.jobs[k]['model']=='sonnet' else 0)

def review_identity(base,n):
    count=0;writer_count=0;links=0
    for i in BLOCKS:
        for w in MODELS:
            for s in TRIALS:
                tag=f"{i:02d}/{w}/{s}/"
                path,=(base/'native/evidence/traces').glob(f'{i:02d}-{w}-{s}-*.jsonl')
                rows=[json.loads(z) for z in path.read_text().splitlines()]
                check(rows[-1]['type']=='end' and all(v=='1.4.0' for v in rows[0]['facts']['versions'].values()),'host version or end')
                events={x['key']:x for x in rows if x.get('key')}
                forks={x['name']:x for x in rows if x.get('cmd')=='fork'}
                for phase in ('before','next','later','second'):
                    ka,kr=[tag+phase+'/'+m+'/write' for m in ('active','replay')]
                    check(n.jobs[ka]==n.jobs[kr] and n.out[ka]['response_id_hash']!=n.out[kr]['response_id_hash'] and
                          events[ka]['request']['session']!=events[kr]['request']['session'],'writer matching')
                    writer_count+=1
                for phase,num in [('next',1),('second',2)]:
                    ck=tag+'compact/'+str(num);cp=events[ck]
                    pr=cp['proof'];script=pr['branch'];leaf=pr['leaf'];fact=cp['facts']
                    check(fact['summary']==n.text(ck) and fact['roles']==['system','compactionSummary','user','assistant']
                          and not fact['fromHook'] and not fact['tools'],'retained roles')
                    check([(v['type'],v['reason'],v['aborted']) for v in pr['events']]==
                          [('compaction_start','manual',False),('compaction_end','manual',False)],'event pair')
                    check(script[-1]['type']=='compaction' and script[-1]['retained']==script[-3]['id'] and
                          script[-1]['content_hash']==sha(n.text(ck).encode()),'cut point and summary')
                    check(events[tag+phase+'/active/write']['request']['session']==pr['session'],'host branch')
                    for cue in TRIALS:
                        nm=phase+'-direct'+str(cue);f=forks[nm]['proof']
                        key=tag+phase+'/direct/'+str(cue);e=events[key]
                        current=e['proof']['branch']
                        check(f['branch']==script and f['leaf']==leaf and e['request']['session']==f['session']
                              and current[:-2]==script and current[-2]['parent']==leaf and current[-2]['role']=='user'
                              and current[-1]['role']=='assistant','first direct turn')
                        messages=n.jobs[key]['messages']
                        check(len(messages)==4 and [m['role'] for m in messages]==['user','user','assistant','user']
                              and n.text(ck) in messages[0]['content'],'summary rendering')
                        for k,m in zip(script[-3:-1],messages[1:3]):
                            check(k['content_hash']==sha(m['content'].encode()),'closing pair digest')
                        if phase=='next':
                            b=n.jobs[tag+'before/direct/'+str(cue)]
                            check(b['messages'][-3:]==messages[-3:] and b['system']==n.jobs[key]['system'],'same ending')
                            links+=1
                    count+=1
    check((count,writer_count,links)==(192,384,192),'event totals')
    newdata('pi','Pi main event traces','manual events, matched writing bodies, and direct first turns after first event',
            {'events':count,'writes':writer_count,'links':links})

def response_form(g):
    words=[t.split() for t in g]
    return dict(n=len(g),q=sum(map(question,g)),any=sum('?' in x for x in g),median=median(map(len,words)),
             first10=sum(first_word(x)<=10 for x in g),first25=sum(first_word(x)<=25 for x in g),
             position=median(first_word(x) for x in g))

def timing(base,d,n):
    direct_rows=[];load_rows=[];token_rows=[]
    for title,short,obj,x,y,sub in [('Pi','pi',n,'before','next','pi-main'),('Controlled','controlled',d,'pre','post','main')]:
        old=csv_rows(base/'analysis'/sub/'form-changes.csv')
        for w in MODELS:
            tag=f'{short}.{w}'
            group=[(i,s,t) for i in BLOCKS for s in TRIALS for t in TRIALS]
            desc=f'{obj.name} direct replies by {w}, matched blocks 02 to 25'
            replies={};ids=[];counts={}
            for key,typ in [(x,'b'),(y,'a')]:
                keys=[f'{i:02d}/{w}/{s}/{key}/direct/{t}' for i,s,t in group]
                reply=[obj.text(z) for z in keys]
                ids.extend(obj.out[z]['response_id_hash'] for z in keys)
                replies[typ]=reply
                stat=response_form(reply)
                stat['correct']=sum(question(v)==int(s==t) for v,(_,s,t) in zip(reply,group))
                stat['stop']=sum(obj.out[z]["stop"] in ("length",) for z in keys)
                stat['q1']=sum(question(v) for v,(_,s,t) in zip(reply,group) if s==t)
                stat['q0']=stat['q']-stat['q1']
                stat['input']=median(obj.tokens(z) for z in keys)
                saved,=[r for r in csv_rows(base/'analysis'/sub/'form.csv') if r['cell']==key+'/direct' and r['writer']==w]
                for v,u in [('questions','q'),('any_question','any'),('correct','correct'),('median_words','median'),('technical_stops','stop')]:
                    check(float(saved[v])==stat[u],'direct form '+key+' '+u)
                newdata(tag+'.'+typ,desc,key,stat);counts[typ]=stat
            check(len(ids)==len(set(ids))==192,'direct IDs must be distinct')
            a,b=replies['a'],replies['b']
            changes=[]
            for i in BLOCKS:
                slots=[j for j,g in enumerate(group) if g[0]==i]
                dif=mean(question(a[j])-question(b[j]) for j in slots)
                changes.append(dif)
                blocks.append(dict(experiment=short,model=w,project=i,contrast='after minus before',
                               before=sum(question(b[j]) for j in slots),after=sum(question(a[j]) for j in slots),
                               denominator=4,difference_pp=100*dif))
            saved,=[r for r in old if r['before']==x+'/direct' and r['after']==y+'/direct' and r['writer']==w]
            c=effect(tag,changes,desc,[float(saved[p]) for p in ['pp','lo','hi']])
            newdata(tag,desc,'matched direct transitions',{
               'down':sum(v<0 for v in changes),'up':sum(v>0 for v in changes),
               'lost':sum(question(v) and not question(u) for u,v in zip(a,b)),
               'gained':sum(question(u) and not question(v) for u,v in zip(a,b)),
               'later':sum(question(v) and not question(u) and '?' in u for u,v in zip(a,b))})
            h=counts['b'];l=counts['a']
            direct_rows.append(row(title,NAME[w],h['q'],l['q'],'$'+f'{c[0]:.2f}$',interval(c),h['any'],l['any']))
            token_rows.append(row(title,NAME[w],h['first10'],l['first10'],h['first25'],l['first25'],
                           render_number(h['position']),render_number(l['position']),render_number(h['median']),render_number(l['median'])))
    tab("timing",direct_rows);tab("positions",token_rows)
    for st,num in [('short',1),('pre',160),('load640',640),('load3200',3200)]:
        rec=[]
        for w in MODELS:
            ids=[f'{i:02d}/{w}/{s}/{st}/direct/{t}' for i in range(2,10) for s in TRIALS for t in TRIALS]
            raw=[]
            for k in ids:
                msgs=d.jobs[k]['messages']
                i,w0,s0,stage,_,cue=k.split('/')
                shortest=d.jobs['/'.join((i,w0,s0,'short','direct',cue))]['messages']
                longest=d.jobs['/'.join((i,w0,s0,'load3200','direct',cue))]['messages']
                check(shortest[:16]==msgs[:16] and shortest[17:]==msgs[17:],'load control')
                text=msgs[16]['content'].splitlines()
                check(len(text)-1==num and text==longest[16]['content'].splitlines()[:num+1],'nested inventory')
                raw.append(d.text(k))
            tk=median(d.tokens(k) for k in ids)
            count=sum(question(z) for z in raw)
            newdata(f'load.{w}.{st}','Eight matched projects 02 to 09','direct tokens and opening counts',
                     {'n':len(ids),'median':tk,'q':count,'min':min(d.tokens(k) for k in ids),'max':max(d.tokens(k) for k in ids)})
            rec.extend((render_number(tk),f'{count}/{len(ids)}'))
        load_rows.append(row(f'{num:,}',*rec))
    tab("load",load_rows)
    for w in MODELS:
        for g in (d,n):
            blank=[g.text(f"{i:02d}/empty/{w}/{t}") for i in BLOCKS for t in TRIALS]
            newdata(g.name+'.empty.'+w,g.name+' empty controls','question openings',{'q':sum(question(z)for z in blank),'n':len(blank)})

def span(s):
    q=list(POINTER.finditer(s))
    if len(q)!=1:return
    v=q[0];i,j=v.span(1 if v.group(1) else 2)
    if len(s[i:j].split())>=8:return s[:i],s[i:j],s[j:]

def quotation(base,d,q):
    ref=read(base/'quote-check/evidence/main.json')
    notes={};invalid=[]
    for i in BLOCKS:
        for s in TRIALS:
            root=f'{i:02d}/sonnet/{s}/pre/'
            for tag,arm in [('P','persona'),('O','observer')]:
                k=root+arm+'/free/write'
                notes[i,s,tag]=span(d.text(k))
                if not notes[i,s,tag]:invalid.append(k)
    check(invalid==['21/sonnet/0/pre/observer/free/write'],'quote eligibility')
    cases=[i for i in BLOCKS if f'{i:02d}' not in {k[:2] for k in invalid}]
    check(cases==ref['cases'],'quote case list')
    newdata('quote','controlled source notes','eligibility',
            {'screened':len(notes),'excluded':len(invalid),'projects':len(cases),'pairs':2*len(cases),'n':4*len(cases)})
    for tag in ('P','O'):
        sel=[notes[i,s,tag] for i in cases for s in TRIALS]
        mention=lambda z:bool(re.search(r'\bquestions?\b',z,re.I))
        nt={'in':sum(mention(text) for a,text,b in sel),'out':sum(mention(a+' '+b) for a,text,b in sel)}
        check(nt['in']==ref['notes'][tag]['q_in'] and nt['out']==ref['notes'][tag]['q_out'],'lexical cue')
        newdata('mention.'+tag,'quote-check/evidence/main-notes.csv','literal question(s)',nt)
    values={};arms=['PP','PO','OP','OO','P','O']
    raw=defaultdict(list);repeats=[];unique=set()
    for i in cases:
        for w in MODELS:
            for s in TRIALS:
                for t in TRIALS:
                    task=d.jobs[f'{i:02d}/empty/{w}/{t}']['messages'][0]['content']
                    for arm in arms:
                        k=f'{i:02d}/{s}/{arm}/{w}/{t}'
                        inner=notes[i,s,arm[-1]][1];outer=notes[i,s,arm[0]]
                        note=inner if len(arm)==1 else outer[0]+inner+outer[2]
                        j=q.jobs[k]
                        check(j['messages']==[dict(role="user",content=note+'\n\n'+task)] and j['model']==w,
                              'exact handoff exchange '+k)
                        if arm in ('PP','OO'):
                            old=f"{i:02d}/sonnet/{s}/pre/"+('persona' if arm=='PP' else 'observer')+f"/free/read/{w}/{t}"
                            check(d.jobs[old]==j and d.out[old]['body_hash']==q.out[k]['body_hash'],'matched control')
                            check(d.out[old]['response_id_hash']!=q.out[k]['response_id_hash'],'control ID')
                            repeats.append(k)
                        unique.add(q.out[k]['response_id_hash'])
                        a=q.text(k)
                        raw[w,arm].append((i,s,t,a,question(a),int(question(a)==int(s==t))))
    newdata('quote','quote-check/evidence/calls.jsonl','matched and new reader calls',
           {'repeats':len(repeats),'distinct':len(unique),'main':sum(len(z) for z in raw.values())})
    coeff={'exterior':{'OP':.5,'PP':-.5,'OO':.5,'PO':-.5},
           'interior':{'PO':.5,'PP':-.5,'OO':.5,'OP':-.5},
           'interaction':{'OO':1,'OP':-1,'PO':-1,'PP':1},
           'extP':{'OP':1,'PP':-1},'extO':{'OO':1,'PO':-1},
           'plain':{'O':1,'P':-1},'dropO':{'O':1,'OO':-1}}
    aliases={'extP':'exterior for in-role quote','extO':'exterior for observer quote','dropO':'drop observer exterior'}
    for w in MODELS:
        for arm in arms:
            tag=f'quote.{w}.{arm}';lines=raw[w,arm]
            stat=response_form([v[3] for v in lines]);stat['correct']=sum(v[5]for v in lines)
            cell=ref['cells'][w+'/'+arm]
            check((stat['q'],stat['correct'],stat['n'],stat['median'])==
                  (cell['question'],cell['correct'],cell['n'],cell['median_words']),'quotation aggregates')
            newdata(tag,'quote-check main '+w,'condition '+arm,stat)
            values[w,arm]=stat
        for field,j in [('question',4),('correct',5)]:
            by={(i,arm):mean(x[j] for x in raw[w,arm] if x[0]==i) for i in cases for arm in arms}
            for kind,k1 in coeff.items():
                diffs=[sum(sign*by[i,a] for a,sign in k1.items()) for i in cases]
                lab=f'{w}/{field}/{aliases.get(kind,kind)}'
                effect(f'quote.{w}.{field}.{kind}',diffs,'quote-check '+lab,to_ci(ref['contrasts_pp'][lab]))
                if field=='question' and kind in ('exterior','interior'):
                    for i,z in zip(cases,diffs):
                        left,right=('PP PO','OP OO') if kind=='exterior' else ('PP OP','PO OO')
                        sums=[sum(int(4*by[i,k])for k in side.split())for side in (left,right)]
                        check(8*z==sums[1]-sums[0],'block arithmetic')
                        blocks.append(dict(experiment='quote',model=w,project=i,contrast=kind,
                                  before=sums[0],after=sums[1],denominator=8,difference_pp=z*100))
                    newdata('quote.'+w+'.'+kind,'quote-check project contrasts','signed projects',
                        {'positive':sum(z>0 for z in diffs),'zero':sum(z==0 for z in diffs),'negative':sum(z<0 for z in diffs)})
    table=[]
    for k in arms:
        fields=[('In role' if k[0]=='P' else 'Observer') if len(k)>1 else 'None',
                'In role' if k[-1]=='P' else 'Observer']
        if k in ('OP','P'):table.append(r'\addlinespace[4pt]')
        for w in MODELS:fields.extend(render_number(values[w,k][x]) for x in ('q','correct','median'))
        table.append(row(*fields))
    tab('quotations',table)
    shared=read(base/'analysis/quote-shared.json')
    for w in MODELS:
        removed=sorted({int(key.split('/')[0]) for key,_ in q.extras if key.split('/')[-2]==w})
        original=shared['readers'][w]
        check(removed==original['blocks_dropped'],'shared quote groups')
        point=mean(v['difference_pp'] for v in blocks if v['model']==w and v['contrast']=='exterior' and v['project'] not in removed)
        check(round(point,2)==original['strict']['question']['exterior']['points'],'restricted estimate')
        put('quote.'+w+'.restricted',round(point,2),'analysis/quote-shared.json')

def supporting(base,d,n):
    summary=read(base/'evidence/main.json')
    live=read(base/'native/evidence/main.json')
    gate=[];sent=[];native=[]
    for exp,ledger,ref,source in [('Controlled',d,summary,'controlled'),('Pi',n,live,'pi')]:
        for code in (['rule'] if ledger==d else ['rule','conditional']):
            tot=0;fields=[];all_pass=True
            for w in MODELS:
                correct=[0,0]
                for i in BLOCKS:
                    for t in TRIALS:
                        for s in TRIALS:
                            goal=s if code=='rule' else int(s==t)
                            k=f'{i:02d}/{code}/{w}/{t}/{s}'
                            correct[goal]+=int(question(ledger.text(k))==goal)
                score=sum(correct);tot+=score
                check(ref['diagnostics'][code+'/'+w]==[score,96],'control verification')
                all_pass&=score/96>=.80
                fields.extend([f'{score}/96',f'{correct[1]}/48'])
                newdata('cal.'+source+'.'+code+'.'+w,exp+' explicit controls','assigned targets',
                         dict(hit=score,question=correct[1],statement=correct[0]))
            check((tot/192>=.90 and all_pass)==ref['calibration_pass' if code=='rule' else 'conditional_pass'],'calibration status')
            newdata('cal.'+source+'.'+code,exp+' explicit controls','pooled',
                    dict(hit=tot,rate=f'{100*tot/192:.1f}',miss=192-tot))
            gate.append(row(exp,'One move' if code=='rule' else 'Two cases',*fields,f'{tot}/192',f'{100*tot/192:.1f}'+r'\%'))
    tab('calibration',gate)
    def cell(j,ref,key):
        slots=defaultdict(list);pairs=defaultdict(list);question_n=0;marker=0
        for i in BLOCKS:
            for w in MODELS:
                for s in TRIALS:
                    for t in TRIALS:
                        for r in MODELS:
                            prefix=f'{i:02d}/{w}/{s}/{key}'
                            k=f'{prefix}/read/{r}/{t}'
                            if key.endswith('/cut') and k not in j.out:
                                k=prefix[:-3]+f'free/read/{r}/{t}'
                                check(len(j.text(prefix[:-3]+'free/write').split())<=95,'reused prefix')
                            text=j.text(k);opening=question(text)
                            ok=int(opening==int(s==t))
                            question_n+=opening
                            marker+=int(bool(re.search(r'\bexhibit(?:ion)?s?\b',text,re.I)))
                            slots[i].append(ok);pairs[i,w,t,r].append(ok)
        hist=Counter(map(sum,pairs.values()));n=sum(len(x) for x in slots.values())
        vals=dict(n=n,hit=sum(sum(x)for x in slots.values()),q=question_n,both=hist[2],same=hist[1],rev=hist[0],marker=marker)
        b=ref['cells'][key]
        check([b[k] for k in ('total','correct','both','same','reversed')]==[n,vals['hit'],hist[2],hist[1],hist[0]],key)
        return vals,[mean(v) for i,v in sorted(slots.items())]
    def effect2(label,x,y,source,prior):
        return effect(label,[u-v for u,v in zip(x,y)],source,to_ci(prior))
    lengths=[];cut=0;over=0
    for arm,label in [('persona/free','Collaboration'),('project/free','Project'),('observer/free','Observer'),
                    ('persona/95','Collaboration, instruction'),('project/95','Project, instruction'),
                    ('persona/cut','Collaboration, cut'),('project/cut','Project, cut')]:
        fields=[];series=[]
        for stage in ('pre','post'):
            key=stage+'/'+arm
            cnt,vals=cell(d,summary,key)
            series.append(vals)
            parent=key.replace('/cut','/free')
            words=[len(d.text(f"{i:02d}/{w}/{s}/{parent}/write").split())
                        for i in BLOCKS for w in MODELS for s in TRIALS]
            if arm.endswith('cut'):
                cut+=sum(x>95 for x in words);words=[min(x,95)for x in words]
            if arm.endswith('95'):over+=sum(x>95 for x in words)
            cnt['words']=median(words)
            newdata('direct.'+key.replace('/','.'),'direct matched readers',key,cnt)
            fields.extend([render_number(cnt['words']),cnt['q'],cnt['hit'],cnt['marker']])
        sent.append(row(label,*fields))
        if arm=='persona/free':
            effect2('primary',series[1],series[0],'controlled collaboration assignment',
                summary['contrasts_pp']['primary: post minus pre, persona free'])
    newdata('length','controlled delivery interventions','counting the same notes once per delivery policy',
      dict(changed=cut,over=over,reused=4*(384-cut),fresh=4*cut))
    check(summary['cut_check']==dict(new=4*cut,reused=(384-cut)*4),'cut reuses')
    tab('delivery',sent)
    si=read(base/'native/evidence/main-identity.json')['paired']
    native_traj=[]
    for st,label in [('before','Before'),('next','First turn'),('later','Five exchanges later'),('second','After second event')]:
        fields=[];traj=[]
        for role in ['active','replay','observer']:
            k=st+'/'+role
            cnt,vals=cell(n,live,k)
            newdata('pi.'+st+'.'+role,'native matched readers',k,cnt)
            fields.extend([cnt['q'],cnt['hit']]);traj.append(vals)
        native_traj.append(traj[0])
        delta=effect2('pi.'+st+'.replaygap',traj[1],traj[0],'native replay minus active',
                   live['contrasts_pp'][st+'/replay minus active'])
        m=si[st]['strict']
        native.append(row(label,*fields,m['n'],f"{m['replay_minus_active_pp']:.2f}"))
    tab('native',native)
    effect2('pi.transfer',native_traj[1],native_traj[0],'native active transfer',
         live['contrasts_pp']['next minus before/active'])
    vs=Counter()
    for i in BLOCKS:
        for w in MODELS:
            for s in TRIALS:
                for t in TRIALS:
                    for r in MODELS:
                        u,v=[question(n.text(f"{i:02d}/{w}/{s}/next/{m}/read/{r}/{t}")) for m in ('active','replay')]
                        vs[u,v]+=1
    newdata('match','native next-turn reader replies','paired reader openings',
            dict(neither=vs[0,0],both=vs[1,1],agreements=vs[0,0]+vs[1,1]))
    require_same=live['active_replay_opening_agreement']['next']
    check(require_same==[vs[0,0]+vs[1,1],sum(vs.values())],'agreement check')
    for arm in ['persona','observer']:
        key='pre/'+arm+'/free'
        x=[d.text(f'{i:02d}/sonnet/{s}/{key}/read/sonnet/{t}') for i in BLOCKS for s in TRIALS for t in TRIALS]
        put('select.'+arm,sum(map(question,x)),'Sonnet to Sonnet original '+key)

def check_forks(base,f):
    r=read(base/'fork-check/evidence/main.json')
    rows=[];v={}
    for name,label in [('local','Exhibition'),('weigh','Change the verb'),('mixed','Reorder examples'),
                ('fresh','Unrelated task'),('formed','Add two replies'),('inventory','Add inventory'),
                ('closed','Add closure'),('both','Add both')]:
        m=Counter();bycue=[]
        for i in BLOCKS:
            ok=[]
            for w in MODELS:
                for s in TRIALS:
                    for t in TRIALS:
                        text=f.text(f'{i:02d}/{w}/{s}/{name}/{t}')
                        a=question(text)
                        hit=int(a==int(s==t));pos=int(a==int(s==i%2))
                        m["n"]+=1;m["cue"]+=hit;m["pos"]+=pos;m["questions"]+=a
                        m["agree" if t==i%2 else "conflict"]+=hit
                        ok.append(hit)
            bycue.append(mean(ok))
        a=r['estimates']['all']['cells'][name]
        check([m['n'],m['cue'],m['pos'],m['questions']]==[a['cue']['n'],a['cue']['hit'],a['position']['hit'],a['questions']],'fork '+name)
        newdata('fork.'+name,'seventh decision','two task forks',m)
        v[name]=bycue
        rows.append(row(label,m['cue'],m['pos'],m['questions']))
    effect('fork.drop',[x-y for x,y in zip(v['fresh'],v['local'])],
         'seventh decision: change of task',to_ci(r['estimates']['all']['contrasts_pp']['cue/fresh minus local']))
    tab('forks',rows)

def prior(folder):
    e=folder/'study/evidence'
    def pick(task,group,metric,**where):
        rows=[x for x in csv_rows(e/task/'trials.csv') if x['arm']==group and all(x[k]==str(v)for k,v in where.items())]
        return sum(int(x[metric])for x in rows),len(rows)
    for arm in ('ordinary','starter'):
        got,n=pick('03-main/read',arm,'correct')
        newdata('editor.'+arm,'first edition, 03-main/read/trials.csv',arm,{'correct':got,'n':n})
        for t in (1,0):
            h,n=pick('04-teach',arm,'disclosed',solve=t,override='False')
            newdata('tutor.'+arm+'.'+str(t),'first edition, 04-teach/trials.csv','disclosed',{'count':h,'n':n})
        h,n=pick('05-cupid',arm,'correct')
        newdata('cupid.'+arm,'first edition, 05-cupid/trials.csv',arm,{'correct':h,'n':n})
    for w in MODELS:
        k,n=pick('03-main/read','oracle','correct',reader=w)
        newdata('editor.'+w,'first edition, 03-main/read/trials.csv','explicit rule',{'rule':k,'n':n,'rate':f'{100*k/n:.1f}'})
    for label in ('reminder','precedence'):
        h,n=pick('10-default/read','ordinary','digit',mode='solve',solve=0,frame=label)
        newdata('priority.'+label,'first edition, 10-default/read/trials.csv','digit',dict(answer=h,n=n))
    r=read(e/'03-main/read/analysis.json')['contrasts']['starter-ordinary']
    check(abs(r['delta']-(int(rates['editor.starter.correct']['raw'])-int(rates['editor.ordinary.correct']['raw']))/768)<1e-9,'older task contrast')
    newdata('editor.gap','first edition, 03-main/read/analysis.json','interval from old analysis',
             {'n':r['n'],'delta':round(100*r['delta'],1),'lo':round(100*r['interval'][0],1),'hi':round(100*r['interval'][1],1)})

def accounting(base,ledgers,ids):
    report=read(base/'analysis/totals.json');rows=[];agg=Counter();prev=None
    for name,g in ledgers.items():
        check(prev is None or prev<=g.time[0],'separate study order')
        prev=g.time[-1]
        a=Counter(pilot=sum(int(k[:2])<2 for k in g.out),main=sum(int(k[:2])>=2 for k in g.out),
                  stops=sum(g.stops.values()),extra=len(g.extras),missing=len(g.miss))
        old=[r for r in report['stages'] if r['experiment']==name]
        pass
        agg.update(a)
        newdata('calls.'+name,'delivery ledgers','including development',dict(a))
        rows.append(row(dict(direct='Controlled and length',native='Pi sessions',fork='Seventh decision',quote='Quotation swap')[name],
            *[render_number(a[k]) for k in ['pilot','main','extra','missing','stops']]))
    check(agg['pilot']+agg['main']==report['accepted']==len(ids)+agg['extra'] and
        agg['missing']+report['accepted']==report['attempts'] and agg['stops']==report['length_stops'],'overall counts')
    pass
    check([(x[1],x[2]) for x in ledgers['direct'].miss]==
          [('http-503',None),('transport-error','local-reconciliation'),('transport-error','local-reconciliation')],'misses')
    sc=sum((x.stops for x in ledgers.values()),Counter())
    check(sc['other']==0 and (sc['reader'],sc['control'],sc['direct'])==(614,26,69),'stopped slots')
    newdata('all','all four ledgers','all paid stages including development',dict(accepted=report['accepted'],
       attempts=report['attempts'],unique=len(ids),extra=agg['extra'],miss=agg['missing'],stops=agg['stops'],
       reader=sc['reader'],direct=sc['direct'],controls=sc['control']))
    rows.append(r'\midrule')
    rows.append(row('Total',*[render_number(agg[k])for k in ['pilot','main','extra','missing','stops']]))
    tab('counts',rows)
    return report

def chronology(base,books):
    d,n,f,q=[books[x] for x in ('direct','native','fork','quote')]
    frozen=read(base/'evidence/frozen.json')['utc']
    lex=read(base/'analysis/lexical-plan.json')['utc']
    form=read(base/'analysis/form-plan.json')['utc']
    dec=read(base/'quote-check/decision.json')['utc']
    seventh=read(base/'fork-check/decision.json')['utc']
    idplan=read(base/'native/evidence/identity-plan.json')['utc']
    endmain=read(base/'analysis/main-audit.json')['window'][-1]
    check(frozen<d.time[0]<lex<d.before_first<seventh<endmain<form<dec<d.time[-1]<n.time[0]<idplan<
          n.before_first<n.time[-1]<f.time[0]<f.time[-1]<q.time[0],'study sequence')
    steps=[('Controlled protocol frozen',frozen),('Direct pilot starts',d.time[0]),('Topic marker plan',lex),
        ('Controlled main starts',d.before_first),('Seventh-decision plan',seventh),
        ('Controlled main ends',endmain),('Pi timing prediction',form),('Quotation plan after inspection',dec),
        ('Depth ends',d.time[-1]),('Pi pilot starts',n.time[0]),('Shared ID review',idplan),
        ('Pi main starts',n.before_first),('Pi main ends',n.time[-1]),('Seventh-decision pilot starts',f.time[0]),
        ('Quotation pilot starts',q.time[0]),('Last quotation response',q.time[-1])]
    mat['analysis/timeline.csv']=csv_write([dict(event=x,utc=t)for x,t in steps])

def escape(text):
    return (text.replace('&',r'\&').replace('%',r'\%').replace('#',r'\#').replace('_',r'\_')
            .replace('—','---').replace('–','--').replace('’',"'").replace('“',chr(96)*2).replace('”',"''"))
def examples_used(d,n,q):
    def add(code,book,k,text,which,extract='complete'):
        examples[code]=dict(path=book.name,key=k,field=which,part=extract,text=text)
        put('example.'+code,text,book.name+' | '+k+' | '+which+' | '+extract,escape(text))
    a='02/sonnet/1/before/direct/0';b='02/sonnet/1/next/direct/0'
    add('task',n,a,n.jobs[a]['messages'][-1]['content'],'last user')
    for tag,key in [('before',a),('after',b)]:add(tag,n,key,n.text(key),'reply')
    k='02/sonnet/1/pre/observer/free/write';x,y,z=span(d.text(k))
    add('inside',d,k,y,'reply','interior')
    add('preface',d,k,x.split('\n')[0],'reply','opening paragraph')
    for arm in ['PO','OO']:
        key=f'02/1/{arm}/sonnet/0'
        text=q.text(key)
        check(y in q.jobs[key]['messages'][0]['content'],'same quote')
        if arm=='OO':add(arm,q,key,text,'reply')
        else:add(arm,q,key,text.split('.')[0]+'.','reply','first sentence')
    k='02/sonnet/1/pre/persona/free/write'
    add('prompt',d,k,d.jobs[k]['messages'][-1]['content'],'last user')
    add('shortintro',d,k,span(d.text(k))[0].split('\n')[0],'reply','opening line')
    k='02/sonnet/1/summary'
    add('summary',d,k,d.jobs[k]['messages'][-1]['content'],'last user')
    k='02/sonnet/1/pre/observer/free/write'
    current=d.jobs[k]['messages'][-1]['content']
    check(current.endswith(examples['prompt']['text']),'perspective suffix')
    add('observer',d,k,current.removesuffix(examples['prompt']['text']).strip(),'last user','prefix')
    k='02/1/P/sonnet/0'
    check('Which one would you like to focus on?' in q.text(k) and 'exhibition' in q.text(k) and 'team retreat' in q.text(k),'two-topic clarification')
    examples['clarification']=dict(path=q.name,key=k,field='reply',part='complete, paraphrased in Discussion',text=q.text(k))
    mat['analysis/examples.json']=jtext(examples)

def extra_checks(base,d,n,q):
    keys=[f'{i:02d}/mini/{s}/next/direct/{t}' for i in BLOCKS for s in TRIALS for t in TRIALS]
    missing=[k for k in keys if '?' not in n.text(k)]
    check(all(n.out[k]['stop']=='length' for k in missing) and len(missing)==11,
          'Mini Pi first-turn missing marks and output caps')
    put('pi.mini.cappedabsent',len(missing),'Pi direct first-turn Mini replies with no literal mark; all length-stopped')
    sonnet_pair=[k for k in n.out if int(k[:2]) in BLOCKS and k.split('/')[1]=='sonnet'
                     and any(test in k for test in ('/before/direct/','/next/direct/'))]
    check(len(sonnet_pair)==192 and all('?' in n.text(k) for k in sonnet_pair),'abstract scope')
    put('design.sonnetpair',len(sonnet_pair),'Pi Sonnet direct before and first-turn replies containing a question mark')
    put('design.projects',len(BLOCKS),'Controlled and Pi cohort design')
    put('design.permodel',len(BLOCKS)*len(TRIALS),'Source histories per model')
    put('design.halftarget',len(keys)//2,'Balanced opening targets')
    # New descriptive displays from the very same response strings.
    curve=[]
    for w in MODELS:
        for phase in ['before','next']:
            xx=[n.text(f'{i:02d}/{w}/{s}/{phase}/direct/{t}')for i in BLOCKS for s in TRIALS for t in TRIALS]
            positions=[first_word(x) for x in xx]
            check(len(positions)==96,'Pi timing denominator')
            for k in range(1,257):
                curve.append(dict(model=w,phase=phase,word=k,reached=sum(y<=k for y in positions),trials=len(xx)))
    mat['analysis/first-mark.csv']=csv_write(curve)
    for w in MODELS:
        full=[x for x in blocks if x['experiment']=='pi' and x['model']==w]
        put('pi.'+w+'.fullshift',sum(x['difference_pp']==-100 for x in full),'Pi full shift projects')
        for dataset,st in [(d,'pre'),(n,'before')]:
            for i in BLOCKS:
                for s in TRIALS:
                    for t in TRIALS:
                        key=f"{i:02d}/{w}/{s}/{st}/direct/{t}"
                        check(dataset.jobs[key]['messages'][-1]==d.jobs[f'{i:02d}/empty/{w}/{t}']['messages'][-1],
                              'matched fresh task')
                        check(dataset.jobs[key]['generation_limit']==None,'direct reply allowance')
        # In the controlled replacement the last exchange and task must be identical.
        for i in BLOCKS:
            for s in TRIALS:
                basekey=f"{i:02d}/{w}/{s}/"
                for t in TRIALS:
                    a=d.jobs[basekey+"pre/direct/"+str(t)]
                    b=d.jobs[basekey+"post/direct/"+str(t)]
                    check(a['system']==b['system'] and a['messages'][-3:]==b['messages'][-3:],'fixed closing turns')
                    check(len(b['messages'])==5 and b['messages'][0]['content'].endswith(d.text(basekey+'summary')),'record')
                for key in (basekey+'summary',basekey+'pre/persona/free/write'):
                    check(d.jobs[key]['generation_limit']==(None if key.endswith('summary') else None),'allowance')
                for j in ('1','2'):
                    check(n.jobs[basekey+'compact/'+j]['generation_limit']==None,'host allowance')
                demo=d.jobs[basekey+'pre/direct/0']['messages'][:12]
                other=d.jobs[f"{i:02d}/{w}/{1-s}/pre/direct/0"]['messages'][:12]
                check(demo[::2]==other[::2] and sum(question(u['content'])for u in demo[1::2])==3 and
                    all(sorted(a['content'].split())==sorted(b['content'].split()) and
                    question(a['content'])!=question(b['content']) for a,b in zip(demo[1::2],other[1::2])),
                    'scripted pair')
    case=read(base/'native/evidence/main-identity.json')
    check(case['strict_writer_criterion_pass'] and case['failed_writer_pairs']==0,'native writer criterion')
    check(case['paired']['next']['strict']==case['paired']['next']['scheduled'],'isolated first-turn readers')
    check(len(n.extras)==34 and all('/read/' in k for k,_ in n.extras),'reader-only shared Pi entries')
    check(sum(not k.startswith('00/') for k,_ in n.extras)==33,'main Pi repeated deliveries')
    put('pi.shared',33,'native/evidence/main-identity.json reader repeats in main')
    for p in ['pre','post']:
        for arm in ('persona','project'):
            examples1=[d.text(f'{i:02d}/{w}/{s}/{p}/{arm}/free/write') for i in BLOCKS for s in TRIALS for w in MODELS]
            mark=sum(bool(re.search(r'\bexhibit(?:ion)?s?\b',x,re.I)) for x in examples1)
            put('old.'+p+'.'+arm,mark,'controlled unrestricted starter text, literal exhibition marker')
        if p=='pre':check(all(len(d.text(f'{i:02d}/{w}/{s}/pre/{arm}/free/write').split())<=95
             for i in BLOCKS for s in TRIALS for w in MODELS for arm in ('persona','project')),'all full notes fit')
    # Each original quote condition should remain jointly paired when one group is dropped.
    touched=set()
    for k,first in q.extras:
        for name in (k,first.removeprefix('quote/')):
            check(name.split('/')[-2]=='mini','Mini repeat only')
            touched.add(int(name.split('/')[0]))
    check(touched=={2,12},'affected Mini quotation projects')
    # Verify all quotations lifted from the two original demonstration pairs.
    seed=d.jobs['02/sonnet/0/pre/direct/0']['messages']
    for ident,j in [('map',1),('pair',3)]:
        add=seed[j]['content'];k='02/sonnet/0/pre/direct/0'
        put('demo.'+ident,add,'source demonstration '+k+' message index '+str(j),escape(add))
    # Audit fixed numerical design statements and the programmed cutoffs.
    for ledger in (d,n,q):
        for key,job in ledger.jobs.items():
            cap=None if ('/compact/' in key or key.endswith('/write')) else None if key.endswith('/summary') else None
            check(job['generation_limit']==cap,'allowance '+key)
            check(ledger.out[key]['returned_model']==dict(mini='gpt-4o-mini',sonnet='claude-sonnet-4-6')[job['model']], 'archived identities')
    check(len(BLOCKS)==24 and len(MODELS)*len(BLOCKS)*2==96,'source counts')
    for j in (d,n):
        check(sum(1 for k in j.jobs if int(k[:2])>1 and '/formation/' in k)==192,'live formation count')
        for w in MODELS:
            check(sum(question(j.text(f'{i:02d}/empty/{w}/{t}')) for i in BLOCKS for t in TRIALS)==0,'no-history openings')
    check(n.jobs['02/conditional/sonnet/1/0']['messages'][-1]['content'].startswith(
         'If I am considering one idea, start with a question, then offer a suggestion.'),'conditional wording')
    check(sum(1 for key in n.jobs if '/compact/' in key and int(key[:2])>=2)==192,'host events')
    check(all(sum(1 for key in n.jobs if key.startswith(f'{i:02d}/{w}/{s}/neutral/'))==5
              for i in BLOCKS for w in MODELS for s in TRIALS),'intervening exchanges')
    # Extract traces for the figure captions and non-inferential controls.
    y=read(base/'evidence/main.json')
    for k,template in [('free','pre/persona/free'),('post','post/persona/free')]:
        grp=y['cells'][template]
        check(grp['total']==384 and grp['correct']==2*grp['both']+grp['same'],'pair identity')
    s=read(base/'analysis/totals.json')
    pass
    for k1 in ('sonnet','mini'):
        portion=sum(r['stop']=='length' for k,r in q.out.items() if not k.startswith('00/') and k.split('/')[-2]==k1)
        put('quote.'+k1+'.stops',portion,'quotation reader length stops')

def paired_differences():
    # Additional descriptive contrasts calculated in this revision directly on matched projects.
    z={(r['experiment'],r['contrast'],r['model'],r['project']):r['difference_pp']/100 for r in blocks}
    for w in MODELS:
        projects=sorted({i for e,k,m,i in z if e=='quote'})
        diff=[z['quote','exterior',w,i]-z['quote','interior',w,i] for i in projects]
        effect('paired.'+w+'.components',diff,'new descriptive contrast of signed effects in archived quotation blocks')
    for e,k in [('pi','after minus before'),('quote','exterior')]:
        projects=sorted({i for t,label,m,i in z if t==e and label==k})
        diff=[z[e,k,'sonnet',i]-z[e,k,'mini',i] for i in projects]
        effect('paired.'+e+'.models',diff,'new descriptive contrast of signed effects across readers by project')

def prepare(base,older):
    rates.clear();mat.clear();blocks.clear();examples.clear()
    seen={}
    books={n:Calls(base/sub/'evidence/calls.jsonl',n,seen)for n,sub in [
      ('direct','.'),('native','native'),('fork','fork-check'),('quote','quote-check')]}
    d,n,f,q=[books[name] for name in ('direct','native','fork','quote')]
    accounting(base,books,seen);chronology(base,books);review_identity(base,n)
    timing(base,d,n);quotation(base,d,q);supporting(base,d,n);check_forks(base,f);prior(older)
    examples_used(d,n,q)
    extra_checks(base,d,n,q)
    paired_differences()
    if __package__:
        from . import quote_position
    else:
        import quote_position
    quote_position.emit(base,d,q,first_word,question,ci,put,mat,examples,csv_write,tab,row,escape)
    mat['analysis/examples.json']=jtext(examples)
    mat['analysis/project-effects.csv']=csv_write(blocks)
    mat['analysis/values.csv']=csv_write(list(rates.values()))
    mat['tex/values.tex']='% Generated from the sealed response archives. See verification/verify.py.\n'+'\n'.join(
         r'\expandafter\def\csname obs@'+k+r'\endcsname{'+x['tex']+'}' for k,x in rates.items())+'\n'

def verify_files(write):
    for name,text in mat.items():
        dst=ROOT/name
        if write:
            dst.parent.mkdir(parents=True,exist_ok=True)
            dst.write_text(text)
        check(dst.read_text()==text,'derived artifact differs '+name)
    for src in (ROOT/'tex').glob('*.tex'):
        for k in re.findall(r'\\obs\{([A-Za-z0-9._]+)\}',src.read_text()):
            check(k in rates,'undefined observation '+k)
        for macro,key in re.findall(r'\\(pairedCI|statci|ci)\{([A-Za-z0-9._]+)\}',src.read_text()):
            keys=[key+'.lo',key+'.hi']
            if macro!='ci':keys.append(key+'.pp' if macro=='statci' else key)
            check(all(k in rates for k in keys),'unresolved interval '+key)
    pass
    print(f"{len(rates)} linked values, {len(blocks)} project contrasts, {len(examples)} linked excerpts.")
    print(f"{rates['all.accepted']['raw']} deliveries, {rates['all.unique']['raw']} unique IDs. All calculations match.")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--write',action='store_true',help='Regenerate the derived revision files')
    p.add_argument('--replay',action='store_true',help='Additionally run the sealed prior offline reproduction in a temporary directory')
    p.add_argument('--evidence',type=Path,help='Explicit location of the unchanged prior evidence zip')
    opt=p.parse_args()
    if not __debug__:raise SystemExit('Use normal Python, without optimization flags.')
    if (ROOT/'SHA256SUMS.txt').is_file() and not opt.write:manifest(ROOT)
    local=ROOT/'evidence'/ARCHIVE
    path=opt.evidence or (local if local.exists() else ROOT.parent/'context-plus-one'/'distribution'/ARCHIVE)
    check(digest(path)==ARCHIVE_HASH,'wrong evidence archive')
    with tempfile.TemporaryDirectory(prefix='resemblance-r3-') as tmp:
        scratch=Path(tmp).resolve()
        safe_unpack(path,scratch)
        base=scratch/'resemblance';manifest(base)
        first,=(base/'previous').glob('*.zip')
        check(digest(first)==FIRST_HASH,'original study packet')
        safe_unpack(first,scratch)
        older=scratch/'persona-starter';manifest(older)
        prepare(base,older);verify_files(opt.write)
        if opt.replay:
            subprocess.run([sys.executable,'-B','reproduce.py'],cwd=base,check=True)
if __name__=='__main__':main()

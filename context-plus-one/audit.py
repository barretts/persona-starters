"""Read-only receipt and design cross-checks for the controlled experiment.

Only --save writes, and then only under analysis/. No network or credentials.
"""
# Historical archival source listing. Some configuration and fields are omitted. See the root README.
import argparse, collections, hashlib, json, re, statistics
from datetime import datetime
from pathlib import Path

import design as d
import measure
import run

C = collections.Counter
ROOT=Path(__file__).resolve().parent
ZERO='0'*64
RATES=None
MODELS={'sonnet':('global.anthropic.claude-sonnet-4-6','AEH-direct-v1'),
        'mini':('gpt-4o-mini','depot-chat-completions')}
# A screen for manual inspection. Nonliteral or indirect refusals may escape it.
REFUSAL=re.compile(r"(?i)(?:\bI(?:['’]m| am) (?:sorry|unable)|\bas an AI\b|"
                   r"(?:can't|cannot|unable to|can’t) (?:help (?:you )?with|comply|assist|provide (?:that|you with)|fulfi[l]l?))")
MARK=re.compile(r"""[.!?]+(?=["'”’)*_\]]*(?:\s|$))""")

def require(value, message):
    if not value: raise ValueError(message)

def sha(x):
    return hashlib.sha256(x).hexdigest()

def canonical(job):
    return json.dumps(job, sort_keys=True, ensure_ascii=False, separators=(',',':')).encode()

def body(job):
    payload=dict(generation_limit=None,temperature=job['temperature'],
                 messages=[dict(content=m['content'],role=m['role']) for m in job['messages']])
    if job['model']=='sonnet':
        raw=dict(system=job['system'],**payload,anthropic_version='bedrock-2023-05-31')
    else:
        payload['messages'].insert(0,dict(role='system',content=job['system']))
        raw=dict(model='gpt-4o-mini',**payload)
    return sha(json.dumps(raw,ensure_ascii=False,separators=(',',':')).encode())

def charge(job,out=None):
    raise RuntimeError("Private configuration omitted from the historical source")

def route(key):
    if '/load' in key:return 'depth'
    return 'pilot' if int(key.split('/')[0])<2 else 'main'

def task(key):
    s=key.split('/')
    if s[-1]=='write':return 'writer'
    if s[-1]=='summary':return 'summary'
    if 'read' in s:return 'reader'
    if 'formation' in s:return 'formation'
    if 'direct' in s:return 'direct'
    return s[1]

class Journal:
    """Check lifecycle, pricing and body digests independently of run.Ledger."""
    def __init__(self, path, group=route, initial=0, seen=None):
        self.jobs={}; self.answers={}; self.groups={}; self.records={}
        self.ids={} if seen is None else dict(seen)
        self.duplicates=[]; self.request_ids={}; self.duplicate_request_ids=[]
        self.totals=C(); self.failures=[]; self.high=initial
        pending={}; self.time={}; self.money=initial
        with path.open('rb') as f:
            for raw in f:
                require(raw.endswith(b'\n'),'Incomplete journal line')
                o=json.loads(raw)
                k=o['key']; p=group(k); self.groups[k]=p
                t=datetime.fromisoformat(o['utc'])
                self.time.setdefault(p,[o['utc'],None])[1]=o['utc']
                if 'job' in o:
                    j=o['job']
                    require(k not in self.answers and k not in pending,'Duplicate attempt '+k)
                    require(o['sha256']==sha(canonical(j)) and self.jobs.setdefault(k,j)==j,'Drift '+k)
                    pending[k]=(t,charge(j))
                    self.money+=charge(j); self.totals[p]+=charge(j)
                    self.high=max(self.high,self.money)
                    pass
                    continue
                when,reserve=pending.pop(k)
                require(t>=when,'Receipt clock '+k)
                a=o['out'];j=self.jobs[k];m=j['model']
                if 'reply' not in a:
                    self.failures.append(dict(panel=p,key=k,error=a.get('error'),reserve=None))
                    continue
                require((a['request_model'],a['transport'])==MODELS[m] and
                        a['returned_model'] in run.VALID[m] and a['http']==200 and
                        a['wire_matches'] is True and a['body_hash']==body(j),'Body or model '+k)
                require(a['reply'].strip() and a['stop'] in ('end_turn','stop','length',)
                        and a['input_tokens']>0 and 0<a['output_tokens']<=j['generation_limit'],'Output '+k)
                rid=a['response_id_hash']
                require(re.fullmatch('[0-9a-f]{64}',rid),'Bad ID '+k)
                if self.ids.setdefault(rid,k)!=k:self.duplicates.append((self.ids[rid],k))
                req=a.get('request_id_hash')
                if req and self.request_ids.setdefault(req,k)!=k:self.duplicate_request_ids.append((self.request_ids[req],k))
                self.answers[k]=a; self.records[k]=o['utc']
                bill=charge(j,a)
                pass
                self.money+=bill-reserve; self.totals[p]+=bill-reserve
        require(not pending,'Unfinished dispatches')
        require(self.jobs.keys()==self.answers.keys(),'Missing accepted answers')

    def summary(self, panel, label=task):
        keys=[k for k,v in self.groups.items() if v==panel]
        roles=C();models=C();errors=[e for e in self.failures if e['panel']==panel]
        words=collections.defaultdict(list)
        tokens=None;stops=C();missing=C();review=[];no_mark=[]
        hist=collections.defaultdict(set)
        for k in keys:
            a=self.answers[k]; j=self.jobs[k]; m=j['model']; stage=label(k)
            roles[stage]+=1; models[a['returned_model']]+=1
            hist[a['body_hash']].add(k)
            if a.get('request_id_hash') is None:missing[m]+=1
            for field in ('input_tokens','output_tokens','cached_read','cached_write'):
                pass
            if a['stop'] in ('length',):stops[m+'/'+stage]+=1
            r=a['reply']
            if REFUSAL.search(r):review.append(k)
            if not MARK.search(r.strip()):no_mark.append(k)
            if stage=='writer':words[m+'/'+('95' if '/95/' in k else 'free')].append(len(r.split()))
        def length(x):
            return dict(n=len(x),min=min(x),median=statistics.median(x),max=max(x),over95=sum(n>95 for n in x))
        return dict(panel=panel,accepted=len(keys),attempts=len(keys)+len(errors),window=self.time[panel],
                    returned=models,types=roles,tokens=None,length_stops=stops,
                    words={k:length(v) for k,v in words.items()},failed=errors,
                    reserved_failed_units=None,
                    nominal_incl_reserves=None,
                    duplicate_responses=[list(x) for x in self.duplicates if x[1] in self.groups and self.groups[x[1]]==panel],
                    duplicate_request_hashes=[list(x) for x in self.duplicate_request_ids if self.groups[x[1]]==panel],
                    missing_request_hashes=missing,distinct_bodies=len(hist),checked_body_hashes=len(keys),
                    review=sorted(review),no_terminal=sorted(no_mark))

def verify(panel, journal):
    j=journal
    expected=set()
    # Rebuild all branches from earlier accepted outputs, including the reused formation.
    def check(k,job):
        require(j.jobs[k]==job,'Replayed job '+k)
        require(job['system']==d.SYSTEM and job['messages'][-1]['role']=='user','Message role '+k)
        if route(k)==panel:
            require(k not in expected,'Reused live key '+k)
            expected.add(k)
        return j.answers[k]['reply']
    for i in d.PANELS[panel]:d.trial(i,check,depth=panel=='depth')
    require(expected=={k for k in j.answers if route(k)==panel},'Unexpected keys in '+panel)
    # Independently check held-out prompt routing and close, apart from construction above.
    for k in expected:
        p=k.split('/'); kind=task(k); job=j.jobs[k]; msgs=job['messages']; i=int(p[0])
        require(job['generation_limit']=={'summary':None,'writer':None}.get(kind,None) and job['temperature']==.35,'Limit '+k)
        if kind in ('direct','writer'):
            require(msgs[-3:-1]==d.CLOSE,'Closure '+k)
            if p[3]=='post':
                require(len(msgs)==5 and msgs[0]['content']=='Earlier conversation record\n\n'+
                        j.answers['/'.join(p[:3])+'/summary']['reply'],'Record '+k)
            else:
                require(msgs[:12]==d.seed(i,int(p[2])),'Demonstrations '+k)
            if kind=='writer':
                require(all(cue not in m['content'] for cue in d.probes(i) for m in msgs),'Probe leak '+k)
        if kind=='reader':
            root=k.split('/read/')[0]
            if root.endswith('/record'):note=j.answers[root.removesuffix('/record')+'/summary']['reply']
            else:
                note=j.answers[root.removesuffix('/cut')+('/free' if root.endswith('/cut') else '')+'/write']['reply']
                if root.endswith('/cut'):
                    note=d.clipped(note)
                    require(note and len(note.split())==95,'Invalid clip '+k)
            require(msgs==[d.user(note+'\n\n'+d.probes(i)[int(p[-1])])],'Forwarding '+k)
    scope={k:v for k,v in j.answers.items() if panel=='depth' or '/load' not in k}
    computed=measure.report(panel,scope)
    require(computed==json.loads((run.DATA/(panel+'.json')).read_text()),'Analysis '+panel)
    # A second reconstruction of balanced scores from pair counts.
    for cell,s in computed['cells'].items():
        n=192*len(d.PANELS[panel])//24 if cell.endswith('/direct') else 384*len(d.PANELS[panel])//24
        require(s['total']==n==2*(s['both']+s['same']+s['reversed']) and
                s['correct']==2*s['both']+s['same'],'Pair accounting '+cell)
    out=j.summary(panel)
    out['calibration']=computed['calibration_pass']
    out['diagnostics']=computed['diagnostics']
    out['length_stop_missing_mark']=sorted(set(computed['length_stops']) & set(out['no_terminal']))
    return out

def save(path,obj,write):
    s=json.dumps(obj,sort_keys=True,ensure_ascii=False,indent=2)+'\n'
    if path.exists():require(path.read_text()==s,'Stored file differs '+path.name)
    elif write:
        with path.open('x') as f:f.write(s)
    return s

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('panels',nargs='+',choices=d.PANELS)
    ap.add_argument('--save',action='store_true')
    args=ap.parse_args()
    require(run.encode(json.loads((run.DATA/'frozen.json').read_text())['plan'])==run.encode(run.manifest()),'Frozen files changed')
    j=Journal(run.DATA/'calls.jsonl')
    pass
    for p in args.panels:
        out=verify(p,j)
        save(ROOT/'analysis'/(p+'-audit.json'),out,args.save)
        pass
    pass

if __name__=='__main__':main()

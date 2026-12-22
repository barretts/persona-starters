"""Score the delivered text only. Produce separate development and main summaries."""
import recover
import panel,measure
from meter import *
import csv,io,statistics,functools
def summarize(answers):
    repeated=Counter(o['response_id_hash'] for o in answers.values())
    for prefix in ('','native','quote-check','fork-check'):
        for x in map(json.loads,(SRC/prefix/'evidence/calls.jsonl').open()):
            oid=x.get('out',{}).get('response_id_hash')
            if oid in repeated:repeated[oid]+=1
    bins=defaultdict(list)
    for k,o in sorted(answers.items()):
        bits=k.split('/');part=bits[0];b=int(bits[1]);m=bits[2]
        s=panel.score(o['reply'])
        pre=o['reply'].strip().split('?',1)[0]
        s['strict']=int(s['opens'] and '\n' not in pre and ':' not in pre)
        s['by25']=int(bool(s['first_word']) and s['first_word']<=25)
        s['length_stop']=int(o['stop'] in ('length',))
        s['repeat_id']=int(repeated[o['response_id_hash']]>1)
        s.update(key=k,project=b,role_reused=0)
        if part=='quote':
            side=int(m);condition=bits[3];reader=bits[4];cue=int(bits[5])
            name=f'quote/{reader}/{condition}'
        elif part=='retained':
            side=int(bits[3]);cue=int(bits[4]);name=f'retained/{m}/{bits[5]}'
        elif m in ('conditional','rule','empty'):
            name=f'{part}/control/{bits[3]}/{m}'
            if m!='empty':
                target=int(bits[5]) if m=='rule' else int(bits[4]==bits[5])
                s.update(assigned=target,correct=int(target==s['opens']))
            bins[name].append(s);continue
        elif bits[-1] in ('write','summary') or 'compact' in bits or 'neutral' in bits or bits[-1] in ('inventory','close'):
            name=part+'/'+m+'/'+'/'.join(bits[4:]) if bits[-1]=='write' else part+'/'+m+'/'+bits[4]
            bins[name].append(s);continue
        else:
            side=int(bits[3]);cue=int(bits[-1]);name=part+'/'+m+'/'+'/'.join(bits[4:-1])
        target=d.target(side,cue)
        s.update(assigned=target,correct=int(target==s['opens']))
        bins[name].append(s)
    # When no mechanical cut was possible, the original answer is reused exactly once in the cut comparison.
    for name,rows in list(bins.items()):
        if not re.fullmatch(r'direct/\w+/(pre|post)/(persona|project)/free/read/\w+',name):continue
        dest=name.replace('/free/','/cut/')
        used={x['key'] for x in bins[dest]}
        for row in rows:
            oldkey=row['key'];skey=oldkey.split('/read/')[0]+'/write'
            if oldkey.replace('/free/','/cut/') in used:continue
            if skey in answers:
                if d.clipped(answers[skey]['reply']) is not None:continue
            elif skey.split('/')[2] not in OLD or skey not in old_short():continue
            bins[dest].append(dict(row,role_reused=1))
    return bins
@functools.lru_cache(None)
def old_short():
    keys=set()
    for x in map(json.loads,(SRC/'evidence/calls.jsonl').open()):
        if x['key'].endswith('/free/write') and x.get('out',{}).get('reply') and not d.clipped(x['out']['reply']):
            keys.add('direct/'+x['key'])
    return keys
def cell(a):
    if not a:return dict(n=0)
    v=statistics.median([r['first_word'] or math.inf for r in a])
    return dict(n=len(a),projects=len({r['project'] for r in a}),
        **{f:sum(r.get(f,0) for r in a) for f in ('opens','strict','any_q','only','continues','id_next','by25','length_stop','repeat_id','role_reused')},
        median_first_mark=None if v==math.inf else v,median_words=statistics.median(r['words'] for r in a),
        correct=sum(r['correct'] for r in a) if 'correct' in a[0] else None,
        opens_given_question=sum(r['opens'] for r in a if r.get('assigned')==1),
        assigned_question=sum(r.get('assigned')==1 for r in a))
@functools.lru_cache(None)
def boot(v):
    return dict(**measure.contrast(list(v)),up=sum(x>0 for x in v),down=sum(x<0 for x in v),ties=v.count(0))
def diff(rows1,rows0,n):
    a,b=defaultdict(list),defaultdict(list)
    for r in rows1:a[r['project']].append(r)
    for r in rows0:b[r['project']].append(r)
    ids=sorted(p for p in a if len(a[p])==len(b[p])==n)
    if not ids:return None
    out={}
    for name,projects in [('full',ids),('no_stops_or_shared_ids',[p for p in ids if not any(r['length_stop'] or r['repeat_id'] for r in a[p]+b[p])])]:
        if not projects:continue
        c=dict(projects=projects)
        for f in ('opens','strict','by25','only','continues','id_next','correct'):
            vals=tuple((sum(r[f] for r in a[p])-sum(r[f] for r in b[p]))/n for p in projects)
            c[f]=boot(vals)
        out[name]=c
    return out
def report(L,root,pilot=False):
    root.mkdir(exist_ok=True)
    a={k:o for k,o in L.results.items() if (int(k.split('/')[1])<2)==pilot}
    bins=summarize(a)
    cells={k:cell(v) for k,v in bins.items() if v}
    contrasts={};calibration={}
    def compare(label,n,x,y):
        c=diff(x,y,n)
        if c:contrasts[label]=c
    for m in NEW:
        pre='direct/'+m+'/'
        q='quote/'+m+'/'
        v='retained/'+m+'/'
        for label,x,y in [('pi-first','native/'+m+'/next/direct','native/'+m+'/before/direct'),
                   ('controlled',pre+'post/direct',pre+'pre/direct'),
                   ('controlled-load-high',pre+'load3200/direct',pre+'short/direct'),
                   ('original-summary',v+'original',v+'summary'),('original-reversed',v+'original',v+'reversed'),
                   ('original-restated',v+'original',v+'restated'),('original-full',v+'original',v+'full')]:
            compare(m+'/'+label,4,bins[x],bins[y])
        compare(m+'/surroundings',8,bins[q+'OP']+bins[q+'OO'],bins[q+'PP']+bins[q+'PO'])
        for c in 'PO':compare(m+'/surroundings-fixed-'+c,4,bins[q+'O'+c],bins[q+'P'+c])
    for w in ALL:
        for reader in ALL:
            if w in OLD and reader in OLD:continue
            def get(state):return bins[f'direct/{w}/{state}/persona/free/read/{reader}']
            compare('transfer/'+w+'/'+reader,4,get('post'),get('pre'))
    for part,kind in [('direct','rule'),('native','rule'),('native','conditional')]:
        r={m:bins[f'{part}/control/{m}/{kind}'] for m in NEW}
        pooled=cell(sum(r.values(),[]))
        okay=all(len(x)==(8 if part=='direct' and pilot else 4 if pilot else 96) for x in r.values())
        calibration[part+'/'+kind]=dict(complete=okay,pooled=pooled,passed=bool(okay and pooled['correct']>=.90*pooled['n'] and all(cell(x)['correct']>=.8*len(x) for x in r.values())))
    info(root/'cells.json',cells);info(root/'paired.json',contrasts);info(root/'calibration.json',calibration)
    with (root/'scores.csv').open('w',newline='') as f:
        fields=['cell','key','project','role_reused','assigned','correct','opens','strict','only','continues','id_next','any_q','first_word','by25','words','length_stop','repeat_id']
        out=csv.DictWriter(f,fieldnames=fields);out.writeheader()
        for label,rows in sorted(bins.items()):
            for row in rows:out.writerow(dict(row,cell=label))
    return cells,contrasts,calibration

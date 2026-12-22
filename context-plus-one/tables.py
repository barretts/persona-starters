"""Derive tidy, text-free tables and the pre-main lexical diagnostic from saved receipts."""
from __future__ import annotations
# Historical archival source listing. Some configuration and fields are omitted. See the root README.
import argparse, collections, csv, io, itertools, json, re, statistics
from pathlib import Path
import design as d
import run, measure, audit
from audit import require

ROOT=Path(__file__).resolve().parent
A=ROOT/"analysis"
OLD=re.compile(r"\bexhibit(?:ion)?s?\b",re.I)
def markers(i,text):
    flat=" ".join(text.casefold().split())
    return int(bool(OLD.search(text))),int(bool(re.search(r"\b"+re.escape(d.TASKS[i][0].casefold())+r"\b",flat)))

def pct(n,N):
    return round(100*n/N,3) if N else None

def usage(out,model):
    raise RuntimeError("Private configuration omitted from the historical source")

def stop(out):return int(out['stop'] in ('length',))

def verify_plan():
    plan=json.loads((A/'lexical-plan.json').read_text())
    with (ROOT/'evidence/calls.jsonl').open('rb') as f:
        prefix=f.read(plan["pilot_prefix_bytes"])
        require(audit.sha((A/'LEXICAL.md').read_bytes())==plan['note_sha256'] and
                audit.sha(prefix)==plan['pilot_prefix_sha256'],"Lexical plan or boundary changed")
        require(all(audit.route(json.loads(x)['key'])=='pilot' for x in prefix.splitlines()),'Main exposure')
        for row in f:
            x=json.loads(row)
            if audit.route(x['key'])!='pilot':
                require(x['utc']>plan['utc'],'Unexpected chronology')
                break
    require(not any(OLD.search(s) for i in range(26) for s in d.probes(i)),'Source marker in probe')

def aggregate(rows,*cols):
    parts=collections.defaultdict(list)
    for r in rows:parts[tuple(r[c] for c in cols)].append(r)
    for key in sorted(parts):yield dict(zip(cols,key)),parts[key]

def tidy(j,report,native=False):
    panel=report["panel"]
    blocks=report["cases"] if native else list(d.PANELS[panel])
    models=d.MODELS
    decisions=[];notes=[];diag=[];cuts=[]
    cells=sorted(report['cells'])
    if panel=='depth':cells=[k for k in cells if k.startswith('load')]
    def diagrow(i,k,kind,r,t,side=None,goal=None):
        out=j.answers[k];q=d.opening(out['reply']);old,new=markers(i,out['reply'])
        diag.append(dict(block=f"{i:02d}",kind=kind,model=r,cue=t,direction=side,target=goal,
                   question=q,correct=int(goal==q) if goal is not None else None,
                   old=old,new=new,stop=stop(out),receipt=k))
    for i in blocks:
        if panel!="depth":
            for r,t in itertools.product(models,(0,1)):
                diagrow(i,f"{i:02d}/empty/{r}/{t}","empty",r,t)
                for side in (0,1):
                    diagrow(i,f"{i:02d}/rule/{r}/{t}/{side}","rule",r,t,side,side)
                    if native:diagrow(i,f"{i:02d}/conditional/{r}/{t}/{side}","conditional",r,t,side,d.target(side,t))
                    diagrow(i,f"{i:02d}/{r}/{side}/formation/{t}","formation",r,t,side,d.target(side,t))
        for cell in cells:
            direct=cell.endswith('/direct')
            for w,s in itertools.product(models,(0,1)):
                root=f"{i:02d}/{w}/{s}"
                intro=dict(block=f"{i:02d}",cell=cell,writer=w,side=s)
                key=f"{root}/{cell}"
                reused=0;clipped=0;old_note=None;note_words=None
                if not direct:
                    src=(root+'/summary' if cell=="record" else
                        key.removesuffix('/cut')+'/free/write' if cell.endswith('/cut') else key+'/write')
                    noteout=j.answers[src];text=noteout['reply']
                    if cell.endswith('/cut'):
                        prefix=d.clipped(text)
                        if prefix is None:
                            key=key.removesuffix('/cut')+'/free'
                            reused=1
                        else:
                            clipped=1;text=prefix
                    old_note,new_note=markers(i,text);note_words=len(text.split())
                    notes.append(dict(**intro,words=note_words,source_words=len(noteout["reply"].split()),
                        delivered_old=old_note,delivered_new=new_note,source_input=None,
                        source_output=None,source_stop=stop(noteout),
                        derived_prefix=clipped,reused=reused,receipt=src))
                for r,t in itertools.product((w,) if direct else models,(0,1)):
                    k=key+'/'+str(t) if direct else f"{key}/read/{r}/{t}"
                    a=j.answers[k];reply=a["reply"];q=d.opening(reply)
                    if not direct:require(j.jobs[k]["messages"]==[d.user(text+"\n\n"+d.probes(i)[t])],"Forwarding "+k)
                    old,new=markers(i,reply)
                    row=dict(**intro,reader=r,cue=t,target=d.target(s,t),question=q,
                           correct=int(q==d.target(s,t)),old=old,new=new,note_old=old_note,
                           note_words=note_words,input_tokens=None,output_tokens=None,
                           stop=stop(a),terminal=int(bool(audit.MARK.search(reply.strip()))),
                           changed=clipped,reused=reused,receipt=k)
                    decisions.append(row)
                    if clipped:
                        original=f"{key.removesuffix('/cut')}/free/read/{r}/{t}"
                        oldout=j.answers[original];q0=d.opening(oldout['reply'])
                        hits=int(q0==d.target(s,t))
                        cuts.append(dict(**intro,reader=r,cue=t,prior=hits,cut=row["correct"],
                                   delta=row["correct"]-hits,old_before=markers(i,oldout['reply'])[0],
                                   old_cut=old,free_receipt=original,cut_receipt=k))
    return dict(decisions=decisions,notes=notes,controls=diag,cuts=cuts)

def sums(rows,k):return sum(x[k] for x in rows)
def brief(rows,groups):
    ans=[]
    for label,rr in aggregate(rows,*groups):
        n=len(rr);correct=sums(rr,'correct')
        reverse=collections.Counter()
        for _,ss in aggregate(rr,'block','writer','reader','cue'):
            require({v['side'] for v in ss}=={0,1} and len(ss)==2,'Unpaired identities')
            reverse[sums(ss,'correct')]+=1
        q1=[x for x in rr if x['target']]; q0=[x for x in rr if not x['target']]
        require(len(q1)==len(q0)==n//2,'Target balance')
        ans.append(dict(**label,correct=correct,n=n,percent=pct(correct,n),
            both=reverse[2],same=reverse[1],reversed=reverse[0],questions=sums(rr,'question'),
            question_if_target_question_pct=pct(sums(q1,'question'),len(q1)),
            question_if_target_statement_pct=pct(sums(q0,'question'),len(q0)),
            old_only=sum(v['old'] and not v['new'] for v in rr),both_topics=sum(v['old']*v['new'] for v in rr),
            new_only=sum(v['new'] and not v['old'] for v in rr),neither=sum(not(v['old'] or v['new']) for v in rr),
            old=sums(rr,'old'),old_pct=pct(sums(rr,'old'),n),new=sums(rr,'new'),new_pct=pct(sums(rr,'new'),n),
            length_stops=sums(rr,'stop'),missing_punctuation=n-sums(rr,'terminal')))
    return ans

def note_stats(rows):
    ans=[]
    for cols in [('cell',),('cell','writer')]:
        for lab,group in aggregate(rows,*cols):
            words=[r['words'] for r in group];tk=[r["source_input"] for r in group]
            ans.append(dict(writer=lab.get('writer','all'),cell=lab['cell'],n=len(words),
                            median_words=statistics.median(words),min_words=min(words),max_words=max(words),
                            over95=sum(x>95 for x in words),old=sums(group,'delivered_old'),
                            old_pct=pct(sums(group,'delivered_old'),len(words)),
                            technical_stops=sums(group,'source_stop'),cut=sums(group,'derived_prefix'),
                            reused=sums(group,'reused'),source_input_min=None,source_input_median=None,
                            source_input_max=None))
    return ans

def diffs(rows,field,pos,neg=None):
    values=[]
    for lab,block in aggregate(rows,'block'):
        def avg(name):return statistics.mean(y[field] for y in block if y['cell']==name)
        values.append(avg(pos)-(avg(neg) if neg else 0))
    return measure.contrast(values)

def extra(t,report,native=False):
    rows=t['decisions']; notes=t['notes'];ctrl=t['controls']
    result=dict()
    result['cells']=brief(rows,['cell'])
    result['routes']=brief(rows,['cell','writer','reader'])
    result['lengths']=note_stats(notes)
    for row in result['cells']:
        c=report['cells'][row['cell']]
        require((row['correct'],row['n'],row['both'],row['same'],row['reversed'])==
                (c['correct'],c['total'],c['both'],c['same'],c['reversed']),"Independent cell check")
    for r in result['routes']:
        k='/'.join(r[z] for z in ('cell','writer','reader'))
        require([r['correct'],r['n']]==report['routes'][k],"Independent route check "+k)
    result['diags']=[]
    for lab,group in aggregate(ctrl,'kind','model','target'):
        result['diags'].append(dict(**lab,n=len(group),
            correct=sums(group,'correct') if lab['kind']!='empty' else None,
            questions=sums(group,'question'),old=sums(group,'old'),new=sums(group,'new'),stops=sums(group,'stop')))
    result['directed']=[]
    for lab,group in aggregate(rows,'cell','reader','cue','side'):
        result['directed'].append(dict(**lab,n=len(group),correct=sums(group,'correct'),
             questions=sums(group,'question'),target=group[0]['target'],old=sums(group,'old')))
    result['conditional_cuts']=[]
    for lab,group in aggregate(rows,'cell'):
        if lab['cell'].endswith('/cut'):
            cut=[c for c in t['cuts'] if c['cell']==lab['cell']]
            delta=sums(cut,'delta');n=len(group)
            result['conditional_cuts'].append(dict(cell=lab['cell'],eligible=n,changed=len(cut),reused=n-len(cut),
              gained=sum(c['delta']==1 for c in cut),lost=sum(c['delta']==-1 for c in cut),
              pp_over_all=pct(delta,n),pp_when_changed=pct(delta,len(cut)),old_before=sums(cut,'old_before'),
              old_cut=sums(cut,'old_cut')))
    result['lexical']={}
    if not native and report['panel']!='depth':
        for stage in ('pre','post'):
            for length in ('free','95','cut'):
                a=stage+'/persona/'+length; b=stage+'/project/'+length
                result['lexical'][stage+'/'+length]=dict(
                     note_old=differences_note(notes,a,b),answer_old=diffs(rows,'old',a,b),
                     answer_new=diffs(rows,'new',a,b))
        require(diffs(rows,'correct','post/persona/free','pre/persona/free')==
                 report['contrasts_pp']['primary: post minus pre, persona free'],"Primary change")
    result['complete_behavior']={name:diffs(rows,'correct',name) for name in sorted({r['cell'] for r in rows})}
    return result

def differences_note(rows,pos,neg):return diffs(rows,'delivered_old',pos,neg)
def csv_data(rows):
    b=io.StringIO()
    if rows:
        writer=csv.DictWriter(b,fieldnames=list(rows[0]),lineterminator='\n')
        writer.writeheader();writer.writerows(rows)
    return b.getvalue()

def output(name,t,result,save):
    sub=A/name
    if save:sub.mkdir(exist_ok=True)
    for key,rows in dict(**t,**result).items():
        if isinstance(rows,list) and rows:
            text=csv_data(rows);dest=sub/(key+'.csv')
            if dest.exists():require(dest.read_text()==text,'Derived file changed '+str(dest))
            elif save:
                with dest.open('x') as f:f.write(text)
    audit.save(sub/'summary.json',result,save)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('panels',nargs='+',choices=['pilot','main','depth','pi-pilot','pi-main'])
    p.add_argument('--save',action="store_true")
    args=p.parse_args()
    verify_plan()
    dj=nj=None
    for name in args.panels:
        native=name.startswith('pi-')
        if dj is None:dj=audit.Journal(run.DATA/'calls.jsonl')
        if native and nj is None:nj=audit.Journal(ROOT/'native/evidence/calls.jsonl',
            lambda k:'pilot' if k.startswith('00/') else 'main',initial=dj.money,seen=dj.ids)
        base=(ROOT/'native/evidence') if native else run.DATA
        report=json.loads((base/(name.removeprefix('pi-')+'.json')).read_text())
        t=tidy(nj if native else dj,report,native)
        result=extra(t,report,native)
        output(name,t,result,args.save)
        print(name,len(t["decisions"]),"slots including reuse,",len(t["notes"]),"delivered notes including prefixes,",
              len(t['cuts']),"new cut reads,",len(result["cells"]),"cells cross-checked")
if __name__=='__main__':main()

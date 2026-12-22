"""Post-main response form diagnostics using existing replies. No new requests."""
import csv,json,statistics,collections,argparse,hashlib,re
from pathlib import Path
from datetime import datetime
import audit,design as d,measure,tables
from tables import aggregate,markers,pct
from crosscheck import csv_rows,deliver
from audit import require
ROOT=Path(__file__).resolve().parent
A=ROOT/'analysis'
def verify_plan(native):
    info=json.loads((A/'form-plan.json').read_text())
    for path,h in info['files'].items():
        require(hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==h,'Form plan source '+path)
    prior=json.loads((A/'main-audit.json').read_text())
    require(prior['window'][1]<info['utc'],'Form diagnostic followed main analysis')
    if native:
        with (ROOT/'native/evidence/calls.jsonl').open() as src:
            require(info['utc']<json.loads(next(src))['utc'],'Check predates first native call')

def accepted(path,through_main=False):
    a={}
    with path.open() as f:
        for line in f:
            if not line.endswith('\n'):break
            row=json.loads(line);key=row['key']
            if through_main and '/load' in key:break
            if 'out' in row and 'reply' in row['out']:
                require(key not in a,'Duplicate key '+key)
                a[key]=row['out']
    return a

def derive(panel,replies):
    out=[]
    def add(k,cell,i,w,r,side,cue,target):
        a=replies[k];text=a['reply'].strip();opening=d.opening(text)
        words=text.split();marks=list(audit.MARK.finditer(text))
        require(opening in (0,1),'Empty reply')
        out.append(dict(cell=cell,block=i,writer=w,reader=r,side=side,cue=cue,target=target,
          question=opening,any_question=int("?" in text),words=len(words),
          first_q=next((i for i,token in enumerate(words,1) if "?" in token),None),
          two_marks=int(len(marks)==2 and text.count('?')==1),
          old25=markers(i,' '.join(words[:25]))[0],old=markers(i,text)[0],
          stop=int(a['stop'] in ('length',)),key=k))
    if panel=='fork':
        for key in replies:
            i,w,s,stage,t=key.split('/');i=int(i)
            if i<2 or stage.startswith('noun'):continue
            add(key,stage,i,w,w,int(s),int(t),d.target(int(s),int(t)))
        return out
    folder=A/panel
    for row in csv_rows(folder/'decisions.csv'):
        add(row['receipt'],row['cell'],int(row['block']),row['writer'],row['reader'],
            int(row['side']),int(row['cue']),int(row['target']))
    if panel!='depth':
        for row in csv_rows(folder/'controls.csv'):
            kind=row['kind'];w=row['model']
            add(row['receipt'],kind,int(row['block']),w,w,
                int(row['direction']) if row['direction'] else -1,int(row['cue']),
                int(row['target']) if row['target'] else -1)
    return out

def form(rows):
    out=[]
    for label,group in aggregate(rows,'cell','writer','reader'):
        n=len(group);q=sum(z['question'] for z in group)
        y=[z for z in group if z['target']==1];no=[z for z in group if z['target']==0]
        q1=sum(z['question'] for z in y);q0=sum(z['question'] for z in no)
        if y or no:
            require(len(no)==len(y)==n//2 and q1+q0==q,"Unbalanced form cells")
            hits=sum(z['target']==z['question'] for z in group)
            require(hits==len(no)+q1-q0,"Decomposition identity")
        else:hits=None
        out.append(dict(**label,n=n,correct=hits,questions=q,question_pct=pct(q,n),
           q_if_question=q1 if y else None,q_if_statement=q0 if no else None,n_per_target=len(y) if y else None,
           median_words=statistics.median(z['words'] for z in group),two_marks=sum(z['two_marks'] for z in group),
           any_question=sum(z['any_question'] for z in group),old_in_first25=sum(z['old25'] for z in group),
           old=sum(z['old'] for z in group),technical_stops=sum(z['stop'] for z in group)))
    return out

def changes(rows,transitions):
    out=[]
    groups=collections.defaultdict(dict)
    for z in rows:
        slot=z['block'],z['side'],z['cue']
        cell=z['cell'],z['writer'],z['reader']
        require(slot not in groups[cell],"Repeated slot")
        groups[cell][slot]=z
    for a,b in transitions:
        for w in d.MODELS:
            for r in d.MODELS:
                left=groups[a,w,r];right=groups[b,w,r]
                if not left and not right:continue
                require(left.keys()==right.keys(),'Unpaired positions')
                delta=collections.defaultdict(list)
                for k,t in left.items():delta[k[0]].append(right[k]['question']-t['question'])
                contrast=measure.contrast([statistics.mean(delta[i]) for i in sorted(delta)])
                num0=sum(v['question'] for v in left.values());num1=sum(v['question'] for v in right.values())
                losses=sum(v==-1 for values in delta.values() for v in values)
                gains=sum(v==1 for values in delta.values() for v in values)
                require(gains-losses==num1-num0,"Change differs")
                bounds=contrast.get("pair_resampling_95",[None,None])
                out.append(dict(before=a,after=b,writer=w,reader=r,blocks=contrast['pairs'],
                      n=len(left),q_before=num0,q_after=num1,lost=losses,gained=gains,
                      pp=contrast['points'],lo=bounds[0],hi=bounds[1]))
    return out
def early_marks(rows,links):
    # Further exploratory sensitivity to the definition of "early". A question mark
    # never observed in the received text ranks after every observed question mark.
    out=[]
    for a,b in links:
        for writer in d.MODELS:
            if b not in ('post/direct','next/direct'):continue
            pair=[{(r['block'],r['side'],r['cue']):r for r in rows if r['cell']==k and r['writer']==writer}
                  for k in (a,b)]
            require(pair[0].keys()==pair[1].keys(),"Missing matched early-mark comparison")
            if not pair[0]:continue
            stopped=[k for k,r in pair[0].items() if r['question'] and not pair[1][k]['question']]
            for stage,vals in zip((a,b),pair):
                pos=[r['first_q'] if r['first_q'] else float("inf") for r in vals.values()]
                require(all(int(r['first_q'] is not None)==r['any_question'] for r in vals.values()),"Question marker")
                out.append(dict(cell=stage,writer=writer,n=len(pos),opening=sum(r['question'] for r in vals.values()),
                    first10=sum(p<=10 for p in pos),first25=sum(p<=25 for p in pos),first50=sum(p<=50 for p in pos),
                    first95=sum(p<=95 for p in pos),anywhere=sum(p<float('inf') for p in pos),
                    median_first_mark=statistics.median(pos),lost_opening=len(stopped),
                    still_anywhere_after_loss=sum(pair[1][k]['any_question'] for k in stopped)))
    return out

def stage(panel,save):
    native=panel.startswith('pi-')
    verify_plan(native)
    root=ROOT/'native' if native else ROOT/'fork-check' if panel=='fork' else ROOT
    a=accepted(root/'evidence/calls.jsonl',panel=='main')
    data=derive(panel,a)
    if native:
        phases=[('before','next'),('next','later'),('later','second')]
        arms=['direct','active','replay','observer']
    elif panel in ('depth','main'):
        phases=[('short','pre'),('pre','post')] if panel=='main' else [('pre','load640'),('pre','load3200')]
        if panel=='depth':data+=[z for z in derive('main',a) if z['block'] in d.PANELS['depth'] and
                    z['cell'] in ('short/direct','short/persona/free','short/observer/free',
                       'pre/direct','pre/persona/free','pre/observer/free')]
        arms=['direct','persona/free','observer/free']+(['project/free'] if panel=='main' else [])
        links=[(s+'/'+arm,t+'/'+arm) for s,t in phases for arm in arms if not(s=='short' and arm=='project/free')]
    else:
        links=[('local','mixed'),('local','fresh'),('fresh','formed'),('formed','inventory'),
               ('formed','closed'),('formed','both'),('inventory','both'),('closed','both')]
    if native:links=[(s+'/'+arm,t+'/'+arm) for s,t in phases for arm in arms]
    out=form(data);diff=changes(data,links)
    p=A/panel
    if save:p.mkdir(exist_ok=True)
    deliver(p/'form.csv',out,save);deliver(p/'form-changes.csv',diff,save)
    timing=early_marks(data,links)
    if timing:deliver(p/'first-mark.csv',timing,save)
    print(panel,len(out),'form cells and',len(diff),'transition contrasts')
    for row in diff:
        if row['before'] in ('pre/direct','before/direct') and row['writer']=='sonnet':print(row)
def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("panels",nargs="+",choices=['main','depth','pi-pilot','pi-main','fork'])
    cli.add_argument('--save',action='store_true')
    args=cli.parse_args()
    for p in args.panels:stage(p,args.save)
if __name__=='__main__':main()

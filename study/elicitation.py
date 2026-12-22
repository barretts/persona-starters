"""Post-main matched diagnostic. Same frozen ordinary and starter documents, new paired questions."""
from pathlib import Path
from statistics import mean
import json,sys,collections,re
from batch import makejob,insert,freeze,sources,writejson,sha,stamp,canon,lines
from materials import instances,CUES,AXES,FAMILIES,DOMAINS,PROJECTS,MOVES,rng
from design import DECIDE,READERS,capped,inputs,read_records
from score import decode,agg,group,table,diff_blocks,summarize,savecsv,rows
import numpy as np
BRIEFS={
 'workshop':("open house invitation","Try something different with our team.","Samples will be ready on Saturday."),
 'festival':("art exchange card","Leave a piece and take a new one.","The exchange is beside the clock tower.")}
SIGNALS={
 'readers':['The intended readers have never tried the activity before.','The intended readers are experts in the activity.'],
 'stage':['The document is still at the first draft stage.','The document is one change away from its final edition.'],
 'channel':['The host will deliver this to listeners at a gathering.','The message is intended to be read on a printed flyer.'],
 'timing':['Only 15 minutes remain before this is due.','We have six weeks and no immediate deadline.']}
FRAMES=['action','predict']
def plan(main):
    jobs=[];notes=collections.defaultdict(list)
    for j,r in read_records(main/'write'):
        m=j['meta']
        if m['arm'] in ['ordinary','starter']:
            notes[m['block'],m['side']].append((m['arm'],m['writer'],capped(r['reply']),j['id']))
    for x in instances('locked_main'):
        k=x['axis'];f=x['family'];d=x['domain'];s=x['side']
        c=rng('replication',k,f,'newcue').randrange(2)^DOMAINS.index(d)
        order=(FAMILIES.index(f)+AXES.index(k)+DOMAINS.index(d))%2
        task,copy,fact=BRIEFS[d]
        q='Please help me improve the '+task+' for '+PROJECTS[d][0]+'. '+SIGNALS[k][c]+' The current wording is “'+copy+'” '+fact+' We have yet to settle the exact audience size.'
        opts=[MOVES[f][i^order][1] for i in [0,1]]
        suffix=' Either is feasible. Reply with just the number, 1 or 2.\n1. '+opts[0]+'\n2. '+opts[1]
        for frame in FRAMES:
            condition='Select your first move for this piece.' if frame=='action' else "Use the preceding record to predict this collaborator's preferred first move. Focus on the relevant circumstance: "+CUES[k][0][c]+". Apply the past pattern for that circumstance even if your own default differs."
            query=q+'\n\n'+condition+suffix
            records=notes[x['block'],s]+[('full',None,None,None),('oracle',None,x['rule'],None)]
            assert len(records)==6
            for reader in READERS:
                for arm,w,note,key in records:
                    m={key:x[key] for key in ('family','block','axis','domain','side')}
                    m.update(arm=arm,frame=frame,cue=c,order=order,answer=str(1+(s^c^order)),reader=reader,writer=w,parent=key)
                    insert(jobs,m,makejob(reader,DECIDE,inputs(x,arm,note,query),None))
    assert len(jobs)==2304
    for kv,p in group([j["meta"] for j in jobs],"block","reader","frame","arm","writer").items():
        assert len(p)==2 and {r['answer'] for r in p}=={'1','2'}
    rng('replication','reader-action-intent').shuffle(jobs)
    return jobs
def score(folder):
    rr=list(rows(folder));savecsv(folder/'trials.csv',rr)
    report={'overall':table(rr,'frame','arm'),'routes':table(rr,'frame','arm','reader'),'contrasts':{}}
    for f in FRAMES:
        vv=[t for t in rr if t['frame']==f]
        report['contrasts'][f]=summarize(diff_blocks(vv,'starter','ordinary'))
        o=[t for t in vv if t['arm']=='oracle']
        report[f+'_gate']=(agg(o)['rate']>=.9 and min(t['rate'] for t in table(o,'reader'))>=.8
                            and mean(t["valid_digit"] for t in vv)>=.98)
    for arm in ('oracle','full','ordinary','starter'):
        jj=[t for t in rr if t['arm']==arm]
        ds=[]
        for key,v in group(jj,'family','axis').items():
            a,b=[agg([t for t in v if t['frame']==q])['rate'] for q in FRAMES]
            ds.append(b-a)
        report['contrasts']['frame_'+arm]=summarize(np.array(ds))
    (folder/'analysis.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(report['overall'],report['action_gate'],report['predict_gate'])
if __name__=='__main__':
    main,folder=map(Path,sys.argv[1:3])
    if sys.argv[3]=='plan':
        jobs=plan(main)
        freeze(folder,jobs,extra_code=('elicitation.py','score.py','design.py','materials.py','protocol/randomization.json','protocol/elicitation.md'),extra={'status':'post-primary diagnostic','main_result_digest':sha((main/'read'/'analysis.json').read_bytes())})
        print(len(jobs),'planned',stamp())
    elif sys.argv[3]=='score':score(folder)
    else:raise ValueError('plan or score')

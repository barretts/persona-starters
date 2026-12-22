"""Budget and identical-request sensitivity checks; neither changes the primary receipts."""
import json, argparse
from pathlib import Path
from collections import Counter
from batch import insert,freeze,sha,stamp
from design import read_records,inputs,makejob,capped,DECIDE
from materials import instances,rng
from score import decode,rows,group,agg,table,savecsv,diff_blocks,summarize
def plans(main):
    cases={(r['block'],r['side']):r for r in instances('locked_main')}
    notes={j['id']:v['reply'] for j,v in read_records(main/'write')}
    tasks=[];ctr=Counter()
    for j,v in read_records(main/'read'):
        m=j["meta"];req=j["call"];pid=m["parent"]
        same=m['reader']==m['writer'] or m['arm']=='full'
        if m['cue']==0 and same and m['arm'] in ('ordinary','starter','conditional','full'):
            insert(tasks,dict(m,base_id=j['id'],test='repeat'),req)
            ctr['repeat']+=1
        if pid is None or len(notes[pid].split())<=95:continue
        nc=cases[(m['block'],m['side'])]; q=nc['probes'][m['cue']]['q']
        assert req['messages']==inputs(nc,m['arm'],capped(notes[pid]),q)
        new=dict(req,messages=inputs(nc,m['arm'],notes[pid],q))
        insert(tasks,dict(m,base_id=j['id'],test='uncut'),new)
        ctr['uncut']+=1
    assert ctr['repeat']==768
    rng('replication','robust').shuffle(tasks)
    return tasks
def build(main,folder):
    tasks=plans(main)
    freeze(folder,tasks,extra_code=('robustness.py','score.py','design.py','materials.py','protocol/randomization.json','protocol/robustness.md'))
    print('robustness',len(tasks),'planned',stamp())
def analyze(main,folder):
    base={r['id']:r for r in rows(main/'read')}
    per=[];rep=[];alluncut={k:v for k,v in base.items()}
    for j,r in read_records(folder):
        m=j['meta'];digit=decode(r['reply']);orig=base[m['base_id']]
        assert orig['answer']==m['answer']
        valid=bool(orig['valid_digit'] and digit)
        rr={**m,'id':j['id'],'valid_pair':valid,'switched':int(digit!=orig['digit']) if valid else None,'digit':digit,'first':orig['digit'],'correct':int(digit==m['answer']),'firstcorrect':orig['correct']}
        if m['test']=='repeat':rep.append(rr)
        if m['test']=='uncut':
            new={**orig,'id':j['id'],'digit':digit,'correct':int(digit==m['answer']),'valid_digit':digit is not None}
            alluncut[m['base_id']]=new
        per.append(rr)
    def blocks(keys,rs):
        return [dict(zip(keys,k),n=len(grouped),valid=sum(r['valid_pair'] for r in grouped),switched=sum(r['switched'] or 0 for r in grouped),before=sum(r['firstcorrect'] for r in grouped),after=sum(r['correct'] for r in grouped)) for k,grouped in group(rs,*keys).items()]
    vals=list(alluncut.values());history=[]
    for _,v in group(rep,'block','arm','reader').items():
        assert len(v)==2
        a,b=v
        history.append(dict(arm=a['arm'],reader=a['reader'],changed=int(a['first']!=b['first']),valid=a['first'] is not None and b['first'] is not None))
    h=[dict(arm=k[0],valid=sum(r['valid'] for r in v),changed=sum(r['changed'] for r in v if r['valid'])) for k,v in group(history,'arm').items()]
    summary=dict(by_test=blocks(['test','arm'],per),by_reader=blocks(['test','arm','reader'],per),by_writer=blocks(['test','arm','writer'],per),
                 uncut=table(vals,'arm'),uncut_by_route=table(vals,'arm','writer','reader'),history_sensitivity=h,
                 contrasts={lab:summarize(diff_blocks(vals,*lab.split('-'))) for lab in ['starter-ordinary','conditional-starter','observer-starter']})
    (folder/'analysis.json').write_text(json.dumps(summary,indent=2,sort_keys=True)+'\n')
    savecsv(folder/'trials.csv',per)
    print(summary['by_test'])
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('main',type=Path);p.add_argument('folder',type=Path);p.add_argument('stage',choices=['plan','score'])
    a=p.parse_args(); (build if a.stage=='plan' else analyze)(a.main,a.folder)

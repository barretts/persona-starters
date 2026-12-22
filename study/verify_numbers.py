"""Reconcile selected claims, including statements used in the manuscript, to stored evidence."""
import json, collections as cc, re
from pathlib import Path
from statistics import mean
from audit import BASE,check,check_materials
from batch import lines
from design import read_records
from verify_tutor import validate as early
from fresh_audit import audit as later,source_targets,number,goal,group_name,seen
from priority import ARMS
import show_case,change_length
import paired_disclosure,tutor_sensitivity,score_robust,score
def verify(finished=True):
    s=BASE/'03-main';a=BASE/'04-teach';c=BASE/'05-cupid';v=BASE/'06-sensitivity/read';z=BASE/'07-elicitation/read'
    rows=lambda d:list(score.rows(d))
    data=rows(s/'read')
    def stats(r):
        return {q['arm']:(q['k'],q['n']) for q in score.table(r,'arm')}
    assert stats(data)==dict(ordinary=(424,768),starter=(441,768),observer=(451,768),conditional=(437,768),none=(96,192),oracle=(311,384),full=(228,384))
    main=cc.defaultdict(dict)
    for r in data:
        if r['arm'] in ['ordinary','starter']:
            main[(r['reader'],r['writer'],r['block'],r['side'],r['cue'])][r['arm']]=r['correct']
    assert cc.Counter(v['starter']-v['ordinary'] for v in main.values())=={0:577,1:104,-1:87}
    ch=stats([r for r in data if r['axis']=='channel'])
    assert ch['starter']==(113,192) and ch['ordinary']==(91,192)
    byreader={t['reader']:t['k'] for t in score.table([d for d in data if d['arm']=='oracle'],'reader')}
    assert byreader=={'sonnet':183,'mini':128}
    orig={j['id']:(j,r) for j,r in read_records(s/'read')}
    switches=cc.Counter();n=cc.Counter()
    for j,r in read_records(v):
        m=j['meta']
        if m['test']!='repeat':continue
        oj,orr=orig[m['base_id']]
        assert orr['body_hash']==r['body_hash'] and oj['call']==j['call']
        assert orr['response_id_hash']!=r['response_id_hash']
        n[m['arm']]+=1;switches[m['arm']]+=int(r['reply'].strip()!=orr['reply'].strip())
    assert len(n)==4 and set(n.values())=={192}
    assert dict(switches)==dict(starter=2,ordinary=10,conditional=5,full=7)
    assert score_robust.calc()==json.load(open(v/'parse_audit.json'))
    assert paired_disclosure.run()==json.load(open(a/'same-route.json'))
    assert tutor_sensitivity.evaluate()==json.load(open(a/'sensitivity.json'))
    early_counts=early()
    assert early_counts["new_queries"]==1200
    cup=json.load(open(c/'analysis.json'))
    assert [(o['arm'],o['k']) for o in cup['by_arm'] if o["arm"] in ('ordinary','starter')]==[('ordinary',25),('starter',25)]
    new=rows(z)
    assert stats([r for r in new if r['frame']=='action'])['oracle']==(176,192)
    assert stats([r for r in new if r['frame']=='predict'])['oracle']==(184,192)
    assert len(new)==2304 and sum(not r['valid_digit'] for r in new)==2
    print('Reconciled original choices, calibration, cue breakouts, repeat identities, free-form disclosure, CUPID and diagnostic.')
    if finished:
        checks=later()
        print('Literal fresh-study cross-checks:',checks)
        assert change_length.summary()==json.load(open(BASE/'08-change/length.json'))
        assert show_case.show()==(BASE.parent/'Case.md').read_text()
        histories,_=source_targets()
        source={j['id']:j for j,v in read_records(BASE/'08-change/read')}
        pairs=cc.defaultdict(dict)
        for j,r in read_records(BASE/'10-default/read'):
            m=j['meta'];initial=source[m['base']]['call']['messages'][0]['content']
            msg=j['call']['messages'][0]['content']
            assert msg.replace('\n\n'+ARMS[m['frame']],'')==initial
            q=msg.split('Current request:\n')[1]
            target=number(q)
            assert target==m['result']
            if 'finish with the exact numerical answer' in q and histories[m['block'],m['side'],group_name(q)]==0:
                pairs[m['base']][m['frame']]=seen(r['reply'],target)
        assert cc.Counter((j['reminder'],j['precedence']) for j in pairs.values())=={(1,1):80,(0,1):10,(0,0):6}
        print('Checked priority framing pairs and the five selected responses.')
if __name__=='__main__':verify()

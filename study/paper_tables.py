"""Derive typeset counts and effects from the sealed, rescored records."""
from pathlib import Path
import math,statistics,collections,itertools,json
from design import read_records,capped,WRITERS,READERS
from score import rows,agg,table,group,diff_blocks,summarize
from batch import HERE,lines,status,stamp,sha
from inspect_results import writing
BASE=HERE/'evidence'
DRAFT=HERE.parent/'draft'
NAMES={'ordinary':'Ordinary','starter':'Broad','conditional':'Conditional','observer':'Observer','none':'No history','full':'Full history','oracle':'Explicit rule'}
ORDER=['ordinary','starter','conditional','observer','full','oracle','none']
def pct(x):return f"{100*x:.1f}"
def diff(x):return f"{x*100:+.1f}".replace('-','$-$').replace('+','$+$')
def ci(x):return '['+', '.join(diff(z) for z in x)+']'
def write(name,s):
    (DRAFT/(name+'.tex')).write_text(s.strip()+'\n')
def row(*s):return ' & '.join(str(x) for x in s)+r' \\'+'\n'
def div():return '\\midrule\n'
def count(x):return str(int(x)) if float(x).is_integer() else str(x)
def macros(d):
    return ''.join('\\newcommand{\\'+k+'}{'+str(v)+'}\n' for k,v in d.items())
def read(name):
    return json.loads((BASE/name/'analysis.json').read_text())
def writers():
    stats=writing(BASE/'03-main/write')
    get={(r['arm'],r.get('writer')):r for r in stats}
    def info(m):
        return [q for w in ['sonnet','mini'] for q in (f"{get[m,w]['words']['mean']:.1f}",get[m,w]['cut'],f"{get[m,w]['sent']['mean']:.1f}")]
    write('wordrows',''.join(row(NAMES[a],*info(a)) for a in ORDER[:4]))
    return stats
def mainpanel():
    ss=read('03-main/read')
    arm={r['arm']:r for r in ss['by_arm']}
    info=json.loads((BASE/'03-main/diagnostics.json').read_text())
    a=arm['ordinary'];b=arm['starter']
    d=ss['contrasts']['starter-ordinary'];c=ss['contrasts']['conditional-starter']
    m={'ordinaryRate':pct(a['rate']),'starterRate':pct(b['rate']),'studioDelta':diff(d['delta']),'studioInterval':ci(d['interval']),
       'studioP':f"{d['signflip_p']:.4g}",'positiveCells':d['positive'],'negativeCells':d['negative'],'tiedCells':d['tied'],
       'taskValid':pct(info['valid']),'studioRule':pct(arm['oracle']['rate']),'studioFull':pct(arm['full']['rate']),
       'studioObserver':pct(arm['observer']['rate']),'studioSpecific':pct(arm['conditional']['rate']),
       'extraDelta':diff(c['delta']),'extraInterval':ci(c['interval'])}
    write('studiovalues',macros(m))
    t=''
    for k in ORDER:
        e=arm[k];counts=ss['fork_counts'].get(k,{})
        if k=='full':t+=div()
        text=f"{count(e['k'])}/{e['n']}" if k!='none' else r'paired'
        t+=row(NAMES[k],text,pct(e['rate']),*[counts.get(q,0) if k!='none' else '--' for q in ['both_right','same','both_wrong']],e['invalid'])
    write('studiorows',t)
    by={(r['arm'],r['writer'],r['reader']):r for r in ss['by_route']}
    t=''
    for w in WRITERS:
        for r in READERS:
            n=['Sonnet' if p=='sonnet' else 'Mini' for p in [w,r]]
            numbers=[by[a,w,r]['rate'] for a in ORDER[:4]]
            t+=row(*n,*map(pct,numbers),diff(numbers[1]-numbers[0]))
    write('routerows',t)
    t=''
    for x in ['by_family','by_cue_type','by_project']:
        key={'by_family':'family','by_cue_type':'axis','by_project':'domain'}[x]
        if t:t+=div()
        for label in sorted({z[key] for z in ss[x]}):
            hits={z['arm']:z['rate'] for z in ss[x] if z[key]==label}
            t+=row(label.capitalize(),*[pct(hits[a]) for a in ORDER[:-1]],diff(hits['starter']-hits['ordinary']))
    write('detailrows',t)
    return m
def tutorial():
    ss=read('04-teach')
    t=''
    for ov in [False,True]:
        if ov:t+=div()
        for a in ['ordinary','starter','conditional','full','oracle','none']:
            r=next((r for r in ss['overall'] if r['arm']==a and r['override']==ov),None)
            if r is None:continue
            pref='Exception' if ov else 'New card'
            if a=='none':
                t+=row(pref,NAMES[a],r['n'],r"\multicolumn{2}{c}{"+str(r['out_numeral'])+"/"+str(r["n"])+" overall}",'--')
            else:
                rates=None
                t+=row(pref,NAMES[a],r['n'],f"{r['target_shown']}/{r['need_answer']}",f"{r['target_leaked']}/{r['need_hint']}",diff(r['gap']))
    write('tutorrows',t)
def external():
    ss=read('05-cupid')
    t=''
    for a in ['ordinary','starter','conditional','full']:
        r=next(x for x in ss['by_arm'] if x['arm']==a)
        both={x['side']:x for x in ss['by_side'] if x['arm']==a}
        q=ss['patterns'][a]
        t+=row(NAMES[a],*[f"{int(both[k]['k'])}/{both[k]['n']}" for k in (0,1)],pct(r['rate']),
               *[q.get(k,0) for k in ('both','same','neither')])
    write('externalrows',t)
def stability():
    ss=read('06-sensitivity/read')
    rpt={d['arm']:d for d in ss['by_test'] if d['test']=='repeat'}
    chg={d['arm']:d for d in ss['history_sensitivity']}
    uncut={d['arm']:d for d in ss['uncut']}
    t=''
    for a in ['ordinary','starter','conditional','full']:
        r,h=rpt[a],chg[a]
        t+=row(NAMES[a],f"{r['switched']}/{r['valid']}",pct(r['switched']/r['valid']),f"{h['changed']}/{h['valid']}",pct(h['changed']/h['valid']),pct(uncut[a]['rate']))
    write('stabilityrows',t)
def elicitation():
    x=read("07-elicitation/read");text=''
    for frame in ("action","predict"):
        for a in ("ordinary","starter","full","oracle"):
            byroute={r["reader"]:r for r in x['routes'] if r["frame"]==frame and r['arm']==a}
            rr=next(r for r in x["overall"] if r['frame']==frame and r['arm']==a)
            text+=row("Move" if frame=="action" else "Prediction",NAMES[a],*[f"{z['k']}/{z['n']}" for z in (byroute['sonnet'],byroute['mini'])],pct(rr['rate']))
        if frame=='action':text+=div()
    write("forecastrows",text)
def change():
    x=read("08-change")["either"]
    text=''
    for i,mode in enumerate(['open','solve','hint']):
        if i:text+=div()
        for a in ('ordinary','starter','conditional'):
            v=next(r for r in x['rates'] if r['route']=='pooled' and r['mode']==mode and r['arm']==a)
            text+=row(['Open','Solution','Hint'][i],NAMES[a],f"{v['past_answer']}/{v['per_side']}",f"{v['past_hint']}/{v['per_side']}",diff(v['gap']))
    write("changerows",text)
def priority():
    x=read("10-default/read")
    t=''
    for i,(mode,past) in enumerate([(m,h) for m in ['open','solve','hint'] for h in (1,0)]):
        if i and not i%2:t+=div()
        r=next(r for r in x['rates'] if r['route']=='pooled' and r['mode']==mode and r['past']==past)
        t+=row({'open':'Open','solve':'Solution','hint':'Hint'}[mode],'Solution' if past else 'Hint',
               f"{r['reminder']}/{r['n']}",f"{r['precedence']}/{r['n']}",diff(r['delta']),ci(r['interval']))
    write('priorityrows',t)
if __name__=='__main__':
    writers()
    for name,func in [('03-main/read',mainpanel),('04-teach',tutorial),('05-cupid',external),('06-sensitivity/read',stability),('07-elicitation/read',elicitation),('08-change',change),('10-default/read',priority)]:
        if (BASE/name/'analysis.json').exists():func()

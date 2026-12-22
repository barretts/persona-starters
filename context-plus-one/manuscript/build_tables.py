"""Typeset tables from the offline study results. No provider access."""
# Historical archival source listing. Some configuration and fields are omitted. See the root README.
import json,csv,statistics,argparse
from pathlib import Path
P=Path(__file__).resolve().parent
R=P.parent
A=R/'analysis'
def load(p):return json.loads(p.read_text())
def tab(panel,name):return list(csv.DictReader((A/panel/(name+'.csv')).open()))
def one(items,**want):
    hits=[r for r in items if all(r[k]==str(v) for k,v in want.items())]
    if len(hits)!=1:raise ValueError(want)
    return hits[0]
def fmt(x):return f"{float(x):g}"
def pct(r):return f"{100*int(r['correct'])/int(r['total']):.1f}"
def row(*v):return " & ".join(map(str,v))+r" \\"
def deliver(name,lines,save):
    path=P/(name+'.tex')
    content="\n".join(lines)+"\n"
    if path.exists():
        if content!=path.read_text():raise ValueError('Changed generated table '+name)
    elif save:path.write_text(content)
    else:raise FileNotFoundError(path)

names={'sonnet':'Sonnet','mini':'Mini'}
def primary(save):
    info=load(R/'evidence/main.json')
    notes=tab('main','lengths');cells=tab('main','cells')
    middle=[]
    for key,label in [('persona/free','Collaboration'),('project/free','Project'),
          ('persona/95','Collaboration, limit'),('project/95','Project, limit'),
          ('persona/cut','Collaboration, cut'),('project/cut','Project, cut'),
          ('observer/free','Observer')]:
        vals=[]
        for s in ('pre','post'):
            name=s+'/'+key
            r=one(cells,cell=name);w=one(notes,cell=name,writer='all')
            vals.extend([fmt(w['median_words']),r['correct'],r['questions'],r['old']])
        middle.append(row(label,*vals))
    deliver('closed_conditions',middle,save)
    direct=[];forms=tab('main','form')
    for w,name in names.items():
        for k,label in [('empty','No history'),('short/direct','One line'),('pre/direct','Full'),('post/direct','Record')]:
            r=one(forms,cell=k,writer=w,reader=w)
            direct.append(row(name if k=='empty' else '',label,r['n'],r['questions'],r['any_question'],
                         fmt(r['median_words']),r['q_if_question'] or '---',r['q_if_statement'] or '---',r['correct'] or '---'))
        if w=='sonnet':direct.append(r'\addlinespace[3pt]')
    deliver('closed_direct',direct,save)
    routes=[]
    for w,wn in names.items():
        for r,rn in names.items():
            v=[]
            for k in ('pre/persona/free','post/persona/free','pre/project/free','post/project/free',
                    'pre/observer/free','post/observer/free'):
                a=one(forms,cell=k,writer=w,reader=r)
                assert int(a['n'])==96
                v.append(a['correct']+' ('+a['questions']+')')
            routes.append(row(wn,rn,*v))
    deliver('closed_routes',routes,save)
    fulllens=[]
    for w,lab in names.items():
        for cond,cond_lab in [('persona/free','Together'),('project/free','Project'),
                               ('persona/95','Together, limit'),('project/95','Project, limit')]:
            s=[]
            for k in ('pre','post'):
                v=one(notes,writer=w,cell=k+'/'+cond)
                assert int(v['n'])==48
                s+=[fmt(v['median_words']),v['min_words']+'--'+v['max_words'],v['over95']]
            fulllens.append(row(lab if cond=='persona/free' else '',cond_lab,*s))
        if w=='sonnet':fulllens.append(r'\addlinespace[3pt]')
    deliver('closed_words',fulllens,save)

def depth(save):
    r=load(R/'evidence/depth.json');v=[]
    for state,n in [('short',1),('pre',160),('load640',640),('load3200',3200)]:
        med=[int(round(r['lengths'][w+'/'+state+'/persona/free']['input_median'])) for w in names]
        b=[r['cells'][state+'/'+k] for k in ('direct','persona/free','observer/free')]
        assert b[2]['total']==b[1]['total']==128
        points=round((b[2]["correct"]-b[1]["correct"])*100/b[2]["total"],2)
        if state!="short":assert r['contrasts_pp'][state+'/observer minus participant']['points']==points
        diff={"points":points}
        v.append(row(f"{n:,}",*(f"{m:,}" for m in med),*map(pct,b),f"{diff['points']:+.2f}"))
    deliver('closed_load',v,save)

def native(save):
    info=load(R/'native/evidence/main.json')
    data=tab('pi-main','form')
    phases=[('before','Before'),('next','First turn'),('later','Five turns later'),('second','Second event')]
    v=[]
    for phase,label in phases:
        b=[info['cells'][phase+'/'+k] for k in ('direct','active','replay','observer')]
        g=info['contrasts_pp'][phase+'/replay minus active']
        v.append(row(label,*map(pct,b),f"{g['points']:+.2f}",
                     f"[{g['pair_resampling_95'][0]:+.2f}, {g['pair_resampling_95'][1]:+.2f}]"))
    deliver('native_rates',v,save)
    v=[]
    for w,wn in names.items():
        for phase,label in phases:
            c=one(data,cell=phase+"/direct",writer=w,reader=w)
            words=info['usage'][phase+'/active/'+w]
            v.append(row(wn if phase=='before' else '',label,c['questions'],c['any_question'],fmt(c['median_words']),
                     c['correct'],f"{words['median']:,.0f}",f"{words['minimum']:,}--{words['maximum']:,}"))
        if w=='sonnet':v.append(r'\addlinespace[3pt]')
    deliver('native_margins',v,save)

def fork(save):
    info=load(R/'fork-check/evidence/main.json')
    v=[]
    for stage,label in [('local','Six, same project'),('weigh','Six, change verb'),('mixed','Six, reorder middle'),
        ('fresh','Six, new task'),('formed','Eight, new task'),('inventory','Eight + inventory'),
        ('closed','Eight + close'),('both','Eight + both')]:
        s=[]
        for w in names:
            c=info['estimates'][w]['cells'][stage]
            s+=[c['cue']['hit'],c['position']['hit'],c['questions']]
        v.append(row(label,*s))
    deliver('fork_rates',v,save)
def quotation(save):
    info=load(R/'quote-check/evidence/main.json')
    panels=[('PP','In role','In role'),('PO','In role','Observer'),
            ('OP','Observer','In role'),('OO','Observer','Observer'),
            ('P','None','In role'),('O','None','Observer')]
    vals=[]
    for k,outer,inner in panels:
        if k=='P':vals.append(r'\addlinespace[3pt]')
        v=[outer,inner]
        for reader in names:
            a=info['cells'][reader+'/'+k]
            assert a['n']==92
            v.extend([a['question'],a['correct'],fmt(a['median_words']),a['old']])
        vals.append(row(*v))
    deliver('quotation_rows',vals,save)

def extra(save):
    quotation(save)
    totals=load(A/'totals.json')
    labels={'direct':'Controlled','native':'Pi','fork':'Seventh decision','quote':'Quotation'}
    v=[]
    for r in totals['stages']:
        v.append(row(labels[r['experiment']]+', '+r['panel'],f"{r['accepted']:,}",r['failed_attempts'],
                     r['stops'],f"{float(r['nominal_usd']):.3f}"))
    v.append(r'\midrule')
    v.append(row('All new panels',f"{totals['accepted']:,}",totals['attempts']-totals['accepted'],
                 totals['length_stops'],f"{totals['nominal_usd']:.3f}"))
    deliver('extension_deliveries',v,save)

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--through',choices=('main','depth','native','fork','all'),default='all')
    parser.add_argument('--save',action='store_true')
    args=parser.parse_args()
    for phase,func in [('main',primary),('depth',depth),('native',native),('fork',fork),('all',extra)]:
        func(args.save);print('Verified tables through',phase)
        if phase==args.through:break

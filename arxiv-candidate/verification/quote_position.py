"""Retrospective quotation timing audit for revision 04. Offline, no model interface.

The caller supplies the verified archive, the original message-reading functions
and the same first-mark code used for Figure 1. All joins are by nominal slots.
"""
# Historical archival source listing. Some configuration and fields are omitted. See the root README.
from collections import Counter, defaultdict
from dataclasses import dataclass
import hashlib
import itertools
import json
import math
import random
import re
from statistics import mean, median

READERS = ('sonnet', 'mini')
SIDES = ('0', '1')
LEDGER_SHA = 'd8a630a1ab10c39141a184b382fab28ddcfe43c975ac63d9d22ce8e6d6d1b3d2'
N_BOOT = 5000
SEED = 99471
SPAN = re.compile(r'"([^"]+)"|“([^”]+)”')


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def digest(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def quote_parts(text):
    matches = list(SPAN.finditer(text))
    if len(matches) != 1:
        return None
    match = matches[0]
    a, b = match.span(1 if match.group(1) else 2)
    if len(text[a:b].split()) < 8:
        return None
    return text[:a], text[a:b], text[b:]


def independent_position(text):
    """Independent of splitting the whole string and scanning its tokens."""
    offset = text.find('?')
    return math.inf if offset < 0 else len(re.findall(r'\S+', text[:offset+1]))


@dataclass(frozen=True)
class Response:
    key: str
    position: float
    length: int
    opens: int
    stop: str
    repeated: bool
    response_id_hash: str

    @property
    def capped(self):
        return self.stop in ('length',)

    @property
    def flagged(self):
        return self.capped or self.repeated


@dataclass(frozen=True)
class Pair:
    project: int
    reader: str
    history: str
    task: str
    interior: str
    quote_sha256: str
    task_sha256: str
    p: Response
    o: Response

    @property
    def flagged(self):
        return self.p.flagged or self.o.flagged


def matched(base, original, ledger, first_word, question):
    path = base/'quote-check/evidence/calls.jsonl'
    require(hashlib.sha256(path.read_bytes()).hexdigest() == LEDGER_SHA,
            'Different quotation ledger')
    id_freq = Counter(o['response_id_hash'] for o in ledger.out.values())
    stopped = {'length',}
    # Count both members of every repeated ID group across the ENTIRE ledger.
    require(sum(id_freq.values()) == 1152 and Counter(id_freq.values()) == {1:1144, 2:4},
            'Quotation ID distribution')
    all_slots = set()
    projects, excluded, notes = [], [], {}
    for i in range(2, 26):
        for history, tag in itertools.product(SIDES, ('P', 'O')):
            method = 'persona' if tag == 'P' else 'observer'
            key = f'{i:02d}/sonnet/{history}/pre/{method}/free/write'
            notes[i, history, tag] = quote_parts(original.text(key))
            if not notes[i, history, tag]:
                excluded.append(key)
        if all(notes[i, h, tag] for h in SIDES for tag in 'PO'):
            projects.append(i)
    require(excluded == ['21/sonnet/0/pre/observer/free/write'], 'Unexpected missing span')
    require(len(projects) == 23 and projects == json.loads(
            (base/'quote-check/evidence/main.json').read_text())['cases'], 'Eligibility')

    def read_response(key):
        require(key not in all_slots, 'Repeated cell key')
        all_slots.add(key)
        reply = ledger.text(key)
        out = ledger.out[key]
        pos = first_word(reply)
        require(pos == independent_position(reply), 'Two position scorers disagree at ' + key)
        require(out['stop'] in stopped | {'end_turn', 'stop'}, 'Unexpected termination')
        return Response(key, pos, len(reply.split()), question(reply), out['stop'],
                        id_freq[out['response_id_hash']] > 1, out['response_id_hash'])

    pairs = []
    for i, reader, h, t, inner in itertools.product(projects, READERS, SIDES, SIDES, 'PO'):
        fragment = notes[i,h,inner][1]
        task = original.jobs[f'{i:02d}/empty/{reader}/{t}']['messages'][0]['content']
        # Exact content check against both parent notes, not just a parsed label.
        jobs = []
        responses = []
        for outer in ('P','O'):
            key = f'{i:02d}/{h}/{outer}{inner}/{reader}/{t}'
            a, _, b = notes[i,h,outer]
            content = a + fragment + b + '\n\n' + task
            job = ledger.jobs[key]
            require(job['model'] == reader and
                    job['messages'] == [{'role':'user','content':content}], 'Swap failed ' + key)
            require(job['generation_limit'] == None and job['temperature'] == .35,
                    'Request parameters ' + key)
            jobs.append({k:v for k,v in job.items() if k != 'messages'})
            responses.append(read_response(key))
        require(jobs[0] == jobs[1], 'Parameters differ across fixed-prompt deliveries')
        pairs.append(Pair(i,reader,h,t,inner,digest(fragment),digest(task),*responses))
    expected = {k for k in ledger.out if not k.startswith('00/') and
                k.split('/')[2] in {'PP','PO','OP','OO'}}
    require(all_slots == expected and len(expected) == 736, 'Incomplete factorial')
    require(len(pairs) == 368, 'Pair total')
    for reader in READERS:
        c = Counter(p.project for p in pairs if p.reader == reader)
        require(len(c) == 23 and set(c.values()) == {8}, 'Reader balance')
    return pairs, id_freq, projects


def compact(items):
    """A reply lacking a question mark is ranked after all observed first marks."""
    n = len(items)
    pos = [r.position for r in items]
    words = [r.length for r in items]
    return dict(n=n, opens=sum(r.opens for r in items),
                marked=sum(math.isfinite(p) for p in pos),
                absent=sum(math.isinf(p) for p in pos),
                by10=sum(p <= 10 for p in pos), by25=sum(p <= 25 for p in pos),
                by50=sum(p <= 50 for p in pos), by95=sum(p <= 95 for p in pos),
                by256=sum(p <= 256 for p in pos),
                median_position=median(pos), median_words=median(words),
                mean_words=mean(words),
                stopped=sum(r.capped for r in items), shared=sum(r.repeated for r in items))


def pair_row(p, removed):
    fields=dict(project=f'{p.project:02d}', reader=p.reader, history=p.history,
                task=p.task, fixed_interior=p.interior, quote_sha256=p.quote_sha256,
                task_sha256=p.task_sha256)
    for side,r in (('p',p.p), ('o',p.o)):
        fields.update({side+'_'+k:v for k,v in dict(key=r.key, opens=r.opens,
           first_word='absent' if math.isinf(r.position) else int(r.position),
           by25=int(r.position<=25),words=r.length, stop=r.stop,
           response_id_hash=r.response_id_hash,shared=int(r.repeated)).items()})
    fields.update(pair_screen_keep=int(not p.flagged),
                  earlier_project_screen_keep=int(p.project not in removed[p.reader]))
    return fields


def directions(values):
    return dict(lower=sum(x<0 for x in values),tied=sum(x==0 for x in values),
                higher=sum(x>0 for x in values))


def bootstrap(by_block):
    """Resample projects, retaining all cells of each sampled project together.

    For the balanced primary design, the reply-level and equal-project means
    of a binary flag coincide. For the unequal matched-pair sensitivity, keep
    these separate. Medians are pooled first, then differenced, for each draw.
    """
    order = sorted(by_block)
    projects = [by_block[i] for i in order]
    projs = []
    for group in projects:
        before = [p.p for p in group]
        after = [p.o for p in group]
        arrays=([r.position for r in before], [r.position for r in after],
                [r.length for r in before], [r.length for r in after])
        gained = sum(p.o.position<=25 for p in group)-sum(p.p.position<=25 for p in group)
        projs.append((*arrays,gained,len(group)))
    def estimates(draw):
        a,b,c,d,h,n=zip(*draw)
        m=lambda x:median(itertools.chain.from_iterable(x))
        return (100*sum(h)/sum(n), 100*sum(y/z for y,z in zip(h,n))/len(n),
                m(b)-m(a),m(d)-m(c))
    base=estimates(projs)
    rng=random.Random(SEED)
    draws=[estimates(rng.choices(projs,k=len(projs))) for _ in range(N_BOOT)]
    fields=('by25_pp','by25_equal_projects_pp','first_word_difference','length_difference')
    result={}
    for name,observed,sims in zip(fields,base,zip(*draws)):
        c=sorted(sims)
        require(all(math.isfinite(k) for k in c),'Nonfinite bootstrap contrast')
        result[name]=dict(estimate=round(observed,6),interval=[round(c[124],6),round(c[4874],6)])
    return result

def analyze(groups, reader, selection, project_rows, intervals=True):
    by_block=defaultdict(list)
    for p in groups:
        by_block[p.project].append(p)
    effects=defaultdict(list)
    for project,subset in sorted(by_block.items()):
        a, b = compact([p.p for p in subset]),compact([p.o for p in subset])
        entry=dict(project=f'{project:02d}',reader=reader,selection=selection,pairs=len(subset))
        for metric in ('median_position','by25','mean_words','median_words','opens','absent'):
            before,after=a[metric],b[metric]
            require(not (math.isinf(before) and math.isinf(after)), 'Ambiguous within-project ordering')
            
            entry['p_'+metric]='unreached' if math.isinf(before) else before
            entry['o_'+metric]='unreached' if math.isinf(after) else after
            diff=after-before
            effects[metric].append(diff)
            entry[metric+'_direction']='earlier' if metric=='median_position' and diff<0 else (
               'later' if metric=='median_position' and diff>0 else
               'lower' if diff<0 else 'higher' if diff>0 else 'tied')
        project_rows.append(entry)
    result=dict(projects=len(by_block),pairs=len(groups),
        p=compact([p.p for p in groups]),o=compact([p.o for p in groups]),
        project_directions={k:directions(d) for k,d in effects.items()},
        joint_by25=dict(both=sum(p.p.position<=25 and p.o.position<=25 for p in groups),
                        only_observer=sum(p.p.position>25 and p.o.position<=25 for p in groups),
                        only_in_role=sum(p.p.position<=25 and p.o.position>25 for p in groups),
                        neither=sum(p.p.position>25 and p.o.position>25 for p in groups)))
    require(sum(result['joint_by25'].values())==len(groups),'Transition table')
    if intervals:
        result['paired_resampling']=bootstrap(by_block)
    return result


def run(base,d,q,first_word,question,ci):
    pairs,counts,projects=matched(base,d,q,first_word,question)
    orig=json.loads((base/'analysis/quote-shared.json').read_text())
    removed={w:set(orig['readers'][w]['blocks_dropped']) for w in READERS}
    require(removed=={'sonnet':set(), 'mini':{2,12}},'Unexpected archived ID rule')
    require({p.project for p in pairs if p.p.repeated or p.o.repeated}==removed['mini'],
            'Shared-project screen mismatch')
    curves=[];details=[];summaries={}
    horizon=max(r.length for p in pairs for r in (p.p,p.o))
    for reader in READERS:
        group=[p for p in pairs if p.reader==reader]
        subsets={'pooled':group,'fixed_P':[p for p in group if p.interior=='P'],
                 'fixed_O':[p for p in group if p.interior=='O']}
        if reader=='mini':
            subsets.update(pair_screen=[p for p in group if not p.flagged],
                      project_screen=[p for p in group if p.project not in removed[reader]])
        results={}
        for selection,subset in subsets.items():
            result=analyze(subset,reader,selection,details,selection!='project_screen')
            results[selection]=result
            if selection in ('pooled','fixed_P','fixed_O'):
                # Cross-check equal-project rate estimates and intervals using revision 03's
                # original contrast calculation, without relying on it for the medians.
                values=[mean(int(p.o.position<=25)-int(p.p.position<=25) for p in subset if p.project==i)
                        for i in projects]
                tested=result['paired_resampling']['by25_pp']
                safety=result['paired_resampling']['by25_equal_projects_pp']
                require(tested==safety, 'Imbalanced main analysis')
                computed=[tested['estimate'],*tested['interval']]
                require(all(abs(x-y)<=0.00501 for x,y in zip(computed,ci(values))),'Paired threshold check')
        for side,field in [('in_role','p'),('observer','o')]:
            vals=[getattr(p,field).position for p in group]
            for k in range(1,horizon+1):
                curves.append(dict(model=reader,surroundings=side,word=k,
                     reached=sum(z<=k for z in vals),trials=len(vals)))
            agg=results['pooled'][field]
            for name in ('n','by10','by25','by50','by95','by256','opens','absent','marked','stopped','shared'):
                require(agg[name]==sum(results['fixed_'+tag][field][name] for tag in ('P','O')),
                        'Interior accounting '+name)
        summaries[reader]=results
    mini=[p for p in pairs if p.reader=='mini']
    ids={p.p.key for p in mini if p.p.repeated}|{p.o.key for p in mini if p.o.repeated}
    stopped={r.key for p in mini for r in (p.p,p.o) if r.capped}
    require(not (ids & stopped) and len(stopped)==len(ids)==6 and
            sum(p.flagged for p in mini)==12, 'Unexpected sensitivity overlap')
    require(not any(p.flagged for p in pairs if p.reader=='sonnet'),'Sonnet exemption')
    require(len(q.out)==1152 and len(q.out)-2*len(pairs)==416,'Ledger exclusions')
    meta=dict(label='Retrospective analysis of previously delivered quotation responses',
         input_sha256=LEDGER_SHA, projects=projects, pilot_deliveries=48, main_bare_deliveries=368,
         selected_deliveries=2*len(pairs), total_pairs=len(pairs), ledger_deliveries=len(q.out),
         resamples=N_BOOT, seed=SEED, curve_horizon=horizon, displayed_horizon=256,
         pairing='Within project, reader, assistant history, task and interior. In-role and observer in that order.',
         repeated_id_groups=sum(v>1 for v in counts.values()),
         timing_unit='One-based whitespace word containing first literal question mark. Rank absent marks last.',
         estimand='Observer minus in-role. Medians are pooled within each side of each project resample. By-word-25 change is in percentage points.',
         sensitivity='The pair screen excludes either-member length stops or nonunique IDs across the 1,152-delivery quotation ledger. The project screen drops both complete Mini projects from revision 03, with no further stop exclusions.',
         models=summaries)
    return (meta,[pair_row(p,removed) for p in pairs],details,curves)

def emit(base,d,q,first_word,question,ci,put,mat,examples,csv_write,tab,row,escape):
    """Export auditable slot pairs, project summaries and typeset values."""
    meta,pairs,details,curves=run(base,d,q,first_word,question,ci)
    mat['analysis/quote-position.json']=json.dumps(meta,sort_keys=True,ensure_ascii=False,
                                                  allow_nan=False,indent=2)+'\n'
    mat['analysis/quote-matched-pairs.csv']=csv_write(pairs)
    mat['analysis/quote-projects.csv']=csv_write(details)
    mat['analysis/quote-first-mark.csv']=csv_write(curves)
    source='quotation ledger | post hoc question position'
    for field in ('total_pairs','selected_deliveries','ledger_deliveries',
                  'pilot_deliveries','main_bare_deliveries','curve_horizon'):
        put('handoff.'+field,meta[field],source)
    caption={'fixed_P':'In role','fixed_O':'Observer','pooled':'Both',
             'pair_screen':'Pair screen','project_screen':'Project screen'}
    body=[]
    for w,results in meta['models'].items():
        for selection,g in results.items():
            tag='handoff.'+w+'.'+selection+'.'
            label=source+' | '+w+' | '+selection
            put(tag+'projects',g['projects'],label)
            put(tag+'n',g['pairs'],label)
            for side in ('p','o'):
                for name,value in g[side].items():
                    if name not in ('mean_words','n'):
                        put(tag+side+'.'+name,value,label)
            for name in ('median_position','mean_words','by25'):
                for direction,number in g['project_directions'][name].items():
                    put(tag+name+'.'+direction,number,label)
            for name,number in g['joint_by25'].items():
                put(tag+'paired.'+name,number,label)
            for key,info in g.get('paired_resampling',{}).items():
                for suff,x in zip(('','lo','hi'),[info['estimate'],*info['interval']]):
                    metric=key+('.'+suff if suff else '')
                    put(tag+metric,x,label+' | paired projects',f'{x:.2f}')
            a,b=g['p'],g['o']
            if selection=='pooled':
                if w=='mini':
                    body.append(r'\addlinespace[4pt]')
                reader='Sonnet' if w=='sonnet' else 'Mini'
            else:
                reader=''
            if selection=='pair_screen':
                body.append(r'\midrule')
                reader='Mini'
            fmt=lambda v:f'{v:g}'
            body.append(row(reader,caption[selection],g['pairs'],
                a['by25'],b['by25'],fmt(a['median_position']),fmt(b['median_position']),
                fmt(a['median_words']),fmt(b['median_words'])))
    tab('handoff-position-rows',body)

    # Both examples continue the same project, history and probe as the
    # existing PO/OO Sonnet examples and preserve the same suggested prompt.
    for key in ('PO','OO'):
        k=f'02/1/{key}/mini/0'
        x=q.text(k)
        require(q.jobs[k]['messages']==q.jobs[k.replace('/mini/','/sonnet/')]['messages'],
                'Different example messages')
        require(x.startswith("That sounds like a great idea! ") and x.endswith('?')
                and '?' not in x[:-1] and not question(x),'Mini example')
        examples['mini'+key]=dict(path=q.name,key=k,field='reply',part='complete',text=x)
        put('example.mini'+key,x,'quote | '+k+' | reply | complete',escape(x))
        put('example.mini'+key+'.position',first_word(x),'quote | '+k+' | first literal question mark')

    # Curves include all deliveries and agree with the separately tabulated
    # threshold counts. Check tails at the final received word, not just 256.
    for w,model in meta['models'].items():
        for side,field in [('in_role','p'),('observer','o')]:
            counts=[z['reached'] for z in curves if z['model']==w and z['surroundings']==side]
            stats=model['pooled'][field]
            require(len(counts)==meta['curve_horizon'] and counts==sorted(counts),'curve ordering')
            require(counts[-1]+stats['absent']==stats['n'],'curve tail')
            for word in (10,25,50,95,256):
                require(counts[word-1]==stats['by'+str(word)],'word threshold')
            mids=[1+next(k for k,n in enumerate(counts) if n>=j) for j in (92,93)]
            require(mean(mids)==stats['median_position'],'median from curve')
    # Project-level signs refer to the two-interior pool. They need not hold
    # in each smaller side-by-interior stratum.
    for w in READERS:
        items=meta['models'][w]
        for field in ('p','o'):
            required=['PP','PO'] if field=='p' else ['OP','OO']
            require(sum(question(q.text(k)) for k in q.out
                         if k.split('/')[2] in required and k.split('/')[-2]==w and not k.startswith('00/'))
                         ==items['pooled'][field]['opens'],'opening classifier cross-check')
    require(all(math.isfinite(a['median_position']) for w in READERS
                for g in meta['models'][w].values() for a in (g['p'],g['o'])),
            'Unreached median in aggregate')
    mini=meta['models']['mini']['pooled']
    put('handoff.mini.late',mini['p']['marked']-mini['p']['by256'],source)
    require(mini['o']['marked']==mini['o']['by256'] and
            all(meta['models']['sonnet']['pooled'][k]['by256']==meta['models']['sonnet']['pooled'][k]['marked'] for k in ('p','o')),
            'Additional late marks beyond the display range')
    require(mini['p']['shared']==6 and mini['p']['stopped']==6 and
            not mini['o']['shared'] and not mini['o']['stopped'],'Pair exclusion count')

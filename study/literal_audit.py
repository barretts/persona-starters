"""Independent, post-run construction and label audit by reading literal prompts.
No assignment generator imports. The labels below describe sentence meanings, not participant ratings."""
import json,re,sys,collections
from pathlib import Path
P=Path(__file__).parent/'evidence'
def read(p):
    with open(p) as f:
        for line in f:yield json.loads(line)
# Each row is one meaning expressed at three places: local choice | scored option | rule.
TAGS=[
 ("two competing versions","two viable versions","explore two options"),
 ("one clear recommendation","single best version","choose one recommendation"),
 ("what already works","a strength worth","strongest aspect"),
 ("main weakness","important problem","biggest drawback"),
 ("one thing you need","single clarifying","stop to clarify"),
 ("reasonable working assumption","provisional assumption","proceed on"),
 ("concrete example first","specific illustration","start with an example"),
 ("general principle behind","rule of thumb","start with a general"),
 ("replacement wording","revised copy","rewrite before"),
 ("explain what's wrong","explain the diagnosis","diagnose before"),
 ("guiding question","prompting me","coach with"),
 ("your own solution","your proposed solution","provide a solution")]
TYPES={
  "novice":r'newcomers|starting out|a beginner|no prior experience|for the first time|entirely new to|new to the activity|never tried',
  "expert":r'old hands|knows this activity|a veteran|years of experience|for a decade|taken part many times|experienced participants|experts in',
  "initial":r'rough pass|exploratory|initial sketch|start of drafting|first words|beginning to shape|early draft|first draft stage',
  "final":r'nearly ready|final review|near-final proof|almost done|left before signoff|about to go to press|late draft|final edition',
  "soon":r'in a hurry|within the hour|minutes away|right away|in ten minutes|short meeting ends|tight deadline|15 minutes remain',
  "later":r'ample time|weeks to work|months away|take our time|wide open|next season|no immediate deadline',
  "spoken":r'say it aloud|live announcement|spoken introduction|read this to|over a loudspeaker|into a microphone|delivered orally|listeners at',
  "written":r'read it in print|posted notice|written introduction|on a sign|wall panel|printed sheet|distributed in writing|printed flyer'}
def signal(q):
    hits=[k for k,v in TYPES.items() if re.search(v,q,re.I)]
    if len(hits)!=1: raise ValueError((hits,q[:200]))
    return hits[0]
def tag(q,idx):
    tags=[i for i,opt in enumerate(TAGS) if opt[idx] in q.lower()]
    assert len(tags)==1,(tags,q);return tags[0]
def infer(msgs):
    assert len(msgs)==18
    by_key=collections.defaultdict(list)
    for event,action in zip(msgs[2::4],msgs[4::4]):
        by_key[signal(event['content'])].append(tag(action['content'],0))
    assert len(by_key)==2 and all(len(v)==2 and len(set(v))==1 for v in by_key.values())
    assert len({v[0] for v in by_key.values()})==2
    return {k:v[0] for k,v in by_key.items()}
def audit(sub):
    n=0;plans=list(read(P/'03-main/write/plan.jsonl'));source={}
    for j in plans:
        if j['meta']['arm']=='observer':
            text=j['call']['messages'][0]['content'].split('\n\n',1)[1].split('\n\nEND OF TRANSCRIPT')[0]
            msgs=[{'content':x.split(': ',1)[1]} for x in text.splitlines()]
        else:msgs=j['call']['messages'][:-1]
        expected=infer(msgs);source[j['id']]=expected
    for j in read(P/sub/'plan.jsonl'):
        m=j['meta'];messages=j['call']['messages'];q=messages[-1]['content']
        if m['arm']=='none':continue
        if m['arm']=='full':expected=infer(messages[:-1])
        else:
            detail,q=q.split('\n\nCurrent request:\n')
            if m['arm']=='oracle':
                clauses=detail.split('\n',1)[1].removesuffix('.').split('. ')
                expected={signal(x):tag(x,2) for x in clauses}
            else:expected=source[m['parent']]
        key=signal(q.split('\n')[0])
        actions=re.findall(r'^([12])\. (.+)$',q,re.M)
        mapping={tag(s,1):position for position,s in actions}
        assert len(mapping)==2 and mapping[expected[key]]==m['answer'],j['id']
        n+=1
    print(sub, n, 'keyed choices verified against the literal cue and action wording.')
if __name__=='__main__':
    audit('03-main/read')
    audit('07-elicitation/read')

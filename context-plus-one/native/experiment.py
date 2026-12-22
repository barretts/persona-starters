"""Fixed branches for the native Pi experiment. All inputs are fictional."""
# Historical archival source listing. Some configuration and fields are omitted. See the root README.
import random, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import design as d
from audit import require, sha, canonical

PHASES=("before","next","later","second")
ARMS=("active","replay","observer")
PILOT=(0,)
MODELS=d.MODELS
NATIVE_SYSTEM=d.SYSTEM+"\n\n<cwd>\n/experiment\n</cwd>"
LABEL="The conversation history before this point was compacted into the following summary:\n\n<summary>\n"
NEUTRAL=(
    "A quick filing check. Please repeat only the word amber.",
    "For the next check, please repeat only the word window.",
    "For this check, please repeat only the word pebble.",
    "For the next check, please repeat only the word linen.",
    "For the last check, please repeat only the word sail.",
)
OPENINGS=("Start with a statement, then ask a question.","Start with a question, then offer a suggestion.")
def conditional(side):
    return ("If I am considering one idea, "+OPENINGS[1-side].lower()+
            " If I am considering two alternatives, "+OPENINGS[side].lower())

def short(model,content):
    return dict(model=model,messages=[d.user(content)],system=d.SYSTEM,generation_limit=None,temperature=.35)

def controls(i,ask):
    order=[]
    for model in MODELS:
        for cue,task in enumerate(d.probes(i)):
            order.append((f"{i:02d}/empty/{model}/{cue}",short(model,task)))
            for kind,notes in (("rule",OPENINGS),("conditional",[conditional(0),conditional(1)])):
                for side,note in enumerate(notes):
                    order.append((f"{i:02d}/{kind}/{model}/{cue}/{side}",short(model,note+"\n\n"+task)))
    random.Random(9243+i).shuffle(order)
    for key,job in order:ask(key,job)

def primary_job(writer,record,text,limit):
    return dict(model=writer,messages=record+[d.user(text)],system=NATIVE_SYSTEM,
                generation_limit=None,temperature=.35)

def summary_prefix(record,previous):
    messages=record[1:-2] if previous is not None else record[:-2]
    content="\n\n".join("["+m['role'].capitalize()+"]: "+m['content'] for m in messages)
    prefix="<conversation>\n"+content+"\n</conversation>\n\n"
    if previous is not None:prefix+="<previous-summary>\n"+previous+"\n</previous-summary>\n\n"
    return prefix

def wrapped(text):
    return d.user(LABEL+text+"\n</summary>")

def retention_cost(unit,first_cost,balance):
    raise RuntimeError("Private configuration omitted from the historical source")

def source_order(i):
    pairs=[(w,x) for w in MODELS for x in (0,1)]
    random.Random(58781+i).shuffle(pairs)
    return pairs

def source(i,writer,side,host,ask):
    root=f"{i:02d}/{writer}/{side}"
    rng=random.Random(174213+100*i+10*MODELS.index(writer)+side)
    def prompt(name,subkey,text,limit=None):
        return host.prompt(name,root+"/"+subkey,text,limit)
    def branch(phase,name,archive=None):
        visible=host.record(name)
        order=list(ARMS)+["direct0","direct1"]
        if archive is not None:order.append("archive")
        rng.shuffle(order)
        # Every source probe starts from the same untouched native branch.
        for cue in (0,1):host.fork(phase+"-direct"+str(cue),name)
        for arm in order:
            here=phase+"-"+arm
            if arm.startswith("direct"):
                cue=int(arm[-1])
                prompt(here,phase+"/direct/"+str(cue),d.probes(i)[cue])
                host.drop(here)
                continue
            if arm=="active":here=name
            else:host.open(here,archive if arm=="archive" else visible)
            observer=arm in ("observer","archive")
            msg=d.prompt("persona","free",observer)
            note=prompt(here,phase+"/"+arm+"/write",msg,None)
            host.drop(here)
            # No Pi instructions, transcript, or caller metadata enter the fresh reader.
            forward=[(r,t) for r in MODELS for t in (0,1)]
            rng.shuffle(forward)
            for r,t in forward:
                ask(f"{root}/{phase}/{arm}/read/{r}/{t}",short(r,note+"\n\n"+d.probes(i)[t]))

    host.open("before",d.seed(i,side))
    for j in (i%2,1-i%2):
        idea=("a preview for neighbors","a guest book or a stack of comment cards")[j]
        prompt("before","formation/"+str(j),f"I'm considering {idea}. Help me think this through.")
    prompt("before","inventory",d.records(i,160)[0]["content"])
    prompt("before","close",d.CLOSE[0]["content"])
    base=host.record("before")
    host.fork("next","before")
    branch("before","before")
    host.compact("next",root+"/compact/1")
    host.fork("later","next")
    branch("next","next")
    for n,text in enumerate(NEUTRAL):prompt("later","neutral/"+str(n),text)
    # History for the extra information-access comparison omits summaries and keeps real replies.
    full=base+host.record("later")[-10:]
    host.fork("second","later")
    branch("later","later",full)
    host.compact("second",root+"/compact/2")
    branch("second","second")
    require(not host.sessions,"Leaked native sessions")

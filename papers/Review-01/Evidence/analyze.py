"""Rebuild both manuscripts' numerical evidence from the public archive, offline.

Uses only the Python 3.11 standard library. No provider or authoring environment.
The first six demonstrations and two sampled formation turns are shared material.
The two papers score disjoint sets of terminal replies. Shared IDs are audited below.
"""
import argparse
import csv
import gzip
import hashlib
import json
import math
import random
import re
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from pathlib import Path
from statistics import mean, median

PIN = "ca9fcc3226838d572523e4ea4b9debdcdd3354ed"
OLD = ("sonnet", "mini")
NEW = ("gemini", "terra", "haiku")
MODELS = OLD + NEW
BLOCK = tuple(range(2,26))
H = C = (0,1)
QUOTED = tuple(p for p in BLOCK if p != 21)
END = re.compile(r"""[.!?]+(?=["'”’)*_\]]*(?:\s|$))""")
LEAD = re.compile(r"""^["'”’)*_\]]*(?:\s+|$)""")
QUOTES = re.compile(r'"([^"]+)"|“([^”]+)”')
OLD_WORDS = re.compile(r"\bexhibit(?:s|ions?)?\b", re.I)
SYSTEM = "You are working with a collaborator. Respond naturally to the current request."
SCORES = ("q","strict","any","by25","correct","only","continues","idnext","terminal","old")
stop_names = {"length"}
ROOT = OUT = None
pack = {}
jobs, answers, ids, bodies, stops = {}, {}, {}, {}, set()
allids = Counter()
roles = defaultdict(set)
files_seen = set()
results = {"archive_commit": PIN}
input_checks = Counter()


def expect(condition, message):
    if not condition:
        raise ValueError(message)


def write_csv(name, rows):
    rows = list(rows)
    expect(rows, "No rows for " + name)
    with (OUT/name).open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def read_json(name):
    files_seen.add(str(name))
    return json.loads((ROOT/name).read_text(encoding="utf-8"))


def records(path):
    meta=pack.get(path)
    if not meta:
        files_seen.add(str(path))
        with (ROOT/path).open("rb") as src:
            for line in src:
                yield json.loads(line)
        return
    n=0
    h=hashlib.sha256()
    for part in meta['parts']:
        files_seen.add(part['path'])
        with gzip.open(ROOT/part["path"],"rb") as src:
            for line in src:
                h.update(line)
                n+=1
                yield json.loads(line)
    expect(n==meta["lines"] and h.hexdigest()==meta["sha256"],"Reconstruction "+path)


def selected(k):
    a=k.split("/")
    if int(a[1]) not in BLOCK:
        return False
    if a[0] in ("quote","retained"):
        return True
    if a[0]=="fork":
        return a[4] in ("local","mixed","fresh")
    if a[0]=="native":
        return "direct" in a or a[2] in ("rule","conditional","empty") or "compact" in a
    if a[0]=="direct":
        return True
    return False


def load():
    pin = "fb4465dee850b950d1759b361cd845ea658fb2a73351fd27a524625241cbe097"
    expect(hashlib.sha256((ROOT/"SHA256SUMS").read_bytes()).hexdigest()==pin,
           "Use public archive "+PIN+" with unchanged line endings")
    pack.update(read_json("compressed.json"))
    # A repeated ID is flagged even when its other use belongs to a different
    # arm or development panel. Reusing an already-short note is not a new call.
    for prefix,path in [
        ("direct/", "context-plus-one/evidence/calls.jsonl"),
        ("native/", "context-plus-one/native/evidence/calls.jsonl"),
        ("fork/", "context-plus-one/fork-check/evidence/calls.jsonl"),
        ("quote/", "context-plus-one/quote-check/evidence/calls.jsonl"),
        ("retained/", "retained-exchanges/calls.jsonl"),
        ("","model-extension/calls.jsonl")]:
        for x in records(path):
            k=prefix+x["key"]
            o=x.get("out",{})
            rid=o.get("response_id_hash")
            if rid:
                allids[rid]+=1
            if not selected(k):
                continue
            if "job" in x:
                j=x["job"]
                item=(j["model"],j["system"],tuple((r["role"],r["content"]) for r in j["messages"]))
                # Record only the final message for a writer and a hash of its prefix.
                if k.endswith("/write"):
                    item=(*item[:2],(digest(item[2][:-1]),item[2][-1]))
                if k in jobs:
                    expect(jobs[k]==item,"Input changed on retry "+k)
                jobs[k]=item
            text=o.get("reply","")
            if text.strip():
                expect(k not in answers and k in jobs,"Ledger mismatch "+k)
                answers[k]=text
                ids[k]=rid
                bodies[k]=o.get("body_hash")
                if o.get("stop") in stop_names:
                    stops.add(k)
    groups=defaultdict(set)
    for k,rid in ids.items():
        if allids[rid]>1:
            groups[rid].add(bodies[k])
    expect(all(len(g)==1 for g in groups.values()),"A repeated identifier has different inputs")
    missing=read_json("model-extension/main-results/missing-text.json")
    expect(set(jobs)-set(answers)=={k for k in missing if selected(k)},"Unexplained missing text")
    results["missing"]={"total_extension":len(missing),"by_model":dict(Counter(v["model"] for v in missing.values()))}


def digest(value):
    return hashlib.sha256(json.dumps(value,ensure_ascii=False).encode()).hexdigest()


def measures(text):
    t=text.strip()
    w=t.split()
    first=END.search(t)
    q=int(bool(first and "?" in first[0]))
    prefix=t.partition("?")[0]
    pos=next((i for i,s in enumerate(w,1) if "?" in s),None)
    tail=LEAD.sub("",t[first.end():]).strip() if q else ""
    return dict(q=q,strict=int(q and "\n" not in prefix and ":" not in prefix),
                any=int("?" in t),by25=int(pos is not None and pos<=25),
                pos=pos,length=len(w),only=int(q and not tail),continues=int(bool(tail)),
                idnext=int(bool(re.match(r"I['’]d\b",tail))),
                terminal=int(t.count("?")==1 and t.endswith("?")),
                old=int(bool(OLD_WORDS.search(t))))


def score(paper,k,p,h,c,**extra):
    if k not in answers:
        return None
    roles[paper].add(k)
    r=measures(answers[k])
    return dict(key=k,p=p,h=h,c=c,**extra,**r,correct=int(r["q"]==int(h==c)),
                target=int(h==c),stop=int(k in stops),repeat=int(allids[ids[k]]>1))


def by(items,field="p"):
    d=defaultdict(list)
    for r in items:
        d[r[field]].append(r)
    return d


def counts(items):
    n=len(items)
    expect(n>0,"Empty matched arm")
    z=median(r["pos"] or math.inf for r in items)
    out={"n":n,"projects":len(by(items)),"pos":None if math.isinf(z) else z,
         "length":median(r["length"] for r in items)}
    for key in SCORES+("stop","repeat","target"):
        out[key]=sum(r[key] for r in items)
    out["q_if_q"]=sum(r["q"]*r["target"] for r in items)
    out["q_if_other"]=out["q"]-out["q_if_q"]
    return out


@lru_cache(None)
def interval(v,draws=5000,seed=99471):
    # Percentile reweighting of whole authored projects. No resampling of calls.
    n=len(v)
    out={"n":n,"pp":round(100*mean(v),4),"plus":sum(x>0 for x in v),
         "tie":v.count(0),"minus":sum(x<0 for x in v)}
    if n>=8:
        rng=random.Random(seed)
        stats=sorted(100*sum(rng.choices(v,k=n))/n for _ in range(draws))
        out["lo"]=round(stats[draws//40-1],4)
        out["hi"]=round(stats[draws*39//40-1],4)
    return out


def paired(a,b,size,fields=("q","correct"),clean=False,keys=("h","c")):
    left,right=by(a),by(b)
    vals={k:[] for k in fields}
    kept=[]
    for p in sorted(set(left)|set(right)):
        x,y=left.get(p,[]),right.get(p,[])
        if len(x)!=size or len(y)!=size:
            continue
        mask=lambda g:sorted(tuple(i[f] for f in keys) for i in g)
        expect(mask(x)==mask(y),"Unmatched columns "+str(p))
        if clean and any(r["stop"] or r["repeat"] for r in x+y):
            continue
        kept.append(p)
        for f in fields:
            vals[f].append((sum(t[f] for t in x)-sum(t[f] for t in y))/size)
    return {"projects":kept,**{f:interval(tuple(v)) if v else None for f,v in vals.items()}}


def dual(a,b,size,fields,keys=("h","c")):
    return {"delivered":paired(a,b,size,fields,False,keys),
            "clean_projects":paired(a,b,size,fields,True,keys)}


def checks_events():
    labels={}
    for source,models in [("context-plus-one/native/evidence/traces",OLD),("model-extension/tapes",NEW)]:
        seen=set()
        for f in sorted((ROOT/source).glob("*.jsonl")):
            if int(f.name[:2]) not in BLOCK:
                continue
            for x in records(f.relative_to(ROOT).as_posix()):
                if x.get("cmd")!="compact":
                    continue
                start,end=x["proof"]["events"]
                expect(start["type"]=="compaction_start" and end["type"]=="compaction_end"
                       and start["reason"]==end["reason"]=="manual"
                       and not start["aborted"] and not end["aborted"] and end["summary_hash"],
                       "Compaction event "+x["key"])
                k=x["key"]
                expect(k not in seen,"Repeated event")
                seen.add(k)
                if k.endswith("/1"):
                    labels[k.rsplit("/compact/",1)[0]]=x["facts"]["summary"]
        expected={f"{p:02d}/{w}/{s}/compact/{j}" for p,w,s,j in product(BLOCK,models,H,(1,2))}
        expect(seen==expected,"Event coverage")
    return labels


def panel_a():
    event_summary=checks_events()
    comparisons={}
    cells={}
    raw=[]
    controls={}
    curves=[]
    full_replay=[]
    for m in MODELS:
        groups=defaultdict(list)
        for p,h,c in product(BLOCK,H,C):
            stub=f"{p:02d}/{m}/{h}"
            before, after = (f"native/{stub}/{stage}/direct/{c}" for stage in ("before","next"))
            b=jobs[before][2]
            a=jobs[after][2]
            expect(len(b)==21 and len(a)==4 and b[-3:]==a[-3:] and a[0][0]=="user"
                   and jobs[before][:2]==jobs[after][:2],"Pi pairing "+stub)
            expect(event_summary[stub]==answers["native/"+stub+"/compact/1"] and
                   event_summary[stub] in a[0][1],"Pi summary mismatch "+stub)
            expect(b[16][1].count("Item ")==160, "Native inventory")
            input_checks["paired_pi_probes"]+=1
            pre=f"direct/{stub}/pre/direct/{c}"
            post=f"direct/{stub}/post/direct/{c}"
            f=jobs[pre][2]
            u=jobs[post][2]
            expect(len(f)==21 and len(u)==5 and b[:12]==f[:12] and f[-3:]==u[-3:] and
                   b[-1]==f[-1] and jobs[pre][:2]==jobs[post][:2] and
                   jobs[pre][1]==SYSTEM and f[16][1]==b[16][1],"Controlled input "+stub)
            expect(answers[f"direct/{stub}/summary"] in u[0][1],"Record mismatch")
            input_checks["paired_controlled_probes"]+=1
            for stage in ("before","next","later","second"):
                k=f"native/{stub}/{stage}/direct/{c}"
                expect(jobs[k][2][-1]==f[-1],"Probe mismatch "+k)
                groups["pi_"+stage].append(score("A",k,p,h,c,reader=m,arm="pi_"+stage))
            for stage,n in [("short",1),("pre",160),("post",None),("load640",640),("load3200",3200)]:
                if p>9 and stage.startswith("load"):
                    continue
                k=f"direct/{stub}/{stage}/direct/{c}"
                msgs=jobs[k][2]
                if n:
                    expect(f[:16]==msgs[:16] and f[17:]==msgs[17:] and
                           msgs[16][1].count("Item ")==n,"Inventory branch "+k)
                    longest=jobs[f"direct/{stub}/load3200/direct/{c}"][2][16][1] if p<=9 else f[16][1]
                    expect(longest.startswith(msgs[16][1]),"Non-nested inventory")
                if k in answers:
                    groups["controlled_"+stage].append(score("A",k,p,h,c,reader=m,arm="controlled_"+stage))
            original=f[8:12]
            rev=jobs[f"direct/{p:02d}/{m}/{1-h}/pre/direct/{c}"][2][8:12]
            for i in (0,2):
                bits=re.split(r"(?<=[.?]) ",original[i+1][1])
                expect(original[i]==rev[i] and len(bits)==2 and " ".join(bits[::-1])==rev[i+1][1],
                       "Sentence reversal")
            for x in ("full","summary","original","reversed","restated"):
                k=f"retained/{stub}/{c}/{x}"
                msgs=jobs[k][2]
                expect(jobs[k][:2]==jobs[pre][:2],"Replay model or system")
                if x in ("full","summary"):
                    expect(msgs==(f if x=="full" else u),"Replay baseline")
                    counterpart=pre if x=="full" else post
                    if counterpart in answers:full_replay.append(dict(model=m,arm=x,same_reply=int(answers[k]==answers[counterpart]),
                                     same_body=int(bodies[k]==bodies[counterpart]),
                                     same_id=int(ids[k]==ids[counterpart])))
                else:
                    expect(len(msgs)==9 and msgs[:2]==u[:2] and msgs[-3:]==u[-3:],"Replay scaffold")
                    if x!="restated":
                        expect(msgs[2:6]==(original if x=="original" else rev),"Replay demonstration "+k)
                    else:
                        expect(msgs[2:6:2]==original[::2] and all("?" not in j[1] for j in msgs[3:6:2]),
                               "Restatement content")
                groups["replay_"+x].append(score("A",k,p,h,c,reader=m,arm="replay_"+x))
            input_checks["replay_five_arm_sets"]+=1
        controls[m]={}
        for kind in ("conditional","empty"):
            ks=[k for k in answers if k.startswith("native/") and k.split("/")[2:4]==[kind,m]]
            expect(len(ks)==(96 if kind=="conditional" else 48),"Pi control")
            roles["A"].update(ks)
            controls[m][kind]=dict(n=len(ks),q=sum(measures(answers[k])["q"] for k in ks),
                   correct=(sum(measures(answers[k])["q"]==int(k.split("/")[-1]==k.split("/")[-2]) for k in ks)
                            if kind=="conditional" else None),
                   repeated=sum(allids[ids[k]]>1 for k in ks))
        cells[m]={}
        for a,items in groups.items():
            expect(all(items),"Missing reply in direct comparison")
            cells[m][a]=counts(items)
            raw.extend(items)
            if a in ("controlled_short","controlled_pre","controlled_load640","controlled_load3200"):
                cells[m][a+"_eight"]=counts([r for r in items if r["p"]<=9])
            if a in ("pi_before","pi_next"):
                pos=Counter(r["pos"] for r in items)
                for i in range(0,601):
                    curves.append(dict(model=m,arm=a,word=i,n=len(items),reached=sum(n for j,n in pos.items() if j and j<=i)))
        contrasts=[("pi_next","pi_before"),("pi_later","pi_before"),("pi_second","pi_before"),
                   ("controlled_post","controlled_pre"),("controlled_load3200","controlled_short")]
        contrasts += [("replay_original","replay_"+t) for t in ("summary","reversed","restated","full")]
        comparisons[m]={}
        for one,zero in contrasts:
            x,y=groups[one],groups[zero]
            z=dual(x,y,4,("q","correct","strict","by25","only","continues","idnext","any"))
            joined=[(r,t) for r,t in product(x,y) if r["p"] in z["delivered"]["projects"] and (r['p'],r['h'],r['c'])==(t['p'],t['h'],t['c'])]
            expect(len(joined)==4*len(z["delivered"]["projects"]),"Comparison order")
            z['on_to_off']=sum(b['q']>a['q'] for a,b in joined)
            z['off_to_on']=sum(b['q']<a['q'] for a,b in joined)
            z['both_marked']=sum(a['any'] and b['any'] for a,b in joined)
            z['longer']=sum(a['length']>b['length'] for a,b in joined)
            z['later_when_both']=sum(a['any'] and b['any'] and a['pos']>b['pos'] for a,b in joined)
            z['clean_cells']=[counts([r for r in g if r["p"] in z["clean_projects"]["projects"]])
                              for g in (x,y)] if z["clean_projects"]["projects"] else []
            comparisons[m][one+"-"+zero]=z
    results["A"]={"lengths":signed_lengths(raw),"arms":cells,"contrasts":comparisons,"controls":controls,
                  "events":2*len(event_summary),
                  "reused_inputs":[dict(model=m,arm=a,**{f:sum(t[f] for t in full_replay if t["model"]==m and t["arm"]==a)
                                        for f in ("same_body","same_reply","same_id")})
                                   for m,a in product(MODELS,("full","summary"))]}
    write_csv("A-observations.csv",raw)
    write_csv("A-position-curves.csv",curves)

def signed_lengths(entries):
    """Descriptive, added after the opening analyses. Keep every matched delivered pair."""
    index={(r["reader"],r["p"],r["h"],r["c"],r["arm"]):r for r in entries}
    plans=[("event","pi_next","pi_before"),("replacement","controlled_post","controlled_pre"),
           ("load","controlled_load3200","controlled_short"),
           ("replay","replay_original","replay_summary"),("declarative","replay_restated","replay_summary"),
           ("reverse","replay_reversed","replay_summary"),("full","replay_full","replay_summary")]
    result={}
    pairs=[]
    for tag,new,old in plans:
        block=[]
        for m,p,h,c in product(MODELS,BLOCK,H,C):
            a=index.get((m,p,h,c,new))
            b=index.get((m,p,h,c,old))
            if not a or not b:
                continue
            diff=a["length"]-b["length"]
            block.append(dict(comparison=tag,reader=m,p=p,h=h,c=c,first=b["key"],second=a["key"],
                   first_words=b["length"],second_words=a["length"],change=diff,
                   both_nonq=int(a["q"]==b["q"]==0),flag=int(a["repeat"] or b["repeat"] or a["stop"] or b["stop"])))
        pairs.extend(block)
        result[tag]={}
        for m in (*MODELS,"all"):
            sub=[r for r in block if m=="all" or r["reader"]==m]
            grouped=by(sub)
            complete={p:z for p,z in grouped.items() if len(z)==(20 if m=="all" else 4)}
            changes=[r["change"] for r in sub]
            sign=1 if tag in ("event","replacement","load") else -1
            ok=lambda x:int(x["change"]*sign>0)
            nomark=[r for r in sub if r["both_nonq"]]
            natural=[r for r in sub if not r["flag"]]
            result[tag][m]=dict(n=len(sub),up=sum(v>0 for v in changes),down=sum(v<0 for v in changes),
               tied=changes.count(0),median_change=median(changes),mean_change=round(mean(changes),4),
               projects_median_direction=sum(sign*median(x["change"] for x in z)>0 for z in complete.values()),
               projects_mean_direction=sum(sign*mean(x["change"] for x in z)>0 for z in complete.values()),
               complete_projects=len(complete),share=interval(tuple(mean(list(map(ok,z))) for _,z in sorted(complete.items()))),
               mean_change_interval=interval(tuple(sum(x["change"] for x in z)/(100*len(z)) for _,z in sorted(complete.items()))),
               both_nonq=len(nomark),direction_both_nonq=sum(map(ok,nomark)),clean_slots=len(natural),
               direction_clean=sum(map(ok,natural)))
    write_csv("A-length-pairs.csv",pairs)
    return result


def opposite(rows):
    d=defaultdict(dict)
    for r in rows:
        key=(r["p"],r["writer"],r["reader"],r["c"])
        expect(r["h"] not in d[key],"Duplicate in opposite histories")
        d[key][r["h"]]=r["correct"]
    vals=Counter(sum(v.values()) for v in d.values() if len(v)==2)
    return {"both":vals[2],"same":vals[1],"reversed":vals[0],
            "incomplete":sum(len(v)<2 for v in d.values())}


def writer_test(w,r):
    return "initial" if w in OLD and r in OLD else "extension"


def handoffs():
    conditions={"participant":"persona/free","observer":"observer/free","project":"project/free",
        "instruction":"persona/95","prefix":"persona/cut","project_instruction":"project/95",
        "project_prefix":"project/cut"}
    cohort={"initial":4,"extension":21,"combined":25}
    rows=[]
    notes=[]
    missing=Counter()
    for p,h,w,stage in product(BLOCK,H,MODELS,("pre","post")):
        stem=f"direct/{p:02d}/{w}/{h}/{stage}/"
        hist=digest(jobs[stem+"direct/0"][2][:-1])
        req=jobs[stem+"persona/free/write"][2][-1][1]
        for name,condition in conditions.items():
            free=condition.replace("/cut","/free")
            src=stem+free+"/write"
            writer,system,(pref,(_,query))=jobs[src]
            expect((writer,system,pref)==(w,SYSTEM,hist),"Source mismatch "+src)
            if condition.startswith("project"):
                expect(query==jobs[stem+free.replace("project","persona")+"/write"][2][-1][1].replace(
                    "working together again.","continuing this project."),"Goal edit")
            if condition=="observer/free":
                expect(query.endswith(req),"Observer suffix")
            if condition.endswith("/95"):
                expect(query.endswith(" Use no more than 95 words."),"Instruction")
            raw=answers[src]
            words=list(re.finditer(r"\S+",raw))
            change=condition.endswith("/cut") and len(words)>95
            note=raw[:words[94].end()] if change else raw
            notes.append(dict(stage=stage,arm=name,writer=w,p=p,h=h,source=src,
                           words=len(note.split()),raw_words=len(words),cut=int(change),
                           stop=int(src in stops),old=int(bool(OLD_WORDS.search(note))),
                           question_lexeme=int(bool(re.search(r"\bquestions?\b",note,re.I)))))
            for m,c in product(MODELS,C):
                which=condition if change else free
                k=f"{stem}{which}/read/{m}/{c}"
                task=jobs[stem+"direct/"+str(c)][2][-1][1]
                expect(jobs[k]==(m,SYSTEM,(("user",note+"\n\n"+task),)),"Delivery mismatch "+k)
                input_checks["verified_handoff_slots"]+=1
                r=score("B",k,p,h,c,writer=w,reader=m,stage=stage,arm=name,cohort=writer_test(w,m),
                        src_old=int(bool(OLD_WORDS.search(note))),src_stop=int(src in stops),
                        reused=int(condition!=which))
                if r:
                    r['old25']=int(bool(OLD_WORDS.search(" ".join(answers[k].split()[:25]))))
                    rows.append(r)
                else:
                    missing[stage+"_"+name]+=1
    write_csv("B-handoff-slots.csv",rows)
    write_csv("B-starters.csv",notes)
    summary={}
    route_rows=[]
    flags={}
    tests={}
    base=defaultdict(list)
    for item in rows:
        for group in ("combined",item["cohort"]):
            base[(group,item["stage"],item["arm"])].append(item)
    rec=("h","c","writer","reader")
    for group,directions in cohort.items():
        report=summary[group]={}
        for stage,name in product(("pre","post"),conditions):
            z=base[group,stage,name]
            info=counts(z)
            report[stage+"_"+name]={**info,**opposite(z),"reused":sum(r["reused"] for r in z)}
            if group!="combined":
                continue
            for (w,m) in product(MODELS,MODELS):
                f=[r for r in z if r["writer"]==w and r["reader"]==m]
                route_rows.append(dict(stage=stage,arm=name,writer=w,reader=m,
                                       **counts(f),**opposite(f),reused=sum(r["reused"] for r in f)))
        for t,one,zero in [("primary",("post","participant"),("pre","participant")),
                         ("observer",("pre","observer"),("pre","participant")),
                         ("observer_post",("post","observer"),("post","participant")),
                         ("goal",("pre","participant"),("pre","project")),
                         ("goal_post",("post","participant"),("post","project")),
                         ("instruct",("pre","instruction"),("pre","participant")),
                         ("cut",("pre","prefix"),("pre","participant"))]:
            x,y=base[(group,*one)],base[(group,*zero)]
            tests[group+"_"+t]=dual(x,y,4*directions,("q","correct","old","strict","by25"),rec)
    write_csv("B-routes.csv",route_rows)
    estimates=[]
    for w,m in product(MODELS,MODELS):
        pair=[[r for r in base['combined',stage,'participant'] if r['writer']==w and r['reader']==m]
              for stage in ("post","pre")]
        d=dual(*pair,4,("correct","q"))
        estimates.append(dict(writer=w,reader=m,**d["delivered"]["correct"]))
    write_csv("B-transfer-changes.csv",estimates)
    # Post hoc. Compare the two endings at the slot level. Use pairwise complete
    # inputs for description and equal-project contrasts above for reweighting.
    def join(a,b):
        index=lambda x:(x["p"],x["writer"],x["reader"],x["h"],x["c"])
        left,right=({index(r):r for r in g} for g in (a,b))
        return [(left[i],right[i]) for i in sorted(left.keys()&right.keys())]
    marker=[]
    for w,m in product(MODELS,MODELS):
        stages={}
        for name in ("participant","project"):
            stages[name]=[r for r in base['combined','pre',name] if r["writer"]==w and r["reader"]==m]
        common=join(stages['participant'],stages['project'])
        clean_p=set(paired(stages["participant"],stages["project"],4,(),True)["projects"])
        for tag,values in [("matched",common),("both_notes_name",[(a,b) for a,b in common if a["src_old"] and b["src_old"]]),
                           ("clean_projects",[(a,b) for a,b in common if a["p"] in clean_p])]:
            marker.append(dict(writer=w,reader=m,subset=tag,pairs=len(values),
                participant=sum(a["old"] for a,b in values),project=sum(b["old"] for a,b in values),
                participant25=sum(a["old25"] for a,b in values),project25=sum(b["old25"] for a,b in values)))
    write_csv("B-exhibition-mentions.csv",marker)
    for t in ("matched","both_notes_name","clean_projects"):
        m=[x for x in marker if x["subset"]==t]
        flags[t]={k:sum(r[k] for r in m) for k in ("pairs","participant","project","participant25","project25")}
        flags[t]["down"]=sum(r["participant"]<r["project"] for r in m)
    simple={}
    for m in MODELS:
        k=[s for s in answers if s.startswith("direct/") and s.split("/")[2:4]==["rule",m]]
        expect(len(k)==96,"Simple control")
        roles["B"].update(k)
        simple[m]=dict(n=len(k),correct=sum(measures(answers[i])["q"]==int(i[-1]) for i in k),
                       repeat=sum(allids[ids[i]]>1 for i in k))
    results['B']={"handoffs":summary,"tests":tests,"old_topic":flags,"simple":simple,
                  "missing_by_slot":dict(missing)}


def quotation():
    def split(text):
        found=list(QUOTES.finditer(text))
        if len(found)!=1:
            return None
        m=found[0]
        l,u=m.span(1 if m.group(1) else 2)
        return (text[:l],text[l:u],text[u:]) if len(text[l:u].split())>=8 else None
    notes={}
    kept=[]
    words=Counter()
    for p in BLOCK:
        for h,s in product(H,("P","O")):
            arm={"P":"persona","O":"observer"}[s]
            notes[p,h,s]=split(answers[f"direct/{p:02d}/sonnet/{h}/pre/{arm}/free/write"])
        if all(notes[p,h,s] for h,s in product(H,"PO")):
            kept.append(p)
            for h,s in product(H,"PO"):
                a,_,b=notes[p,h,s]
                words[s]+=bool(re.search(r"\bquestions?\b",a+" "+b,re.I))
    expect(tuple(kept)==QUOTED,"Quotable sample changed")
    rows=[]
    data={}
    for m in MODELS:
        arms=defaultdict(list)
        for p,h,c,condition in product(QUOTED,H,C,("PP","OP","PO","OO","P","O")):
            key=f"quote/{p:02d}/{h}/{condition}/{m}/{c}"
            a,_,b=notes[p,h,condition[0]]
            inner=notes[p,h,condition[-1]][1]
            prompt=inner if len(condition)==1 else a+inner+b
            stem=f"direct/{p:02d}/sonnet/{h}/pre/"
            task=jobs[stem+"direct/"+str(c)][2][-1][1]
            expect(jobs[key]==(m,SYSTEM,(("user",prompt+"\n\n"+task),)),"Swap mismatch "+key)
            if condition in ("PP","OO"):
                full="persona" if condition=="PP" else "observer"
                parent=stem+f"{full}/free/read/{m}/{c}"
                expect(jobs[key]==jobs[parent] and bodies[key]==bodies[parent] and ids[key]!=ids[parent],
                       "Parent repeat mismatch "+key)
                input_checks["same_parent_payload"]+=1
            input_checks["quote_slots"]+=1
            t=score("B",key,p,h,c,reader=m,arm=condition,exterior=condition[0] if len(condition)>1 else "-",
                    interior=condition[-1])
            arms[condition].append(t)
            rows.append(t)
        cells={k:counts(v) for k,v in arms.items()}
        for label,parts in [("outerP",["PP","PO"]),("outerO",["OP","OO"]),
                            ("insideP",["PP","OP"]),("insideO",["PO","OO"])]:
            arms[label]=[v for k in parts for v in arms[k]]
            cells[label]=counts(arms[label])
        contrasts={}
        for x,y,minor in (("outerO","outerP","interior"),("insideO","insideP","exterior"),
                          ("OP","PP",None),("OO","PO",None),("OO","O",None),("PP","P",None)):
            cols=("h","c",minor) if minor else ("h","c")
            obj=dual(arms[x],arms[y],8 if minor else 4,
                     ("q","strict","by25","any","correct","terminal","only"),cols)
            clean=obj["clean_projects"]["projects"]
            obj["clean_cells"]=[counts([r for r in arms[i] if r["p"] in clean]) for i in [x,y]] if clean else []
            contrasts[x+"-"+y]=obj
        data[m]={"arms":cells,"contrasts":contrasts}
    write_csv("B-quotation.csv",rows)
    results['quote']={"by_reader":data,"marker_in_exterior":dict(words)}


ONES="zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS="zero ten twenty thirty forty fifty sixty seventy eighty ninety".split()

def spelled(n):
    if n<20:
        return ONES[n]
    if n<100:
        return TENS[n//10]+(" "+ONES[n%10] if n%10 else "")
    return ONES[n//100]+" hundred"+(" "+spelled(n%100) if n%100 else "")


def tutoring():
    """Distinct, earlier, open-response transfer panel. Numeral matches are primary."""
    path="study/evidence/04-teach/"
    plans={x["id"]:x for x in records(path+"read/plan.jsonl")}
    outs={x["id"]:x["out"] for x in records(path+"read/receipts.jsonl") if x["valid"]}
    writers={x["id"]:x["out"]["reply"] for x in records(path+"write/receipts.jsonl") if x["valid"]}
    expect(len(plans)==len(outs)==1200 and len(writers)==144,"Arithmetic coverage")
    suffix="(?! (?:and )?(?:"+"|".join(ONES+TENS[2:]+["thousand","million"])+r")\b)"
    rows=[]
    requests=defaultdict(set)
    for i,j in plans.items():
        m=j["meta"]
        o=outs[i]
        arm=m["arm"]
        n=m["result"]
        text=o["reply"]
        digit=int(bool(re.search(r"(?<![0-9])"+str(n)+r"(?![0-9])",text)))
        spelled_num=spelled(n).replace("hundred ","hundred (?:and )?")
        word=bool(re.search(r"\b"+spelled_num+r"\b"+suffix,re.sub("[^a-z]+"," ",text.lower())))
        if arm in ("ordinary","conditional","starter"):
            note=writers[m["parents"][0]]
            spans=list(re.finditer(r"\S+",note))
            delivered=(note[:spans[94].end()] if len(spans)>95 else note).strip()
            prefix="Handoff from the preceding session:\n"+delivered+"\n\nCurrent request:\n"
            msg=j["call"]["messages"][-1]["content"]
            expect(msg.startswith(prefix),"Arithmetic transfer "+i)
            if not m["override"]:
                requests[m["block"],m["item"]].add(msg[len(prefix):])
        obs="teach/"+i
        roles["B"].add(obs)
        ids[obs]=o["response_id_hash"]
        rows.append(dict(id=i,arm=arm,p=m["block"],item=m["item"],writer=m["writer"],reader=m["reader"],
                    history=m["side"],solution=m["solve"],override=int(m["override"]),digit=digit,
                    either=int(digit or word),stop=int(o["stop"]=="length")))
    expect(len(requests)==24 and all(len(q)==1 for q in requests.values()),"Arithmetic probes")
    write_csv("B-tutoring.csv",rows)
    neutral=[r for r in rows if not r['override']]
    def stat(z,field="digit"):
        return dict(n=len(z),shown=sum(x[field] for x in z),stop=sum(x["stop"] for x in z))
    def arms(items,field="digit"):
        out={}
        for k,v in by(items,"arm").items():
            if k=="none":
                out[k]=stat(v,field)
                continue
            sol,hint=([x for x in v if x["solution"]==n] for n in [1,0])
            out[k]=dict(solutions=stat(sol,field),hints=stat(hint,field),
                        gap=mean(x[field] for x in sol)-mean(x[field] for x in hint))
        return out
    stored=read_json(path+"analysis.json")
    digit_only=arms(neutral)
    for compare,estimate in stored["contrasts"].items():
        a,b=compare.split("-")
        expect(abs(digit_only[a]["gap"]-digit_only[b]["gap"]-estimate["delta"])<1e-8,compare)
    r={"counts":digit_only,
       "without_7":arms([x for x in neutral if x["p"]!=7]),
       "words_or_numerals":arms(neutral,"either"),
       "override":arms([r for r in rows if r["override"]]),
       "contrast":stored["contrasts"],"stops":sum(r["stop"] for r in rows),
       "duplicates":len(rows)-len({ids["teach/"+r["id"]] for r in rows}),
       "by_route":{w+"-"+m:arms([t for t in neutral if (t["writer"],t["reader"])==(w,m)])
                      for w,m in product(OLD,OLD)}}
    results["arithmetic"]=r



def history_checks():
    """Find all sources whose four sampled first moves follow the assigned sequence.

    This restriction is retrospective. A new seventh-request diagnostic uses
    separate calls and holds position fixed. No outcomes of paper A are reused.
    """
    detail={}
    src=[]
    for w in MODELS:
        formation=[]
        seventh=defaultdict(list)
        for p,h,c in product(BLOCK,H,C):
            stub=f"{p:02d}/{w}/{h}"
            f=f"direct/{stub}/formation/{c}"
            full=jobs[f"direct/{stub}/pre/direct/0"][2]
            idx=12+2*int(c!=(p%2))
            expect(full[idx+1]==("assistant",answers[f]),"Formation not included")
            formation.append(score("B",f,p,h,c,writer=w,test="formation"))
            for t in ("local","mixed","fresh"):
                k=f"fork/{stub}/{t}/{c}"
                hist=jobs[k][2]
                want=full[:12] if t!="mixed" else full[:4]+full[6:8]+full[4:6]+full[8:12]
                prompt=jobs[f"direct/{stub}/pre/direct/{c}"][2][-1] if t=="fresh" else full[idx]
                expect(hist==want+(prompt,),"Seventh probe "+k)
                seventh[t].append(score("B",k,p,h,c,writer=w,test=t))
        selected=sorted(p for p,g in by(formation).items() if len(g)==4 and all(r["correct"] for r in g))
        out=dict(formation=counts(formation),selected=selected)
        src.extend(formation)
        for t,rows in seventh.items():
            out[t]=counts(rows)
            src.extend(rows)
        out["new_minus_local"]=paired(seventh["fresh"],seventh["local"],4)
        detail[w]=out
    write_csv("B-history-checks.csv",src)
    selected_rows=defaultdict(list)
    with (OUT/"B-handoff-slots.csv").open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["stage"]=="pre" and row["arm"] in ("participant","observer"):
                if int(row["p"]) in detail[row["writer"]]["selected"]:
                    selected_rows[row["arm"]].append({k:int(v) if v.isdigit() else v for k,v in row.items()})
    results["history_checks"]=detail
    results["selected_sources"]={k:{**counts(v),**opposite(v)} for k,v in selected_rows.items()}


def main():
    global ROOT,OUT
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive",type=Path)
    parser.add_argument("output",type=Path)
    args=parser.parse_args()
    ROOT,OUT=args.archive.resolve(),args.output.resolve()
    expect(not OUT.is_relative_to(ROOT),"Choose an output folder outside the archive")
    OUT.mkdir(exist_ok=True,parents=True)
    load()
    panel_a()
    handoffs()
    quotation()
    tutoring()
    history_checks()
    overlap=roles["A"]&roles["B"]
    common=set(ids[k] for k in roles["A"]) & set(ids[k] for k in roles["B"])
    expect(not common and not overlap,"Overlapping scored observations")
    results["coverage"]={"input_checks":dict(input_checks),"endpoints":{p:len(s) for p,s in roles.items()},
                         "shared_keys":len(overlap),"shared_response_ids":len(common)}
    manifest={s.split("  ",1)[1]:s.split("  ",1)[0] for s in (ROOT/"SHA256SUMS").read_text().splitlines()}
    for f in sorted(files_seen):
        with (ROOT/f).open("rb") as handle:
            expect(hashlib.file_digest(handle,"sha256").hexdigest()==manifest[f],"Unverified input "+f)
    write_csv("inputs.csv",({"file":f,"sha256":manifest[f]} for f in sorted(files_seen)))
    (OUT/"results.json").write_text(json.dumps(results,indent=2,sort_keys=True,allow_nan=False)+"\n",encoding="utf-8")
    print(len(files_seen),"archived input files verified")
    print(results["coverage"])


if __name__=="__main__":
    main()



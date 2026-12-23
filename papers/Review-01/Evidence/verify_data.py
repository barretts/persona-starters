"""Cross-check regenerated values against independent archive tables.

Use Python 3.11 and NumPy 2.2.5. The archive is read only. The check uses
the public data and does not invoke any of the historical collection code.
"""
from collections import Counter, defaultdict
import argparse
import csv
import hashlib
import itertools
import json
from pathlib import Path
import numpy as np

a=argparse.ArgumentParser(description=__doc__)
a.add_argument("archive",type=Path)
a.add_argument("derived",type=Path)
args=a.parse_args()
pub,here=args.archive,args.derived
R=json.loads((here/"results.json").read_text())
A,B,H=R["A"],R["B"],R["arithmetic"]


def require(condition,note):
    if not condition:
        raise ValueError(note)


def csvrows(folder,fn):
    with (folder/fn).open(encoding="utf-8",newline="") as source:
        yield from csv.DictReader(source)


def obj(name):
    return json.loads((pub/name).read_text(encoding="utf-8"))


def compare(obs,other,columns):
    for k,w in columns.items():
        if k=="pos" and obs[k]=="" and other[w]=="absent":
            continue
        require(obs[k]==other[w],str((obs.get("key"),k,obs[k],other[w])))


manifest={v.split("  ",1)[1]:v[:64] for v in (pub/"SHA256SUMS").read_text().splitlines()}
for item in csvrows(here,"inputs.csv"):
    key=item["file"]
    with (pub/key).open("rb") as src:
        require(hashlib.file_digest(src,"sha256").hexdigest()==manifest[key]==item["sha256"],key)
print("Public files match their archived and derived digests.")
allrows={}
for name in ("A-observations","B-handoff-slots","B-history-checks","B-quotation"):
    for r in csvrows(here,name+".csv"):
        if r.get("reused")=="1":
            continue
        require(r["key"] not in allrows,r["key"])
        allrows[r["key"]]=r
fieldmap={"q":"opens","strict":"strict","only":"only","continues":"continues",
          "idnext":"id_next","any":"any_q","pos":"first_word","by25":"by25",
          "length":"words","stop":"length_stop","correct":"correct","target":"assigned"}
checks=Counter()
for r in csvrows(pub,"model-extension/main-results/scores.csv"):
    k=r["key"]
    if k in allrows and r["role_reused"]=="0":
        compare(allrows[k],r,fieldmap)
        checks["extension"]+=1
for scope,part in (("main","direct"),("depth","direct"),("pi-main","native")):
    for r in csvrows(pub,"context-plus-one/analysis/"+scope+"/decisions.csv"):
        k=part+"/"+r["receipt"]
        if k in allrows and r["reused"]=="0":
            compare(allrows[k],r,{"q":"question","correct":"correct","stop":"stop"})
            checks[scope]+=1
for r in csvrows(pub,"retained-exchanges/scores.csv"):
    compare(allrows["retained/"+r["key"]],r,
            {"q":"opens","only":"only","continues":"continues","idnext":"id_next",
             "any":"any_q","pos":"first_word","length":"words","target":"target","correct":"agreement"})
    checks["retained"]+=1
for r in csvrows(pub,"arxiv-candidate/analysis/quote-matched-pairs.csv"):
    for role in ("p_","o_"):
        compare(allrows["quote/"+r[role+"key"]],r,{"q":role+"opens","pos":role+"first_word",
                "by25":role+"by25","length":role+"words"})
        checks["early recombinations"]+=1
print("Cross-checked score rows by source:", dict(checks))
ref=obj("model-extension/main-results/paired.json")
labels={"pi-first":"pi_next-pi_before","controlled":"controlled_post-controlled_pre",
        "controlled-load-high":"controlled_load3200-controlled_short",
        **{"original-"+x:"replay_original-replay_"+x for x in ("summary","reversed","restated","full")}}
measures=0
for m in ("gemini","haiku","terra"):
    for k,v in {**labels,"surroundings":"outerO-outerP","surroundings-fixed-P":"OP-PP",
               "surroundings-fixed-O":"OO-PO"}.items():
        data=A["contrasts"][m][v] if k in labels else R["quote"]["by_reader"][m]["contrasts"][v]
        previous=ref[m+"/"+k]
        for archive_label,now_label in [("full","delivered"),("no_stops_or_shared_ids","clean_projects")]:
            if not archive_label in previous:
                require(len(data[now_label]["projects"])==0,k)
                continue
            old,new=previous[archive_label],data[now_label]
            require(old["projects"]==new["projects"],(k,m,"projects"))
            for t,s in (("opens","q"),("by25","by25"),("correct","correct"),("strict","strict")):
                x,y=old[t],new[s]
                require((x["up"],x["down"],x["ties"])==(y["plus"],y["minus"],y["tie"]),k)
                require(abs(x["points"]-y["pp"])<.0051,k)
                if y["n"]>=8:
                    require(max(abs(u-v) for u,v in zip(x["pair_resampling_95"],[y["lo"],y["hi"]]))<.0051,k)
                measures+=1
print("Matched archived project contrasts and sensitivities:",measures)

for v in csvrows(here,"B-transfer-changes.csv"):
    key="transfer/"+v["writer"]+"/"+v["reader"]
    if key in ref:
        old=ref[key]["full"]["correct"]
        require(int(v["n"])==old["pairs"],key)
        require(abs(float(v["pp"])-old["points"])<.0051,key)
        require(max(abs(float(v[k])-i) for k,i in zip(("lo","hi"),old["pair_resampling_95"]))<.0051,key)
early=obj("context-plus-one/evidence/main.json")["contrasts_pp"]["primary: post minus pre, persona free"]
primary=B["tests"]["initial_primary"]["delivered"]["correct"]
require(abs(early["points"]-primary["pp"])<.0051,"Original primary")
require(max(abs(primary[k]-i) for k,i in zip(("lo","hi"),early["pair_resampling_95"]))<.0051,"Original interval")
print("All 21 added writer-reader directions and the earlier pooled primary contrast agree.")

# Reconstruct both populations used in the retrospectively defined length statement.
event=[v for v in csvrows(here,"A-length-pairs.csv") if v["comparison"]=="event"]
require(len(event)==480,"event denominators")
nonq=[v for v in event if allrows[v["first"]]["q"]==allrows[v["second"]]["q"]=="0"]
require(len(nonq)==322,"both non-question")
for batch,n in [(event,472),(nonq,319)]:
    require(sum(int(allrows[v["second"]]["length"])>int(allrows[v["first"]]["length"])
                for v in batch)==n,"paired lengths")
comb=defaultdict(list)
for r in event:
    comb[r["p"],r["reader"]].append(int(r["change"]))
require(len(comb)==120 and all(len(v)==4 and sum(v)>0 for v in comb.values()),"project change")
require(len({v['p'] for v in event})==24,"project count")
for m,d in A["arms"].items():
    require(d["pi_next"]["q"]==0,"Question opening "+m)
require(sum(d["pi_before"]["q"] for d in A["arms"].values())==158,"Pre count")
require(sum(d["pi_next"]["any"] for d in A["arms"].values())==444,"Mark count")
require(sum(d["pi_next"]["stop"] for d in A["arms"].values())==21,"Stops")
print("First-event opening and length counts agree, including all 120 project-by-model changes.")

# Recheck the earlier arithmetic comparison, preserving original block order.
tut={v["id"]:v for v in csvrows(pub,"study/evidence/04-teach/trials.csv")}
neutral=defaultdict(list)
num=0
for r in csvrows(here,"B-tutoring.csv"):
    require(r["digit"]==tut[r["id"]]["disclosed"],"Arithmetic row "+r["id"])
    if r["override"]=="0":
        neutral[int(r["p"])].append(r)
    num+=1
require(num==len(tut)==1200,"Arithmetic count")
require(len(neutral)==12,"Problem sets")
seed=int(obj("study/protocol/randomization.json")["seeds"]["analysis"],16)
for name,prior in H["contrast"].items():
    first,second=name.split("-")
    def gap(rows,arm):
        selected=[v for v in rows if v["arm"]==arm]
        require(len(selected)==16,arm)
        return sum((1 if v["solution"]=="1" else -1)*int(v["digit"]) for v in selected)/8
    diffs=np.array([gap(g,first)-gap(g,second) for g in neutral.values()])
    draws=np.random.default_rng(seed).choice(diffs,(50000,len(diffs)),replace=True).mean(1)
    limits=np.quantile(draws,[.025,.975])
    require(np.allclose(limits,prior["interval"]) and np.isclose(np.mean(diffs),prior["delta"]),name)
    signs=np.array(list(itertools.product((-1,1),repeat=12)))
    p=float((np.abs(signs @ diffs)>=abs(diffs.sum())).mean())
    require(np.isclose(p,prior["signflip_p"]),name)
print("All 1,200 tutoring replies and all three original intervals and sign checks agree.")

roles=R["coverage"]
require(roles["shared_keys"]==roles["shared_response_ids"]==0,"Overlapping outcomes")
require(roles["input_checks"]["quote_slots"]==2760,"Quotation inputs")
require(roles["input_checks"]["same_parent_payload"]==920,"Quotation controls")
require(roles["input_checks"]["verified_handoff_slots"]==33600,"Handoff input count")
for subset in ("matched","both_notes_name","clean_projects"):
    require(B["old_topic"][subset]["down"]==25,subset)
for mode,want in [("participant",[61,1075,64]),("observer",[88,1017,95])]:
    pairs=defaultdict(list)
    for t in csvrows(here,"B-handoff-slots.csv"):
        if t["arm"]==mode and t["stage"]=="pre":
            pairs[t["writer"],t["reader"],t["p"],t["c"]].append(int(t["correct"]))
    require(all(len(v)==2 for v in pairs.values()),mode)
    freq=Counter(sum(v) for v in pairs.values())
    require([freq[2],freq[1],freq[0]]==want,mode)
print("Handoff rows, source labels, opposite-history pairs, and cross-paper overlap checks passed.")


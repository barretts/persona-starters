"""Typeset the numerical tables from the offline analysis. No external packages."""
import argparse, csv, json
from pathlib import Path
from statistics import median
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument("data",type=Path)
parser.add_argument("output",type=Path)
args=parser.parse_args()
R=json.loads((args.data/"results.json").read_text())
A,B,Q,T=R["A"],R["B"],R["quote"]["by_reader"],R["arithmetic"]
M=("sonnet","mini","gemini","terra","haiku")
Aout,Bout=[],[]

def fmt(n):
    return r"\notreached" if n is None else f"{n:g}" if abs(n)<1000 else f"{n:,}"

def change(s,places=2):
    def num(v):
        return f"{v:+.{places}f}" if v else f"{v:.{places}f}"
    return "$"+num(s["pp"])+r"\;["+num(s["lo"])+r",\, "+num(s["hi"])+"]$"

def pair(g,h,k):
    return fmt(g[k])+r" $\to$ "+fmt(h[k])

def rows(target,name,body):
    lines=[r"\newcommand{\rows"+name+"}{%"]
    for row in body:
        lines.append(row if type(row)==str else " & ".join(str(c) for c in row)+r" \\")
    lines.append("}")
    target.append("\n".join(lines))

def sectionA():
    pi,late,control,thresholds,restore,order,length,turns,checks=([] for _ in range(9))
    for m in M:
        name=m.title()
        arm=A["arms"][m]
        test=A["contrasts"][m]
        pre,post=arm["pi_before"],arm["pi_next"]
        cur=test["pi_next-pi_before"]
        v=cur["delivered"]["q"]
        pi.append((name,pair(pre,post,"q"),change(v),pair(pre,post,"any"),pair(pre,post,"pos")))
        later,second=arm["pi_later"],arm["pi_second"]
        late.append((name,later["q"],fmt(later["length"]),later["stop"],second["q"],fmt(second["length"]),second["stop"]))
        length.append((name,fmt(pre["length"]),fmt(post["length"]),fmt(A["lengths"]["event"][m]["median_change"]),
                       change(A["lengths"]["event"][m]["mean_change_interval"],1),cur["later_when_both"],cur["both_marked"]))
        e,f=arm["controlled_pre"],arm["controlled_post"]
        v=test["controlled_post-controlled_pre"]["delivered"]["q"]
        control.append((name,f["n"],pair(e,f,"q"),change(v),pair(e,f,"length"),pair(e,f,"pos")))
        loads=[arm["controlled_"+x+"_eight"] for x in ("short","pre","load640","load3200")]
        thresholds.append([name]+[str(t["q"]) for t in loads]+[fmt(t["length"]) for t in loads])
        arms=[arm["replay_"+x] for x in ("full","summary","original","reversed","restated")]
        original,reversed_=arms[2:4]
        restore.append([name]+[t["q"] for t in arms]+[change(test["replay_original-replay_summary"]["delivered"]["q"])])
        order.append([name,original["correct"],reversed_["correct"],change(test["replay_original-replay_reversed"]["delivered"]["correct"]),
                      change(test["replay_original-replay_reversed"]["delivered"]["q"])])
        turns.append([name]+[fmt(t["length"]) for t in arms]+[A["lengths"]["replay"][m]["down"],
                      A["lengths"]["reverse"][m]["down"],A["lengths"]["declarative"][m]["down"]])
        checks.append([name,pre["q_if_q"],pre["q_if_other"],pre["correct"],pre["strict"],
                       A["controls"][m]["conditional"]["correct"],A["controls"][m]["empty"]["q"]])
    for k,v in zip(("Pi","Later","Controlled","Inventory","Restored","Order","Words","ReplayLength","Checks"),
                   (pi,late,control,thresholds,restore,order,length,turns,checks)):
        rows(Aout,k,v)

def sectionB():
    primary,exterior,quote,detail,clean,assignment=([] for _ in range(6))
    for k,name in [("initial","Initial four"),("extension","Added 21"),("combined","All 25")]:
        v=B["handoffs"][k]
        p,q=v["pre_participant"],v["post_participant"]
        c=B["tests"][k+"_primary"]["delivered"]["correct"]
        primary.append((name,f'{p["correct"]:,}/{p["n"]:,}',f'{q["correct"]:,}/{q["n"]:,}',c["n"],change(c)))
    for k,name in [("pre_participant","In role"),("pre_observer","Observer"),
                   ("post_participant","In role, record"),("post_observer","Observer, record")]:
        v=B["handoffs"]["combined"][k]
        assignment.append((name,fmt(v["n"]),fmt(v["q"]),fmt(v["correct"]),v["both"],fmt(v["same"]),
                           v["reversed"],v["incomplete"],v["stop"]))
    for m in M:
        v=Q[m]["arms"]
        x=Q[m]["contrasts"]["outerO-outerP"]
        s=x["delivered"]
        a,b=v["outerP"],v["outerO"]
        quote.append([m.title()]+[v[t]["q"] for t in ("PP","OP","PO","OO","P","O")]+[change(s["q"])])
        exterior.append([m.title(),pair(a,b,"pos"),pair(a,b,"by25"),pair(a,b,"length"),pair(a,b,"terminal")])
        detail.append([m.title(),change(Q[m]["contrasts"]["insideO-insideP"]["delivered"]["q"]),
                       change(s["correct"]),s["q"]["plus"],s["q"]["tie"],s["q"]["minus"]])
        clean.append([m.title(),a["stop"]+b["stop"],a["repeat"]+b["repeat"],
                      x["clean_projects"]["q"]["n"],change(x["clean_projects"]["q"]),change(s["strict"])])
    for k,v in zip(("Primary","Positions","Quotes","Effects","Clean","Assignments"),
                   (primary,exterior,quote,detail,clean,assignment)):
        rows(Bout,k,v)
    sources=[]
    for m in M:
        g=R["history_checks"][m]
        sources.append([m.title()]+[g[s]["correct"] for s in ("formation","local","mixed","fresh")]+[change(g["new_minus_local"]["correct"])])
    rows(Bout,"Source",sources)
    with (args.data/"B-starters.csv").open() as src:
        starters=list(csv.DictReader(src))
    full=[]
    for stage in ("pre","post"):
        for k,title in [("participant","In role"),("project","Project"),
                        ("observer","Observer"),("instruction","In role, instruction"),
                        ("prefix","In role, cut"),("project_instruction","Project, instruction"),
                        ("project_prefix","Project, cut")]:
            obj=B["handoffs"]["combined"][stage+"_"+k]
            notes=[s for s in starters if s["stage"]==stage and s["arm"]==k]
            full.append(["Full" if stage=="pre" else "Record",title,fmt(median(int(t["words"]) for t in notes)),
                         fmt(obj["n"]),obj["q"],fmt(obj["correct"]),fmt(obj["old"]),obj["stop"],fmt(obj["reused"])])
        if stage=="pre":full.append(r"\midrule")
    rows(Bout,"Variants",full)
    arithmetic=[]
    for k,label in [("ordinary","Ordinary"),("starter","Familiarity"),("conditional","Conditional"),
                    ("full","Full history"),("oracle","Explicit rule")]:
        x=T["counts"][k]
        y=T["words_or_numerals"][k]
        def show(a,b):
            return f'{a[b]["shown"]}/{a[b]["n"]}'
        arithmetic.append([label,show(x,"solutions"),show(x,"hints"),"$"+f"{x['gap']*100:+.1f}"+"$",
                           show(y,"solutions"),show(y,"hints")])
    rows(Bout,"Tutor",arithmetic)

sectionA()
sectionB()
for name,items in [("Compaction",Aout),("Handoffs",Bout)]:
    folder=args.output/name
    folder.mkdir(exist_ok=True,parents=True)
    (folder/"tables.tex").write_text("\n\n".join(items)+"\n",encoding="utf-8")


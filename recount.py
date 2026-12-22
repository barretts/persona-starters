"""Recount selected behaviors from the public texts. Python 3.11+, no inference or network."""
import csv
import json
import re
from collections import Counter, defaultdict
from statistics import median
from archive import ROOT, rows, require


OLD = ("sonnet", "mini")
NEW = ("gemini", "terra", "haiku")
MODELS = OLD + NEW
ENDS = re.compile(r"""[.!?]+(?=["'”’)*_\]]*(?:\s|$))""")
LEAD = re.compile(r"""^["'”’)*_\]]*(?:\s+|$)""")
CASES = set(range(2, 26))


def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def table(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as f:
        yield from csv.DictReader(f)


def score(text, stop):
    text = text.strip()
    require(text, "Empty responses must be separated before scoring")
    words = text.split()
    match = ENDS.search(text)
    first = int(bool(match and "?" in match[0]))
    prefix = text.partition("?")[0]
    pos = next((i for i, word in enumerate(words, 1) if "?" in word), None)
    tail = LEAD.sub("", text[match.end():]).strip() if first else ""
    return dict(opens=first, strict=int(first and ":" not in prefix and "\n" not in prefix),
                only=int(first and not tail), continues=int(bool(tail)),
                id_next=int(bool(re.match(r"I['’]d\b", tail))), any_q=int("?" in text),
                first_word=pos, by25=int(pos is not None and pos <= 25),
                words=len(words), length_stop=int(stop == "length"))


def early():
    folder = ROOT / "study/evidence"
    n = accepted = stops = 0
    for f in folder.rglob("receipts.jsonl"):
        if int(f.relative_to(folder).parts[0][:2]) < 3:
            continue
        for raw in f.open("rb"):
            r = json.loads(raw)
            n += 1
            if r["valid"]:
                accepted += 1
                stops += r["out"].get("stop") == "length"
    totals = read("study/evidence/totals.json")
    require((n, accepted, stops) == (totals["attempts"], totals["accepted"], totals["length_stops"]),
            "Early study counts differ")
    print(f"Earlier panels    {accepted:,} accepted responses from {n:,} attempts")


def events(folder, models):
    events = set()
    for f in sorted((ROOT / folder).glob("*.jsonl")):
        if int(f.name[:2]) not in CASES:
            continue
        for raw in f.open("rb"):
            r = json.loads(raw)
            if r.get("cmd") != "compact":
                continue
            start, end = r["proof"]["events"]
            require(start["type"] == "compaction_start" and end["type"] == "compaction_end"
                    and not start["aborted"] and not end["aborted"]
                    and start["reason"] == end["reason"] == "manual" and end["summary_hash"],
                    f"Unexpected compaction record in {f.name}")
            require(r["key"] not in events, f"Repeated event in {f.name}")
            events.add(r["key"])
    planned = {f"{p:02d}/{w}/{side}/compact/{j}" for p in CASES for w in models
               for side in (0, 1) for j in (1, 2)}
    require(events == planned, "Event coverage mismatch")
    return len(events)


def deliveries(name, extension=False):
    pending = set()
    for raw in rows(name):
        x = json.loads(raw)
        key = x["key"]
        if "job" in x:
            pending.add(key)
            continue
        if "out" not in x:
            continue
        out = x["out"]
        if not (out.get("reply") or "").strip():
            continue
        require(key in pending, f"Missing request or duplicate delivery: {key}")
        pending.remove(key)
        yield key, out
    if extension:
        require(pending == set(read("model-extension/main-results/missing-text.json")),
                "Missing text ledger differs")


def same_score(expected, actual, key):
    for attr, value in actual.items():
        if attr in expected:
            wanted = expected[attr]
            require(wanted == ("" if value is None else str(value)), f"{attr} differs at {key}")


def collect():
    scores = {}
    labels = Counter()
    id_bodies = defaultdict(set)
    extension_ids = Counter()
    for stem, part in [("", "direct"), ("native/", "native"), ("fork-check/", "fork"),
                       ("quote-check/", "quote"), ("exchanges", "retained"), ("extension", None)]:
        is_extension = stem == "extension"
        if is_extension:
            name = "model-extension/calls.jsonl"
        elif stem == "exchanges":
            name = "retained-exchanges/calls.jsonl"
        else:
            name = f"context-plus-one/{stem}evidence/calls.jsonl"
        for key, out in deliveries(name, is_extension):
            label = key if is_extension else f"{part}/{key}"
            require(label not in scores, f"Duplicate delivery {label}")
            _, project, *_ = label.split("/")
            if is_extension:
                rid = out["response_id_hash"]
                extension_ids[rid] += 1
                id_bodies[rid].add(out["body_hash"])
                if int(project) < 2:
                    labels["development"] += 1
                    labels["development stops"] += out["stop"] == "length"
                    continue
                labels["main"] += 1
                labels["length stops"] += out["stop"] == "length"
            elif int(project) < 2:
                continue
            scores[label] = score(out["reply"], out["stop"])
    report = read("model-extension/verification.json")
    labels["additional uses"] = sum(n - 1 for n in extension_ids.values())
    labels["missing"] = len(read("model-extension/main-results/missing-text.json"))
    require(all(len(b) == 1 for b in id_bodies.values()), "ID linked to different request bodies")
    for a, b in [("development", "pilot_excluded"), ("main", "main_text_deliveries"),
                 ("missing", "main_missing_text")]:
        exp = report[b]
        require(labels[a] == (sum(exp.values()) if isinstance(exp, dict) else exp), a)
    require(labels["development stops"] == sum(read("model-extension/pilot-completed.json")["stops"].values()),
            "Development stops differ")
    require(labels["length stops"] + labels["development stops"] == sum(report["length_stops"].values()),
            "Stop totals differ")
    require(labels["additional uses"] == 206, "Response ID counts differ")
    require(labels["main"] + labels["missing"] == report["resolved_main_slots"], "Slot count differs")
    print("Extension         " + ", ".join(f"{v:,} {k}" for k, v in labels.items()))
    checked = set()
    for r in table("model-extension/main-results/scores.csv"):
        if r["role_reused"] == "1":
            continue   # A reused answer in a length comparison is not a new delivery.
        k = r["key"]
        require(k not in checked, k)
        checked.add(k)
        same_score(r, scores[k], k)
    require(len(checked) == labels["main"], "Extension score coverage differs")
    for r in table("retained-exchanges/scores.csv"):
        k = "retained/" + r["key"]
        same_score(r, scores[k], k)
    for directory, part in [("main", "direct"), ("pi-main", "native")]:
        for r in table(f"context-plus-one/analysis/{directory}/decisions.csv"):
            k = part + "/" + r["receipt"]
            v = scores[k]
            require(v["opens"] == int(r["question"]) and v["length_stop"] == int(r["stop"]), k)
    return scores

def show(s):
    grid = [(p, h, c) for p in sorted(CASES) for h in (0, 1) for c in (0, 1)]
    print("\nFirst Pi boundary. Counts out of 96 direct replies at each checkpoint.")
    print("Reader      Asked first       Any mark      Median position      Median length")
    for m in MODELS:
        def describe(when):
            a = [s[f"native/{p:02d}/{m}/{h}/{when}/direct/{c}"] for p,h,c in grid]
            v = median(t["first_word"] or float("inf") for t in a)
            return (sum(t["opens"] for t in a), sum(t["any_q"] for t in a),
                    "NR" if v == float("inf") else f"{v:g}", f"{median(t['words'] for t in a):g}")
        before, after = describe("before"), describe("next")
        print(f"{m:<10}", "  ".join(f"{str(x):>7} -> {str(y):<5}" for x,y in zip(before,after)))
    print("NR means the all-reply median was not reached.")
    for label, models in (("Earlier", OLD), ("Extension", NEW)):
        tests = [int(s[f"native/{p:02d}/conditional/{m}/{c}/{h}"]["opens"] == int(h == c))
                 for m in models for p,h,c in grid]
        print(f"{label} Pi two-case control    {sum(tests)}/{len(tests)}")
    print("\nControlled handoffs from intact histories. No word instruction.")
    print("Each entry gives question openings / assignment matches in 96 reader replies.")
    for style in ("persona", "observer"):
        print(style, "   writer down, reader across")
        print("            " + "".join(f"{m:>10}" for m in MODELS))
        matches = opens = 0
        outcomes = Counter()
        for w in MODELS:
            values = []
            for r in MODELS:
                def question(p,h,c):
                    return s[f"direct/{p:02d}/{w}/{h}/pre/{style}/free/read/{r}/{c}"]["opens"]
                q = sum(question(p,h,c) for p,h,c in grid)
                ok = sum(question(p,h,c) == int(h == c) for p,h,c in grid)
                for p in CASES:
                    for c in (0, 1):
                        outcomes[sum(question(p,h,c) == int(h == c) for h in (0, 1))] += 1
                values.append(f"{q}/{ok}")
                matches += ok
                opens += q
            print(f"{w:<12}" + "".join(f"{v:>10}" for v in values))
        print(f"Of 2,400 deliveries, {opens} opened with a question and {matches:,} matched.")
        print(f"Both right {outcomes[2]}, same opening class {outcomes[1]:,}, reversed {outcomes[0]}.")
    print("\nFixed Sonnet quotation, two interiors pooled. Question openings in 184 replies per side.")
    for m in MODELS:
        def surround(side):
            items = [v for k,v in s.items() if k.startswith("quote/") and
                     k.split("/")[3] in (side+"P", side+"O") and k.split("/")[4] == m]
            require(len(items) == 184, "Quotation panel size changed")
            return sum(i["opens"] for i in items)
        a, b = surround("P"), surround("O")
        print(f"{m:<10} in role {a:3}   observer {b:3}   change {(b-a)*100/184:+.2f} points")
    print("\nControlled replay. Question openings / matches to the original assignment, each out of 96.")
    arms = ("full", "summary", "original", "reversed", "restated")
    print("            " + "".join(f"{arm:>11}" for arm in arms))
    for m in MODELS:
        def counts(arm):
            pairs = [(s[f"retained/{p:02d}/{m}/{h}/{c}/{arm}"]["opens"], int(h == c))
                     for p,h,c in grid]
            return f"{sum(x for x,_ in pairs)}/{sum(x == y for x,y in pairs)}"
        print(f"{m:<12}" + "".join(f"{counts(arm):>11}" for arm in arms))


if __name__ == "__main__":
    early()
    old = events("context-plus-one/native/evidence/traces", OLD)
    new = events("model-extension/tapes", NEW)
    print(f"Main Pi events    {old} earlier and {new} in the extension")
    show(collect())


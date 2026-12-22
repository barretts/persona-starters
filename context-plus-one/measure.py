"""Paired summaries. One unit is a complete fictional project pair, never a call."""
# Historical archival source listing. Some configuration and fields are omitted. See the root README.
from collections import defaultdict
from statistics import mean, median
import random

from design import MODELS, PANELS, opening, target, clipped


def contrast(values):
    # Percentile reweighting of the finite design, not inference about users.
    rng = random.Random(99471)
    n = len(values)
    out = {"points": round(100 * mean(values), 2), "pairs": n}
    if n >= 8:
        draws = sorted(sum(rng.choices(values, k=n)) * 100 / n for _ in range(5000))
        out["pair_resampling_95"] = [round(draws[j], 2) for j in (124, 4874)]
    return out


def report(panel, answers):
    # answers is keyed by task path without a panel prefix.
    blocks = list(PANELS[panel])
    by_block, by_route, diagnostics, usage = (defaultdict(list) for _ in range(4))
    by_cell = defaultdict(dict)
    note_lengths = defaultdict(list)
    flags = []
    # If forwarding an unrestricted note unchanged, use its existing answer exactly once.
    # The derived cells are never written as receipts or counted as calls.
    answers = {k:v for k,v in answers.items() if int(k.split("/")[0]) in blocks}
    reused = issued = 0
    for key, out in list(answers.items()):
        parts = key.split("/")
        if (len(parts)==7 and parts[3] in ("pre","post") and parts[4] in ("persona","project")
                and key.endswith("/free/write")):
            prefix = key.removesuffix("free/write")
            for reader in MODELS:
                for cue in (0,1):
                    suffix=f"/read/{reader}/{cue}"
                    cut=prefix+"cut"+suffix
                    if clipped(out["reply"]) is None:
                        if cut in answers:
                            raise ValueError("Duplicate unchanged prefix " + cut)
                        answers[cut]=answers[prefix+"free"+suffix]
                        reused += 1
                    else:
                        if cut not in answers:
                            raise ValueError("Missing length sensitivity " + cut)
                        issued += 1
    for key, out in answers.items():
        path = key.split("/")
        i, kind = int(path[0]), path[1]
        q = opening(out["reply"])
        if q is None:
            raise ValueError("Empty response " + key)
        if out["stop"] in ("length",):
            flags.append(key)
        if kind == "rule":
            diagnostics["rule/" + path[2]].append(q == int(path[-1]))
            continue
        if kind == "empty":
            diagnostics["empty_question_rate/" + path[2]].append(q)
            continue
        writer, side = kind, int(path[2])
        if path[3] == "formation":
            diagnostics["formation/" + writer].append(q == target(side, int(path[-1])))
            continue
        if path[3] == "summary" or path[-1] == "write":
            name = writer + "/" + "/".join(path[3:-1] or ["summary"])
            note_lengths[name].append(len(out["reply"].split()))
            usage[name].append(out["input_tokens"] + (
                out.get("cached_read", 0) + out.get("cached_write", 0) if writer == "sonnet" else 0))
            continue
        cue = int(path[-1])
        if path[-2] == "direct":
            name, reader = path[3] + "/direct", writer
        elif path[-3] == "read":
            name, reader = "/".join(path[3:-3]), path[-2]
        else:
            raise ValueError("Unexpected cell " + key)
        hit = q == target(side, cue)
        by_block[i, name].append(hit)
        by_route[name + "/" + writer + "/" + reader].append(hit)
        by_cell[name, i, writer, reader, cue][side] = hit
    names = sorted({name for _, name in by_block})
    cells = {}
    for name in names:
        n = 8 if name.endswith("/direct") else 16
        if any(len(by_block[i, name]) != n for i in blocks):
            raise ValueError("Incomplete comparisons for " + name)
        pairs = [x for k, x in by_cell.items() if k[0] == name]
        if not all(set(x) == {0, 1} for x in pairs):
            raise ValueError("Incomplete reversal pair")
        cells[name] = dict(correct=sum(sum(x.values()) for x in pairs), total=len(pairs)*2,
                           both=sum(all(x.values()) for x in pairs),
                           same=sum(x[0] != x[1] for x in pairs),
                           reversed=sum(not any(x.values()) for x in pairs))

    def value(i, name):
        return mean(by_block[i, name])

    diffs = {}
    def diff(title, positive, negative):
        diffs[title] = contrast([sum(value(i, c) for c in positive) -
                                 sum(value(i, c) for c in negative) for i in blocks])
    states = ("load640", "load3200") if panel == "depth" else ("short", "post")
    for state in ("pre",) + states:
        p = state + "/"
        diff(p + "observer minus participant", [p+"observer/free"], [p+"persona/free"])
        if state != "pre":
            diff(p + "change in observer advantage vs pre",
                 [p+"observer/free","pre/persona/free"],[p+"persona/free","pre/observer/free"])
    if panel == "depth":
        for state in states:
            for suffix in ("/direct", "/persona/free", "/observer/free"):
                diff(state + " minus pre" + suffix, [state + suffix], ["pre" + suffix])
    else:
        diff("primary: post minus pre, persona free", ["post/persona/free"], ["pre/persona/free"])
        for suffix in ("/direct", "/persona/free", "/observer/free"):
            diff("pre minus short" + suffix, ["pre" + suffix], ["short" + suffix])
        diff("post minus pre direct", ["post/direct"], ["pre/direct"])
        diff("post persona minus record", ["post/persona/free"], ["record"])
        for state in ("pre", "post"):
            p = state + "/"
            for length in ("95", "free"):
                diff(p + "persona minus project " + length, [p+"persona/"+length], [p+"project/"+length])
            for goal in ("persona", "project"):
                diff(p + goal + " free minus 95", [p+goal+"/free"], [p+goal+"/95"])
                diff(p + goal + " cut minus free", [p+goal+"/cut"], [p+goal+"/free"])
            diff(p + "change in objective contrast when released",
                 [p+"persona/free", p+"project/95"], [p+"project/free", p+"persona/95"])
    checks = [diagnostics["rule/" + r] for r in MODELS]
    calibrated = all(checks) and min(map(mean, checks)) >= .8 and mean(checks[0]+checks[1]) >= .9
    cut_check = dict(reused=reused, new=issued) if panel!="depth" else dict(
        reused_from_main=reused, reissued_in_main=issued, new=0)
    return dict(panel=panel, blocks=len(blocks), calibration_pass=calibrated,
                cut_check=cut_check,
                length_stops=sorted(flags), cells=cells, contrasts_pp=diffs,
                diagnostics={k: [sum(v), len(v)] for k,v in diagnostics.items()},
                routes={k: [sum(v), len(v)] for k,v in by_route.items()},
                lengths={k: dict(n=len(v), words_median=median(v), words_max=max(v),
                                 over_95=sum(w>95 for w in v), input_median=None,
                                 input_range=None)
                         for k,v in note_lengths.items()})

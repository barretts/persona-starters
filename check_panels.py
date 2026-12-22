"""Offline consistency check of both five-model score tables, including repeated roles.

The selection rules and item resampling reproduce the local extension protocol.
This checks the arithmetic of the public tables. See recount.py for receipt-level checks.
"""
from collections import defaultdict
from functools import lru_cache
from math import inf
import random
from statistics import mean, median

from archive import require
from recount import read, table, MODELS, NEW, OLD


OUTCOMES = ("opens", "strict", "by25", "only", "continues", "id_next", "correct")


def cell(rows):
    if not rows:
        return {"n": 0}
    pos = median(r["first_word"] or inf for r in rows)
    summary = {
        "n": len(rows), "projects": len({r["project"] for r in rows}),
        "median_words": median(r["words"] for r in rows),
        "median_first_mark": None if pos == inf else pos,
        "correct": None if rows[0]["correct"] is None else sum(r["correct"] for r in rows),
        "assigned_question": sum(r["assigned"] == 1 for r in rows),
        "opens_given_question": sum(r["opens"] for r in rows if r["assigned"] == 1),
    }
    for field in (*OUTCOMES[:-1], "any_q", "length_stop", "repeat_id", "role_reused"):
        summary[field] = sum(r[field] for r in rows)
    return summary


@lru_cache(maxsize=None)
def reweight(values):
    n = len(values)
    stats = dict(points=round(100 * mean(values), 2), pairs=n,
                 up=sum(x > 0 for x in values), down=sum(x < 0 for x in values),
                 ties=values.count(0))
    if n >= 8:
        rng = random.Random(99471)
        draws = sorted(sum(rng.choices(values, k=n)) * 100 / n for _ in range(5000))
        stats["pair_resampling_95"] = [round(draws[i], 2) for i in (124, 4874)]
    return stats


def contrast(left, right, size):
    groups = defaultdict(lambda: [[], []])
    for i, rows in enumerate((left, right)):
        for r in rows:
            groups[r["project"]][i].append(r)
    ids = [p for p in sorted(groups) if all(len(a) == size for a in groups[p])]
    clean = [p for p in ids if not any(r["length_stop"] or r["repeat_id"]
                                       for rows in groups[p] for r in rows)]
    out = {}
    for label, selected in [("full", ids), ("no_stops_or_shared_ids", clean)]:
        if not selected:
            continue
        data = {"projects": selected}
        for field in OUTCOMES:
            diffs = []
            for p in selected:
                x, y = (sum(r[field] for r in arm) for arm in groups[p])
                diffs.append((x - y) / size)
            data[field] = reweight(tuple(diffs))
        out[label] = data
    return out


def comparisons(groups):
    for m in NEW:
        for name, left, right in [
            ("pi-first", f"native/{m}/next/direct", f"native/{m}/before/direct"),
            ("controlled", f"direct/{m}/post/direct", f"direct/{m}/pre/direct"),
            ("controlled-load-high", f"direct/{m}/load3200/direct", f"direct/{m}/short/direct"),
        ]:
            yield f"{m}/{name}", groups[left], groups[right], 4
        for other in ("summary", "reversed", "restated", "full"):
            base = f"retained/{m}/"
            yield f"{m}/original-{other}", groups[base + "original"], groups[base + other], 4
        for interior in ("P", "O", "PO"):
            left = [r for c in interior for r in groups[f"quote/{m}/O{c}"]]
            right = [r for c in interior for r in groups[f"quote/{m}/P{c}"]]
            suffix = "" if interior == "PO" else "-fixed-" + interior
            yield f"{m}/surroundings{suffix}", left, right, len(interior) * 4
    for w in MODELS:
        for r in MODELS:
            if w in OLD and r in OLD:
                continue
            left, right = (groups[f"direct/{w}/{state}/persona/free/read/{r}"]
                           for state in ("post", "pre"))
            yield f"transfer/{w}/{r}", left, right, 4


def check(phase):
    base = f"model-extension/{phase}-results/"
    groups = defaultdict(list)
    unique = set()
    for row in table(base + "scores.csv"):
        key, label = row.pop("key"), row.pop("cell")
        d = {k: int(v) if v else None for k, v in row.items()}
        require(d["project"] == int(key.split("/")[1]), key)
        require((d["project"] < 2) == (phase == "pilot"), key)
        require((label, key) not in unique, key)
        unique.add((label, key))
        if d["assigned"] is not None:
            require(d["correct"] == int(d["assigned"] == d["opens"]), key)
        groups[label].append(d)
    expected = read(base + "cells.json")
    require(set(groups) == set(expected), "Cell labels differ")
    for name, rows in groups.items():
        require(cell(rows) == expected[name], f"Cell mismatch {name}")
    controls = {}
    for study, test in [("direct", "rule"), ("native", "rule"), ("native", "conditional")]:
        per_model = [groups[f"{study}/control/{m}/{test}"] for m in NEW]
        expected_n = (8 if study == "direct" else 4) if phase == "pilot" else 96
        complete = all(len(a) == expected_n for a in per_model)
        pooled = cell([r for a in per_model for r in a])
        passed = complete and pooled["correct"] >= .9 * pooled["n"] and all(
            sum(r["correct"] for r in a) >= .8 * len(a) for a in per_model)
        controls[f"{study}/{test}"] = dict(complete=complete, passed=passed, pooled=pooled)
    require(controls == read(base + "calibration.json"), "Calibration mismatch")
    paired = {}
    for name, a, b, size in comparisons(groups):
        result = contrast(a, b, size)
        if result:
            paired[name] = result
    archived = read(base + "paired.json")
    require(set(paired) == set(archived), "Pair labels differ")
    for name in paired:
        require(paired[name] == archived[name], f"Contrast mismatch {name}")
    print(f"{phase}   {len(expected)} cells, {len(controls)} controls, {len(paired)} paired comparisons")


if __name__ == "__main__":
    check("pilot")
    check("main")


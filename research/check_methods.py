"""Read existing NamedMethods records without running an evaluation.

Usage: python3 research/check_methods.py REFERENCE_DIRECTORY
Requires the two revisions below in the local Git object store. No network,
model, checkout change, participant material, or transcript export is needed.
"""
import csv
import io
import json
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean

AUGUST = "93f7804efdf952d841d42aa0d4ee950d94ecfdb2"
NOVEMBER = "10e5c7a23ff2ceabe4b9245edd5241dc3472cd13"
EVIDENCE = "docs/experiments/evidence"
FEATURES = f"{EVIDENCE}/compression-decomposition-20260801"
CELLS = f"{EVIDENCE}/second-order-20260731/primary-cells"


def main(repository):
    def git(*args):
        return subprocess.check_output(
            ["git", "-C", str(repository), *args], text=True, encoding="utf-8"
        )

    def table(name):
        tsv = git("show", f"{AUGUST}:{FEATURES}/{name}-features.tsv")
        return list(csv.DictReader(io.StringIO(tsv), delimiter="\t"))

    ladder = table("ladder")
    section = table("section")
    counts = Counter(row["condition"] for row in ladder)
    if counts != {arm: 65 for arm in ("C0", "C1", "C2", "C2f", "C3")}:
        raise ValueError(f"Unexpected upstream counts {counts}")
    upstream = {r["cellId"] + ".json": r for r in ladder}
    by_id = {r["cellId"]: r for r in section}
    paths = git("ls-tree", "-r", "--name-only", AUGUST, CELLS).splitlines()
    if (len(upstream), len(section), len(by_id), len(paths)) != (325, 60, 60, 60):
        raise ValueError("Expected 325 upstream features and 60 unique downstream records")
    pairs = defaultdict(dict)
    files_seen = set()
    for path in paths:
        cell = json.loads(git("show", f"{AUGUST}:{path}"))
        row = by_id[Path(path).stem]
        source = upstream[cell["upstreamFile"]]
        if cell["excluded"] or cell["upstreamFile"] in files_seen:
            raise ValueError(f"Excluded cell or reused source in {path}")
        files_seen.add(cell["upstreamFile"])
        if not (
            cell["upstreamFile"] == row["upstreamFile"]
            and cell["arm"] == row["arm"] == source["condition"]
            and cell["task"] == row["task"] == source["task"]
            and str(cell["trial"]) == row["trial"] == source["trial"]
            and str(cell["artifactChars"]) == row["artifactChars"] == source["artifactChars"]
            and str(cell["primary"]) == row["primaryItems"]
            and row["bullets"] == source["bullets"]
        ):
            raise ValueError(f"Record mismatch in {path}")
        pair = pairs[cell["task"]]
        key = (cell["arm"], cell["trial"])
        if key in pair:
            raise ValueError(f"Duplicate trial {path}")
        pair[key] = row

    keys = {(arm, i) for arm in ("C2f", "C3") for i in (1, 2)}
    if len(pairs) != 15 or any(set(pair) != keys for pair in pairs.values()):
        raise ValueError("Expected 15 tasks with two trials of both arms")
    print("Joined 60 records to both saved feature tables across 15 tasks.")
    print("Field             C2f       C3   Mean C2f-C3   C3 higher (tasks)")
    for field in ("artifactChars", "bullets", "primaryItems"):
        values = {
            arm: [mean(int(pair[arm, i][field]) for i in (1, 2)) for pair in pairs.values()]
            for arm in ("C2f", "C3")
        }
        diffs = [a - b for a, b in zip(values["C2f"], values["C3"])]
        print(f"{field:<14}{mean(values['C2f']):8.2f}{mean(values['C3']):9.2f}"
              f"{mean(diffs):14.3f}{sum(d < 0 for d in diffs):12d}/15")
    print("This checks the joins and arithmetic, not the original text extraction or causality.")
    for name in ("instrument-pilot-20260801/gate-2-audited-report.json",
                 "instrument-pilot-replacement-20260801/pilot/gate-2-report.json"):
        pilot = json.loads(git("show", f"{NOVEMBER}:{EVIDENCE}/{name}"))
        misses = pilot["failedCoordinates"]
        match = next(r for r in misses if r["gateId"].startswith("matched-beats-mismatch"))
        denom = pilot["denominator"]
        print(name.split("/")[0], pilot["verdict"], denom["conversations"], "conversations,",
              f"{match['observed']['directionalTemplates']}/{denom['independentScenarioTemplates']}",
              "templates favored the matching expert over the mismatched one.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Supply the path to the NamedMethods checkout.")
    main(Path(sys.argv[1]))

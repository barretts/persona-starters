> Historical record. The [public archive](../README.md) describes the available files and current offline checks. Original verification and release instructions refer to the earlier private copies.

# A Considerable Resemblance
*Persona Starters Across Sessions and Tasks*

[Read the working paper](A-Considerable-Resemblance.pdf) · [See one pair of replies](Pair.md) · [Inspect results and limitations](Results.md) · [Open the manuscript source](manuscript/main.tex)

A project can end while someone still wants to work with the same collaborator. What would help that way of working return on a different task?

The study found a difference worth keeping in view. A model could change **when** it asked a question almost completely while still asking one in every reply. The same change could occur in both of two opposite histories, leaving a test of **which assistant** came first almost unchanged. In a follow-up, text around a proposed prompt changed one reader's first move far more than swapping the text inside it.

The opening of the paper distinguishes project continuity from persona continuity. The first three experiments concern how a user wanted help. Experiment 4 holds the scripted user turns fixed and changes the assistant's contribution. The empirical material contains no private research dialogue. The human study is a proposal. No subjective judgment of familiarity is inferred from model outputs.

## Reading the evidence

| Question | Design | Evidence |
| --- | --- | --- |
| What changes when a record replaces earlier messages? | [Controlled protocol](PROTOCOL.md) | [Main](evidence/main.json) · [Routes](analysis/main/routes.csv) · [Development only](analysis/pilot/Review.md) |
| Does adding inventory material have the same effect? | Nested lengths in the same eight projects | [Load table](analysis/depth/matched-load.csv) · [Report](evidence/depth.json) |
| What happens on the first request after a real host event? | [Pi procedure](native/NATIVE.md) · [Identity review](native/IDENTITY.md) | [Results](native/evidence/main.json) · [Events](native/evidence/traces) · [Shared responses](native/evidence/main-identity.json) |
| Did the assistant simply keep alternating? | [Forks at the seventh decision](fork-check/PLAN.md) | [Matched comparisons](fork-check/evidence/main.json) |
| What if someone copies only the suggested prompt? | [Quotation swaps](quote-check/PLAN.md) | [Results](quote-check/evidence/main.json) · [Sensitivity](analysis/quote-shared.json) |


**Calibration.** The new controlled panel passed its simple controls. The native study passed its simple controls but fell below the 90% pooled threshold on its conditional control, with 171/192 correct. Its transfer comparison remains inconclusive. The original editorial calibration is a third, separate check. See [the detailed results](Results.md) for the denominators and scope.

## Historical reproduction record

From this directory on macOS or Linux with Python 3.11, run the following. It uses the standard library, reads the captured results and makes no model calls. The SDK is unnecessary for the default audit.

```sh
python3.11 -B reproduce.py
```

The audit checks packaged digests if present, reconstructs the scheduled requests, verifies client request bodies, reads the native event chains, recalculates the scores and the sensitivity comparisons, and reconciles the four ledgers. It also checks the literal case study and generated tables. Replaying observations cannot reproduce the internal sampling process at a provider.

To examine another pair, change the two-digit block, models or number of ideas. The cell names are in the [controlled table](analysis/main/cells.csv) and [Pi table](analysis/pi-main/cells.csv). The source and reader must be the same model for a direct comparison.

```sh
python3.11 -B inspect_pair.py --block 02 --cell pre/persona/free --writer sonnet --reader mini --ideas 1 --full
python3.11 -B inspect_pair.py --panel pi-main --block 02 --cell next/active --writer sonnet --reader sonnet --ideas 2
```

For an additional offline check with the exact original Pi 1.4.0 build and Node 22.23.1, set `PI_RUNTIME` to the directory containing its `node_modules`. Then use `python3.11 -B native/reviewed.py pilot --sdk` and `python3.11 -B native/reviewed.py main --sdk`. These re-run the host's session operations with the saved replies. No credential is passed to Pi. The original native pilot stopped at a global response-ID check. The reviewed runner preserves that stop, validates shared deliveries and tests the original writer criterion. Do not use a live flag for reproduction.


## Manuscript and earlier edition

The [build notes](manuscript/README.md) cover the two figures and the LaTeX source. The source-only archive is for reviewing or typesetting the paper. The larger reproduction archive includes the unchanged earlier study packet in the `previous` directory, with its own offline instructions. In the project workspace the earlier releases retain their original names and locations. This edition is a working draft awaiting human authorship and publication review. It has not been submitted.

> Historical record. The [public archive](../README.md) describes the available files and current offline checks. Original verification and release instructions refer to the earlier private copies.

# A Considerable Resemblance

*How Summaries and Handoffs Can Change an Assistant’s First Move*

[Read the 16-page working paper](A-Considerable-Resemblance.pdf) · [Open the LaTeX source](tex/main.tex) · [Inspect the examples](analysis/examples.json) · [Check the chronology](analysis/timeline.csv)

This third edition reorganizes the completed studies around two decisions. What does a model see after a conversation is condensed? What does a fresh reader see when someone copies a recommended prompt with or without the text around it?

On pages 3–5, the source assistant answers a new problem on branches of an existing interaction. On pages 5–7, a fresh reader answers after receiving a model-written handoff. The quotation swap uses the original full histories from the controlled experiment. It is separate from the Pi event comparison. Page 8 explains why the same opening can be common across two histories and still do little to tell them apart. Page 9 discusses alternative explanations and a possible human test.

No new inference calls or participant judgments were used in this revision. The conversation examples are synthetic study records. The human authorship review and any submission remain open.

## Files for readers

- [Experiment guide](analysis/guide.md) maps the central claims to the prior records, including exceptions and reporting choices.
- [Numerical evidence](analysis/values.csv) links the values used in the manuscript to calculations on the archive.
- [Project differences](analysis/project-effects.csv) gives one row per model, contrast and project, preserving the unit used for the intervals.
- [First-question curves](analysis/first-mark.csv) has the cumulative counts behind Figure 1. [Figure 2](tex/quote-effects.pdf) combines project directions with paired contrasts.
- [Source checks](analysis/sources.md) explains what the cited work contributes to this argument.

## Rebuilding the manuscript

In the source packet, build from the directory containing `main.tex`. In the complete reproduction packet that directory is `tex`.

```sh
tectonic --keep-intermediates main.tex
```

The source packet includes the two finished vector figures, static tables, numerical values, a BibTeX database and a compiled bibliography. It needs no model credentials, raw transcripts or Python to typeset the paper. A locally cached TeX environment can use the additional flag `--only-cached`.

## Verifying the evidence

In the full packet use Python 3.11 or later on macOS or Linux, in the directory containing this README. The first command uses only the standard library. The second also runs the preceding edition's archived offline replay and takes longer.

```sh
python3.11 -B verification/verify.py
python3.11 -B verification/verify.py --replay
```

The default check reads the exact previous evidence archive, verifies its digest and enclosed file lists, reconstructs the key comparisons, checks Pi branch ancestry and compares the resulting files against this revision. The script reads the earlier study archive nested inside that packet to verify the supporting appendix. It operates in a temporary directory. No host needs to be running. The prior package has a separate optional check for those who have the exact Pi SDK build.

The full packet includes the previous reproduction archive under `evidence/`. In the project workspace the verifier finds the preserved sibling archive in `../context-plus-one/distribution/`. You can also supply its location with `--evidence /path/to/archive.zip`. A different archive digest is rejected.

The figures can optionally be checked with `python3.11 -B verification/figures.py` in an environment with ReportLab 4.4.10. The two verification scripts also support `--write` to regenerate derived files in a working copy. Keep the release intact when doing so.

This edition retains the earlier comparison's null or weak results, missed calibration checks and operational exceptions. Reading the old results alongside this paper does not add another independent sample.

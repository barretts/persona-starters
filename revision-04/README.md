> Historical record. The [public archive](../README.md) describes the available files and current offline checks. Original verification and release instructions refer to the earlier private copies.

# A Considerable Resemblance

*How Summaries and Handoffs Can Change an Assistant’s First Move*

[Read the 18-page working paper](A-Considerable-Resemblance.pdf) · [Open the LaTeX source](tex/main.tex) · [Inspect the examples](analysis/examples.json) · [Check the chronology](analysis/timeline.csv)

**Revision 04** adds a retrospective test of when the first question mark appears after a handoff. Mini rarely opened with a question under either surrounding text. The median first mark nevertheless moved from word 29 to word 19.5. Its replies also shortened from a median of 116 words to 25.

[Read the timing analysis](analysis/quotation-timing.md) · [Open Figure 3](tex/handoff-position.pdf) · [PNG](analysis/handoff-position.png) · [Trace all 368 pairs](analysis/quote-matched-pairs.csv)

On pages 3–5, the source assistant answers directly on branches of an existing interaction. On pages 5–8, a fresh reader answers after receiving a handoff. The quotation swap uses full histories from the controlled experiment, separately from the live Pi comparisons. Page 8 pairs the two Mini replies with the new cumulative curves. Page 9 covers the calibration limit. The conclusion is on page 10. Appendix A on page 11 separates the two fixed interiors and the two sensitivity rules.

No new inference calls or participant judgments were used in this revision. The conversation examples are synthetic study records. The human authorship review and any submission remain open.

## Files for readers

- [Experiment guide](analysis/guide.md) maps the central claims to the prior records, including exceptions and reporting choices.
- [Numerical evidence](analysis/values.csv) links the values used in the manuscript to calculations on the archive.
- [Project differences](analysis/project-effects.csv) gives one row per model, contrast and project, preserving the unit used for the intervals.
- [First-question data](analysis/first-mark.csv) gives the cumulative counts behind Figure 1. [Figure 2](tex/quote-effects.pdf) combines project directions with paired contrasts. [Handoff curves](analysis/quote-first-mark.csv) cover all word positions through the longest delivered reply.
- [Source checks](analysis/sources.md) explains what the cited work contributes to this argument.

## Rebuilding the manuscript

In the source packet, build from the directory containing `main.tex`. In the complete reproduction packet that directory is `tex`.

```sh
tectonic --keep-intermediates main.tex
```

The source packet includes the three finished vector figures, static tables, numerical values, a BibTeX database and a compiled bibliography. It needs no model credentials, raw transcripts or Python to typeset the paper. A locally cached TeX environment can use the additional flag `--only-cached`.

## Verifying the evidence

The default verifier calls the [quotation timing module](verification/quote_position.py). In the full packet use Python 3.11 or later on macOS or Linux, in the directory containing this README. The first command uses only the standard library. The second also runs the original studies’ archived offline replay and takes longer.

```sh
python3.11 -B verification/verify.py
python3.11 -B verification/verify.py --replay
```

The default check reads the original sealed evidence archive, verifies its digest and enclosed file lists, reconstructs the key comparisons, checks Pi branch ancestry and compares the resulting files against this revision. The script reads the earlier study archive nested inside that packet to verify the supporting appendix. It operates in a temporary directory. No host needs to be running. The prior package has a separate optional check for those who have the exact Pi SDK build.

The full packet includes the original study reproduction archive under `evidence/`. In the project workspace the verifier finds the preserved sibling archive in `../context-plus-one/distribution/`. You can also supply its location with `--evidence /path/to/archive.zip`. A different archive digest is rejected.

The figures can optionally be checked with `python3.11 -B verification/figures.py` in an environment with ReportLab 4.4.10. The data and figure scripts also support `--write` to regenerate derived files in a working copy. Keep the release intact when doing so.

For a second implementation of the quotation recount, the optional [Node checker](verification/recount.cjs) reads the original JSON Lines file. Run `node verification/recount.cjs /path/to/resemblance/quote-check/evidence/calls.jsonl` after extracting the archive in `evidence/`. In this project workspace the command also works without the file argument. It checks each cumulative value as well as medians, project directions and the two Mini sensitivity subsets. It makes no network requests.

This edition retains the earlier comparison's null or weak results, missed calibration checks and operational exceptions. Reading the old results alongside this paper does not add another independent sample.

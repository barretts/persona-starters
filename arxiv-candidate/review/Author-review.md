> Historical record. The [public archive](../../README.md) describes the available files and current offline checks. Original verification and release instructions refer to the earlier private copies.

# Author review

[Review PDF](../A-Considerable-Resemblance-review.pdf) · [Expanded source](../upload-source/) · [Copy-ready fields](Metadata.md) · [Citation audit](Citation-audit.md) · [Local checks](Checks.md)

**The source builds. The human byline is intentionally empty.** Nothing has been submitted or published.

## What changed from revision 04

- **Pages 1–4.** The title and abstract now put question placement first. The 92/96 to 0/96 result concerns the source model after manual compaction. The earlier controlled reconstruction motivated the prediction. All 11 Mini replies without a question mark immediately after compaction hit the output limit.
- **Pages 5–9.** The exploratory handoff swap was selected after seeing a gap. The 65.76-point increase applies to Sonnet’s opening rate. Both readers reached a mark earlier in the retrospective analysis, alongside shorter replies. The 171/192 conditional calibration remains a miss.
- **Pages 10 and 15–18.** Recognition remains open. The earlier public report supports a hypothesis. I clarified data attribution, the two sensitivity checks and AI assistance, fixed identifiers, and embedded the figure fonts. No new responses were sampled.

## Your decisions

1. Confirm human names, order, affiliation if applicable, consent, full-paper accuracy and the disclosure on page 17. In a copy of [main.tex](../upload-source/main.tex), complete the empty `\author{}` field on line 14. Match the metadata. No affiliation was inferred.
2. Confirm rights, license, declarations, endorsement and submission history. My recommendation is **cs.CL** without an initial cross-list. See [metadata and policy notes](Metadata.md).
3. Rebuild and check the byline, page count and arXiv preview before approval. Use only the edited [four source files](../upload-source). The saved ZIP still has the blank byline. Keep the review PDF, evidence and notes separate.

If using a ZIP, run these commands from the edited copy to create a fresh `author-copy.zip` in its parent directory.

```sh
pdflatex -no-shell-escape -halt-on-error main.tex
pdflatex -no-shell-escape -halt-on-error main.tex
pdflatex -no-shell-escape -halt-on-error main.tex
zip -X ../author-copy.zip main.tex fig01-position.pdf fig02-effects.pdf fig03-handoff.pdf
```

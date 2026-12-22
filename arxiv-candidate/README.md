> Historical record. The [public archive](../README.md) describes the available files and current offline checks. Original verification and release instructions refer to the earlier private copies.

# A Considerable Resemblance
*How Summaries and Handoffs Shape Question Placement in AI Replies*

[Review PDF](A-Considerable-Resemblance-review.pdf) · [Author review and changes](review/Author-review.md) · [Metadata](review/Metadata.md) · [Citations](review/Citation-audit.md) · [Checks](review/Checks.md)

## For the author

The arXiv source consists of the four files in [upload-source](upload-source). The matching source-only ZIP in the project is the base for the author's final copy. **The human byline is empty.** Only the author can confirm it, choose the license, approve the manuscript, complete declarations and decide whether to submit. The separate reproduction package is for local verification. Do not select it as the arXiv manuscript.

The paper distinguishes the opening from the position of the first question mark. Pages 3–5 cover the direct Pi replies and controlled comparisons. Pages 5–8 cover delivery of the proposed prompt and surrounding text. The calibration limit is on page 9 and the human question remains open on page 10. The appendix begins on page 11.

## Verify the manuscript

The assembled upload input contains the full text, inline bibliography and all numeric rows in one source file with three vector PDFs. The directory `tex/` in the research workspace or full packet is the editable modular edition for reproducing the tables and text. Those files are not additional upload inputs.

In the full reproduction packet or project run these commands from the folder containing this README using Python 3.11 or later. They use the standard library. The optional full replay expects macOS or Linux. No model calls are involved.

```sh
python3.11 -B verification/verify.py
python3.11 -B verification/assemble.py
python3.11 -B verification/verify.py --replay
```

The first command reconstructs the main measures, controls, timing curves and additional comparisons from archived replies. It also checks the hashes of the original archives. The second checks that the assembled, byline-free submission exactly reflects the editorial sources and numerical tables. The third additionally runs the prior offline study reproduction. The optional `python3.11 -B verification/figures.py` compares regenerated vector figures using ReportLab 4.4.10. An optional [independent quotation recount](verification/recount.cjs) accepts a path to the extracted `resemblance/quote-check/evidence/calls.jsonl` as its argument.

For the archived data see the [evidence guide](analysis/guide.md), [values](analysis/values.csv), [study chronology](analysis/timeline.csv), [exact examples](analysis/examples.json) and [quotation timing analysis](analysis/quotation-timing.md). The full verification packet contains the immutable study archive under `evidence/`. In the project workspace the verifier locates that same archive under the preserved sibling directory `context-plus-one/distribution/`. No third-party papers or external dataset downloads are needed to run the default checks.

The project also preserves a full earlier research packet. The recorded historical programs and prior paper in that archive belong to earlier releases. Use only the offline commands above for this verification.

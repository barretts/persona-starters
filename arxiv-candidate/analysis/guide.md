# From observation to claim

All paths in the evidence column are relative to the extracted copy of the sealed study archive under the reproduction packet’s evidence directory. The [verification program](../verification/verify.py) chooses the stored inputs by hash. It has no live mode.

| Paper location | Evidence | Interpretation |
| --- | --- | --- |
| Opening and §3 | `native/evidence/calls.jsonl` and `native/evidence/traces/*` | Per model, 24 projects × 2 source histories × 2 separate new-task branches at each checkpoint. The first compaction of each source provides the main before–after comparison. Each of the two probes starts on its own copy of the checkpoint. |
| §3, controlled comparison | `evidence/calls.jsonl`, paths containing `/pre/direct/` or `/post/direct/` | The earlier controlled observation led to a dated directional prediction before Pi. The controlled procedure uses a reconstruction, an explicit summary request, and a fixed acknowledgement. |
| Table 3 | Direct paths under `short`, `pre`, `load640`, `load3200` | Same eight projects, IDs 02–09. The new table measures the actual input to the direct task. The older load table measured writing prompts. Both are available. |
| §4 | `quote-check/PLAN.md`, `quote-check/evidence/main-notes.csv`, `quote-check/evidence/calls.jsonl` | A follow-up selected after seeing the initial Sonnet result. The same proposed words were crossed with both exteriors. Project 21 is outside this diagnostic because one note lacked a unique qualifying quotation. All 24 projects remain in the other main panels. |
| §4.5, Figure 3 and Appendix A | Same quotation ledger and its parent writer requests | A retrospective comparison of first-mark positions. See the [timing note](quotation-timing.md) for the matching, exclusions, direction counts and uncertainty. |
| §5 | `evidence/main.json`, `native/evidence/main.json` | The original controlled primary measure was agreement with an assigned opening. The native conditional gate failed. The claim about sentence position concerns the output itself. The evidence does not establish felt recognition. |
| Appendices C and D | `fork-check/evidence/main.json`, `native/evidence/main-identity.json`, `previous/` | Tests of turn order, task change and history-specific behavior. Earlier preference tasks use other outcomes and have separate calibration. |
| Appendix E | `analysis/totals.json`, `analysis/identity-groups.json`, `evidence/interruption-01.json`, `native/IDENTITY.md` | Matches, retries and repeated IDs can affect how many observations are usable for different claims. Every accepted delivery stays in the accounting. |

## How to inspect the calculations

The first qualifying group of terminal punctuation determines whether a reply opens with a question. A mark later in the reply still contributes to the cumulative curve. The direct Pi curves in Figure 1 keep a denominator of 96 each. The matched handoff curves in Figure 3 keep 184 deliveries per model and surrounding text condition. It counts received text only. Ranking an absent mark after all finite words is a descriptive convention. It does not estimate question timing beyond a generation limit.

For the quotation study, P is in-role text and O is observer text. In a two-letter code the first letter names the surroundings and the second the quotation. A single letter means only the words between the delimiters. For each reader and project, calculate the four question-opening rates from the two histories and two probes in each combination.

- Exchanging the surroundings gives the average of OP minus PP and OO minus PO.
- Exchanging the quotation gives the average of PO minus PP and OO minus OP.
- Their signed difference is OP minus PO. It is different from the interaction, which measures how much the exterior contrast changes when the quotation changes.
- The two conditions without surroundings are separate comparisons.

Each row of [project-effects.csv](project-effects.csv) records a matched numerator pair and denominator. In Pi and the controlled comparison, the columns before and after denote the intact and condensed inputs. In quotation rows, before means in-role and after means observer for the component being varied. The other component is averaged over both versions. A reader–project comparison therefore has eight replies on each side for that display. These are arithmetic summaries of the same crossed cells.

The [timeline](timeline.csv) records event order in UTC using local files and ledger clocks. These records are not an external preregistration. The question-position curves, project directions, cross-reader comparison, signed component comparison and inventory sizes are displays or descriptive calculations first assembled in revision 03. Revision 04 applies the first-mark analysis to the quotation ledger and adds a pair-level sensitivity check. Both revisions use the same delivered responses.

The four cumulative curves in [quote-first-mark.csv](quote-first-mark.csv) contain all 1,196 reader, condition and word combinations. A second implementation, [recount.cjs](../verification/recount.cjs), independently matched all 1,196 to the raw quotation ledger. The figure displays only the common word range through 256. The [paired rows](quote-matched-pairs.csv) identify the original key and response ID digest on both sides, as well as membership in the two restricted analyses.

The [examples](examples.json) include stable job keys and the exact field or passage used in the paper. Quotation marks, typographic dashes, and rendered emphasis in the PDF may differ from plaintext. The bracketed placeholder in the proposed prompt was present in the output. No private handoff, personal conversation or researcher reaction is an experimental example.

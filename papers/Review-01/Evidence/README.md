# Reproducing the two papers

The data source is the [public Persona Starters tree at ca9fcc3](https://github.com/barretts/persona-starters/tree/ca9fcc3226838d572523e4ea4b9debdcdd3354ed). The new scripts read local files, never call a model and do not require the earlier private environment.

## Quick start

Use a fresh copy of the public tree at the indicated commit, with unchanged line endings. The [source snapshot](https://github.com/barretts/persona-starters/archive/ca9fcc3226838d572523e4ea4b9debdcdd3354ed.zip) can be extracted and renamed to `archive`. The path below should contain the archive's README, SHA256SUMS and compressed.json. Run from the directory containing this guide. You may use an absolute path to your own checkout instead.

~~~sh
python3 -B archive/archive.py
python3 -B analyze.py archive rebuilt
python3 -B verify_data.py archive rebuilt
python3 -B tables.py rebuilt paper-inputs
python3 -B figures.py rebuilt figure-inputs
~~~

The first two commands and the table generator need only Python 3.11. The comparison with the earlier arithmetic resamples uses NumPy 2.2.5. The vector figure generator uses ReportLab 4.4.10 and the Vera fonts bundled with that package. The supplied manuscripts have all the generated files they need. Compiling either paper requires neither Python nor a copy of the corpus.

`analyze.py` checks the archived manifest's digest and the input files it uses. It reads the ordered compressed parts in sequence. There is no need to restore the ledgers to disk first. A new output location outside the archive is required. The included [derived tables](derived/) and [cross-check log](checked.txt) are reference outputs. Generating them again does not require running the historical collector. A full comparison can use `diff -qr derived rebuilt` on systems with that command.

## Mapping to the manuscripts

| Output | What one row represents |
| --- | --- |
| [A-observations.csv](derived/A-observations.csv) | One delivered direct or replay reply in the first paper. The separate calibration and no-history controls are summarized in the results file. |
| [A-length-pairs.csv](derived/A-length-pairs.csv) | Two deliveries at the same model, project, history and probe. Change is second minus first in whitespace words. A response can occur in multiple comparisons. |
| [A-position-curves.csv](derived/A-position-curves.csv) | Cumulative reach of a literal question mark, including replies without one in the denominator. |
| [B-handoff-slots.csv](derived/B-handoff-slots.csv) | One delivered slot across the two writer histories and seven note conditions. A repeated role in a physical-cut arm has reused = 1. |
| [B-starters.csv](derived/B-starters.csv) | The words, marker presence and cut status of the note under each condition, before multiplying by readers or tasks. |
| [B-routes.csv](derived/B-routes.csv) | One writer, reader, source view and condition. Used to draw the 25-direction matrices. |
| [B-transfer-changes.csv](derived/B-transfer-changes.csv) | Record minus full-history assignment agreement within each writer–reader direction. |
| [B-history-checks.csv](derived/B-history-checks.csv) | A sampled exhibition reply, or a separate probe on a fixed seventh turn. |
| [B-exhibition-mentions.csv](derived/B-exhibition-mentions.csv) | Matched collaboration and project counts, by direction and inclusion rule. |
| [B-quotation.csv](derived/B-quotation.csv) | One of six fresh deliveries. P denotes the participant and O the observer. Two letters assign exterior first, quoted text second. A single letter is a bare quote. |
| [B-tutoring.csv](derived/B-tutoring.csv) | One open arithmetic reply. Solution indicates the earlier practice. Override indicates an explicit change on the new request. |
| [results.json](derived/results.json) | Counts, medians, estimates, intervals, complete-project sets, sensitivity checks and cross-paper coverage. |
| [inputs.csv](derived/inputs.csv) | Relative paths and digests of the public inputs used to regenerate the observations. |

The terminal keys in the two analysis sets have an empty intersection. So do their provider response identifiers. Some generated turns analyzed in the second paper are inputs to the first. The papers share projects and experimental design. Counting their results as independent replications would be inappropriate.

## Definitions and exclusions

- In the exhibition files, `p` is a project from 02 through 25, `h` the assigned history and `c` the current cue. The assigned question opening is `h == c`. The quotation panel omits project 21. The longest inventories use 02 through 09.
- `q` is the question-opening indicator. `strict` also requires no colon or newline before that first mark. `pos` is a one-based whitespace word index. An empty field indicates no mark. `only` means the opening question has no continuation under the terminal rule. `terminal` means there is exactly one literal question mark and it is the final non-whitespace character. A reply can satisfy one condition without satisfying the other.
- `stop` denotes a length stop. `repeat` flags all occurrences of a response identifier shared across the checked ledgers, including development. Reuse of a role is separate. Only delivered text is scored. The analysis retains stops and separately excludes affected projects as indicated in the papers.
- The paired contrasts use equal weights among complete projects. The added 21 directions, original four, and descriptive grid are separate calculations. In the results file a signed contrast is first named condition minus second. For length pairs use the two explicit delivery keys and the change column. The length share measures increases for the event, replacement and load comparisons and decreases for original, reversed, restated and full versus summary. Interval fields labeled `pp` are percentage points for rates and words for `mean_change_interval`.
- The tutoring study has 12 separate problem sets. Its original 50,000 resamples are verified independently against the recorded contrasts. It is never pooled with the exhibition studies.

## Independent checks

The [comparison script](verify_data.py) aligns the new rows with existing decision tables, quotation pairs, and response data. It checks the earlier primary comparison, the added directions, the model-specific paired findings, the complete-project exclusions and the arithmetic resamples. It also verifies that the two papers do not share scored deliveries. The export's earlier private hashes are historical identifiers. These checks validate the public version.

For figures, copy `paired-length.pdf` and `first-question.pdf` to the compaction source directory. Copy `handoff-grid.pdf` and `quotation-changes.pdf` to the handoff source directory. The corresponding `tables.tex` inputs are in `paper-inputs/Compaction` and `paper-inputs/Handoffs`. The supplied source bundles contain those exact figure and table inputs.


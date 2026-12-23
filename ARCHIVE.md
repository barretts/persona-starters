# What is here

The original archive contains the experiments, historical drafts and proposed follow-ups. The [two later reports](papers/) revisit those measurements. The question of human recognition remains open.

## How to read the experiments

| Folder | Question and records |
| --- | --- |
| [study](study/) | Earlier preference experiments on editing, tutoring, paired choices, reminders, and changing course. The [evidence map](study/README.md#evidence-map) separates development from the scored panels. |
| [context-plus-one](context-plus-one/) | Controlled replacement of an intact exhibition history with a record. Includes transfer to a fresh reader, two different 95-word comparisons, and a separate inventory load comparison. See the [protocol](context-plus-one/PROTOCOL.md) and [results](context-plus-one/Results.md). |
| [Native Pi sessions](context-plus-one/native/) | Manual compaction in an actual session host. The [event definition](context-plus-one/native/NATIVE.md) and retained traces distinguish the direct probes from the handoffs. |
| [Quotation swap](context-plus-one/quote-check/) | An exploratory follow-up using 23 eligible projects. Each of two quoted interiors was held fixed while the surrounding text changed. The five readers received materials written by Sonnet. The design does not cross all five writers. |
| [Seventh decision](context-plus-one/fork-check/) | Additional probes addressing the order of examples, the wording and the task switch. |
| [retained-exchanges](retained-exchanges/) | A separate controlled replay. Full history, summary alone, two original exchanges, reversed sentence order and declarative restatement. The initial study includes 960 replies. |
| [model-extension](model-extension/) | Extension to Gemini, Terra and Haiku. The [plan](model-extension/PROTOCOL.md) preceded the additional runs and followed the earlier findings. The original four writer–reader combinations were retained. The [development](model-extension/pilot-results/) and [main](model-extension/main-results/) panels are separate. |
| [human](human/) | An unrun rating instrument, [demonstration](human/Demonstration.html), and software checks on fictional examples. No participant responses. |

The [recount](RECOUNT.txt) uses the same five model labels as the README. In the 25-pair comparison, writer means the model asked for a starter. Reader means the model given the writer’s entire answer followed by a new task. Each pairing has 24 projects × 2 histories × 2 probes. An in-role writer answers the request as a participant. An observer gets an additional perspective instruction. Both receive the full history. Each 95-word condition is separate from this comparison. One asks for a short starter. The other physically cuts a longer starter, reusing the earlier response if the starter already fits.

The question-opening measure uses the first qualifying run of terminal punctuation. First-mark position uses the one-based whitespace word containing the first literal question mark. Replies without a mark rank after finite positions. NR in the recount means that the median was never reached. Neither outcome assesses what the question does.

A conditional control gives the reader the two-case rule explicitly. In the original Pi cohort it scored 171/192, below the planned 90% pooled threshold. Its conditional comparison is inconclusive. The three later readers scored 286/288 and met both the pooled and per-reader criteria. That later success cannot change the earlier result. Prompt wording, dates, model settings, and delivery limits differ. The experiment cannot establish the effect of reasoning effort.

## Record boundaries

The extension resolved 78,690 scheduled slots including 4,322 development replies. Of 74,368 main slots, 74,325 delivered text. [43 Terra responses](model-extension/main-results/missing-text.json) supplied no visible answer after reaching the limit during reasoning. They were recorded as missing, without replacement or a negative score. The main replies include 1,712 length stops. The combined stop record includes 78 more from development.

Across both phases there were 206 additional uses of response identifiers. Each repeated identifier corresponded to the same request-body hash. Reused roles in the physical cut comparison are a different matter. A reused role is an intentional reference to a previous delivery. It does not represent a fresh call. See the [operational record](model-extension/AMENDMENTS.md), [empty-response decision](model-extension/EMPTY-RECEIPTS.md), [gateway review](model-extension/GATEWAY-REVIEW.md), [role check](model-extension/ROLE-CHECK.md), and [timeout note](model-extension/MINI-TIMEOUT.md).

The [paired tables](model-extension/main-results/paired.json) keep whole projects together. They include a separate sensitivity calculation that omits paired projects affected by a length stop or repeated response identifier, where possible. The intervals describe reweighting of these particular projects. Counts of replies are not counts of independent people or independent projects.

## Drafts and background

The entries below are historical snapshots. They predate the completed model extension. The [new technical reports](papers/) include the five-model results.

- [Original research proposal](Paper.md), [one-page note](Paper.pdf), [early excerpts](research/early/) and [research notes](research/).
- [Nine background reports](deep-research/) and the [comparative reading notes](research/Reports.md). These are research leads. Claims, proposed studies and example outcomes in them should be checked before reuse.
- [Earlier overview](README-original.md), [interim draft](draft/Interim-results.pdf), [initial working draft](draft/A-Considerable-Resemblance.pdf) and [source](draft/).
- [Exhibition draft](context-plus-one/A-Considerable-Resemblance.pdf) and [source](context-plus-one/manuscript/).
- [Revision 03](revision-03/A-Considerable-Resemblance.pdf) and [source](revision-03/tex/). [Revision 04](revision-04/A-Considerable-Resemblance.pdf) and [source](revision-04/tex/).
- [Last review draft](arxiv-candidate/A-Considerable-Resemblance-review.pdf), [expanded source](arxiv-candidate/upload-source/), [citation review](arxiv-candidate/review/Citation-audit.md) and [historical verification scripts](arxiv-candidate/verification/). The directory name reflects a previous plan.
- [Two interactive figure fragments](visualizations/) and [31 additional helper scripts](historical-tools/). The fragments originally used a host style sheet. The scripts come from working directories used for the study, rendering, source review and packaging.

Generative AI assisted with design, implementation, literature review, execution, analysis, figures, and writing. The separate experimental models are identified in the records.

## What changed for public release

The public records retain the tested model identities, synthetic prompts and replies, experiment labels, response counts, and scoring fields. Private conversations, personal handoffs, identifying details of the research partners, private machine settings, and operational accounting are excluded. Public scholarly citations retain the authorship needed to identify and credit the sources. A reference to the project owner’s earlier work is anonymized.

Some fictional replies also discuss money. We masked financial language conservatively, including ordinary words that can occur in hypothetical questions. Markers such as `[amount]` and `[omitted]` indicate edited text. In the early arithmetic materials, some units are expressed as points or counters. Fictional game markers are described as counters. A few incidental expressions were neutralized. The archived stop label `length` combines the provider spellings for a length stop. Host session identifiers are pseudonymous. Record hashes for matching requests or repeated responses remain as historical labels.

At export we compared 246,547 records in 330 line-oriented files with the private originals. The 115,768 nonempty reply fields included 23,248 with text edits. No difference was found in opening classification, the stricter opening check, first-mark position, word length, presence of a question mark, continuation measures, or length-stop status. These totals include the earlier studies and development data. They are not a separate experimental sample. Lexical and semantic analyses may be affected by the masking.

The source and reproduction ZIPs from the old releases are represented by their expanded contents. Their duplicate copies and obsolete checksums are excluded. The available manuscript sources were edited to remove private material and rebuilt. The earlier interim PDF has local redactions where editable source was unavailable. Historical source listings retain the experimental logic, including versions that failed. Some settings and code sections are replaced with empty values, neutral text, or explicit stops. Live collection is disabled in the public adapters. Old command lines, hash checks and environment assumptions in the historical notes are records of the original workflow.

### Integrity and recovery

[SHA256SUMS](SHA256SUMS) covers the released files other than itself. [compressed.json](compressed.json) lists the ordered gzip parts, their digests and record counts, and the digest and byte size of each reconstructed public ledger. Each part is independently decompressible. Join the decoded bytes without adding separators. The optional restore command in the [README](README.md) does this in a new directory and checks each output. All other ledgers are already expanded.

Three scripts at the repository root check the archived study. The [manuscript analyses](papers/#reproduce-the-manuscript-results) use the earlier data snapshot and have their own checks.

1. [archive.py](archive.py) verifies file contents and the reconstruction of all three ledgers.
2. [recount.py](recount.py) reads the archived deliveries, checks the earlier study totals, manual event records and score tables, and reports the main comparisons.
3. [check_panels.py](check_panels.py) recomputes development and main cell summaries, control thresholds and paired comparisons, including the project resampling and sensitivity results.

Historical request digests, freeze files, byte offsets, timelines and verification reports refer to earlier versions. Reformatting, redaction and compression change bytes. The public checks cannot attest to the exact original requests, reissue them, or establish independent timing.

## Attribution

The earlier paired-choice adaptation uses simulated interactions from Tae Soo Kim and colleagues, [CUPID, COLM 2025](https://arxiv.org/abs/2508.01674). The [KIXLAB dataset](https://huggingface.co/datasets/kixlab/CUPID) is provided under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [adaptation protocol](study/protocol/external.md) describes selection, pairing, and the changed evaluation. The public redactions above also apply. No endorsement is implied. Third-party works retain their own terms. The [two published technical reports](papers/) are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). That license applies to the deposited reports. No additional license has been selected for the rest of the original project material.


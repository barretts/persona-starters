> Historical record. The [public archive](../README.md) describes the available files and current offline checks. Original verification and release instructions refer to the earlier private copies.

# Isolated Persona Starter study

These are model-only measurements. The scripted requests, fictional class materials, external benchmark activities, software demonstrations and human follow-up are separate. No researcher's correspondence, handoff letter, self-assessment, named persona or personal work product is an evaluation input. The study did not solicit participants or collect anyone's experience of returning.

## Begin with an offline check

From the repository root, use Python 3.11 with NumPy 2.2.5. The original environment used Node 22.23.1 for live inference. PyArrow 22.0.0 is needed only for the original CUPID Parquet. The offline verification commands need neither a provider key nor the private harness. Use normal Python, with assertions enabled.

```sh
cd study
python3 check_logic.py
python3 literal_audit.py
python3 offline_qa.py
python3 check_change.py
python3 replay.py
python3 verify_numbers.py
```

The first command checks the factorial construction against fixed-answer, correct and reversed-answer controls. The literal audit independently decodes cue and action text, including option order, without using the fixture generator. The offline rehearsal checks the downstream interface with in-memory software fakes. The replay command reads the frozen plans and receipts, checks hashes, verifies complete reply counts, reproduces the eight sets of empirical score files in a temporary directory, and compares the bytes. The source hash checks require the exact retained files. Numerical claim checks for the recorded experiments use fixed expected values and are independent of a new live rerun. The dated records are local integrity checks. No secure time service or external registry is implied.

To verify the external subset from the original public source, run `python3 replay.py --cupid test.parquet`. Use PyArrow 22.0.0 for this additional cross-check. The precise source and license are in [external.md](protocol/external.md) and the hash and revision in [external-reservation.json](protocol/external-reservation.json). The script checks the dataset digest before using PyArrow. The other plans can be regenerated entirely from local files. Inspection commands such as `python3 batch.py evidence/03-main/read` show counts and never launch a model without `--live`.

## Evidence map

| Directory | What it contains |
| --- | --- |
| `00-preflight` | Route calibration, excluded. Earlier connectivity probes are described separately. |
| `01-development` | The first market pilot, including its halted read phase and the source used at that time. |
| `02-format` | The revised market pilot, excluded. |
| `03-main` | Primary matched histories. `write` holds all handoffs. `read` holds the test decisions and scores. |
| `04-teach` | Generated source turns 0–3, handoffs, open replies, overrides, and answer disclosure scores. |
| `05-cupid` | Adaptation of the public CC BY 4.0 dialogue dataset. Separate from the original benchmark scoring task. |
| `06-sensitivity` | Repeats and full-length replays where the primary packet was cut. |
| `07-elicitation` | Exploratory reader diagnostic designed after the primary calibration failed, under a separate hash. |
| `08-change` | New arithmetic problems with both prior histories exposed to identical new instructions. Designed after the first tutoring study. |
| `09-cupid-length` | Exploratory uncapped delivery check on CUPID, planned after checking writer lengths. |
| `10-default` | Exploratory precedence vs attention reminder on all ordinary-note fresh arithmetic requests. |

Each batch has a plan, a pre-run manifest with digests, an append-only JSONL receipt file and a final manifest. A plan line separates analysis metadata from the call. Only the call's system and role text and inference arguments reach the model. The metadata and answer key stay with the local scorer. A completed provider response can be unparseable or cut off. That response is retained rather than retried for quality. A retry of an absent response has a separate attempt number. Transport errors are counted separately. We retained text replies, timing and hashes of service identifiers and request bodies. Authentication, machine-specific destinations, raw headers and hidden reasoning are absent from the study package.

The `valid` flag refers to response delivery and model identity in the main and later phases. Earlier pilot 01 required a normal finish as well. The strict digit score is a separate check. A CLI argument name collided with the assistant-turn constructor during the first tutoring run. The separate teach_cli.py entry point calls the same frozen functions. See protocol/teach-cli-recovery.json. The optional word-form and arithmetic-overlap checks are in tutor_sensitivity.py and verify_tutor.py. Records can be joined from a decision's `parent` (or `parents`) to the earlier plan's `id`, then by `id` to its accepted receipt. `call_sha256` hashes compact UTF-8 JSON with sorted keys. Provider-specific `body_hash` covers the distinct client serialization. Run `audit.py` for the full local check and counts. Recomputing from the results does not replicate the underlying generations.

## Live inference

The archived collector and adapters are historical source listings. Use the [offline checks](../README.md) to inspect the released data.
## Which parts were fixed when

- Main prompts, paired scoring and thresholds were fixed before any main writer calls in `protocol/methods-lock.json`. These timestamped files are local freezes, not a public registration. Development outputs and methods are retained separately.
- The original tutoring and external plans preceded any primary scores. The reissue plan for repeats and the 95-word cap preceded the first primary reader call. The files for those scopes have separate hashes. The 19 external pairs are a conservative, heavily filtered subset of an otherwise held-out set, not a population sample. A false-positive lexical exclusion is still an exclusion.
- The diagnostic question and fresh teaching problems followed the initial scores. They have new plans. They are not interchangeable with the original analysis. Reporting an improved secondary calibration cannot retroactively repair a failed primary threshold.
- The first tutoring run completed 48 initial replies before CLI argument parsing shadowed an assistant-turn constructor at the next planning step. The recovery record names the unchanged functions and replacement launcher. No scoring inputs or generated replies were replaced.
- The supplemental number-word and overlap scripts retain the original scoring rule and the expanded rule. The same-route comparison in `paired_disclosure.py` is post hoc. The scripts for recognition by people are in a different directory and receive none of these trial labels.

- Two grouping loops in the new change-of-course analysis failed the in-memory rehearsal before its first model call. The correction uses the dictionary item iterator. The original preflight plan and code are under `evidence/08-change/preflight`. Request bytes did not change, and only the later plan was executed.
- A final paired reminder check uses the ordinary notes from the new arithmetic study. It was specified after looking at that study. The two 23-word texts, the timing and the comparison are in `protocol/default.md` and `priority.py`. This evidence should not be counted as an independent task sample.

## Notes on reproducing a release

The default run folders are preserved for auditing. Build a new copy with distinct output folders to run live. Code in `audit.py` and `verify_numbers.py` checks the **shipped** runs and their captured totals. Do not expect a fresh model run to have the same counts of correct responses, lengths, or network errors.

The 15,212 scheduled calls count decision requests, writing requests and source turns across eight panels. They do not count attempts without an answer, development or smoke tests, and they are not an effective sample size. A re-used decision is not an additional model call. The post-primary experiments and check-specific timing are recorded in the `protocol/` directory. See `evidence/experiments.csv` for the individual totals.

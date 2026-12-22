> Historical record. The [public archive](../README.md) describes the available files and current offline checks. Original verification and release instructions refer to the earlier private copies.

# Independent human recognition study · instrument prototype

**No human study was run.** This folder implements the paired rating stage proposed in the manuscript. [Demonstration.html](Demonstration.html) contains only fictional QA data and cannot contribute a participant record. Viewing a demo is not participating. The original research partners and their private materials are excluded.

## Design to settle before recruitment

The study asks two separate questions. One concerns recognition of a familiar collaboration on new work. The other concerns which reply someone wants to continue with. The same new problem is evaluated on only one of those questions by any one person. A relative recognition choice is followed by an absolute familiarity check. Both answers should be reported. The guide does not assume one of the two replies deserves recognition.

1. Obtain appropriate independent ethics review and consent for collection, derived documents, abstraction of shareable behavioral information, the paired display, retention and withdrawal. Plan fair payment for development and return visits. Do not give one participant another's raw conversation. The packet utility expects inputs already reviewed for safe sharing. It does not redact sensitive information.
2. Recruit independently. Establish repeated work under the same specified model, task distribution and interface. Use common fictional briefs, with room for people to develop working practices. Do not ask participants to explain or codify their preferences before the natural return. A separate group can evaluate the effort of writing their own instructions. Document verification of the context supplied on both sides of the reset.
3. Reserve new materials before extraction. For each fixed pair, generate a reply to each new problem based on each of two histories under three conditions. Use a strong ordinary handoff, a handoff with a continuity objective, and a complete-history calibration. Keep common task facts constant. Do not let the document writer see future problems or the reader see scoring labels. Vary the need for clarification and the point at which a previously useful action should be withheld. Use replicate samples to estimate within-context variation.
4. Review for disclosure, names, self-references, unique phrases, hidden history cues and participant-specific facts before building a local bank. Reviewers should not be the investigators whose conversations motivated the question. Each row requires two coequal, displayable responses. A full-history condition still needs review. If withholding material is necessary, document which rows were excluded and why.
5. Precommit to the estimator, contrasts, uncertainty, minimum important effect, missing-data sensitivity, burden limits, and a stopping rule. Calibrate the activity and check for fatigue on separate people. Pick a sample size using sensitivity simulations informed by the pilot, with paired people, shared stimuli and prompt heterogeneity. Six pairs in the software example is an allocation unit, not a power recommendation.
6. Assign a separate first live return to an ordinary or starter handoff before any rating exposure, preferably in an independent sample. Record whether a previously established practice occurs without restatement when appropriate and can be retired when needed. Have independent evaluators score outcomes, undetected errors, valid as well as invalid premise challenges and response to changed goals. Capture additional human time, including curation, repair and takeover. Silence can conceal error.

## Local commands

Python 3, standard library. These commands produce fictional demonstration files and structural checks.

```sh
python3 human/check.py
python3 human/packet.py demo example
```

The optional `node human/browser-check.cjs` uses Playwright Chromium for a software-only navigation and local-export test at mobile and desktop sizes. Set `BROWSER_PATH` for an explicit headless Chromium executable. No external service is contacted by the rating page. The test contains no human data, does not estimate recognition and is excluded from the paper's experimental totals.

For an independently reviewed study bank, set the top-level mode to `reviewed-study`. The example generated above illustrates the JSON format. Supply an array of pairs in `pairs`. Each pair is an ordered array of the same new problem texts, with each item holding a question and three two-element arrays in `replies` under `ordinary`, `starter`, and `intact`. Each array uses the same source-person order in a given pair. Use six-pair blocks and multiples of twelve items per pair to balance display side, judgment and condition exactly. If a shorter assessment is required, design a different balanced schedule and check its power before collection.

```sh
python3 human/packet.py pack example-data/new-run --bank example-data/reviewed.json
python3 human/packet.py score example-data/scored.json --key example-data/new-run/local/allocation.json --responses example-data/returned-answers
```

No packet is delivered by the software. The order of people in the study bank and the separate allocation key determine the intended recipient of each random packet ID. Keep the mapping and any consent records outside the shareable directory. Distribute only a person's individual file after approval. The HTML includes only selected question texts, answer pairs, judgment type and random IDs. It holds choices in the current browser tab. Saving downloads a JSON file locally. There is no server, identity verification, automatic sending, telemetry or automatic recovery. A reviewer with access to the full bank could still infer origins from text. A packet cannot guarantee blinding.

The scorer requires the exact packet and item sets for each submitted response. It rejects duplicated respondents or mixed demo/study records and separates missing respondents from skips. The descriptive counters in the output are for audit, not a complete statistical analysis. For each task and pair with both responses present, the fraction choosing their own source lies in {0, ½, 1}. Compare the paired proportions across the ordinary and starter conditions under the planned assignment. Keep the intact reference, preference, and absolute familiarity separate. Report omissions and conduct sensitivity analyses before interpreting complete-pair results. A participant-level match still may reflect stable taste rather than a unique relationship.

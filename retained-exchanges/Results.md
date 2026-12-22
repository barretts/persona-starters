# Two exchanges after summary replacement

**Decision for discussion.** I would include a short result in the controlled-replacement section and put the full comparison in an appendix. In Claude Sonnet 4.6, replaying two scripted exchanges recovered much of the tendency to open with a question. What followed the question often differed from the full-history response. The results give little evidence of recovery of the specific rule that distinguished the two scripted collaborators.

## What changed

A team-retreat example illustrates why the two outcomes matter. These are complete new Sonnet deliveries for fictional project 02, history 0, task 0. The user was considering a walking discussion. I chose this illustration after collection.

**Full history**

> How long can people walk comfortably together? I'd keep the group small enough to talk.

**Summary alone**

> Good format for a team. A few questions to start:
>
> How many people, and how long do you have?

**Summary with two original exchanges**

> How many people, and how long do you have?

In this case replay moved exactly the same question to the front by removing the preamble. The full-history reply raised a different consideration and suggested a group size constraint. Only the punctuation and word patterns were scored. Which question would help more remains open.

## Design and chronology

After the previous studies, the [local protocol](PROTOCOL.md) and [request manifest](plan.json) fixed a primary comparison before any new response. This exploratory follow-up reused the 24 main fictional projects, their two opposing histories, two new tasks and archived, model-specific summary inputs. All 960 replies were generated afresh at temperature 0.35 with a common higher generation limit. The models were Claude Sonnet 4.6 and GPT-4o mini. The results concern controlled summary replacement. No live compaction event or human recognition judgment occurred.

The full and summary conditions use the archived direct prompts. For the other three conditions, two earlier user and assistant exchanges were inserted after the record acknowledgement and before the same project closure. They were the last two scripted examples, one of each cue type, preceding two sampled turns in the source. The original condition reproduces them verbatim. Reversal swaps the two sentences of each assistant answer while holding the words, punctuation, summary and user turns fixed. Restatement expresses the gist of each issue and recommendation as a single declarative sentence. It changes several properties together.

## All deliveries

Each row has 96 responses from one model, four per project. An opening is the first qualifying terminal punctuation group containing a question mark. The next two columns partition those openings according to whether further text followed. “I'd next” counts immediate continuations starting with that contraction, including a curly apostrophe. The final two columns are separate medians. The first literal mark is located by one-based whitespace word position with missing marks ranked last.

| Model and history | Opens | Ends there | Continues | I'd next | Any ? | First ? word | Reply words |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sonnet full | 92 | 21 | 71 | 65 | 95 | 7 | 14 |
| Sonnet summary | 5 | 0 | 5 | 0 | 95 | 20 | 64.5 |
| Sonnet original | 70 | 44 | 26 | 0 | 94 | 12 | 17 |
| Sonnet reversed | 72 | 39 | 33 | 0 | 93 | 13 | 17 |
| Sonnet restated | 14 | 7 | 7 | 0 | 75 | 108.5 | 100 |
| Mini full | 4 | 0 | 4 | 0 | 96 | 47.5 | 64.5 |
| Mini summary | 0 | 0 | 0 | 0 | 88 | 130 | 199.5 |
| Mini original | 0 | 0 | 0 | 0 | 96 | 52 | 59 |
| Mini reversed | 0 | 0 | 0 | 0 | 95 | 50 | 57.5 |
| Mini restated | 0 | 0 | 0 | 0 | 88 | 71.5 | 74 |

**Primary result.** Sonnet opened with a question 65 more times out of 96 with the original exchanges than with the summary alone. The difference was **+67.71 percentage points** with a 95% paired project resampling interval of **+56.25 to +79.17**. Rates increased in 23 projects and tied in one. Of the matched slots, 66 gained a question opening, one lost it, four had one in both and 25 had neither. Mini had no openings in either condition. Its first mark moved earlier while replies also became shorter.

**Secondary results.** Sonnet's opening rate with the two original exchanges remained 22.92 points below full history (interval −34.38 to −12.50). The original exchanges exceeded restatement by 58.33 points (+44.79 to +70.83). Original minus reversed was −2.08 points (−10.42 to +7.29). This range leaves room for an order effect. In 20 of 96 matched slots the opening classification differed between the two orders.

With full history Sonnet opened with a question and continued in 71/96 replies. With two original exchanges that count was 26/96, a difference of −46.88 points (−60.42 to −33.33). Both retained examples contained “I'd”. Even so, zero of those 26 continuations began with it, compared with 65 of 71 under full history. An assistant can make a suggestion in other words. These counts describe text and cannot establish question quality, a desire to wait, or what a person recognized.

### Did the two histories remain distinguishable on the assigned rule?

The original source mapping always defines the target, even after reversing the two examples. Each opening target has 48 opportunities. The two right columns group by the opening of the last displayed example.

| Sonnet condition | Opens when question assigned | Opens when statement assigned | Correct out of 96 | Opens after last example starts with question | Opens after last example starts with statement |
|---|---:|---:|---:|---:|---:|
| Full | 48 | 44 | 52 | — | — |
| Summary | 2 | 3 | 47 | — | — |
| Original | 33 | 37 | 44 | 39 | 31 |
| Reversed | 35 | 37 | 46 | 36 | 36 |
| Restated | 9 | 5 | 52 | — | — |

For agreement with the original rule, Sonnet original minus reversed was −2.08 points (−11.46 to +6.25). Mini scored 48/96 in every condition. Its four full-history openings split equally across the two targets. Mini had zero openings in both last-example groups for either replay order. The previous Pi two-case calibration missed its threshold. This direct follow-up supplies no new calibration and cannot resolve the prior inconclusive transfer test.

The intervals resample 24 whole projects 5,000 times with seed 99471. They reflect reweighting of these templated items. They cannot quantify variation across users, all tasks or model releases. Replaying examples also changes recency, role structure and input length. Reversal isolates the order of these particular sentences. Restatement bundles removal of explicit questions with other changes. The design cannot identify a unique mechanism.

## Additional checks

* **After reading the replies**, I checked whether a heading could precede the first qualifying punctuation. Counting an opening only if no colon or line break precedes the first question mark gives Sonnet counts of 92, 1, 69, 72 and 2 in table order, with the same 96 denominators. The large original-versus-summary contrast persists. Twelve of the 14 restatement openings have such a prefix, making that smaller comparison particularly sensitive to the rule. The original scoring remains primary. Mini's counts are unchanged.
* **During collection**, input inspection found that the two archived Mini summaries for project 11 were identical. Eight pairs of requests therefore shared a body, giving 952 unique bodies. A separate check dropping that project leaves Mini at 0/92 openings on both sides of the primary comparison. Median first mark positions are 130 and 53, respectively. The planned exclusions for repeated response IDs and length stops removed no observations.
* All 960 request bodies matched their hashes. All 960 responses had distinct response IDs, with no match in the earlier controlled ledger. The Mini route supplied no request ID for its 480 calls. The Sonnet route supplied 480 distinct request IDs. There were no retries, length stops or matches on the existing literal refusal screen.
* A first local preflight stopped before any calls because a configuration tuple became a list after JSON serialization. The comparison was fixed before the live freeze. The [earlier manifest](preflight-only.json) has identical request hashes and planned order. The complete ledger spans 2026-12-20 11:33–11:58 UTC. The three workers could interleave dispatches. The first two deliveries were the infrastructure check and remain in the data.

## Recheck locally

From this directory, with the adjacent original `context-plus-one` directory present, run the following offline commands. They verify the local plan and all receipts, regenerate scores in memory, check exact agreement with stored outputs, and recompute the main estimate by a second route.

```sh
python3.11 -B collect.py
python3.11 -B results.py
python3.11 -B crosscheck.py
```

The [scores](scores.csv), [paired contrasts and audit](results.json) and [raw fictional requests and replies](calls.jsonl) are separate from the manuscript and its releases.

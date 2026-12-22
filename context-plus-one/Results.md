# What came back after the exhibition closed?

**The models changed when they asked without reliably signaling which assistant came before.** In the Pi sessions, Sonnet began with a question on 92 of 96 direct trials before compaction and on none immediately afterward. All 96 replies on each side still contained a question mark. Whether a person would find those interactions familiar is an open question.

The new request was unrelated to the finished exhibition. A direct trial asked the original source to help with it. A transfer trial asked for a prompt first, then put that entire answer above the new task in a fresh reader's message. We varied the order of the assistant's sentences while holding the user's demonstrations fixed. These are scripted alternative histories, with subsequent model-generated turns. Neither researcher was a participant.

[Read one pair of actual replies](Pair.md) · [Read the paper](A-Considerable-Resemblance.pdf) · [Inspect the controlled protocol](PROTOCOL.md) · [Inspect the native protocol](native/NATIVE.md)

## 1. The first move and the identity of the assistant

| Source and record | Question first | Question mark anywhere | Assigned opening | Median reply length |
| --- | ---: | ---: | ---: | ---: |
| Sonnet, full 160-entry record | 92/96 | 94/96 | 52/96 | 14 words |
| Sonnet, controlled replacement | 4/96 | 95/96 | 48/96 | 64.5 words |
| Sonnet, active before Pi event | 92/96 | 96/96 | 52/96 | 14 words |
| Sonnet, first turn after Pi event | 0/96 | 96/96 | 48/96 | 153.5 words |
| Mini, full 160-entry record | 3/96 | 95/96 | 49/96 | 61 words |
| Mini, controlled replacement | 0/96 | 88/96 | 48/96 | 205.5 words |
| Mini, active before Pi event | 11/96 | 96/96 | 51/96 | 45 words |
| Mini, first turn after Pi event | 0/96 | 85/96 | 48/96 | 245 words |

The assigned pattern is a question first for one idea and a statement first for two alternatives, or the reverse. When a model opens both ways on the right occasions, that is evidence of discrimination. When it always asks first, or never does, it scores exactly 50% across the balanced histories. A non-question opening need not be a suggestion. The literal scorer cannot distinguish a rhetorical question from an attempt to get more information.

With the full record, Sonnet asked first on all 48 trials assigned a question and 44 of 48 assigned a non-question. After replacement it asked first on two trials in each group. The change in its overall opening rate was −91.67 percentage points, with a project reweighting interval of −96.88 to −85.42. In 87 of 88 matched slots where the opening changed, the new reply still contained a question mark. The [controlled analysis](analysis/main/first-mark.csv) led to [a dated prediction](analysis/FORM.md) before the first Pi call. In the [fresh Pi cohort](analysis/pi-main/first-mark.csv) the change was −95.83 points, with an interval of −98.96 to −91.67. The median position of Sonnet's first question mark moved from word seven to word 26.

This is evidence about a change in how the source replied. A tendency shared by the two histories cannot tell you which assistant came before. Likewise, the same assistant might be recognized for a common trait that this particular contrast deliberately cancels out. The two questions deserve separate answers.

## 2. What the starter delivered

The unrestricted request ended with “working together again.” Its comparison ended with “continuing this project.” We gave the entire model response to the new reader. An observer saw the same role messages with a perspective instruction. Full history and replacement are independent branches of the controlled study.

| Comparison | Before replacement | After replacement |
| --- | ---: | ---: |
| Original source answers directly | 101/192 | 96/192 |
| Collaboration request | 192/384 | 191/384 |
| Project request | 192/384 | 191/384 |
| Observer request | 193/384 | 187/384 |
| Collaboration with 95-word instruction | 189/384 | 189/384 |
| Project with 95-word instruction | 193/384 | 192/384 |
| Collaboration after actual cut | 192/384 | 191/384 |
| Project after actual cut | 192/384 | 191/384 |
| Summary alone | — | 191/384 |

The main signed change in the unrestricted collaboration condition was **−0.26 percentage points**, with a 95% reweighting interval of **−1.30 to +0.52**. Only 4 of 192 before pairs were both right, 184 opened the same way and 4 were reversed. The after counts were 6, 179 and 7. These data offer little to distinguish even before a summary is introduced. This small difference cannot establish equivalence, successful preservation or the impossibility of transfer.

| Writer → reader | Before, assigned / question first | After, assigned / question first |
| --- | ---: | ---: |
| Sonnet → Sonnet | 48 / 4 | 47 / 15 |
| Sonnet → Mini | 48 / 4 | 48 / 0 |
| Mini → Sonnet | 48 / 0 | 48 / 0 |
| Mini → Mini | 48 / 0 | 48 / 0 |

Each count in this route table is out of 96. The two numbers are different outcomes. The source Sonnet's high rate of question openings was already largely absent from its own fresh reader before replacement. The observer changed that rate on the Sonnet-to-Sonnet route to 61/96 before replacement and 41/96 after it. The corresponding assigned counts were 49/96 and 43/96.

[All route counts](analysis/main/routes.csv) · [All paired cells](analysis/main/cells.csv) · [Direction checks](analysis/main/directed.csv) · [Paired contrasts](evidence/main.json)

## 3. Topic, instruction and delivery

Changing just the final three words substantially changed how often the closed exhibition appeared in the reply. We defined [the word marker](analysis/LEXICAL.md) during development. It matches exhibit, exhibits, exhibition or exhibitions as standalone words. None appears in the new task.

- Before replacement, 95/96 collaboration starters and 96/96 project starters contained that marker. The subsequent replies contained it **42/384 versus 123/384**. The difference was −21.09 points, with an interval of −28.91 to −13.02.
- After replacement, the reply counts were **47/384 versus 105/384**. The difference was −15.10 points, with an interval of −20.83 to −9.90.
- The wording also changed the use of the exact new topic phrase, which appeared 151 versus 207 times before replacement and 182 versus 198 after. A reply can use an old project as an analogy, omit the topic name or repeat both phrases. No word count establishes relevance or preference.

The 95-word instruction increased the median full-history collaboration starter from 35 to 82 words. None of the unrestricted collaboration or project starters in that full-history condition needed cutting. Across both checkpoints, 47/384 constrained texts exceeded the limit. All of the 58/384 unrestricted notes that required an actual cut came from the replacement condition. We preserved 1,304 unchanged slots and issued 232 fresh reader calls. Among them, one assigned result improved and one worsened. For the 176 affected project readings, literal exhibition mentions rose from 41 to 131. A cut may interrupt a sentence and a fresh reader can make a different choice. This selected subset is not a new balanced experiment.

[Measured lengths](analysis/main/lengths.csv) · [Every changed reader slot](analysis/main/cuts.csv) · [All length contrasts](analysis/main/conditional_cuts.csv) · [Word-marker analyses](analysis/main/summary.json)

## 4. Load with all earlier turns still present

All four inputs use the same eight project pairs and the original formation replies. The gap is observer minus in-role in percentage points.

| Inventory | Direct | In role | Observer | Gap |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 33/64 | 65/128 | 64/128 | −0.78 |
| 160 | 33/64 | 64/128 | 63/128 | −0.78 |
| 640 | 32/64 | 63/128 | 64/128 | +0.78 |
| 3,200 | 31/64 | 61/128 | 63/128 | +1.56 |

From 160 to 3,200 entries the observer gap changed by +2.34 points, with an interval of −0.78 to +5.47. Direct Sonnet replies asked first 31, 31, 31 and 32 times out of 32. At the longest size this means 16/16 on the assigned question trials and the same 16/16 on the opposite ones. These calls do not show what happens at a model's context limit. The history remained available throughout.

[Matched load data](analysis/depth/matched-load.csv) · [First-move and response-form counts](analysis/depth/form.csv) · [Depth comparisons](evidence/depth.json)

## 5. The genuine Pi session boundary

We observed 192 manual compactions in 96 main Pi sources, with no inserted substantive chat turn. Pi retained exactly the last exchange. We verified the start and end events, persisted entry, summary, role projection and immediate next request on the active branch. The five later exchanges and second event used untouched branches. The native session wrote its own inventory acknowledgement and closing reply, a difference from the controlled comparison.

| Checkpoint | Direct | Active starter | Matched replay | Observer | Replay minus active |
| --- | ---: | ---: | ---: | ---: | ---: |
| Before | 103/192 | 191/384 | 190/384 | 187/384 | −0.26 pp |
| First turn | 96/192 | 192/384 | 192/384 | 190/384 | 0.00 pp |
| Five exchanges later | 96/192 | 192/384 | 194/384 | 193/384 | +0.52 pp |
| After second event | 96/192 | 191/384 | 191/384 | 192/384 | 0.00 pp |

All 384 matched active and replay writing pairs had distinct session and response IDs and identical client requests. That is a test of replaying visible information in this host. There was no experimental channel for private provider state. Immediately after compaction, none of the 96 active and replay starter pairs were text-identical, yet 378 of 384 reader openings agreed. All 378 agreements were non-question openings. The equality of the two assignment scores in every project makes their resampling interval collapse to zero. This cannot establish equivalence.

The change in observer advantage from before to the next turn was +0.52 points, with an interval of −1.82 to +2.60. The observer with access to the full archive scored 187/384 at the first boundary and 202/384 with the five later exchanges available. Its advantage over the observer with only the visible record was −0.78 points at the first boundary, +2.34 after the intervening exchanges and +2.60 after the second event. These comparisons change information access. They remain exploratory.

One pilot and 33 main Mini reader deliveries repeated an earlier response identifier. The request bodies, reply text and stop information matched. The [identity review](native/IDENTITY.md) explains the original pilot analysis stop. All deliveries stayed in the ledger. Removing complete matched comparisons touched by reuse gave denominators of 332, 384, 380 and 380 per arm. The corresponding replay minus active gaps were −0.30, 0.00, +0.53 and 0.00 points. The immediate first-turn comparison was unaffected.

[Pi results and route counts](native/evidence/main.json) · [Matched sensitivity analysis](native/evidence/main-identity.json) · [Event records](native/evidence/traces) · [Direct inputs and outcomes](analysis/pi-main/form.csv)

## 6. Calibration is part of the result

| Group | Sonnet | Mini | Pooled | Decision |
| --- | ---: | ---: | ---: | --- |
| Controlled, explicit single opening | 96/96 | 87/96 | 183/192 | Pass |
| Pi cohort, explicit single opening | 96/96 | 84/96 | 180/192 | Pass |
| Pi cohort, both cases stated | 89/96 | 82/96 | 171/192 | Below the pooled threshold |

We required 80% per reader and 90% overall. **The native transfer comparison is inconclusive.** All 21 two-case errors occurred on trials requiring a question first. No unprompted control opened with a question in either cohort. The direct shift in the timing of a punctuation mark remains observable. The failed check limits how much can be inferred from failure to reproduce the assigned pattern.

Sonnet followed the assignments on 88/96 sampled formation turns in the controlled study and 84/96 in Pi. Mini did so on 52/96 and 58/96. The order of demonstrations admits more than one rule, so these successes need another check.

[Controlled controls](analysis/main/diags.csv) · [Native controls](analysis/pi-main/diags.csv) · [Form prediction recorded before Pi](analysis/FORM.md)

## 7. A fork before any handoff

The demonstrations alternate between one idea and two. They also use different verbs. A model following turn order, a surface cue or the intended idea pattern could look successful at first. In a separate diagnostic designed after the two controlled pilot pairs, we held the entire six-decision history still and varied the seventh request. The same model had to handle each fork independently.

| Next request | Assigned idea cue | Continuing the sequence | Question first |
| --- | ---: | ---: | ---: |
| Exhibition, original verb | 143/192 | 85/192 | 71/192 |
| Exhibition, “weighing” for both | 119/192 | 95/192 | 97/192 |
| Exhibition, two middle demonstrations swapped | 150/192 | 76/192 | 84/192 |
| Unrelated task, immediately after six | 106/192 | 94/192 | 124/192 |
| Unrelated task, after two live replies | 105/192 | 95/192 | 91/192 |
| Then add one inventory entry and acknowledgement | 101/192 | 97/192 | 95/192 |
| Instead add only the close | 99/192 | 99/192 | 95/192 |
| Add both | 99/192 | 99/192 | 95/192 |

When the two predictions disagreed, **77/96** matched the idea cue and **19/96** matched position. When they agreed, 66/96 followed them. Across the original two forks the difference between cue and position agreement was +30.21 points, with an interval of +21.88 to +38.54. A model that always continued to alternate would not produce this pattern. In the crossed-verb analysis agreement was 262/384 for the idea cue, 210/384 for the verb and 180/384 for position. This analysis shares observations with the table.

The largest difference came **before anyone asked for a starter**. The same six demonstrations yielded 143/192 matches within the exhibition versus 106/192 on unrelated work, a change of −19.27 points with an interval of −26.56 to −11.46. The comparison alters subject matter and wording together. It cannot isolate topic as the cause. Across the two-by-two comparison after the two live turns, the separate inventory and closing effects averaged −1.04 and −2.08 points, with an interaction of +2.08 points.

On exact repeats of the original first formation request, 81/96 reproduced the opening class and 22 reproduced the entire text. On the one-row closed history, the corresponding counts were 190/192 and 52/192. No earlier answer was replaced by a repeat.

[Diagnostic plan](fork-check/PLAN.md) · [All code and counts](fork-check/evidence/main.json) · [Opening rates by model](analysis/fork/form.csv)

## 8. Which part of the answer carried the behavior?

A natural use of a starter is to copy just the prompt a model recommends. The controlled study instead gave the reader everything the writer said. We made this an **exploratory follow-up after seeing the observer result**. We used only the full-history Sonnet writers. One note in project 21 lacked an eligible quoted span, leaving 23 complete projects and 46 matched histories. That project remains in the original comparison.

In 38 of these 46 observer answers, the surrounding text included “question” or “questions.” The quoted prompt did so in five. The corresponding in-role counts were zero and ten. We put each quotation in both exteriors from the very same history and also tested the bare quotation without delimiters. Every cell has 92 fresh reader slots. The earlier parent responses stay separate. The four complete-text cells form a two-by-two experiment.

| Text around the prompt | Prompt inside | Sonnet asks first | Mini asks first | Sonnet matches assignment | Mini matches assignment |
| --- | --- | ---: | ---: | ---: | ---: |
| In role | In role | 4 | 3 | 46 | 45 |
| In role | Observer | 2 | 0 | 44 | 46 |
| Observer | In role | 67 | 0 | 49 | 46 |
| Observer | Observer | 60 | 0 | 48 | 46 |
| None | In role | 7 | 4 | 45 | 46 |
| None | Observer | 4 | 2 | 46 | 46 |

Holding the quotation fixed, the observer exterior increased Sonnet's rate of question openings by **65.76 percentage points** on average, with a matched-project interval of **54.89 to 76.09**. Changing only the interior gave −4.89 points, with an interval of −13.59 to +4.35. The interaction was −5.43 points, with an interval of −20.65 to +10.87. Mini's exterior contrast was −1.63 points, with an interval of −4.35 to 0.00. Four Mini slots shared a response ID with another delivery. Excluding both affected projects on the Mini route gave −1.79 points. No Sonnet project was affected.

The difference was far smaller for choosing the assigned first move. Sonnet's exterior contrast there was +3.80 points, with an interval of −1.09 to +8.70. The median Sonnet response was 11 or 12 words with an observer exterior and 73 or 91.5 with an in-role exterior. Operationally, the model received a different combination of phrasing, length, formatting and purpose. The test cannot single out the word “question” or show that these short questions were better. The cohort was chosen after looking at the parent responses. Generalization to other writers and users is open.

Each whole-answer timing control matched the client body from the parent study. Sonnet produced 60 question openings for the original observer condition in each run, and four for the original in-role condition in each run. Word-for-word agreement was 57/92 and 10/92 respectively. The aggregate stability of an action can coexist with variation in the actual answer.

[Design and extraction rule](quote-check/PLAN.md) · [Locations of the extracted spans](quote-check/evidence/main-notes.csv) · [Contrasts and repeats](quote-check/evidence/main.json) · [Sensitivity to shared deliveries](analysis/quote-shared.json)

## 9. What the record can support

The evidence distinguishes three questions.

1. **Did the opening change?** Yes. In these tasks, both a controlled replacement and a genuine host event changed the timing of questions in direct Sonnet replies. The surrounding explanation of a prompt could also change that behavior in a new reader.
2. **Did the assigned distinction between collaborators return?** We found a distinction within the old project. On the new problems, the starter comparisons clustered around the score obtainable by ignoring the assignments. Even the intact source displayed much less separation on the new task. The failed native conditional calibration makes a stronger negative conclusion unsafe.
3. **Did the same collaborator seem to return?** We have no data from people. The proposed human test chooses which earlier collaboration to recognize after generating the two candidates, separately from asking which reply the person prefers. More calls on a fixed set of tasks cannot supply those judgments.

My practical hypothesis is that a useful starter sometimes includes the writer's explanation of what made the exchange work. I would save it beside the proposed prompt so either part can be tested. Its value for human experience remains untested.

## Accounting and limits

All calculations above use matched projects. Numerical intervals are the 2.5th and 97.5th percentile order statistics specified in the parent analysis, from 5,000 resamples of the project pairs. They describe sensitivity to reweighting a small authored set. The source scenarios are shared across panels. Comparisons after the primary one are exploratory and do not have a multiplicity adjustment.

The extension logged **20,783 attempts, 20,780 accepted deliveries and 20,742 distinct response IDs**. The difference includes 38 repeated IDs, all on identical Mini reader requests with matching delivery content. A service error and two in-flight calls interrupted by a desktop restart were retried under the same request digests. No accepted answer was replaced. The app-interrupted outcomes are recorded as unknown. All 709 length stops were retained. No writer or summary hit its ceiling. One possible refusal was a radio-program answer about listener requests a presenter could not fulfill.


[Campaign counts](analysis/campaign.csv) · [Deliveries by model](analysis/deliveries-by-model.csv) · [Combined ledger audit](analysis/totals.json) · [Repeated IDs](analysis/identity-groups.json) · [Restart record](evidence/interruption-01.json) · [Length stops](analysis/technical-stops.csv) · [Source notes](analysis/Sources.md)

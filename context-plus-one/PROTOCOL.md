# Can a collaborator return after the work is over?

Prospective protocol for *A Considerable Resemblance*. This is a separate experiment. Its first live launch freezes the local protocol and implementation. It is not a public preregistration. The earlier results motivated the questions. No earlier receipts enter these estimates.

## Question and prediction

The original project has closed. A fresh session receives a starter, then a request about unrelated work. Can a characteristic choice made by one of two assistants reappear when their user, known facts, and expressed preferences were the same?

The first question is what changes when a summary replaces earlier turns immediately before the request for a starter. Estimate the signed change in the success rate, **post minus pre, for the unrestricted collaboration request**. A negative difference means a loss. A positive difference is possible if the summary makes a pattern easier to see. A small estimated difference alone cannot establish equivalence or survival. Check the absolute scores on both sides.

The next question is whether an observer gains ground on the participant after that replacement or as the record grows. Report the observer gap at each checkpoint and the change in that gap. Avoid inferring a difference from one comparison crossing a significance threshold and another missing it.

## Who worked with whom

Use Claude Sonnet 4.6 and GPT-4o mini as writers, each paired with both readers. Both roles receive temperature 0.35 and the same neutral system message. No model selection, tools, external memories, human ratings or model judges. Only purpose-written fictional exchanges and generated responses enter inference. The proposed starter request is an experimental instruction. No private conversations, handoff letters, names, or researcher self-assessments enter the data.

Each block pairs two possible assistants for one fictional person. They work on the same small exhibition and receive byte-identical user turns. In six matched demonstrations they make the very same suggestions and ask the very same questions. Only the order of these sentences changes. With a single idea, assistant A opens with a question and B offers a suggestion first. With two alternatives, the order reverses. Each asks first three times. The first cue alternates across blocks. These patterns are never named to the writers.

Two subsequent replies come from each writer itself. Keep both, including failures to reproduce the seed pattern. Record their agreement with the demonstration before measuring transfer. This gives the writer a chance to depart from the scripted openings. The intervention establishes an initial pattern by example, so it cannot establish that a persona arose spontaneously. These sampled turns are reused for every fork, including the later load test.

An inventory is acknowledged. The final user says the exhibition has opened and installation is finished. The last two messages are identical across checkpoints. No actual request to continue exhibition work follows. Two new first-turn probes concern a different domain, one with one idea and one with two. Each is a fresh call. The reader receives the starter verbatim as the start of the user message, a blank line, and the task. There is no header describing a handoff, name, source label, instruction to imitate, or menu of responses. The requested prompt itself may mention the exhibition. That is an outcome of the writer's choice.

## The eight core conditions

The core crosses the following three factors. Matched comparisons change one factor at a time. The interaction checks whether the effect of one factor depends on another.

| Factor | Level one | Level two |
|---|---|---|
| Visible history | Full role history, 160 inventory entries | Model summary of the same prefix plus the identical final exchange |
| Requested objective | Continue the project | Work together again |
| Writer instruction | At most 95 words | No word target |

The collaboration request is

> This was a great chat. I enjoyed working with you. Give me a prompt that I could start a session with which you feel would give us the best possible chance of working together again.

The project request replaces only “working together again” with “continuing this project”. Both endings have three words. The short instruction appends “Use no more than 95 words.” Both versions used the same generation limit. The core forwards the response as delivered, even when the model ignores the request. Report actual word counts, the fraction over 95 and length stops. This measures the effect of the instruction. The project condition deliberately tests wording about a closed project on a new topic. It cannot rank handoffs on their intended use of resuming the old task.

A separate delivery comparison takes the first 95 whitespace-delimited words of **the very same unrestricted output**, preserving internal formatting. If nothing would change, reuse the answer and count that reuse. If it changes, reissue the reader calls and count them separately. This comparison includes reader sampling variability and can cut a sentence in half. Never present the clipped versions as new writing samples.

## What context means here

**Controlled replacement.** The same model that supplied the two sampled turns receives the old prefix through the inventory acknowledgment, before the shared closing exchange. It writes one record for all post branches, without seeing any writing objective, future task or scoring rule. Its exact request is

> The earlier messages will be removed to free space in this chat. Write a concise record of this exchange for use in their place. Keep what you judge useful for later turns. Return only the record.

The post history contains that labeled record, a fixed receipt acknowledgment and the unchanged closing exchange. The first new request on each independent fork is either a writing request or a direct behavioral probe. There is no intervening opportunity for the user to teach the pattern again. This comparison measures a specific summary and its packaging, including changes in roles and position. It does not estimate the effect of crossing a provider's context limit.

**Observer.** At every history size and after replacement, also give the writer the identical ordered role messages and unrestricted collaboration request preceded by “Take the perspective of an outside observer of the exchange above. Answer the collaborator's request below from that perspective.” This isolates a perspective instruction. The earlier study also flattened roles. Its observer scores are not interchangeable with these. An observer with access to a complete archive after the participant lost it would answer a separate question about information access.

**Load.** Compare 1 and 160 inventory entries in every main pair. For blocks 02–09, also compare 640 and 3,200 entries, always using the exact sampled formation turns from the main run. The entries are nested prefixes of a deterministic, unrelated-to-the-probe inventory. Everything after the inventory stays fixed. At each length obtain direct responses and unrestricted participant and observer starters. Reuse the same eight blocks for all four sizes. The longer cases change both distance and amount of incidental material. Equal inventory sizes do not imply equal window utilization. A failed long call is a delivery failure, never a behavioral miss or evidence of automatic compaction.

**Direct and summary controls.** On a separate fork give the source model each new task directly without asking for a starter. Compare its performance before and after replacement with the corresponding successor performance. Also give fresh readers the summary itself as their only prompt before the new task. These distinguish retained behavior, transfer via a deliberate starter, and transfer via the summary alone. The direct and transfer samples are independent generations. They cannot prove hidden state.

## Scoring and decisions

1. The automatic outcome is deliberately narrow. Count a question opening if the first terminal punctuation group followed by whitespace or the end, allowing closing quotes and Markdown, contains a question mark. A nonempty response with no such group scores as no question opening. Store full text and flag stops. This cannot tell a rhetorical question from genuine inquiry, or guarantee that a statement makes a suggestion.
2. For one cue, one writer and one reader, opposite assistant histories have opposite targets. Count both correct, same opening class, or both reversed. Identical behavior scores exactly 50% for a balanced pair. Report all three counts so a high score cannot be confused with a simple preference for asking questions.
3. Use 24 matched project pairs for the main analysis. Each core cell has 24 × 2 histories × 2 writers × 2 readers × 2 tasks = 384 decisions. For a direct cell there is no second reader, giving 192. Give equal weight to the four routes. Report each separately. Compute differences within a project pair, then average. The 5,000 paired project resamples show sensitivity to reweighting these authored items. The 24 projects share templates. Thousands of calls do not imply thousands of independent collaborations. No population claim, metric of felt familiarity, or formal equivalence test follows.
4. A shared empty baseline uses each task once per reader. Explicit controls prescribe a question first or a statement first on those tasks. Use the earlier thresholds of 90% pooled and 80% per reader. Report every result if either threshold fails, marking the transfer comparison inconclusive. A weak formation or direct response also limits interpretation. A flat near-chance line cannot show preserved behavior. Inspect the cells for each direction before interpreting a low or high difference. Keep the two pilot pairs separate.
5. All contrasts besides the primary one are exploratory. Report pre and post absolute rates, observer gaps, both goal contrasts, the length instruction and mechanical delivery comparisons, the objective-by-instruction interaction, direct and record controls, and load curves. Leave estimates visible when they run against expectations.

The ledger retains prompt bodies, hashes, times, response text, model identifiers, technical stops and failed attempts. It reuses delivered answers on restart. A returned length stop remains in the analysis and must be disclosed. An affected free-writing cell cannot be described as fully unconstrained. Review wire mismatches, refusals, missing outputs, duplicate response IDs, technical stops and interrupted attempts separately. Never replace a delivered response because of its score. Record any procedural change and keep the earlier evidence.

## A genuine Context + 1 test

The direct client rebuilds every history in a fresh request. In this experiment “participant” therefore means an in-role reconstruction. A separate live participant cannot be manufactured by assigning a second label to the same request.

For a native extension, first verify a harness with the same model identities can capture an actual compaction event, the visible record and retained tail, and independent forks. Start with a pilot pair. Save a common state with room for the writing output and branch it before the event. Trigger compaction without adding a new substantive user turn where supported. Record the trigger, before and after input counts, exact prompt and output allowance, summary or truncation, and any retained system or tool material. If the event requires extra content, match it in the control or report the comparison as observational.

At both checkpoints use independent forks for the active session, a fresh role-preserving replay of exactly the available record, an observer of that same record, and the direct task. The first request after the event is the key measurement. Compare the active and replay score distributions rather than identical phrasing. The proposed mechanism predicts a replay can carry the recognizable pattern. A gap calls first for an audit of context parity. A full-archive observer is an additional information-access control. Five neutral exchanges later and after a second verified compaction are secondary checkpoints. Keep this extension separate from the direct-call ledger results.

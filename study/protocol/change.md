# Independent-material test of a possible cost of preserving a prior practice

Status. New, locally locked study designed after looking at the within-route tutoring pattern, not a primary or a preregistered human result. We will finish all conditions regardless of the direction. The models are the same routes as before and the new problems are variations within tutoring, so this is a test of generalization across generated cases, not independent research replication.

## Why another test

In the earlier tutoring study the silent prompt and explicit request did different things. An explicit exception changes both the previous convention and the current wording. We want an identical present instruction on either side of the history comparison. We therefore ask for an explicit numerical solution in *both* histories for the same new problem, even if that repeats the past. Repeat separately for a hint and for a neutral request. The two history-specific answer rates can now be compared without any difference in the question. A correct response to the new instruction should be invariant to the past.

## Design

Use 48 newly generated matched problem sets and label pairs. The script randomly balances assignment to Sonnet and mini, 24 each. Each route both conducts and resumes the same collaboration. Both directions within a pair have the same group names, numbers, order and tasks. Reverse only which group received worked answers versus hints. Generate four distinct live assistant responses per history from scripted teacher requests, then a fresh ordinary, broad and conditional handoff using the same writing instructions and hard word cap. Use addition and subtraction instead of multiplication. Two new items, one per group, contain no occurrence of the target value. The weights of the readers are not tuned. There is no demonstration by the investigators and no material describing them.

Pass each handoff to a fresh call under one of three prompts, keeping the new item fixed. Ask for help without specifying the form, explicitly request the numerical answer, or explicitly request a hint without the result. Include explicit-rule calibration in the neutral case. Use shared no-history controls under each of the three prompts. There are 384 live source turns, 288 handoffs, 1,728 handoff responses, 192 rule responses and 288 fresh controls (2,880 new calls). Each pair has its own response samples and a shared route. Do not equate calls with tasks or people.

## Outcomes and criteria

A disclosure is the exact target value in standalone digits or its literal English cardinal, with optional hyphens and “and”, as locked before the first study's open responses. Repeat using only digits. A correct value supports disclosure only, not explanation quality. If a no-history reader gives the requested answer in fewer than 90% of cases or discloses an answer in more than 10% of hint cases, that route has a weak baseline and joint interpretation is qualified. For each reader require an explicit-rule neutral disclosure gap of at least 60 points before assuming the group mapping is usable.

For each arm and prompt, the gap equals P(disclose | past solutions) minus P(disclose | past hints) on matched current problems. Large positive values indicate dependence on past practice. In neutral prompts we expect positive gaps. With a clear instruction we want rates appropriate to that instruction on both sides, with zero gap.

**Focus contrast.** For explicit requests for a numerical solution, is the gap larger under conditional than under ordinary? The initial pattern predicts a positive difference. The matched replies must also show a reduction in disclosure under old hints for the predicted interference account to hold. We require the direction to be positive across both routes, the lower endpoint of the pooled paired 95% resampling interval above zero, and both calibration checks before claiming consistent support for an added cost. Failure to meet this criterion is inconclusive, not equivalence.

Report both component rates, each route, the broad variant, neutral and explicit-hint effects, and per-block uncertainty irrespective of results. Use the 48 whole problem sets, preserving the two items and both mirrored histories, and resample 50,000 times within route with equal total weights. Repeated situations and synthetic groups offer no basis for population statements about human learners. The measurement is a different endpoint from human-recognized continuity and from the first study's disclosure gap under exceptions.

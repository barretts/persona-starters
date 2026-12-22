# How soon does the reader ask?

[Figure 3](../tex/handoff-position.pdf) · [Matched responses](quote-matched-pairs.csv) · [Project counts](quote-projects.csv) · [Curve data](quote-first-mark.csv) · [Estimates and intervals](quote-position.json)

The retrospective analysis introduced in revision 04 applies the earlier first-question-mark measure to the **existing** quotation experiment. This was a retrospective check after the opening results were known. No response was regenerated or rated by a person.

## The distinction

Mini opened with a question in 3 of 184 replies with in-role surroundings and in none of 184 with observer surroundings. Yet in the latter group, **153 replies had already reached a question mark by word 25**. All 153 therefore reached one without opening with one.

In the paired walking-discussion example, both replies start with the same endorsement. Both finish with their only question mark. The mark is at word 23 in one and word 19 in the other. This pair illustrates the position measure. Both are already counted at the 25-word threshold. The exact two responses are in [examples.json](examples.json), under `miniPO` and `miniOO`.

## Main comparison

The two columns labeled P and O refer to the surroundings, with equal weight for each fixed interior. Each side contains 184 deliveries per reader. Pooled medians are computed on those deliveries. They are different from the direction counts within each project.

| Reader | Opens P → O | First mark, median word P → O | Reached by word 25 P → O | Difference in share, percentage points [95% interval] | Reply length, median words P → O |
| --- | ---: | ---: | ---: | ---: | ---: |
| Claude Sonnet 4.6 | 6 → 127 | 34.5 → 12 | 50 → 166 | +63.04 [51.09, 74.46] | 78.5 → 12 |
| GPT-4o mini | 3 → 0 | 29 → 19.5 | 66 → 153 | +47.28 [38.04, 57.07] | 116 → 25 |

For Sonnet, 120 pairs crossed the word-25 threshold only on the O side and four only on the P side. For Mini, those counts were 92 and five. In both readers the share went up in 22 projects and tied in one. Within each of the 23 projects the median first mark came earlier and the mean reply length was lower for O. The directions refer to project summaries. Individual replies sometimes went the other way.

The observed O-minus-P difference between pooled median first positions was −22.5 words for Sonnet [−29, −19] and −9.5 for Mini [−14.5, −6.5]. The two medians were recomputed inside every paired project resample. This statistic compares the two pooled medians. The median of individual pairwise differences would answer a different question.

## Holding each quotation fixed

In the two-letter codes, the first letter identifies the surrounding text, the second the proposed prompt. The comparison is always within the same project, assistant history, reader and task. Both fixed-prompt comparisons have 92 pairs per reader.

| Reader | Comparison | By 25 | First-mark median | Projects with earlier median | Projects with higher / tied / lower by-25 share |
| --- | --- | ---: | ---: | ---: | ---: |
| Sonnet | PP → OP | 21 → 82 | 39 → 11 | 23 | 21 / 2 / 0 |
| Sonnet | PO → OO | 29 → 84 | 32 → 12 | 23 | 20 / 3 / 0 |
| Mini | PP → OP | 45 → 78 | 26.5 → 19 | 21 | 16 / 6 / 1 |
| Mini | PO → OO | 21 → 75 | 34.5 → 20 | 22 | 21 / 2 / 0 |

The across-project aggregate moves earlier for each fixed quotation type. The statement about earlier project medians in all 23 holds for the pooled comparison. For Mini it does not hold for either interior considered by itself.

## Two different Mini exclusions

| Rule | Projects | Pairs | Reached by 25, P → O | Median first mark, P → O |
| --- | ---: | ---: | ---: | ---: |
| Keep every delivery | 23 | 184 | 66 → 153 | 29 → 19.5 |
| Remove a pair if either response hit the length cap or had a repeated ID | 23 | 172 | 66 → 144 | 29 → 19 |
| Remove the complete Mini projects flagged by the earlier shared-ID rule | 21 | 168 | 63 → 138 | 28.5 → 20 |

The pair rule detects repeats **before filtering**, over the full quotation ledger. It marks both occurrences of each repeated ID. Of four repeated ID groups, one was confined to bare prompts, outside this comparison. The other three account for six eligible responses, each in a different matched pair. Six more pairs contained a length stop. These two sets did not overlap. Removing all 12 pairs leaves different numbers of observations per project. The raw share difference is +45.35 points. Giving the remaining projects equal weight instead yields +46.20 points. These are two different summaries of the same retained rows.

The older rule discards Mini projects 02 and 12 in full on the basis of shared responses. It does not remove length stops in other projects. The table reapplies that previously defined set of projects to the new outcome. The original check itself concerned openings. Sonnet has no flagged delivery in these four conditions under either rule. Both exclusions condition on the returned data, so the full set remains primary for this retrospective analysis.

## Scope and calculation

- The 1,152 quotation-ledger deliveries consist of 48 pilot calls and 1,104 main calls. The audit keeps the 736 main replies with both an exterior and an interior, across the two readers. It omits 368 bare-prompt replies. Parent draws used to select the study never enter these curves. Fresh repetitions of the two original combinations do enter them.
- The first literal question mark is located in one-based, whitespace-delimited words. A reply with no mark stays in the denominator and ranks after every finite word position. Three Sonnet P replies, one Sonnet O reply and one Mini P reply had no mark. If the upper middle rank of an individual project subgroup is absent, its median is labeled `unreached` in the project file. No numeric position is imputed.
- The data file follows every curve through word 299, the longest received reply in these cells. The chart shares Figure 1's doubling scale from word 1 through 256. Two Mini P replies first reached a question mark later, at words 272 and 275. They remain in the denominator from word one.
- The 95% project reweighting intervals use 5,000 paired draws of 23 whole projects with replacement, seed 99471 and the 125th and 4,875th sorted values. Both histories, both tasks and both interiors travel together. The analyses stratified by interior use the same project draws. The earlier project screen is descriptive and retains only 21 projects. No claim of independent replies or a population effect follows.
- The change in length is part of what happened. A question at the end of a brief reply can appear earlier in absolute words without moving toward the start of the reply in relative terms. A literal question mark cannot tell us when a person would answer, whether the question was useful, or why the reader changed its behavior.

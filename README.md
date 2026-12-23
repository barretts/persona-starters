# Persona Starters

**Published on Zenodo, 23 December 2026** · Barrett Sonntag

- [The First Reply After Context Compaction in Five Language Models](https://doi.org/10.5281/zenodo.25547594)
- [A Considerable Resemblance: What Model-Written Handoffs Carry Across Tasks](https://doi.org/10.5281/zenodo.25547608)
- [PDFs, editable sources, analysis and checks](papers/) · [BibTeX](papers/Zenodo-Records/citations.bib)

The reports measure response length, question placement and transfer across tasks. The broader question of human recognition remains open.

## The original research question

The [first archive](https://github.com/barretts/persona-starters/tree/ca9fcc3226838d572523e4ea4b9debdcdd3354ed) recorded our assessment of the broader claim about recognizable collaborators.

> We didn’t find evidence we considered strong enough to publish this as a paper. We’re sharing the data, code, and drafts anyway, so you can check our conclusions or ask a better question.

A project can be finished and you may still want to work with the same collaborator again. Could you ask an AI assistant to write an introduction for a fresh session and recognize something you valued about working together, even on an unrelated task?

We never established that. Nobody rated the replies for familiarity, helpfulness, or preference. The experiments measured narrower features of model behavior. The working title *A Considerable Resemblance* survives here in the drafts.

## What we could measure

In one study, 24 fictional exhibition projects each had two histories. In one history the assistant asked a question first when the user proposed one idea and offered a suggestion first when the user proposed two alternatives. The other history reversed that pattern. Each branch then faced the same two requests about a different project.

We asked five models to write a starter for working together again, without a word instruction. We gave each starter to each of the five models as a fresh reader. The original four writer–reader combinations came from the earlier study. The extension added 21. They share projects and prompts.

Of **1,200 matched pairs** of replies to the same new request, the reader used the same kind of opening under both histories in **1,075**. It matched both assigned openings in **61** pairs and reversed both in **64**. Overall, 1,197 of 2,400 replies matched the assignment. Always opening with a statement would have matched 1,200. The simple distinction we planted in the histories gave us little evidence of transfer through those starters. It cannot stand in for everything someone might recognize.

We also measured what happened on the first direct reply after manual compaction in the Pi session host. These are separate branches of the experiment.

| Reader | Question openings before | Immediately after | Replies still containing a question mark after |
| --- | ---: | ---: | ---: |
| Claude Sonnet 4.6 | 92/96 | 0/96 | 96/96 |
| GPT-4o mini | 11/96 | 0/96 | 85/96 |
| Gemini 3.7 Flash | 47/96 | 0/96 | 96/96 |
| GPT-5.6 Terra | 1/96 | 0/96 | 71/96 |
| Claude Haiku 5.5 | 7/96 | 0/96 | 96/96 |

The starting rates varied widely. Terra had a question mark somewhere in only 32 of 96 replies before compaction, so that count actually rose. Responses also changed length. Punctuation alone cannot tell us whether a question helped anyone or whether the conversation improved.

## Explore the archive

- [Study map and limitations](ARCHIVE.md) explains what was held fixed, what changed, and what is missing.
- [Five-model results](model-extension/main-results/) include [individual scores](model-extension/main-results/scores.csv), [paired comparisons](model-extension/main-results/paired.json), and [calibration](model-extension/main-results/calibration.json).
- [Earlier findings](context-plus-one/Results.md) and the [replay study](retained-exchanges/Results.md) cover summaries, handoffs, and restoring two exchanges.
- [Drafts, notes, and supporting material](ARCHIVE.md#drafts-and-background) include the earlier papers, figures, and unrun human study prototype. The drafts predate the five-model results.

## Check it offline

Use Python 3.11 or later from the root of a fresh checkout. These checks use the standard library and the files in this repository. They make no network requests.

~~~sh
python3 -B archive.py
python3 -B recount.py
python3 -B check_panels.py
~~~

The [saved recount](RECOUNT.txt) shows the expected results. To extract the three packed public ledgers into a new directory, run the following optional command.

~~~sh
python3 -B archive.py --restore ../persona-ledgers
~~~

This is a redacted archive. The original collection scripts and draft release instructions are historical records. Use the commands above for this copy. See [what changed for public release](ARCHIVE.md#what-changed-for-public-release) before doing any new text analysis.


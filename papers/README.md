# Persona Starters reports

Barrett Sonntag published these two technical reports on Zenodo on 23 December 2026. Both reports are open under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Download BibTeX citations](Zenodo-Records/citations.bib). The reports use the same [archived experiments](https://github.com/barretts/persona-starters/tree/ca9fcc3226838d572523e4ea4b9debdcdd3354ed). They score distinct replies but share the exhibition design, some source histories and the opening rule. Neither study tested whether people would recognize or prefer a previous collaborator.

## The First Reply After Context Compaction in Five Language Models

[Zenodo DOI 10.5281/zenodo.25547594](https://doi.org/10.5281/zenodo.25547594) · [PDF](Zenodo-Records/01-First-Reply.pdf) · [LaTeX](Zenodo-Records/Sources/Compaction/) · [Source ZIP](Zenodo-Records/Sources/01-First-Reply-source.zip)

In a retrospective comparison, 472 of 480 matched replies were longer after manual compaction. The study distinguishes the recorded host event from controlled replacement, increasing the amount of material in an intact history, and restoring two exchanges.

## A Considerable Resemblance

[Zenodo DOI 10.5281/zenodo.25547608](https://doi.org/10.5281/zenodo.25547608) · [PDF](Zenodo-Records/02-Considerable-Resemblance.pdf) · [LaTeX](Zenodo-Records/Sources/Handoffs/) · [Source ZIP](Zenodo-Records/Sources/02-Considerable-Resemblance-source.zip)

Across 25 writer–reader pairings, an observer instruction more than doubled the number of question openings. It produced little change in how often the reader matched the assigned pattern. A tutoring comparison shows when an ordinary handoff did carry a strong distinction between histories.

## Data and supporting work

- [Published PDF and source checksums](Zenodo-Records/SHA256SUMS)
- [Evidence, code and derived tables](Review-01/Evidence/) and [verification record](Review-01/Review/Checks.md)
- [Scope and overlap](Review-01/Review/Read-first.md) and [source audit](Review-01/Review/Sources.md)
- [Earlier review bundle](Persona-Starters-review-01.zip) and [checksum](Persona-Starters-review-01.zip.sha256)

The [Zenodo copies](Zenodo-Records/) include their respective DOIs and link to one another. The PDFs match the public Zenodo downloads byte for byte. [Reports-01](Reports-01/) preserves the named pre-deposit copies. [Review-01](Review-01/) preserves the earlier review copies and the original analysis package as assembled. Its status notes and blank bylines refer to that stage. The reports use the same analyses, tables and figures.

To rebuild either PDF, extract its source ZIP into its own directory and run `pdflatex -no-shell-escape main.tex` three times. The compiled bibliography is included.

## Reproduce the manuscript results

The paper analysis pins the checksums of the original data snapshot. The root manifest now also lists these papers. From a full clone, run the commands below at the repository root to provide the exact original data to the analysis. The first two Python commands use the standard library. See the [evidence notes](Review-01/Evidence/README.md) for the optional comparison and figure dependencies.

~~~sh
work=$(mktemp -d)
mkdir "$work/archive"
git archive ca9fcc3226838d572523e4ea4b9debdcdd3354ed | tar -xf - -C "$work/archive"
python3 -B papers/Review-01/Evidence/analyze.py "$work/archive" "$work/derived"
python3 -B papers/Review-01/Evidence/tables.py "$work/derived" "$work/tables"
diff -qr papers/Review-01/Evidence/derived "$work/derived"
~~~

An identical result produces no output from the final command. A checkout without the old commit can use the linked [data snapshot](https://github.com/barretts/persona-starters/archive/ca9fcc3226838d572523e4ea4b9debdcdd3354ed.zip) instead.

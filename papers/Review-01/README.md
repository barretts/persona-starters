# Persona Starters · manuscript review 01

**Prepared for human review, 22 December 2026.** The two papers answer different questions. The earlier public archive and private studies remain unchanged. No manuscript has been submitted or uploaded.

| Reading copy | Main question | Editable material |
| --- | --- | --- |
| [The First Reply After Context Compaction in Five Language Models](01-The-First-Reply-After-Context-Compaction.pdf) · 13 pages | How does the first turn change, and which features reappear when two exchanges return? | [LaTeX](Compaction/main.tex) · [Independent source ZIP](01-The-First-Reply-After-Context-Compaction-source.zip) |
| [A Considerable Resemblance](02-A-Considerable-Resemblance.pdf) · 16 pages | Can a written handoff preserve when two collaborators respond differently? | [LaTeX](Handoffs/main.tex) · [Independent source ZIP](02-A-Considerable-Resemblance-source.zip) |

Start with the [editorial note](Review/Read-first.md) for the scope, overlap and unresolved author decisions. The [citation audit](Review/Sources.md) maps the literature to the claims. The [verification record](Review/Checks.md) covers the data, document and packaging checks.

## Build a paper

Each source ZIP contains seven files, including two vector figures and a compiled bibliography. Extract either ZIP to its own empty directory. From that directory, with a standard TeX Live installation, run the following commands. The same commands work on a copy of either editable directory.

~~~sh
pdflatex -no-shell-escape -halt-on-error main.tex
pdflatex -no-shell-escape -halt-on-error main.tex
pdflatex -no-shell-escape -halt-on-error main.tex
~~~

After editing the bibliography, run `bibtex main` after the first pass. No network or model connection is needed once the TeX packages are installed. The resulting file is `main.pdf`. Author fields are intentionally blank. Each paper's title and visible author line are set in `main.tex`. Review labeling and typesetting are in `style.tex`.

## Inspect the evidence

[Reproduction instructions](Evidence/README.md) cover all numerical tables and figures. [Derived data](Evidence/derived/) and the [original public archive](https://github.com/barretts/persona-starters/tree/ca9fcc3226838d572523e4ea4b9debdcdd3354ed) serve different purposes. The review bundle includes the new analysis and the results needed to inspect it. A full reconstruction starts with that public archive. No private source material is necessary.

To verify this bundle on macOS, run `shasum -a 256 -c SHA256SUMS` from its top directory. The manifest excludes itself.


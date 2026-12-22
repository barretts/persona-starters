> Historical record. The [public archive](../../README.md) describes the available files and current offline checks. Original verification and release instructions refer to the earlier private copies.

# Working manuscript

This is a new, local working edition of *A Considerable Resemblance*. The source of the previous edition was taken from the verified earlier source release. Its three studies and later arithmetic analyses remain identifiable. The fourth experiment concerns a different question about the assistant's own way of working after an exhibition has closed. Never combine the original and new calibration gates.

## Typesetting

From this directory, build with `tectonic --keep-intermediates main.tex`. The bibliography is supplied as both BibTeX entries and a compiled bibliography. The numeric tables and figures are static files in this directory. The PDF in the parent directory is the readable copy. The source archive can be built independently of the live infrastructure.

## Editorial status

The opening uses the approved project and persona distinction as motivation. The private dialogue is outside the research evidence. All exhibition stimuli are synthetic, and the human designs are proposals. This paper has not been submitted. Human authorship, the full interpretation, institutional or research oversight requirements for any future human work, archive permissions and a final check of submission metadata remain for the authors before public release.

## Packaging for review

The revised source archive has a top-level `main.tex`, included text and tables, two vector figures, `references.bib` and a corresponding `main.bbl`. These match the [arXiv TeX preparation guidance](https://info.arxiv.org/help/submit_tex.html) on including a bibliography. The separate reproduction bundle holds the measurements and software. Its earlier-study archive is preserved intact.

The draft describes generative assistance in the research-process paragraph. [arXiv's policy for generative AI tools](https://info.arxiv.org/help/moderation/index.html) calls for disclosure of substantial use and leaves responsibility with human authors. The source has no invented author list or claim of human approval. Human authors should confirm the byline and responsibility for the finished text. Local typesetting does not establish how arXiv will process a submission.

## Optional figure and table checks

In the full reproduction directory, run `python3.11 -B manuscript/build_tables.py` to reconstruct and compare the numerical rows. Run `python3.11 -B manuscript/figure.py` with ReportLab 4.4.10 for an exact rendering check of the direct-response chart. The finished figures are already included. Neither step calls a model.

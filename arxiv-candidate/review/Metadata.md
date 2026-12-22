> Historical record. The [public archive](../../README.md) describes the available files and current offline checks. Original verification and release instructions refer to the earlier private copies.

# arXiv metadata

Prepared 20 December 2026. The three plain-text files below are the copy sources. They use ASCII, expand the typesetting commands and match the candidate. The title and abstract are 93 and 1,219 characters respectively, excluding the final newline.

## [Title](title.txt)

A Considerable Resemblance: How Summaries and Handoffs Shape Question Placement in AI Replies

## [Abstract](abstract.txt)

Across 24 paired fictional projects, Claude Sonnet 4.6 opened 92 of 96 replies with a question before manual context compaction in the Pi agent host and 0 of 96 on the first turn afterward. All 192 replies contained a question mark. The median position of the first mark moved from word 7 to word 26. We scored openings by the first terminal punctuation group. Before collecting the Pi replies, we predicted a drop in question openings based on an earlier controlled reconstruction. Adding material to the intact history did not reproduce the drop. In an exploratory experiment on 23 of the projects, we held each proposed handoff prompt fixed and exchanged the text around it. Switching from in-role to observer commentary raised Sonnet's question-opening rate by 65.76 percentage points (95% project reweighting interval 54.89 to 76.09). GPT-4o mini rarely opened with a question under either condition. In a retrospective analysis of the same replies, both models reached a question mark earlier and wrote shorter replies. We cannot separate these changes. The Pi study missed its calibration threshold for recovering an earlier assistant's pattern. Whether people would recognize a valued collaborator remains open.

## [Comments](comments.txt)

18 pages, 3 figures, 10 tables

Recheck the page count after adding the author information. No journal, conference, institutional report number, DOI, funding, conflict or publication status is asserted. Enter a report number if the institution supplied one. The DOI of the earlier Zenodo report belongs in the bibliography only. See [arXiv's required and optional fields](https://info.arxiv.org/help/prep.html).

## Category recommendation

**Primary category — cs.CL (Computation and Language)**

The empirical objects are generated language, the structure of conversation records and the placement of question marks in model responses. The methods compare message histories, model-written prompts, and two language models. This places the work in natural language processing under the [official category taxonomy](https://arxiv.org/category_taxonomy).

**Cross-list — leave empty initially**

The interaction-design implications may interest cs.HC readers. The manuscript leaves human recognition and preference to a proposed study. I would reserve an HCI cross-list for a version with a stronger human-factors contribution. The primary recommendation is editorial. A moderator may classify the paper differently under the [moderation policy](https://info.arxiv.org/help/moderation/index.html).

## Author decisions

- **Authors and affiliations.** Confirm every human author's name, order, consent and accurate current affiliation, if any. Use the same author list on the title page and in the form. Follow [the author-field instructions](https://info.arxiv.org/help/prep.html) for names and affiliations. The empty byline in the review copy is intentional. Anonymous submissions are not accepted. The AI assistance disclosure is in Appendix E.
- **Rights and license.** Choose the [distribution license](https://info.arxiv.org/help/license/index.html) personally after considering all rights holders, third-party material, funder and publisher terms. The selection is irrevocable for that version. CUPID's data license does not make the manuscript's choice for you.
- **Submission history.** The numbers on the local drafts do not establish arXiv versions. If this work already has an arXiv identifier, review [replacement guidance](https://info.arxiv.org/help/versions.html) before starting another submission. The cited Zenodo technical report concerns a different work. No arXiv identifier or account eligibility was assumed.
- **Account and declarations.** Confirm the [endorsement](https://info.arxiv.org/help/endorsement.html) and [rate-limit](https://info.arxiv.org/help/moderation/index.html) position of the submitting account. The current general limits are two new submissions per UTC calendar month per author and three new active submissions at once. Review and accept any [submission agreement](https://info.arxiv.org/help/policies/submission_agreement.html) and declarations yourself. None has been accepted here.

## Source processing

Use the source archive after the byline is set. Choose **pdfLaTeX** with the default TeX Live 2025 option. [TeX Live at arXiv](https://info.arxiv.org/help/faq/texlive.html) identifies the 3 August 2025 snapshot. The four-file source has one top-level manuscript with inline bibliography and three PDF figures. No shell commands, extra styles, external fonts, model access or supplementary data are required. arXiv [requires the source for a TeX manuscript](https://info.arxiv.org/help/submit/index.html). Review the [processor output](https://info.arxiv.org/help/submit_tex.html) and metadata in the portal before deciding whether to finish submission.

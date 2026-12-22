> Historical record. The [public archive](../../README.md) describes the available files and current offline checks. Original verification and release instructions refer to the earlier private copies.

# Local checks for the submission candidate

Checked 20 December 2026. This is a preparation record. It establishes neither an arXiv moderation decision nor author approval.

## Source and PDF

- The [Expanded source](../upload-source/) has four top-level entries, `main.tex` and three PDF figures. The bibliography and numerical tables are inline. Only case-matched local figure files are referenced. There are no review notes, result logs, credentials, private paths, helper programs, compiled article PDFs or unrelated assets in the upload archive.
- I extracted that ZIP into a clean directory and ran three passes of pdfLaTeX with shell execution disabled, an explicitly restricted environment, a separate local TeX tree and no user TeX inputs. The package snapshot is [TeX Live 2025 as of 3 August 2025](https://info.arxiv.org/help/faq/texlive.html), pdfTeX 1.40.28 on macOS arm64. I verified 138 TeX packages against the dated repository's SHA-512 records. The file-access log showed only the four inputs, distribution files and the build's own auxiliary and bookmark files. No BibTeX call is needed for the upload copy.
- The extracted source produced the [same PDF bytes](../A-Considerable-Resemblance-review.pdf) with the build clock fixed. I inspected the rendered pages, then compared the text and page pixels at 144 dpi. All 18 pages agreed. All 13 fonts are embedded. The 10 tables, three figures, ten bibliography targets and internal references resolve. No missing fonts, missing characters, overfull boxes or unresolved references were reported on the final pass. The only warning concerns disabled EPS conversion. Every supplied figure is already PDF. See the [render checks](page-checks.json).
- A separate build with a later TeX Live 2025 package set gave the same page count and page text. A scratch test with two lines reserved for authorship also fit on 18 pages. The final names can still affect layout.
- I compared the [title](title.txt), [abstract](abstract.txt) and [comments](comments.txt) with the assembled source and rendered counts. I checked the abstract's quantitative claims against the source records. The metadata fields use plain text.

## Research record

I replayed the completed experiments offline. The ledger contains 20,780 deliveries on 20,783 attempts, with 20,742 distinct response identifiers. All 38 repeated deliveries were kept and audited. None of the direct timing pairs or the native active versus replay writing comparisons shared a response identifier. Of 709 length stops, none affected writers or summarizers. All had a qualifying terminal mark. All 11 Mini replies with no question mark on the first direct post-compaction task hit the cap.

The verification checks prompts, body digests, native event lineage, exposure to the quoted text, both sensitivity rules, project-level reweighting and the extracts used as examples. It reconstructs the tables and underlying figure data, including the 1,196 cumulative values for quotation timing. I rechecked the older preference study and replayed its CUPID adaptation against the original pinned Parquet file. Its SHA-256 was `6d68af09f7fbe52df0a3bd621604104696d0f481f166be5c06dd65bbb089aaae`. No model was queried for new study observations.

The two earlier evidence archives retain their own checksums. I checked the text for account addresses, credentials, local paths and private research identifiers. The occurrence of the earlier author's name in the manuscript is a public citation. An older file named HANDOFF.md inside the historical verification packet is a short public replication note. No personal handoff or private research transcript was included.

## What remains outside these checks

The clean build is local. It cannot test arXiv's own PDF generation, HTML rendering, account-specific permissions, rate limits, endorsement or moderation. Review the generated preview again after entering the real byline. The [author checklist](Author-review.md) and [field guide](Metadata.md) identify the remaining decisions. No files were uploaded.

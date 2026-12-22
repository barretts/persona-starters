> Historical record. The [public archive](../../README.md) describes the available files and current offline checks. Original verification and release instructions refer to the earlier private copies.

# Citation audit

Checked 20 December 2026. I retained all ten references. The table distinguishes the claims supported by prior work from our numerical results, which come from the archived study records.

| Use in the candidate | Primary source and location | Finding and editorial decision |
| --- | --- | --- |
| §2, resuming the old task | [Chen et al., CompAct-Bench](https://arxiv.org/pdf/2611.25673v1#page=4), p. 4 and Appendix A.3 | The executor resumes the original task after compaction with a matched continuation allowance. The manuscript contrasts that endpoint with a new task after closure. Preprint, v1. |
| §2, successor effort | [KC and Budathoki, Handoff Debt](https://aclanthology.org/2026.emnlp-main.738/), §§2.3 and 4.4 | They test handoff views in repository work and measure cost with prompt tokens and agent events. The claim stays specific to coding agents. EMNLP 2026, pp. 17110–17126. |
| §6, formatting | [Sclar et al., ICLR 2024 paper](https://proceedings.iclr.cc/paper_files/paper/2024/file/6c0e99d736da621403018ca7b32b1a4d-Paper-Conference.pdf), pp. 3–5 | Formatting can affect few-shot performance. We changed words and presentation together. I pinned the [camera-ready preprint](https://arxiv.org/abs/2310.11324v2). |
| §6, position in context | [Liu et al., Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/), §§2–3 | Position of information affects performance on retrieval and multi-document questions. This motivates an alternative explanation. The paper did not test question placement. TACL 12, 2024, pp. 157–173. |
| §6, acting on preferences | [Li et al., MemPABench](https://arxiv.org/pdf/2610.30485v1#page=7), abstract and p. 7 | When an agent should clarify, confirm or act is a broader choice than our punctuation measure. Preprint, v1. |
| §6, partner specificity | [Wang et al., Aligned but Not Partner-Specific](https://arxiv.org/pdf/2606.08081v2#page=6), §3.4 | Their comparison with matched pseudo-dyads tests alignment beyond shared task vocabulary. It motivates the distinction between a shared behavior and a distinctive one. Preprint, v2. |
| §6, enacting a role | [Narayanan Venkit et al., ANCHOR](https://arxiv.org/pdf/2607.28818v1#page=5), Fig. 2 and §3.4 | Role enactment and trajectory recall use different probes. Neither supplies human recognition data for this study. Preprint, v1. |
| §6, judgments from people | [Tejwani et al., Migratable AI](https://arxiv.org/pdf/2007.05801v3), study design, pp. 3–5 | The researchers varied information and identity migration and collected participant judgments. I used the published title and official [IEEE identifier](https://doi.org/10.1109/RO-MAN47096.2020.9223436), with the accessible author text alongside it. RO-MAN 2020, pp. 877–884. |
| Appendix D, adapted task | [Kim et al., CUPID](https://arxiv.org/pdf/2508.01674v2#page=5), p. 2 and §§3.1–3.2 | Simulated histories underwent human validation. Our adapted choice score has a different denominator and task. The primary PDF identifies COLM 2025. The [pinned dataset](https://huggingface.co/datasets/kixlab/CUPID/tree/f6e5fdae9b31f2b400d6ceb281a6a6760cc00309) declares [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). I added the source link and described the changes. |
| Named roles | Prior report on prompting | Technical report. Identifying reference omitted. |

## Version and access checks

The two deposits of the prior report refer to revisions of one work.

The Pi link in Appendix B now targets the [v1.4.0 compaction reference](https://github.com/earendil-works/pi/blob/v1.4.0/packages/coding-agent/docs/compaction.md). The recorded event chain and request bodies establish what actually ran. The manual boundary is distinct from automatic overflow.

The [source records](source-records.csv) give ordered authors, titles, identifiers, primary texts, page counts and SHA-256 values. I checked versioned arXiv records, ACL and ICLR proceedings, Crossref and DataCite where applicable. The [PDF link check](link-check.csv) covers all 17 external destinations. The MIT Press DOI for Liu returned HTTP 403 and IEEE returned 202 without a readable article to the automated client. Both redirects target the expected publisher, and both identifiers match Crossref. I checked the actual texts at ACL and arXiv respectively. The optional OpenReview mirror challenged automated access, so I used the versioned COLM paper for CUPID.

# Sources and scope

This candidate draws on the same completed studies as revision 04. See the [candidate citation audit](../review/Citation-audit.md) for version and identifier checks. The [quotation timing analysis](quotation-timing.md) uses the saved replies only. The [evidence guide](guide.md) maps the empirical claims to the original deliveries and traces. The following works establish the surrounding research questions. None independently reproduces the estimates in this paper.

## Condensation, handoff and prompt form

- [Chen et al., CompAct-Bench](https://arxiv.org/pdf/2611.25673v1), p. 4 and Appendix A.3. The executor takes up the original task after compaction, with the boundary and continuation allowance controlled. Our direct outcome concerns a different task after the first project has closed.
- [KC and Budathoki, Handoff Debt](https://aclanthology.org/2026.emnlp-main.738/). Coding-agent handoffs can be assessed by the cost of recovering prior work. The present experiment instead scores an opening move without a task-completion criterion.
- [Sclar et al., ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/file/6c0e99d736da621403018ca7b32b1a4d-Paper-Conference.pdf). Their experiments vary prompt presentation. Our exchange of surrounding prose changes content as well as presentation, so it does not isolate a formatting effect.
- [Liu et al., Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/). The position of information can matter in retrieval and multi-document tasks. Our inventory comparison concerns one response feature in a different setting. It cannot establish a general limit for long contexts.

## Interaction and recognition

- [Li et al., MemPABench](https://arxiv.org/html/2610.30485v1). Selecting context-appropriate preferences and realizing them in actions can be evaluated separately. The punctuation measure used here is narrower than either construct.
- [Wang et al., Aligned but Not Partner-Specific](https://arxiv.org/pdf/2606.08081v2). Their comparison with pseudo-dyads asks how much alignment is specific to a partner. In our paired design a response pattern can be shared across alternative histories.
- [Narayanan Venkit et al., ANCHOR](https://arxiv.org/pdf/2607.28818v1), Figure 2 and §3.4. Role-related behaviors and trajectory recall are distinct outcomes. Our opening class is a much smaller behavioral observation.
- [Tejwani et al., Migratable AI](https://arxiv.org/abs/2007.05801v3). Researchers vary identity and information across embodiments and collect judgments from people. Such judgments are absent from our model-only study.

## Earlier work and implementation

- [Kim et al., CUPID](https://arxiv.org/abs/2508.01674v2). The older study adapted a matched subset. See the earlier packet for the original dataset revision, transformations and attribution. We do not compare our adapted score to a published leaderboard.
- Prior work on named reasoning roles. Its identifying reference is withheld in this copy.
- [Pi compaction guide](https://github.com/earendil-works/pi/blob/v1.4.0/packages/coding-agent/docs/compaction.md) and [SDK guide](https://github.com/earendil-works/pi/blob/v1.4.0/packages/coding-agent/docs/sdk.md). The public guides can change. The study used the installed 1.4.0 build. The actual program and trace digests govern what is reported about the manual trigger, summary and retained exchanges.

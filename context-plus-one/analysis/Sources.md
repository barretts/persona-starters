# Sources and limits for Context + 1

The observations in this extension come from the two new local ledgers and the Pi event records. The papers below help distinguish the questions. None supplies a replication of these outcomes. I checked the linked primary materials on 19 December 2026. The original manuscript keeps its own bibliography and source record.

| Source checked | What it contributes | Where the comparison ends |
| --- | --- | --- |
| Chen et al., [CompAct-Bench](https://arxiv.org/pdf/2611.25673v1), p. 4 and Appendix A.3 | After a checkpoint the executor resumes in a matched environment with the original task and a limited continuation allowance. The benchmark scores completion. | The same project can benefit from detailed state. Here the project closes, and the behavioral test happens on different work. |
| Li et al., [Why Bother Me Again?](https://arxiv.org/html/2610.30485v1), evaluation and preference selection analysis | MemPABench distinguishes selecting a simulated user's preference from delivering behavior consistent with it. It includes clarification and confirmation decisions. | The present paired histories keep the user's words fixed. The variation is in how the assistant responded. A demonstrated pattern need not be a user preference. |
| Narayanan Venkit et al., [Best Friends, Not Forever](https://arxiv.org/pdf/2607.28818v1), Fig. 2, §3.4 and discussion | ANCHOR separates questions about the trajectory from role-related measures and distinguishes questionnaire responses from ongoing behavior. | The present task concerns one opening decision after a restart. It has no assigned companion identity or long-horizon human relationship. |
| Fraile Navarro, [The Persona Is Still There, but Who Is Speaking?](https://arxiv.org/pdf/2610.01490v1), experiments and discussion | This report varies a system-level persona anchor and preceding interaction, including scheduled checks. It makes the system channel consequential to the design. | No system identity changes here. The fixed client system prompt and delivered role messages are logged. A matched client request provides no differential channel for a session identity. |
| Tejwani et al., [Migratable AI](https://arxiv.org/pdf/2007.05801v3), study design and results, [published version](https://doi.org/10.1109/RO-MAN47096.2020.9223436) | The experiment manipulates what migrates with a conversational agent across embodiments and obtains judgments from people. | The present software outcomes cannot stand in for a person's judgment of a particular collaboration. |

## What the software establishes

The [Pi compaction guide](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/compaction.md) describes manual and automatic compaction events. The [SDK guide](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/sdk.md) describes using sessions in code. The guides can change. For this run the relevant source is the installed Pi 1.4.0 implementation. In particular, the session's manual compaction method appends a compaction entry and refreshes the projected context. The session manager's in-memory branching method gives each branch a separate session ID. The messages module renders the compaction summary in the user role. The provider adapter separately checks this projection, and each saved trace records the local implementation digests.


## Original project

[A Considerable Resemblance](../../draft/A-Considerable-Resemblance.pdf) is the earlier working paper. Its editorial and arithmetic studies concern how a person wanted help. This new study asks whether one assistant's way of starting a reply can be distinguished from another's when their user said the same things. The experiments should not be pooled. The prior [research notes and bibliography](../../research/Evidence.md) remain available in the project. The first paper and its archives have separate release digests.

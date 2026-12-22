# Claims worth making, and where they stop

Source checks for *A Considerable Resemblance* · 19 December 2026

These notes distinguish evidence about carrying a conversation from evidence about remembering content, following a prompt, or recognizing a speaker. The [ledger](sources.tsv) connects all 64 [bibliography entries](references.bib) to the material examined. This is a targeted review. I would make no claim of exhaustive coverage or priority.

## The closest neighbors

**Someone has already described maintaining a starter at length.** [Ziyuan Jiang, *Caring for the system that cares for me*](https://doi.org/10.1016/j.daai.2026.100087), distinguishes a profile of a person from the relay of an unfinished interaction. The author describes six months, eighteen iterations, written rules, a style guide and relay documents. The curation itself becomes work for the person the assistant was supposed to help. This is remarkably close to the motivating idea, including its limits. The journal abstract and highlights and [earlier abstract](https://doi.org/10.2139/ssrn.6731642) support that description. I could not retrieve the full article. Cite the case as a case. It cannot establish the prevalence of the experience or the effect of a particular representation.

**The practice extends beyond one author.** [Lee et al., FAccT 2026, §§4.2–4.4](https://arxiv.org/pdf/2601.13188v3#page=12), studied a companion community using posts and comments, 43 survey responses and 13 interviews. Participants described editing instructions, pruning documents, moving between products, and sometimes letting an assistant organize the record. This is evidence that people do the work. There is no controlled estimate here of how well it transfers. A preference for discovering a companion also does not establish that seeing instructions destroys spontaneity.

**The work of recovery is already a research subject.** [He and Kim, REALM 2026](https://aclanthology.org/2026.realm-1.106/), distinguish who initiates and who resolves a repair. The reported κ of .75 concerns category presence in 30 dialogues using an earlier rubric. It does not validate the new event boundaries. [Rönnbäck, 2026](https://doi.org/10.1007/s44564-026-00035-w), derives lower bounds on external repair given an explicit inventory of constraints and assumptions about recoverability. The example and sensitivity analysis are constructed. An amount of missing constraint information is different from the time, thought or frustration required to restore it.

**Two histories for the same person deserve serious consideration.** [Çögenli, preprint v2, §§3.6 and 4.2](https://arxiv.org/pdf/2609.04542v2#page=9), followed one researcher down two branches that started with the same project materials. Different research questions emerged. Each branch used a different model, so the effects of path and system cannot be separated. [Liao et al., preprint](https://arxiv.org/abs/2612.00020v1), compared incremental state with one-time reconstruction in 30 constructed relationships, with three human annotators. This is prior art for *when* a representation gets built. It leaves open whether a returning collaborator can recognize or use it.

**There is a way to look for familiarity without asking for a familiarity rating.** In [Metzing and Brennan, 2003](https://doi.org/10.1016/S0749-596X(03)00028-7), the original speaker's unexpected renaming of an object delayed listeners' looks more than the same change by another speaker. [Kronmüller and Barr, 2015](https://doi.org/10.1016/j.jml.2015.03.008), reviewing ten eye-tracking experiments, describe both speaker-specific effects and a large speaker-independent contribution. [Brennan and Clark, 1996](https://doi.org/10.1037/0278-7393.22.6.1482), treat negotiated terms as revisable. These are human reference tasks. They motivate an analogy worth testing in collaborative dialogue. A familiar partner may license an expectation that makes a later breach more consequential.

There is a computational counterpoint. [Wang et al., *Aligned but Not Partner-Specific*, v2](https://arxiv.org/abs/2606.08081v2), preserved the target and round structure of a reference game while breaking the actual pairing. High label agreement among multimodal agents survived that substitution. [Zeng et al.](https://arxiv.org/abs/2601.19792v5) also measured both overlap and reduced description length in repeated reference games. Similarity in wording alone is a weak measure of a history shared with one partner.

## Checking the numbers that steer the design

### What MemUse can tell us

[Sumida, Inoue and Kawahara, EMNLP 2026](https://aclanthology.org/2026.emnlp-main.804/), provide a particularly useful distinction. Their four-month deployment included 40 people and 1,872 sessions. The main satisfaction analysis retained **29 people and 1,270 sessions** after quality and rating-variation exclusions. All seven conditions included a summary. The study varied what was added to it.

[Table 13](https://aclanthology.org/2026.emnlp-main.804.pdf#page=18) gives four different scores for the same generator. The denominators matter.

| Setting | Existing QA benchmarks | Direct answers on MemUse | Facts mentioned in conversation | Moments judged to show integration |
| --- | ---: | ---: | ---: | ---: |
| Summary | 19.7% | 44.9% | 7.9% | 23.6% |
| Summary plus LC-100 | 70.1% | 78.8% | 7.9% | 22.2% |

The middle two columns compare 316 fact questions with spontaneous references. The final column is a judgment across 72 conversational moments. The often quoted 71-point gap compares direct answers with explicit mentions. **It is not a 71-point deficit in continuity.** A good reply can use a fact without saying it aloud.

* [Appendix E, Table 23](https://aclanthology.org/2026.emnlp-main.804.pdf#page=24) reports 37 failures to reference among 48 instances in which the first step found the target details. The ablation used 73 detected moments, one more than the released set, as explained on PDF p. 20. This conditional result concerns that pipeline. It cannot estimate the failure rate for applying a conversational norm.
* [Section 6.1 and the sensitivity analysis on PDF p. 20](https://aclanthology.org/2026.emnlp-main.804.pdf#page=20) link integration to satisfaction in 48 sessions from 16 users. The rank correlation was .29, nominal p = .046. The clustered percentile interval for the estimated shift excluded zero, the Wald interval included zero, and the within-user permutation p was .23. The authors themselves limit the inference. Causal language is unwarranted.
* [Table 27 and surrounding text](https://aclanthology.org/2026.emnlp-main.804.pdf#page=29) put the mistimed-callback mean at −0.48 within-user SD for **eight** rating-valid events, with a reported interval of −1.17 to +0.21. The more robust negative association involved word count in sessions with cross-session continuity. Neither result establishes that any particular person was explaining themselves unnecessarily.

The useful question is whether the successor acts on a practice when it matters and leaves it alone when it would get in the way. Asking it to describe the practice first would itself supply a cue. Use separate contexts for direct questions and natural responses.

### How easily a control can manufacture an advantage

[Romanova et al., Table 2 and §3.5](https://arxiv.org/pdf/2611.09609v1#page=6), is a workshop study of LaMP-2 news categorization. Six category labels reproduced **86% of the own-versus-random gap in that setting**. Among unseen users the own-versus-similar comparison was 0.65 percentage points, with a bootstrap interval from −1.1 to +2.2. This tells us to worry about topic mismatch. It gives us neither a universal fraction nor a required matching algorithm. [Zhu, Rzeszotarski and Mimno](https://arxiv.org/abs/2605.05767v1) observed early stabilization in user expression across 139,535 sessions from 7,955 users. That makes stable habits a serious alternative explanation. The logs cannot apportion credit to user and assistant.

[Spangher et al., v2, pp. 2 and 7](https://arxiv.org/pdf/2610.03025v2#page=7), do report the range that the third ChatGPT pass left unresolved. Their 61–85% refers to recoverable shared preference signal under particular prediction procedures across subjective domains. They did not ask returning individuals to articulate a personal conversational practice. Treating the complement as the percentage of a person that cannot be put into words would misstate the estimand. An automatically written artifact beating a ten-minute human draft would show a difference between methods under those conditions. A claim about inability to articulate needs stronger evidence.

### Welcoming a person and accepting a premise

* [Jain et al., CHI 2026](https://arxiv.org/pdf/2509.12517v3#page=2) used two-week histories from 38 people. Memory profiles gave the largest agreement increases for three models. Another showed no significant change with profiles, and a fifth showed no significant change with profiles or history. Synthetic context moved some models too. Personal specificity cannot be assumed.
* [Cheng et al., Science](https://doi.org/10.1126/science.aec8352) report three experiments and 2,405 participants. The [earlier preprint](https://arxiv.org/abs/2510.01395v1) reports two and 1,604. Count one work. Preference and willingness to repair interpersonal conflicts moved in opposite directions. The published summary supports a claim about stated intentions in that setting, not a long-run outcome in intellectual collaboration.
* [Isley et al., v2, Figure 2](https://arxiv.org/pdf/2609.26579v2#page=4) made replies more receptive. The social-sycophancy measure increased despite a model judge classifying the underlying verdict as preserved in 97.9% of cases. That judge introduces its own uncertainty. [Ibrahim et al.](https://doi.org/10.1038/s41586-026-10410-0) found higher error rates after training for warmth, with smaller and less consistent results under prompting. These are compatible findings. The first questions a measure of deference. The second investigates a way of producing warmth.
* [Mao et al. v1](https://arxiv.org/abs/2607.10526v1) report 45.0% versus 71.9% over twelve models. [Version 5](https://arxiv.org/abs/2607.10526v5) examines sixteen models and two frameworks, reporting 35.6% versus 68.1% conditional on whether the claim was saved. These are revisions of a benchmark. Neither contrast supplies an effect size for a handoff between collaborators.
* [Wei et al.](https://doi.org/10.3389/fpsyt.2026.1963839) measured model replies on scripted trajectories. After Holm correction only the human-support interaction survived among three interaction tests. [Fang et al. v2, pp. 4–5](https://arxiv.org/pdf/2503.17473v2#page=4), distinguish assignment to a modality from how long people chose to use it. I would omit the reports' strong causal claims about text, mirroring, and dependence.

### Restraint and mistaken measurement

[OP-Bench](https://aclanthology.org/2026.emnlp-main.1168.pdf#page=6) is in the EMNLP proceedings. The second ISTA report misclassified it. Table 2 gives 83.10 without memory, 55.96 with retrieval, and 40.46 with MemU on GPT-4o-mini. These are benchmark scores designed to capture excess personalization, not success rates for live assistants. Section 4.3 does report a memory-to-query attention ratio above two. That is an association in the inspected configurations. It does not establish the mechanism, a safe length limit or a reason to discard rich histories altogether.

[PRISK, Table 3](https://aclanthology.org/2026.emnlp-main.679.pdf#page=7) compares three models with and without profile context across three reasoning benchmarks. Seven of nine cells decline, with a largest drop of 4.3 percentage points. Two CSQA cells rise. The larger percentages quoted elsewhere concern specially defined personalization risks. Table 3 cannot rank every memory architecture.

[Tejwani et al.'s RO-MAN 2020 study](https://arxiv.org/abs/2007.05801v3) manipulated appearance and voice separately from transferred information across devices. This design distinction survives. The claim about anger comes from a [separate ICSR 2021 chapter](https://doi.org/10.1007/978-3-030-90525-5_22) analyzing video. [MIT's accepted manuscript](https://dspace.mit.edu/entities/publication/820ff225-1f4d-47b3-9e00-d4dc2b5a6ff5) and the [arXiv PDF, p. 9](https://arxiv.org/pdf/2010.13319v2#page=9) match by MD5, `5f88eebaea1c28fd2fa89633426487b4`. The omnibus results, checked against the stated χ² reference with three degrees of freedom, do not reconcile.

| Facial-affect score | Reported statistic | Reported p | Upper-tail p from printed statistic |
| --- | ---: | ---: | ---: |
| Joy | 7.560 | .016 | .0560 |
| Surprise | 4.400 | .033 | .2214 |
| Anger | 3.157 | .041 | .3680 |

These are arithmetic checks of printed values, not a reanalysis of participant data. Either column could contain a transcription error. Pairwise contrasts are separate tests. The final publisher record was accessible, but the publisher's typeset full text was unavailable. I would drop the claim about anger. The manuscript measured inferred affect from facial video, not participants reporting that they felt angry or a test of text-only handoffs.

## Technical work that changes the claims we can make

| Proposed claim | Evidence to cite | More defensible use |
| --- | --- | --- |
| A compact record can capture both sides of a dialogue. | [Wang et al.](https://doi.org/10.1016/j.neucom.2025.130193), [LD-Agent](https://aclanthology.org/2025.naacl-long.272/), [COMEDY](https://aclanthology.org/2025.coling-main.51/) | Give the ordinary summary access to both speakers, decisions and prior corrections. Deliberately depriving it of one speaker makes a weak test. |
| A demonstration can be replaced by a verbalized practice. | [DIIR](https://aclanthology.org/2024.findings-acl.782/), [PROSE](https://proceedings.mlr.press/v267/aroca-ouellette25a.html), [DITTO](https://arxiv.org/abs/2406.00888v2) | Induced strategies, examples and hybrids deserve comparison. The PROSE human check involved 16 people evaluating writing, not their own returning conversation. DITTO uses training. The studies do not identify one best format. |
| Feedback can shape a reusable persona. | [Shen et al., pp. 9–10](https://arxiv.org/pdf/2610.38561v1#page=9), [CORE/PERSIST](https://aclanthology.org/2026.findings-emnlp.666/) | The first uses learned adapters and simulated evaluation. The second separates temporary observations from persistent revisions. Neither settles which naturally occurring turns a human would wish to preserve. |
| One word can bring an interaction back. | [Dong et al., Tables 1 and 3](https://arxiv.org/pdf/2511.23271v2#page=6), [Ueno, § on relational reuse](https://arxiv.org/abs/2608.08443v2), the prior study, §3 | A trained embedding, a symbol with a supplied local history, and a familiar name with learned associations are three different mechanisms. Dong's Table 1 contains retention ratios both below 98% and above 100%. Avoid a universal fidelity figure. |
| The artifact is portable. | [SoMem, Table 6](https://arxiv.org/pdf/2611.11929v1#page=8) | GPT-5.6 Luna as writer and Qwen 3.8 Flash as reader scored 93.25% on 1,540 LoCoMo questions under model judging. That is evidence for transferring a factual memory format. It does not measure whether a person recognizes a collaborator. |
| Repeated handoffs risk losing important exceptions. | [The Compaction Cliff](https://doi.org/10.1145/3799682.3840567) and [ContextEcho](https://arxiv.org/abs/2605.24279v3) | The 53% then 10% preservation rates after one and five rounds concern safety rules in 20 agent configurations. A much larger repository count is not the denominator. Coding-session register drift is a separate phenomenon. |
| Recovery can be cheaper even when outcomes barely move. | [Handoff Debt, EMNLP 2026](https://aclanthology.org/2026.emnlp-main.738/), [HALIE](https://arxiv.org/abs/2212.09746v5) | The former measures successor-agent events and tokens. The latter separates interactive experience from static output scores. Human effort after a conversational reset needs its own measure. The DIH third pass gives the wrong arXiv ID for Handoff Debt. [2608.25277](https://arxiv.org/abs/2608.25277) is *Routed Graph Handoff*. [2606.02875](https://arxiv.org/abs/2606.02875) is the relevant preprint. |

[The separate review of the prior study and the named-role system](Prior-methods.md) also covers the boundary with [Bansal](https://arxiv.org/pdf/2605.23108v1#page=5). Figure 1 in the latter labels the denominator as total findings, while the text describes a fraction of disposition findings. Only 34 of 50 PRs had the generic comparison. I would not repeat the 51% headline.

## What a low repair count can hide

[Corti and Gillespie](https://doi.org/10.1016/j.chb.2015.12.039) varied both how Cleverbot's replies were presented and whether participants knew who generated them. The rate at which people tried to elicit repairs changed. The rate of self-repair in response to a request did not show the same pattern. The older interface and speech-shadowing design matter. The transferable lesson is to record the opportunity for repair as well as its occurrence.

[Chen et al.](https://arxiv.org/abs/2609.33623v1) document the tension between memory oversight and interaction cost. [Li et al.](https://arxiv.org/abs/2608.19564v3) distinguish persistence from local use, verification and asking the user. [Lin et al.](https://arxiv.org/abs/2609.25337v1) report that clarifying later can fail to undo an early interpretation in controlled tasks. These three preprints motivate measuring how easily an old practice can be changed. They leave open what a person chooses to leave unsaid after a return.

## What remains open

[Measurement theory from Voudouris et al.](https://doi.org/10.1007/s11023-026-09805-9) suggests specifying the system and situations before interpreting an average as a disposition. That matters even for an apparently ordinary request such as letting a partner take the initiative. Initiative could be helpful while a person is exploring, intrusive after the person has chosen, and useful again when a new constraint emerges. A single average can hide all three.

This review uses the nine supplied reports as leads, checks primary records and selected PDFs, and extends the search to human conversational precedent, cross-session repair, sustained memory work, and matching histories. The [source ledger](sources.tsv) gives reading depth and locators. A recorded PDF hash identifies the analyzed edition, including when a public manuscript accompanies a later journal citation. In the Cheng row the PDF hash is for the earlier preprint. Journal metadata and the published abstract supplied the revised sample size. I did not independently reproduce the studies, review every paper in the exported bibliographies, or find grounds for a claim of exclusive priority.

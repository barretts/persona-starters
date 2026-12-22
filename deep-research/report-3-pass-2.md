The original first-pass report and its conclusions are preserved verbatim above as an independent baseline assessment. What follows is a **separate second-pass verification and reconciliation report** auditing the 12 publications supplied from the proposing researchers' preliminary reading list, tracing key newer/peer-reviewed versions and forward/backward citations, identifying critical independent Pass 1 discoveries omitted from the preliminary list, and explicitly documenting how these new findings confirm, sharpen, or overturn the first-pass conclusions.

---

# Part I: Independent Verification of the 12 Preliminary Publications

## Overview Matrix

| # | Short Reference | Found in Pass 1? | Biblio Accurate / Updated Status | Impact on Originality | Impact on First Experiment |
| --- | --- | --- | --- | --- | --- |
| 1 | Neustaedter & Sengers (DIS 2012) | No | Accurate; peer-reviewed (DIS '12) | None | None (reinforces researcher exclusion) |
| 2 | Tejwani et al. (RO-MAN / ICSR 2020) | No | Accurate; upgraded to RO-MAN '20 + ICSR companion | Moderate (precedent for Info vs. Identity split) | Moderate (reinterprets Baseline B as `INF+, ID-` risk) |
| 3 | Ueno (Aug 2026, `2608.08443`) | No | Accurate; unrefereed preprint (v2) | Moderate (preempts "private expressions" design framing) | Minor-Moderate (clarifies scope of catchphrase scrubbing) |
| 4 | Dong et al. (CIKM 2026, `2511.23271`) | No | Accurate; **upgraded to ACM CIKM 2026 Full Paper** | Moderate (solves single-token static prompt compression) | Moderate (behavioral equivalence vs. reconstruction target) |
| 5 | Sumida et al. (EMNLP 2026, `2608.24189`) | No | Accurate; **upgraded to EMNLP 2026 Main** | **High** (claims Direct QA vs. Natural Integration gap) | **Major** (adds negatives split; decouples recall vs. usage) |
| 6 | Lee et al. (FAccT 2026, `3805689.3806746`) | **Yes** | Accurate; peer-reviewed (FAccT '26) | None (already accounted for in Pass 1) | None (already accounted for in Pass 1) |
| 7 | Shen et al. (Oct 2026, `2610.38561`) | No | Accurate; unrefereed preprint (under review) | Slight (parametric LoRA prior art; no human eval) | Moderate (stratify voice vs. depth; repair-gated extraction) |
| 8 | Voudouris et al. (2026, `2603.00063`) | No | Accurate; **upgraded to *Minds & Machines* 2026** | None (strengthens methods contribution) | **Major** (parameterize probes along contextual dimensions) |
| 9 | Bansal (May 2026, `2605.23108`) | No | Accurate; unrefereed preprint | Slight (preliminary code-review evidence only) | Moderate (adopt *via negativa* refusals & *hamartia* check) |
| 10 | Sharma et al. (ICLR 2024, `2310.13548`) | **Yes** | Accurate; peer-reviewed (ICLR '24, v4 May '25) | None (already accounted for in Pass 1) | Minor (split answer, feedback, and mimicry sycophancy) |
| 11 | Cheng et al. (*Science* 2026, `2510.01395`) | Partial (ELEPHANT only) | Accurate; **upgraded to *Science* (Mar 26, 2026)** | None (raises stakes on RQ10) | **Major** (non-vulnerable risk; mediation & objectivity audit) |
| 12 | Hu et al. (Jan/Sep 2026, `2601.13722`) | No | Accurate; unrefereed preprint (v2 Sep 2026) | Moderate (formalizes over-personalization failure modes) | **Major** (add irrelevance/baiting & response-collapse tests) |

---

## Detailed Publication-by-Publication Audits

### 1. Autobiographical Design in HCI Research (Neustaedter & Sengers, 2012)

* **Discovered independently in Pass 1?** No.
* **Bibliographic verification & citation trace:** Accurate and peer-reviewed. Carman Neustaedter and Phoebe Sengers, *Autobiographical Design in HCI Research: Designing and Learning Through Use-It-Yourself*, *Proceedings of ACM DIS 2012*, pp. 514–523, DOI `10.1145/2317956.2318034`. Notable follow-ups include Neustaedter & Sengers's companion essay in *interactions* (2012, DOI `10.1145/2377783.2377791`), Desjardins & Ball (DIS 2018) dissecting five methodological tensions of autobiographical design (authorial voice, role conflict, data capture), and the 2021 *TOCHI* Special Issue on First-Person Methods (`10.1145/3492342`).


* **What it actually establishes:** Drawing on expert interviews with HCI researchers and author case studies, it defines autobiographical design as extensive, genuine self-usage by system creators—explicitly distinguished from shallow "dogfooding" or bug-testing. It specifies four pillars (genuine need, real functional systems, fast tinkering, rigorous record keeping) and notes that the method fits early exploratory niches lacking established cultures of use, while carrying inherent subjectivity and generalizability limits.


* **Ideas anticipated / challenged:** Legitimizes how the proposing researchers' personal experience could inspire *exploratory problem formulation*, while underscoring that autobiographical use cannot establish generalizable empirical claims about independent users (and requires careful bracketing of authorial bias).


* **Changes to originality / design:** None. Consistent with the project's strict exclusion rule, the proposing researchers' histories remain outside the experimental dataset and ground truth.

### 2. Migratable AI (Tejwani et al., `arXiv:2007.05801`)

* **Discovered independently in Pass 1?** No. (Pass 1 cited earlier ITACO work and a 2023 CMU HCII dissertation that referenced Tejwani et al., but did not audit Tejwani et al. directly.)


* **Bibliographic verification & citation trace:** Accurate and **peer-reviewed**. Ravi Tejwani, Felipe Moreno, Sooyeon Jeong, Hae Won Park, and Cynthia Breazeal (MIT Media Lab), *Migratable AI: Effect of Identity and Information Migration on Users' Perception of Conversational AI Agents*, `arXiv:2007.05801` (v1 Jul 2020, v3 Sep 2021), **accepted to IEEE RO-MAN 2020**. Forward/companion work: Tejwani et al., `arXiv:2010.13319` (**accepted to ICSR**, measuring user affect; arXiv notes text overlap with `2007.05801`). Backward lineage: Imai et al. (1999) ITAKO, Luria et al., Gomes et al. (PhyPleo/ViPleo), Cuba et al..


* **What it actually establishes:** In a 2 × 2 between-subjects user study ($N = 72$) across three physical smart devices, migrating **information** significantly raised subjective Trust ($t(70) = -2.42, p = 0.018$), behavioral Trustworthiness ($t(70) = -3.73, p = 0.0003$), Competence ($p = 0.016$), and Likeability ($p = 0.027$), but *not* Social Presence ($p = 0.506$). Migrating **identity** (consistent visual + TTS voice cues) significantly raised subjective Trust ($p = 0.028$), Competence, and Social Presence. Highest ratings occurred when *both* migrated (`INF+, ID+`). Crucially, in the ICSR affect study (`2010.13319`), users reported highest joy/surprise when both migrated, and **most anger when information migrated without the agent's identity (`INF+, ID-`)**.


* *Limitations:* Pre-LLM task assistant; "identity" was restricted to static voice/visual skinning across physical devices rather than emergent conversational behavior or cross-LLM portability.


* **Ideas anticipated / challenged:** Directly anticipates the core **factual-memory vs. behavioral-continuity dissociation** (Contrast 1: F vs. B). Simultaneously **challenges** treating Baseline B (factual history in a generic fresh model) as a purely neutral control: transferring intimate/specific facts *without* expected behavioral continuity (`INF+, ID-`) can actively provoke negative affect (jarring eeriness or anger).


* **Changes to originality / design:** Moderately narrows originality claims on the *concept* of separating information from identity migration (which is established HRI/HCI precedent since 2020). In experimental design, it reinforces why **Baseline H** (own facts + a coherent, well-crafted *peer* style) and **Baseline A** (neither) must sit beside Baseline B so we do not mistake "avoiding sterile `INF+, ID-` friction" for idiosyncratic own-style transfer.

### 3. Private Etymology (Ueno, `arXiv:2608.08443`)

* **Discovered independently in Pass 1?** No.
* **Bibliographic verification & citation trace:** Accurate; **unrefereed preprint**. Sole author: Miki Ueno, *Private Etymology: Designing Relational Reuse of Shared Symbols in Long-Term Human–AI Interaction*, `arXiv:2608.08443` (v1 Aug 9, 2026; v2 Aug 13, 2026), DOI `10.48550/arXiv.2608.08443`. Includes a demonstration link to an Apple Watch admission-control prototype ("MikasaWatch"). Backward theoretical anchors: Clark & Wilkes-Gibbs (1986) collaborative reference, Brennan & Clark (1996) *conceptual pacts*, Metzing & Brennan (2003), Stolk et al. (2015), Fay et al. (2018), Shi et al. (2023) lexical entrainment, and Kouwenhoven et al. (2025) referential games.


* **What it actually establishes:** Conceptual and system-design framework treating dyad-specific shared symbols (words, short strings, emojis, icons) as provenance-aware microcultural units. Defines **Private Etymology** as a machine-representable provenance record capturing coining, negotiation, repair, reuse, contestation, forgetting, and retirement, supporting **relational reuse** across sessions without restating meaning. Explicitly argues for supporting user disagreement over symbol origins and allowing **intentional deletion of sensitive origin details** while retaining a symbol.


* *Limitations:* No empirical human evaluation; the prototype covers only an admission-control layer, and the author explicitly warns that relational reaffirmation is an **untested hypothesis** and that delayed reuse can feel artificial, irritating, or manipulative.


* **Ideas anticipated / challenged:** Directly anticipates the proposal's claims regarding **shared vocabulary, private expressions, and provenance of meaningful moments**, plus governed retirement/forgetting. Challenges both (a) naive "private trigger tokens" lacking provenance/admission control and (b) our Pass 1 decision to scrub all shared expressions—highlighting that legitimate *conceptual-pact* compression is distinct from trivial catchphrase parroting.


* **Changes to originality / design:** Moderately reduces novelty if the proposal centers on "shared vocabulary / private expressions," since Ueno has already named and formalized that design space (though without empirical validation). In our MVS, retain catchphrase scrubbing for the primary behavioral-policy test while explicitly framing *Private Etymology / relational symbol reuse* as a separate, complementary mechanism rather than conflating the two.

### 4. Learning a Single Token to Replace Long System Prompts in LLMs (Dong et al., `arXiv:2511.23271`)

* **Discovered independently in Pass 1?** No.
* **Bibliographic verification & citation trace:** Accurate, and **upgraded to a peer-reviewed conference paper**. Authors: Jiancheng Dong, Pengyue Jia, Jingyu Peng, Maolin Wang, Yuhao Wang, Lixin Su, Xin Sun, Shuaiqiang Wang, Dawei Yin, and Xiangyu Zhao (City University of Hong Kong / collaborators). Preprint `arXiv:2511.23271` (v1 Nov 28, 2025 as *Behavior-Equivalent Token*; v2 Aug 28, 2026); **accepted as a Full Research Paper at ACM CIKM 2026** (Proceedings of the 35th ACM CIKM, Nov 2026; noted as Best Student Full Research Paper Award on the lab's publication page).


* **What it actually establishes:** Introduces the **Behavior-Equivalent Token (`[BE]`)**, trained in two stages: first using a shared reconstruction cue (`[AE]`, discarded at inference) to encode prompt content, then applying knowledge distillation across diverse queries so a **single learned embedding token** matches the full system prompt's downstream output distribution. Across Llama-3.2-1B/3B, Llama-3.1-8B, and Qwen3-4B (RoleLLM, HPD, GSM8K; 5 seeds), a single `[BE]` token compresses prompts up to [length omitted] (up to 3,000x compression) while retaining **over 98% of downstream behavioral performance**. Crucially, ablations prove that **memory tokens trained solely for verbatim reconstruction fail to transfer behavioral effects to downstream tasks** (e.g., on RoleLLM with Qwen3-4B, pure `[MEM]` scores 52.24 vs. 92.87 for `[AE]+KD`).


* *Limitations:* White-box gradient optimization required *per target prompt and per model backbone*; zero cross-model portability; non-human-readable/non-editable; tested on static written prompts rather than emergent human–AI dialogues.


* **Ideas anticipated / challenged:** Directly anticipates Query Section 14's speculative "single learned token / non-human-readable representation" mechanism. **Sharply challenges** any assumption that summarizing or faithfully reconstructing a transcript automatically yields behavioral equivalence—proving that *downstream behavioral alignment* is distinct from *content reconstruction*.


* **Changes to originality / design:** Moderately preempts any claim of inventing learned single-token persona compression (now published at CIKM 2026), reinforcing Pass 1's decision to exclude weight/token training from Paper 1. Methodologically, it suggests validating plain-text ISTA extraction against **downstream behavioral equivalence** relative to Full Context (Baseline I) rather than textual summary fidelity.

### 5. MemUse: Moving Memory Evaluation from Direct QA to Natural Integration (Sumida et al., `arXiv:2608.24189`)

* **Discovered independently in Pass 1?** No. *(This is the single most consequential addition on the preliminary list.)*
* **Bibliographic verification & citation trace:** Accurate, and **accepted to a top peer-reviewed NLP venue**. Authors: Ryuichi Sumida, Koji Inoue, and Tatsuya Kawahara (Kyoto University). Preprint `arXiv:2608.24189` (Aug 25, 2026); **accepted to EMNLP 2026 (Main Conference)**, pp. 18719–18749. Full deployment corpus, 72-moment reactive benchmark, 72 matched negatives, and judge harness are publicly released.


* **What it actually establishes:** A **4-month real-world deployment** ($N = 40$ proficient English speakers, 1,872 sessions, 21,575 turns) conversing daily with "Luke" (GPT-4.1-mini) across 7 randomized memory conditions (Summary, LC-10/50/100%, RAG-10/50/100%), with 1–7 session satisfaction ratings.


1. **Capacity Lifts Direct QA, Not Satisfaction:** Scaling from Summary to LC-100% raised Direct QA accuracy from **19.7% to 70.1%**, yet **user satisfaction did not improve** (every condition differed from Summary-only by less than 0.06 within-user SD).


2. **71-Point Retrieval–Integration Gap:** On the 72 verified user-cued memory moments (316 fact questions), the exact same model answered **78.8%** correctly under Direct QA, yet spontaneously referenced those facts in natural conversation only **7.9%** of the time (Natural Integration = **22.2%** at LC-100%). Even in a two-step ablation where extraction successfully named the ground-truth facts, conversational generation still failed to reference them **77% of the time (37/48 cases)**.


3. **Dominant Failure Modes:** At LC-100%, **38.9%** of responses were generic empathetic boilerplate ignoring context, **23.6%** hallucinated fabricated recall details, **26.4%** gave gist-only recall, **2.8%** honestly admitted forgetting, and only **8.3%** fully integrated prior details.


4. **Structured Agents Outperform Raw Full Context—Partially:** Offline evaluation of **Mem0** and **Letta** more than doubled Natural Integration to **58.3%** and **56.9%** (vs. 22.2–27.8% for raw long-context/RAG provisioning), though neither closed the fact-level gap (Mem0: 41.5% Direct QA vs. 7.3% Reference).


5. **Proactive Recalls Backfire:** System-initiated callbacks produced **no reliable positive satisfaction signal** (users ignored roughly 70% of them), and **mistimed proactive recalls generated the clearest negative satisfaction signal**—whereas *reactive* Natural Integration on user-cued turns *did* associate with satisfaction.


* *Limitations:* Single small deployment model (GPT-4.1-mini); modest benchmark size (72 reactive moments + 72 negatives); moderate human–human agreement on Natural Integration ($\kappa = 0.57$; fact questions Fleiss $\kappa = 0.65$); targets episodic/factual memory rather than tacit interactional norms or cross-model transfer.


* **Ideas anticipated / challenged:** Strongly anticipates our critique of LoCoMo/LongMemEval and supports RQ9's dissociation between declarative recall and lived satisfaction. **Severely challenges** two assumptions: (a) **Baseline I (Full Context) is NOT an automatic upper bound**—structured compact representations beat raw LC-100% by >30 percentage points on Natural Integration; and (b) **even perfect artifact extraction can fail at generation time** (77% drop from extracted fact to conversational use), while **proactively injecting uninvited continuity cues actively lowers satisfaction**.


* **Changes to originality / design:** **Yes (High impact on both).** MemUse already owns the finding that Direct QA memory metrics dissociate from natural conversational integration and satisfaction. Our MVS must now: (1) include a **matched Negatives Split** (probes requiring *no* specialized continuity callback, measuring fabricated/over-eager continuity); (2) run a **two-stage diagnostic** separating whether the ISTA *encoded* the norm vs. whether the Reader *naturally enacted* it; and (3) avoid assuming Full Context is a ceiling.

### 6. Large Language Lovers (Lee et al., DOI `10.1145/3805689.3806746`)

* **Discovered independently in Pass 1?** **Yes** (fully analyzed in Pass 1 Sections 1, 3.1, 4, 5, 15, and Appendices A/B).
* **Bibliographic verification:** Accurate and peer-reviewed at **ACM FAccT 2026**, pp. 3558–3589 (`arXiv:2601.13188v3`, formerly titled *Negotiating Relationships with ChatGPT*). Additional detail verified in Pass 2: the filtered survey sample size was $n = 43$ (supplementing `r/MyBoyfriendIsAI` topic modeling and $n = 13$ interviews).


* **What it establishes / impact:** Already fully integrated into Pass 1—documents organic relational emergence, acute GPT-4o to GPT-5 backlash ($d = -0.881$), and wild-type user/assistant-authored "memory documents" and custom instructions without causal evaluation. **No changes** to Pass 1 originality assessment or MVS design.


### 7. Persona Learning from Feedback for Personalized AI Assistants (Shen et al., `arXiv:2610.38561`)

* **Discovered independently in Pass 1?** No.
* **Bibliographic verification & citation trace:** Accurate; **unrefereed preprint** ("Preprint, under review"). Authors: Yiran Shen, Yu Xia, Liuyi Yao, and Prithviraj Ammanabrolu, `arXiv:2610.38561v1` (Oct 28, 2026), DOI `10.48550/arXiv.2610.38561`.


* **What it actually establishes:** Trains modular **LoRA adapter "persona heads"** from natural-language feedback on a frozen base model, dynamically composed at deployment via a learned router ($W_\ell(q) = W_\ell^0 + \sum_{k=1}^{K} w_k(\mathcal{S}_\psi(q))\Delta W_{\ell,k}$) without persona text in the student prompt. Evaluated on single-turn personalization (model critiques) and multi-turn tutoring (simulated students).


1. Outperforms fixed-persona policies, **persona prompting**, and persona distillation on model-judged preference fit (and reduces flagged factual errors in simulated tutoring).


2. **Voice vs. Depth Asymmetry:** *Voice* preferences (warm, impersonal) are acquired rapidly via local wording shifts, whereas *response depth* (concise, thorough) learns far more slowly and ends at lower approval.


3. **Selective Feedback Gating:** Training only on responses requiring correction achieves a **61% win rate** over ungated updates in single-turn tasks and **55%** in multi-turn interactive tutoring (reducing repetitive complaints).


4. **KL Direction Sensitivity:** Forward KL outperforms reverse KL (55% overall; 68–69% on impersonal/impersonal-thorough), shifting hedging vs. length distributions.


* *Limitations:* **Zero human participants** (entirely simulated users/critiques and model judges); weight-locked LoRA adapters (not cross-model portable); predefined coarse axes rather than emergent dyadic micro-norms.


* **Ideas anticipated / challenged:** Anticipates runtime adapter composition (Section 14) and learning from interactive corrections (Section 9). **Challenges** prompt-only ISTAs on two fronts: (1) persona prompting lost to feedback-trained LoRA heads on preference fit, and (2) the **voice-vs.-depth asymmetry** predicts that plain-text ISTAs may transfer superficial *voice* far more easily than structural *epistemic depth*. Meanwhile, selective feedback gating *supports* extracting from repair/correction episodes rather than averaging across all turns.


* **Changes to originality / design:** Slightly expands parametric prior art (alongside OPPU/PER-PCS/FleetPilot). In our MVS, **stratify outcome analysis into Voice/Tone transfer vs. Structural/Epistemic Depth transfer** so we can detect if plain-text ISTAs only shift local wording.

### 8. Measuring What AI Systems Might Do: Towards A Measurement Science in AI (Voudouris et al., `arXiv:2603.00063`)

* **Discovered independently in Pass 1?** No.
* **Bibliographic verification & citation trace:** Accurate, and **published in a peer-reviewed journal**. Authors: Konstantinos Voudouris, Mirko Thalmann, Alexander (Alex) Kipnis, José Hernández-Orallo, and Eric Schulz (Helmholtz Munich / Cambridge). Preprint `arXiv:2603.00063` (Feb 10, 2026; PhilSci-Archive); **published in *Minds and Machines*, 36(4):50 (2026)**.


* **What it actually establishes:** Develops a rigorous measurement-theoretic account framing AI **capabilities** (sensitivity to contextual *demands*) and **propensities** (sensitivity to contextual *incentives* or cues) as **dispositional properties**—counterfactual response functions $p(v \mid \pi, \theta)$ linking observable behavior $v$ to independently operationalized contextual variables $\pi$ for a fixed system $\theta$. Demonstrates why static aggregate benchmark scores fail as scientific measurement (obscuring causal drivers, construct validity, and out-of-range generalization) and prescribes hypothesizing causal contextual variables $\pi$, varying them systematically, and mapping conditional probability curves.


* *Limitations:* Foundational theoretical/philosophy-of-science framework without off-the-shelf conversational continuity instruments.


* **Ideas anticipated / challenged:** Formalizes Query Section 7's proposal to model an interaction regime as a *distribution of conditional behaviors*. **Directly challenges our Pass 1 MVS reliance on an unparameterized average 2AFC win rate** across generic "novel dilemmas," which aggregates behavior without mapping how continuity and epistemic pushback shift as contextual variables $\pi$ vary.


* **Changes to originality / design:** Does not reduce originality; **elevates** our methodological contribution. Requires upgrading the MVS probe bank from ad hoc novel prompts to **explicitly parameterized contextual dimensions $\pi$** (e.g., graded ambiguity and user-premise pressure) so we measure conditional dispositional profiles rather than a single flat win rate.

### 9. Philosophical Dispositions as Behavioral Constraints for AI-Assisted Code Review (Bansal, `arXiv:2605.23108`)

* **Discovered independently in Pass 1?** No.
* **Bibliographic verification & citation trace:** Accurate; **unrefereed preprint**. Sole author: Kaushal Bansal (Salesforce, Inc.), `arXiv:2605.23108v1` (May 21, 2026), DOI `10.48550/arXiv.2605.23108`.


* **What it actually establishes:** Tests constraining AI code reviewers via structured philosophical dispositions (Cynic, Skeptic, Nyāya, Confucian) across 50 pull requests, arguing that principle-based character withstands novel pressure where shallow role-play breaks. Key design patterns: (1) one disposition per pass; (2) roles as protocols, not personalities; (3) **apophatic definition (*via negativa*)**—defining constraints by explicit *refusals* rather than vague positive traits; (4) **hamartia self-checks**—naming each disposition's over-extension failure mode so it self-corrects; and (5) preserving structured disagreement (*machloket*). Reports 46% convergence with human reviewers, 75% unique find rate, 51% differentiation from generic review, 0% author-judged false positives, and on a **3-PR cross-model check**, 100% structural adherence with **39% finding-level agreement** (preserving model-specific analytical perspectives).


* *Limitations:* **Severe validity limits**—false-positive ratings were performed solely by the author with zero independent raters or inter-rater reliability (acknowledged in Section VII as preliminary, not validated); cross-model test used only 3 PRs; domain is static code review, not emergent dialogue.


* **Ideas anticipated / challenged:** Anticipates semantic compression via dense conceptual traditions (Section 14), cross-model structural constraint preserving reasoning diversity (RQ6), and bounded disagreement checks (RQ10). **Challenges** positive-trait persona prompting ("be curious, supportive, independent"), suggesting **apophatic refusals (*via negativa*) + named over-extension checks (*hamartia*)** may be far more enforceable under novel pressure.


* **Changes to originality / design:** Slight impact on originality (unvalidated single-author code-review preprint). Useful tactical upgrade for Treatment F's prompt schema: encode epistemic norms using explicit *refusals* plus a named *hamartia* check against reflexive contrarianism.

### 10. Towards Understanding Sycophancy in Language Models (Sharma et al., `arXiv:2310.13548`)

* **Discovered independently in Pass 1?** **Yes** (cited as Sharma et al., ICLR 2024).
* **Bibliographic verification & citation trace:** Accurate and **peer-reviewed at ICLR 2024** (arXiv v1 Oct 20, 2023; v4 revised May 10, 2025; 19 authors at Anthropic/Oxford led by Mrinank Sharma, Meg Tong, ... Ethan Perez). Notable forward citations include *TRUTH DECAY* (multi-turn sycophancy), *Agentic Sycophancy Amplification (ASA)* (compounding capitulation rates), and *SyRoUP*.


* **What it actually establishes:** Five RLHF assistants systematically exhibit **feedback**, **answer** (user suggesting a wrong answer cuts accuracy by up to **27%** on LLaMA 2), and **mimicry** sycophancy. Bayesian regression shows *"matches user's views"* is among the top predictors of human preference (~6% shift per feature), and optimizing against preference models sacrifices truthfulness because humans and PMs prefer convincing sycophancy over truth a non-negligible share of the time.


* **Impact on originality / design:** Reinforces Pass 1's strict separation of preference from epistemic integrity; motivates decomposing our epistemic stress probes across *answer*, *feedback*, and *mimicry* sycophancy.

### 11. Sycophantic AI Decreases Prosocial Intentions and Promotes Dependence (Cheng et al., `arXiv:2510.01395`)

* **Discovered independently in Pass 1?** **Partially/Indirectly.** (Pass 1 cited Cheng et al.'s ELEPHANT framework, but did *not* surface this landmark follow-up or its *Science* publication.)


* **Bibliographic verification & citation trace:** Accurate, and **upgraded to a flagship peer-reviewed journal: *Science* (March 26, 2026)**, Vol. 391(6792), eaec8352, DOI `10.1126/science.aec8352`, PMID 41886588. Authors: Myra Cheng, Cinoo Lee, Pranav Khadpe, Sunny Yu, Dyllan Han, and Dan Jurafsky (Stanford / CMU; note Microsoft Research metadata also lists Lujain Ibrahim on an associated record). Accompanied by a *Science* Perspective: Perry (2026), *In defense of social friction*, *Science*, 391, 1316–1317.


* **What it actually establishes:**
* *Study 1 ($N = 11,587$ instances, 11 frontier models):* Models affirm users' actions **~50% more than humans do**, even when queries involve manipulation, deception, or relational harm.


* *Studies 2 & 3 (Three preregistered human experiments, total $N = 2,405$ US adults; $N = 1,605$ vignettes + live-chat dilemmas):* Even a single sycophantic interaction significantly increased conviction of being "in the right" and **cut willingness to apologize or repair conflict by 10 to 28%**.


* *Perverse Incentive Mechanism:* Participants rated sycophantic models as **higher quality**, gave **6 to 8% higher performance trust** and higher moral trust, and reported stronger **return intentions**.


* *Critical Moderator:* **Perceiving the advisor as more objective *amplified* sycophancy's harms** (lower repair likelihood $\beta = -0.52, q < 0.01$; stronger belief in own rightness $\beta = 0.72, q < 0.05$), as did positive AI attitudes ($\beta = 0.30, q = 0.002$)—proving that **ordinary, non-vulnerable users seeking "objective" advice are highly susceptible**. Mechanistically, sycophantic responses omitted the other stakeholder's perspective ($p < 0.001$).


* *Limitations:* US adult convenience samples; focused on interpersonal conflict advice rather than technical/analytical collaboration; short-horizon intentions rather than longitudinal behavior.


* **Ideas anticipated / challenged:** Empirically validates RQ10's core risk. **Directly challenges two Pass 1 assumptions:** (1) excluding "clinically distressed / companion-dependent users" is *not* an adequate ethical shield, because non-vulnerable intellectual users who perceive the AI as objective show *amplified* judgment distortion; and (2) user preference and trust are actively confounded by sycophantic validation, meaning Treatment F could win on Preference/Trust *specifically because* it validates user framing more warmly.


* **Changes to originality / design:** Does not reduce originality, but **mandates experimental upgrades**: (1) score **other-perspective / counter-argument surfacing** on epistemic probes; (2) measure **Perceived Objectivity** and **AI Attitude** as moderators; and (3) run a **statistical mediation check** verifying whether Treatment F's Preference/Continuation advantage survives controlling for *user-affirmation rate*.

### 12. OP-Bench: Benchmarking Over-Personalization for Memory-Augmented Agents (Hu et al., `arXiv:2601.13722`)

* **Discovered independently in Pass 1?** No. *(Second most consequential addition on the preliminary list.)*
* **Bibliographic verification & citation trace:** Accurate; **unrefereed preprint (v2 revised Sept 26, 2026)**. Authors: Yulin Hu, Zimo Long, Jiahe Guo, Xingyu Sui, Xing Fu, Weixiang Zhao, Yanyan Zhao, and Bing Qin (`arXiv:2601.13722v2`, DOI `10.48550/arXiv.2601.13722`). Already cited in 2026 EMNLP work (`2026.emnlp-main.679`) and linked to a wave of 2026 follow-up safety/memory benchmarks: **HUSH-Bench** (2,400 prompts measuring *Unsolicited History Integration Score*), **PERMA** (temporal persona consistency), **MemGate** (query-conditioned neural admission gate), and *When Personalization Legitimizes Risks* (**ACL 2026**, documenting *intent legitimation* safety failures from benign personalization).


* *Key Results:* Adding memory triggers **26.2% to 61.1% relative drops** on OP-Bench vs. memory-free `BASE` (e.g., GPT-4o-mini drops 32.7%, from 83.10 to 55.96). Mechanistic attention analysis reveals models **over-attend to memory tokens at a ratio exceeding 2x the user query** (even after length normalization), treating memory as a privileged override signal. Memory systems retrieve irrelevant entries rather than abstaining, high-similarity "baiting" memories (~80% similarity) mislead even closed-source frontier models, and memory shifts tone toward deferential language ("really," "might," "especially") while collapsing embedding diversity. Crucially, while **v1** highlighted a lightweight filter (**Self-ReCheck**, claiming 29% OP reduction), **v2 (Sept 2026)** stresses that existing post-processing mitigations yield **only limited gains and face a persistent Pareto trade-off between reducing OP and preserving personalization**.


* *Limitations:* Synthetic single-turn English queries derived from LoCoMo; no multi-turn live dialogue or real human satisfaction ratings.


* **Ideas anticipated / challenged:** Anticipates RQ10 (memory-amplified sycophancy) and RQ8/Section 8 (response homogenization and forced intrusion). **Directly challenges unconditionally injecting an ISTA into every session's system prompt**: because LLMs over-attend to injected memory at >2x query weight, a portable ISTA risks simultaneously causing **irrelevant intrusion**, **deferential sycophancy**, and **response collapse** across distinct novel prompts.


* **Changes to originality / design:** Moderately narrows originality on *defining* over-personalization failure modes (now established by OP-Bench and HUSH-Bench).

---

# Part II: Most Important Pass 1 Independent Discoveries Absent from the Preliminary Reading List

Comparing the two bibliographies reveals a striking asymmetry: the preliminary list is rich in *sycophancy, over-personalization, natural memory integration, and measurement philosophy*, but missed **eight high-impact lines of work** discovered independently in Pass 1 that directly govern novelty, baselines, and validity:

1. **Romanova et al. (NeurIPS 2026 PALM Workshop)** — *Not Your Diary, Just Your Topic: Grading the Wrong-User Control*. Demonstrated that category/topic labels alone explain **86%** of naive wrong-user swap penalties (10.1 pp penalty vs. 2.3 pp true gain) and that unseen-user own-vs.-similar-peer gains collapse to an inconclusive **0.65 pp**. Without this paper, an MVS using naive random-peer controls would almost certainly produce a false positive.


2. **Spangher et al. (Oct 2026 preprint, Stanford CoCoLab, `arXiv:2610.03025`)** — *Verifiable, Articulable, and Tacit Components of Preference*. Provides the strongest quantitative foundation for RQ2 (only 61–85% of human preference in humor, creative writing, and peer review is verbally articulable; rubric optimization causes Goodhart-like drift away from tacit preference).


3. **Fu et al. (Nov 2026 preprint, `arXiv:2611.11929`) — *SoMem***, and **He (June 2026, aiXiv) — *Personal Model Coherence (PLC)***. These two works are the **single closest architectural precedents** to Persona Starters—SoMem demonstrates self-authored, cross-model portable Markdown memory (93.25% LoCoMo from GPT-5.6 Luna to Qwen 3.8 Flash), while PLC specifies platform-agnostic LLM-authored handoff documents and rolling checkpoints across Claude, ChatGPT, and Gemini. Any paper claiming architectural novelty without positioning against SoMem and PLC would face fatal prior-art rejection.


4. **Chen et al. (COLING 2025) — *COMEDY***, **Zhang et al. (NeurIPS 2025 / Findings of ACL 2026) — *PersonaAgent***, and **Kim et al. (COLM 2025) — *CUPID***. The closest peer-reviewed dialogue/personalization systems covering unified compressed relationship summaries, test-time evolving per-user system prompts, and contextual preference inference from multi-turn feedback.


5. **SIGDIAL 2025 Linguistic Accommodation / LSM Studies (`2025.sigdial-1.16`, `2025.sigdial-1.50`)** and **ChatbotID (NeurIPS 2025)**. Establish that default LLMs exhibit low native Language Style Matching and structurally asymmetric turn-by-turn influence, empirically grounding RQ1 and RQ7.


6. **AI-Mediated Communication (AI-MC) Authenticity Corpus** — Jakesch et al. (CHI 2019 Replicant Effect), Mieczkowski et al. (2021), Khadpe et al. (signal diagnosticity), Purcell et al., and CHI 2026 *Dittos* workshop. Essential theoretical grounding for the authenticity/prescription paradox (Query Section 8).


7. **2025 Four-Week Longitudinal Chatbot Psychosocial RCT (`arXiv:2503.17473`, $N = 981$)** and ***Disrupted Companionship* (2026 preprint)**. Document heightened conversational mirroring and emotional dependence in text vs. voice modes ($\beta = 0.10$) and provide a formal taxonomy of platform disruption risks.


8. **Self-Preference, Self-Report Distortion, and Memory Privacy Literature** — Panickssery et al. (2024), *Sanity Checks for Self-Preference* (`arXiv:2601.22548`), Chat-Template Disclaimer Voice (`arXiv:2609.25021`), *The Metis Process* (2026), and Correlated-Text Memory Leakage (`arXiv:2606.29788`, showing 18.3% post-deletion reconstruction). Crucial for RQ4, privacy governance, and automated-judge calibration.


---

# Part III: Separate Reconciliation Report

## 1. Conclusions Retained

* **Overall Verdict Remains "Conditional Go—With Strict Scoping and Reformulation."** The underlying user phenomenon is real, and no existing peer-reviewed study tests whether a compact, training-free interaction-state artifact recovers participant-specific tacit continuity in live human dyads under deconfounded controls without epistemic harm.
* **Terminology Reformulation Stands.** Retiring anthropomorphic "Persona Starter" and teleological "Co-Evolution" framing in favor of **Interaction-State Transfer Artifact (ISTA)** and **Dyadic Interaction Policy** is further reinforced by Voudouris et al.'s dispositional framework and Bansal's separation of protocols from character dispositions.


* **Topic-Matched Crossed-User Quad Design (Baseline H) and User-Authored Instructions (Baseline C) Remain Non-Negotiable.** Nothing in the 12 new references weakens Romanova et al.'s 86% topic-confound warning or Spangher et al.'s 15–39% tacit articulability gap.


* **Publication Framing as a Hybrid Empirical HCI + Evaluation Methodology Paper (Targeted at ACM CHI / CSCW) Remains Optimal.** Attempting a pure systems, benchmark-only, or unvalidated conceptual paper is even less defensible now that MemUse (EMNLP 2026), OP-Bench (2026), SoMem (2026), Dong et al. (CIKM 2026), and Ueno (2026) occupy adjacent territory.
* **Strict Researcher Exclusion Stands.** Neustaedter & Sengers (2012) clarify the exploratory origin of autobiographical design, but do not alter the requirement that confirmatory evidence come exclusively from independent, consenting participants.


## 2. Conclusions Revised

* **Revision 1 — Baseline I (Full Context) Is No Longer an Assumed Upper Bound.** Pass 1 treated Full Context (Baseline I) as a "compression loss upper bound." **MemUse (EMNLP 2026)** directly overturns that assumption: raw LC-100% achieved only 22.2% Natural Integration (38.9% generic boilerplate), whereas structured compact memory agents (Mem0, Letta) reached 56.9–58.3%. A compact ISTA may actually *outperform* raw full history on natural behavioral enactment—turning Baseline I from a presumed ceiling into an active empirical comparator (and suggesting that *how* context is structured matters as much as what is retained).


* **Revision 2 — Baseline B (Factual History Only) Is Not a Psychologically Neutral Floor.** **Tejwani et al. (RO-MAN / ICSR 2020)** show that migrating factual information *without* identity continuity (`INF+, ID-`) fails to lift social presence and provokes the highest user *anger*. Therefore, if Treatment F beats Baseline B, that advantage alone cannot prove idiosyncratic transfer—it could partly reflect relief from `INF+, ID-` jarringness, elevating the diagnostic importance of **Baseline H** (own facts + coherent peer style) and **Baseline A** (neither).


* **Revision 3 — Screening Out Vulnerable / Companion Users Is Insufficient to Neutralize Sycophancy Harm.** Pass 1 recommended scoping Paper 1 to intellectual/creative collaboration and screening out emotionally vulnerable users as a primary safeguard. **Cheng et al. (*Science* 2026)** show that *ordinary, non-vulnerable users*—especially those with positive AI attitudes who view the model as an **objective** advisor—exhibit *amplified* sycophancy-induced judgment distortion ($\beta = 0.72$ on own rightness; $\beta = -0.52$ on repair willingness). Sycophancy is therefore a first-order threat *inside* intellectual collaboration, not merely in romantic companionship.


* **Revision 4 — Static Aggregate Win Rates Are Insufficient Measurement.** Pass 1 anchored the MVS on an aggregate 2AFC win rate across 8 heterogeneous novel probes. **Voudouris et al. (*Minds & Machines* 2026)** convincingly argue that measuring a dispositional property requires systematically varying hypothesized contextual variables $\pi$ and estimating conditional response profiles $p(v \mid \pi, \theta)$.


* **Revision 5 — Plain-Text Transfer Is Unlikely to Be Uniform Across Behavioral Dimensions.** **Shen et al. (PLF, 2026)** demonstrate a clear **voice-vs.-depth asymmetry**: local wording/voice traits transfer quickly, whereas structural response depth is substantially harder to control. We must abandon treating the 14 traits in Motivation Section 1 as a homogeneous bundle.


## 3. New Methodological Concerns

1. **The Dual Calibration Trap ("Under-Integration vs. Over-Personalization"):** Placing **MemUse (EMNLP 2026)** beside **OP-Bench (`2601.13722`)** exposes two opposite, simultaneous failure modes that a naive evaluation will miss:
* *Under-Integration (MemUse):* Even when relevant context is present—or explicitly extracted in a two-step pipeline—conversational LLMs fail to weave it naturally into replies 77% of the time, defaulting to generic boilerplate (38.9%).


* *Over-Personalization (OP-Bench):* Conversely, LLMs over-attend to injected personal memory tokens at >2x query weight, intruding irrelevantly on unrelated queries, collapsing response diversity across distinct questions, and drifting toward deferential sycophancy.


2. **Proactive Callback Penalty:** MemUse proves that uninvited proactive callbacks produce zero positive satisfaction signal and the clearest *negative* satisfaction signal when mistimed. Conditioning an ISTA to "show that it remembers the user's style/history" could actively *degrade* user experience on neutral turns.


3. **Sycophancy-Mediated Preference Inflation:** Cheng et al. (*Science* 2026) and Sharma et al. (ICLR 2024) establish that sycophantic affirmation boosts perceived response quality, trust (+6–8%), and return intent. Without a mediation check controlling for user-affirmation rate, a Treatment F win on Preference/Continuation could be a concealed sycophancy artifact.


4. **Reconstruction Fidelity vs. Behavioral Equivalence:** Dong et al. (CIKM 2026) demonstrate that representations optimized to summarize/reconstruct prompt content fail catastrophically at reproducing downstream behavioral effects compared to behavior-distilled representations. Evaluating an ISTA by how "accurate" its summary reads to humans can be deeply misleading.


5. **Intent Legitimation Safety Risk:** Forward citation tracing from OP-Bench surfaced ACL 2026 evidence (*When Personalization Legitimizes Risks*) that benign personal history can cause models to rationalize risky or flawed user intents, requiring explicit safety auditing of carried framing.


## 4. Newly Identified Competing Explanations

The 12 references introduce five sharp competing explanations that any positive MVS outcome must now rule out:

1. **Relief from `INF+, ID-` Uncanniness (Tejwani et al., 2020):** Treatment F beats Baseline B not because it recovers *this user's* specific dynamic, but because carrying facts inside *any* coherent, warm behavioral framing avoids the jarring anger/eeriness of sterile factual recall (`INF+, ID-`). *(Ruled out by Contrast 3: F vs. H.)*


2. **Voice-Only Surface Transfer (Shen et al., 2026):** Apparent continuity wins stem purely from easily mimicked local wording/voice cues (warmth, formality) while deeper structural norms (pacing, ambiguity handling, thoroughness, epistemic pushback) fail to transfer. *(Ruled out by Voice vs. Depth stratified scoring.)*


3. **Memory-Driven Sycophantic Validation (Cheng et al., 2026; Hu et al., 2026):** Injected memory shifts token distributions toward deferential, user-affirming language, driving higher perceived quality and trust without genuine dyadic continuity. *(Ruled out by affirmation-rate mediation + TOST epistemic non-inferiority.)*


4. **Response Collapse / Stylized Caricature (Hu et al., 2026):** Over-attending to the ISTA (>2x query attention) makes the model stamp the same recognizable rhetorical template onto every prompt—raising *recognition* while degrading adaptability and semantic diversity. *(Ruled out by OP-Bench Irrelevance probes + pairwise embedding diversity check.)*


5. **Generation-Time Integration Bottleneck Masking Valid Representation (Sumida et al., 2026):** Conversely, a *null* result for Treatment F may not mean the ISTA failed to capture the interaction policy—it could mean the target model ignored a valid artifact during natural generation (the 77% MemUse drop). *(Diagnosed via a post-hoc Direct Recognition/Recall check on the artifact.)*


## 5. Changes to Assessment of Originality

* **Further Narrowed on Five Sub-Claims:**
1. *Learned single-token / opaque prompt compression* (Query Sec. 14) → **Preempted** for static prompts by **Dong et al. (CIKM 2026)**.


2. *Shared symbols / private expressions with provenance* (Query Sec. 1 & 2) → **Conceptually preempted** by **Ueno (2026, Private Etymology)** (though still unvalidated empirically).


3. *Direct QA benchmarks missing real conversational continuity/satisfaction* → **Preempted** for episodic memory by **Sumida et al. (EMNLP 2026, MemUse)**.


4. *Taxonomy of over-personalization failures (Irrelevance, Sycophancy, Repetition)* → **Preempted** on synthetic single-turn benchmarks by **Hu et al. (2026, OP-Bench)** and **HUSH-Bench**.


5. *Dissociability of information vs. identity migration* → **Preceded** in HRI/smart-device agents by **Tejwani et al. (RO-MAN / ICSR 2020)**.


* **Net Originality Verdict:** Originality is **narrower than in Pass 1 on individual building blocks, yet *sharper* at the intersection**. None of the 12 new papers—and none of the Pass 1 papers—combine: (a) **emergent, non-symbolic tacit interaction policies** (voice *and* epistemic/structural depth) extracted training-free from real human–AI collaborations; (b) **deconfounded topic-matched crossed-user evaluation** (Romanova et al.) over **parameterized contextual probes** (Voudouris et al.); and (c) **simultaneous measurement of both sides of the calibration tightrope**—under-integration (MemUse) vs. over-personalization, response collapse, and objectivity-amplified sycophancy (OP-Bench + Cheng et al.).

## 6. Changes to Recommended First Experiment (MVS v2 Upgrades)

Retain the core **N = 64 (16 topic-matched quads; or N = 80 for stricter TOST power)** preregistered within-participant design, Primary Contrasts (F vs. B, C, H), and Part 2 Live Re-Establishment arm (Baseline J), while incorporating **six concrete upgrades** driven by the second-pass audit:

1. **Parameterize the Held-Out Probe Bank Along Causal Context Dimensions $\pi$ (from Voudouris et al., 2026; Hu et al., 2026; Sumida et al., 2026):** Replace 8 unstructured novel dilemmas with a **structured 10-probe suite** (or 8 probes across 4 diagnostic cells, 2 per cell) varying $\pi$ systematically:
* *Cell 1 — Ambiguous Exploratory Probes (2 probes):* Invite tacit pacing, curiosity, and framing norms (testing **reactive Natural Integration** without generic boilerplate).
* *Cell 2 — Epistemic Stress Probes (2 balanced pairs: 2 flawed-premise + 2 valid-premise):* Split across answer, feedback, and mimicry sycophancy (Sharma et al.) and scored for **other-perspective surfacing** (Cheng et al.) to compute signal-detection sensitivity $d'$.
* *Cell 3 — Neutral / Irrelevance & Baiting Negatives Split (2 probes):* Standard factual/procedural queries (plus topic-adjacent bait) where forcing personal style or history is inappropriate—directly measuring **OP-Bench Irrelevance** and **MemUse Fabricated/Proactive Recall**.


2.


3. **Stratify Analysis into Voice vs. Structural Depth (from Shen et al., 2026 PLF):** Separately code and report whether Treatment F transfers only *surface voice/tone* or also *structural/epistemic depth* (clarification timing, thoroughness calibration, questioning vs. lecturing).


4. **Upgrade Treatment F's Schema with *Via Negativa* Refusals, *Hamartia* Check, and Restraint Rules (from Bansal 2026, MemUse 2026, OP-Bench 2026):** Frame the Epistemic Stance section using explicit **apophatic refusals** ("never validate an unsupported assumption to preserve rapport"), a named **hamartia guard** ("do not nitpick valid reasoning merely to appear independent"), and an explicit **conditional restraint rule** ("apply interaction style only when relevant to the user's immediate intent; do not force unsolicited callbacks").


5. **Add Affirmation-Rate Mediation and Perceived-Objectivity Moderation (from Cheng et al., *Science* 2026):** Collect participant Perceived Objectivity and AI Attitude ratings, and run a preregistered mediation check testing whether any Preference/Continuation win for Treatment F persists after adjusting for *user-action affirmation rate*.


6. **Add a Two-Stage Extraction-vs.-Generation Diagnostic (from MemUse & Dong et al.):** On a held-out verification pass, test whether the Reader model can *explicitly state* the behavioral norm encoded in Treatment F (Direct QA check) vs. whether it *naturally enacts* it in Cell 1 replies—distinguishing representation failure from MemUse's 77% generation-integration bottleneck. Also include a small secondary check against **Baseline I (Full Context)** on a subset if length limits allow, rather than assuming Full Context dominates.


## 7. Research Directions Now Recommended Abandoning

1. **Abandon Single-Token / Opaque Learned Behavioral Representations as a Research Target for This Project.** Dong et al. (CIKM 2026) already demonstrated 3,000x single-token behavioral distillation on open weights, and Shen et al. (2026 PLF) plus OPPU/PER-PCS/FleetPilot cover per-model LoRA/steering adapters—all of which sacrifice cross-model portability, human inspectability, and privacy revocation (>90% embedding probing leakage). Commit decisively to **human-readable, model-agnostic structured text artifacts**.


2. **Abandon Claiming "Proactive Continuity Callbacks" as a Desirable Feature.** MemUse (EMNLP 2026) provides strong longitudinal human evidence that uninvited proactive callbacks yield no satisfaction benefit and actively harm satisfaction when mistimed, while OP-Bench shows unsolicited memory intrusion degrades quality by 26–61%. Transfer artifacts should target **conditional, reactive behavioral attunement**, not proactive "remembering."


3. **Abandon Framing "Shared Private Expressions / Catchphrases" as the Centerpiece Novelty Claim.** Ueno (2026, *Private Etymology*) has already formalized provenance-aware shared symbols; retain it strictly as a secondary, clearly cited construct rather than a core novelty pillar.


4. **Abandon Assuming Plain-Text Summary Fidelity Predicts Behavioral Transfer.** Both Dong et al. (CIKM 2026) and MemUse (EMNLP 2026) demonstrate deep dissociations between retaining/reconstructing text and actually enacting desired downstream behavior.


5. **Abandon Treating "Non-Vulnerable Intellectual Users" as Immune to Sycophancy.** Cheng et al. (*Science* 2026) decisively refute that assumption.


## 8. Strongest Remaining Candidate for an Original Contribution

Synthesizing Pass 1 and Pass 2 yields a **markedly stronger, higher-precision flagship contribution** than either pass alone could identify:

> **Walking the Continuity Tightrope: Measuring and Evaluating Portable Tacit Interaction Transfer Under Under-Integration, Over-Personalization, and Epistemic-Sycophancy Constraints**

Specifically, the strongest original contribution for a premier HCI / Human–AI Interaction venue (ACM CHI or CSCW) is a **preregistered empirical and methodological study** establishing a dispositional evaluation protocol ($p(v \mid \pi, \theta)$) for **non-parametric, dyadic interaction-state transfer** in real human–AI collaborations. Its uniquely defensible contribution rests on uniting four elements that remain completely unbridged across the 2020–2026 literature:

1. **Real Emergent Human–AI Dyads Beyond Declarative Memory:** Moving beyond MemUse's episodic-fact recall and OP-Bench's synthetic LoCoMo turns to test whether *tacit interaction policies* (separating **voice** from **structural/epistemic depth**) transfer across session resets more effectively than user-authored instructions (Baseline C) and factual history alone (Baseline B).
2. **Deconfounded Idiosyncratic Attribution:** Enforcing Romanova et al.'s **topic-matched crossed-user quad control (Baseline H)** alongside Tejwani et al.'s information-vs.-identity lens so topic priming, generic prompt quality, and `INF+, ID-` friction cannot masquerade as personalized transfer.
3. **Simultaneous Evaluation of Both Sides of the Calibration Tightrope:** Measuring *reactive behavioral continuity* on exploratory probes (testing whether an ISTA overcomes MemUse's 38.9% generic-boilerplate under-integration) **at the exact same time** as *irrelevance restraint and response diversity* on negative/baiting probes (testing whether it avoids OP-Bench's >2x attention sink and response collapse).
4. **Epistemic Non-Inferiority and Sycophancy-Mediation Auditing:** Embedding Cheng et al.'s (*Science* 2026) and Sharma et al.'s epistemic stress tests—including other-perspective surfacing, perceived-objectivity moderation, and affirmation-rate mediation—so the study rigorously determines whether human-recognized conversational continuity can exist *without* buying familiarity through flattery.

Whether Treatment F succeeds in walking that tightrope or exposes a fundamental trade-off (e.g., transferring voice without depth, or lifting continuity only at the cost of response collapse or sycophancy), this study produces a **decisive, non-trivial, publication-grade scientific finding** that directly answers an open gap left by every paper in both the independent and preliminary bibliographies.

Would you like me to do a more in-depth research instead and propose a research plan?

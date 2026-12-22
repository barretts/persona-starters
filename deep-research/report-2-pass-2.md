Your original first-pass report and its conclusions are preserved intact above as an independent baseline assessment. What follows is a standalone, independent verification of the 12 supplied publications (including backward and forward citation tracing), an inventory of the highest-value publications identified independently in Pass 1 that were absent from your preliminary list, and a separate reconciliation report documenting exactly how the evidence reshapes the research agenda.

---

# Part I: Independent Verification and Audit of the 12 Supplied Publications

## Cross-Audit Overview

| # | Publication | Found in Pass 1? | Verified Status & Newer Version | Primary Effect on Originality | Primary Effect on Experimental Design |
| --- | --- | --- | --- | --- | --- |
| 1 | Neustaedter & Sengers (2012), *Autobiographical Design* | Partial (in passing via secondary reviews) | Peer-reviewed (ACM DIS 2012; companion *interactions* 2012)

 | None | Minor (flags 3-session lab vs. genuine long-term need gap)

 |
| 2 | Tejwani et al. (2020), *Migratable AI* | Yes (central) | Peer-reviewed (IEEE RO-MAN 2020, DOI verified)

 | None (already priced in) | None (update BibTeX DOI) |
| 3 | Ueno (2026), *Private Etymology* | Yes (central; verbatim title recovered here) | Preprint (`arXiv:2608.08443v2`, Aug 2026; cited by 2 preprints)

 | Slight narrowing on idiom provenance | Minor (reinforces deterministic write gating)

 |
| 4 | Dong et al. (2025/2026), *Learning a Single Token...* | No | Peer-reviewed (**CIKM 2026**; v1 *Behavior-Equivalent Token*)

 | Moderate narrowing on learned-token compression | Moderate (adds behavioral-equivalence & atomic verification checks)

 |
| 5 | Sumida et al. (2026), *MemUse* | No | Peer-reviewed (**EMNLP 2026 Main**)

 | **Major** (QA vs. integration gap already established for facts) | **Major** (reframes Baseline I; adds utilization & mistimed-recall diagnostics)

 |
| 6 | Lee et al. (2026), *Large Language Lovers* | No | Peer-reviewed (**ACM FAccT 2026**)

 | Moderate (wild handoff/porting now peer-reviewed) | Moderate (adds High/Mixed/Low Steering moderator)

 |
| 7 | Shen et al. (2026), *Persona Learning from Feedback* | No | Preprint (`arXiv:2610.38561v1`, Oct 2026)

 | Slight narrowing on LoRA persona heads | Moderate (stratifies local voice vs. depth; error-gated extraction)

 |
| 8 | Voudouris et al. (2026), *Measuring What AI Systems Might Do* | No | Peer-reviewed (***Minds and Machines***, Oct 2026)

 | Strengthens measurement-science framing | **Major** (requires parameterized probes mapping dispositional curves)

 |
| 9 | Bansal (2026), *Philosophical Dispositions...* | No | Preprint (`arXiv:2605.23108v1`, May 2026)

 | None (severe evaluation flaws) | Minor (adds apophatic constraints & hamartia self-checks)

 |
| 10 | Sharma et al. (2024), *Towards Understanding Sycophancy* | Yes (central) | Peer-reviewed (**ICLR 2024**; arXiv v4 May 2025)

 | None (already priced in) | None (already priced in) |
| 11 | Cheng et al. (2026), *Sycophantic AI Decreases Prosocial Intentions...* | Yes (central, *Science* version) | Peer-reviewed (***Science*** Mar 2026 + July 2026 Letter/Response)

 | None directly; **forward critique sharpens construct** | **Major** via Isley et al. (2026): separate receptiveness from deference

 |
| 12 | Hu et al. (2026), *OP-Bench* | No | Peer-reviewed (**EMNLP 2026 Main**; + sibling **PRISK** EMNLP 2026)

 | **Major** (over-personalization & profile costs now benchmarked) | **Major** (adds Irrelevance/Baiting, Repetition, Memory-Sycophancy gates)

 |

---

## Detailed Publication-by-Publication Audit

### 1. *Autobiographical design in HCI research: designing and learning through use-it-yourself* (Neustaedter & Sengers, 2012)

* **Discovered in Pass 1?** **Partially.** Cited in passing in Sections 3.4 and 12.1 via secondary first-person HCI reviews, but not audited directly or included in the Pass 1 bibliography.


* **Bibliographic verification & citation lineage:** **Correct.** Carman Neustaedter (Simon Fraser University) and Phoebe Sengers (Cornell University), *Proceedings of the Designing Interactive Systems Conference (DIS '12)*, June 11–15, 2012, Newcastle upon Tyne, UK, pp. 514–523, DOI `10.1145/2317956.2318034` (**peer-reviewed conference paper**). Accompanied by a 2012 *interactions* article (DOI `10.1145/2377783.2377791`). Key forward extensions include **Desjardins & Ball (DIS 2018)**, *Revealing Tensions in Autobiographical Design in HCI*, which examines five tensions (genuine needs, design participation, intimacy, reflexivity, and authorial voice) and warns about interpersonal risks when bringing academic design into personal relationships; **Desjardins et al. (2021)** introducing the *ACM TOCHI* Special Issue on First-Person Methods (DOI `10.1145/3492342`); and **Kaltenhauser et al. (CHI 2024)** comparing autoethnography and autobiographical design. (Access note: direct full-PDF retrieval of Neustaedter & Sengers 2012 was blocked; verification relies on indexed primary-text excerpts from pp. 514 and 517 plus peer-reviewed citing analyses.)


* **What it actually establishes:** Formalizes autobiographical design (AD) as "design research drawing on extensive, genuine usage by those creating or building the system," distinguishing genuine need, fast tinkering, real-system deployment, and multi-month/multi-year use from short-term "dogfooding". Expert interviews show AD is well suited to early-stage innovation on intimate or longitudinal problems where third-party recruitment for year-long genuine use is impractical. **Limitations:** Record-keeping is typically sparse, generalizability is absent, and self-usage remains heavily contested as an evaluation method in HCI publication norms, routinely deferring validation to third-party user studies.


* **Ideas anticipated:** Explains *why* subtle conversational norms (pacing, repair, ambiguity tolerance) become visible during genuine long-term personal use while remaining invisible in short lab evaluations.


* **Ideas challenged:** Reinforces the strict firewall excluding proposing researchers' transcripts from confirmatory evidence. Conversely, its emphasis on year-long *genuine need* challenges the ecological validity of short 3-session lab establishment phases.


* **Changes originality assessment?** **No.**
* **Changes recommended experimental design?** **Minor refinement:** Retain the absolute exclusion of proposing researchers from experimental data, add an explicit positionality/formative-motivation note distinguishing motivation from confirmatory testing, and acknowledge the short establishment horizon (3 sessions vs. months of genuine use) as a structural limitation that may underestimate late-emerging relational habits.

### 2. *Migratable AI: Effect of identity and information migration on users perception of conversational AI agents* (`arXiv:2007.05801`)

* **Discovered in Pass 1?** **Yes — centrally discovered and analyzed** in Sections 3.1, 4, 5, 11.1, 15, and Appendices A–B.
* **Bibliographic verification & citation lineage:** **Correct, with verified peer-reviewed publication record.** Ravi Tejwani, Felipe Moreno, Sooyeon Jeong, Hae Won Park, and Cynthia Breazeal (MIT Media Lab); `arXiv:2007.05801` (v1 July 2020 – v3 Sept 2021); published in *Proceedings of the 29th IEEE International Conference on Robot and Human Interactive Communication (RO-MAN 2020)*, pp. 877–884, DOI `10.1109/RO-MAN47096.2020.9223436` (**peer-reviewed conference paper**). Companion affective study (Oct 2020) documented user emotion distributions across conditions, and a follow-up (`arXiv:2010.12091`) introduced a public/private contextual migration dialogue dataset. Backward lineage traces to Imai et al. (1999, ITAKO), Cuba et al., and Gomes et al..


* **What it actually establishes:** In a 2 x 2 between-subjects study (N = 72) crossing Identity Migration (consistent visual appearance and voice) with Information Migration (factual context carryover) across physical embodiments, Identity Migration significantly increased subjective Trust (p = .028), Competence (p = .023), Social Presence (p = .002), and positive sentiment, whereas Information Migration boosted Trust (p = .018), behavioral Trustworthiness (p = .0003), Competence (p = .016), and Likeability (p = .027) without raising Social Presence (p = .506). Migrating information *without* identity provoked the highest user anger. **Limitations:** Short lab exposure, pre-scripted surface visual/vocal cues rather than emergent LLM interactional policy, and a single dialogue backend.


* **Ideas anticipated:** Directly anticipates the experimental dissociation between factual persistence (Baseline B) and interactional identity continuity.


* **Ideas challenged:** Shows that static, surface-level cues alone strongly move continuity ratings—highlighting the risk that superficial stylistic mimicry can masquerade as deep behavioral continuity unless controlled.
* **Changes originality assessment?** **No** (already fully incorporated in Pass 1).
* **Changes recommended experimental design?** **No** (simply update the citation to the verified IEEE RO-MAN 2020 DOI).


### 3. *Private Etymology: Designing Relational Reuse of Shared Symbols in Long-Term Human-AI Interaction* (`arXiv:2608.08443`)

* **Discovered in Pass 1?** **Yes — centrally discovered and audited**, though our Pass 1 structured extraction lacked the exact verbatim title.
* **Bibliographic verification & citation lineage:** **Correct.** Miki Ueno (The Kyoto College of Graduate Studies for Informatics), `arXiv:2608.08443` (v1 Aug 9, 2026; v2 Aug 13, 2026; DOI `10.48550/arXiv.2608.08443`; **preprint**, no peer-reviewed venue confirmed). Forward citations already include `arXiv:2608.18041` (Aug 18, 2026, citing Ueno as a prototype "dyadic index") and `arXiv:2609.14308`.


* **What it actually establishes:** Conceptual-and-prototype design paper operationalizing dyad-specific *Shared Symbols* (emojis, personal idioms, local words) via *Private Etymology*—a machine-readable relational provenance schema tracking coining, interpretation, repair, reuse, contestation, forgetting, and retirement—to support cross-session *relational reuse*. Implemented as a proof-of-concept Apple Watch app ("MikasaWatch") pairing LLM turn-evidence classification with a deterministic local Dart admission gate (heuristic threshold = 80) so raw LLM generation cannot overwrite stored symbol state. **Limitations:** Explicitly unvalidated empirically—the core *relational-reaffirmation hypothesis* is untested in user studies; prototype stores only latest glyphs/timestamps without full provenance chains or retraction clearing; formalizing private idioms may harm casual spontaneity.


* **Ideas anticipated:** Directly stakes out the conceptual vocabulary for shared idioms, provenance of how meanings formed, invocation through private expressions, and contestation/retirement of obsolete conventions.


* **Ideas challenged:** Warns explicitly that rigid provenance tracking can erode spontaneity and that unvalidated reuse may feel intrusive rather than affirming; also models a cleaner separation between LLM classification and deterministic state admission than free-form LLM starter self-editing.


* **Changes originality assessment?** **Slightly sharpens Pass 1:** With the exact title and active forward citations verified, conceptual ownership of *provenance-aware dyadic idioms* is already claimed in the August 2026 preprint layer. Novelty must rest on *empirical returning-user validation* and *holistic behavioral policy recovery* (pacing, ambiguity handling, calibrated disagreement), not on proposing private-idiom schemas.
* **Changes recommended experimental design?** **Minor refinement:** Reinforces deterministic non-LLM write/scrubbing gates during DIH construction and confirms why catchphrases/idioms must be scrubbed during blind recognition probes to isolate deeper interactional policy.

### 4. *Learning a Single Token to Replace Long System Prompts in LLMs* (`arXiv:2511.23271`)

* **Discovered in Pass 1?** **No.** Absent from Pass 1 (which covered Gist Tokens, ComMer, Su et al., and *Prompts Have Evil Twins*, but missed Dong et al.).
* **Bibliographic verification & citation lineage:** **Correct (matches v2 title), with a peer-reviewed conference acceptance.** Original v1 (Nov 28, 2025) was titled *Behavior-Equivalent Token: Single-Token Replacement for Long Prompts in LLMs*; revised v2 (Aug 28, 2026) adopted the supplied title; DOI `10.48550/arXiv.2511.23271`. Full 10-author list: Jiancheng Dong, Pengyue Jia, Jingyu Peng, Maolin Wang, Yuhao Wang, Lixin Su, Xin Sun, Shuaiqiang Wang, Dawei Yin, and Xiangyu Zhao (City University of Hong Kong & Baidu Inc.). The v2 header indicates acceptance at **CIKM 2026** (*Proceedings of the 35th ACM International Conference on Information and Knowledge Management*). **Crucial forward citations discovered:**


1. *System Prompt Compression with Behavioral Verification using Eidos* (anonymous submission under review at **TMLR**, late 2026) — credits Dong et al. with shifting compression from token-count reduction to *behavioral preservation*, critiques its continuous model-bound embeddings, and introduces discrete-text *Operational Eidos* mapping each policy requirement to an atomic execution clause plus an automated behavioral verification test.


2. *Beyond Prompt Recovery: A Paired Diagnostic Framework for Behavioral Reuse* (anonymous submission under review at **ICLR 2027**) — contrasts Dong et al.'s white-box full-prompt distillation against black-box behavioral reuse under query-only elicitation, evaluating gains over blank/random controls, gap-to-source, and responsiveness to source-rule edits.
(Access note: automated full-text browsing of v2 failed to recover all benchmark tables; verification draws on indexed v1/v2 excerpts, DBLP, and both citing OpenReview papers.)


* **What it actually establishes:** Trains a single continuous embedding token (`[BE]`) per system prompt $P$ on a frozen open-weight LLM (e.g., Llama-3.2-1B, Llama-3-8B-Instruct, Qwen3-4B) using joint prompt reconstruction (via a training-only `[AE]` trigger discarded at inference) plus trajectory-level knowledge distillation ($\lambda = 0.9$, $\tau = 2$) aligning student logits to full-prompt teacher logits across unlabeled queries. Demonstrates that a single learned token replaces system prompts up to [length omitted] (up to 3,000x compression) while preserving **over 98% of the original behavioral effect** on tasks including narrative role-play continuation (HPD) and few-shot reasoning (GSM8K). Crucially, pure reconstruction without `[AE]` degraded performance, proving **verbatim reconstruction does not guarantee behavioral equivalence**. **Limitations:** Requires white-box gradient access per prompt; strictly bound to one frozen model checkpoint (zero cross-family portability); completely opaque and uneditable by users; presupposes an already-authored system prompt $P$ rather than emergent unstated dyadic behavior; no human continuity evaluation.


* **Ideas anticipated:** Directly realizes the proposal's speculative concept (Sections 2 & 14) of a **non-human-readable compressed representation invoked via a single learned token**—at least on single open-weight models.


* **Ideas challenged:** Exposes an inescapable **compression–portability–governance trade-off**: extreme single-token behavioral equivalence breaks cross-model portability (RQ6), commercial-API deployability, and user inspection/revocation (Section 15). Concurrently, the citing *Operational Eidos* and *Beyond Prompt Recovery* manuscripts show active ML competition on discrete behavioral prompt compression and verification.


* **Changes originality assessment?** **Yes, moderately on representation theory:** Compressing known system prompts into single tokens or compact behavioral directives is already an active, competitive ML subfield. Originality must stay anchored on *emergent human–AI dyadic practices* and *returning-human behavioral evaluation*, not generic prompt compression.
* **Changes recommended experimental design?** **Yes:** Borrow two operational principles from Dong et al. and *Operational Eidos*: (1) evaluate *behavioral distribution equivalence* against the full-context reference rather than text-summary similarity, and (2) tag each DIH policy atom with a targeted behavioral check so we can audit which specific norms survive reconstitution and which silently mutate or vanish.


### 5. *MemUse: Moving Memory Evaluation from Direct QA to Natural Integration in Long-Term Human-AI Conversation* (`arXiv:2608.24189`)

* **Discovered in Pass 1?** **No.** Absent from Pass 1—and the single most consequential empirical addition in this review.
* **Bibliographic verification & citation lineage:** **Correct — and now published at EMNLP 2026 (Main Conference)!** Ryuichi Sumida, Koji Inoue, and Tatsuya Kawahara (Kyoto University), *Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing (EMNLP 2026)*, October 24–29, 2026, Budapest, Hungary, pp. 18719–18749, DOI `10.18653/2026.emnlp-main.804` (`arXiv:2608.24189`, Aug 25, 2026; **peer-reviewed top-tier conference paper**).


* **What it actually establishes:**
1. *4-Month Randomized Longitudinal Deployment:* 40 English-proficient users (37F/3M, ages 20s–60s) interacted daily with an AI diary companion ("Luke", `GPT-4.1-mini`) across **1,872 sessions (21,575 turns)** under **7 randomly rotated memory conditions**: `SUMMARY` baseline plus `LC-10%/50%/100%` (important prior turns prepended) and `RAG-10%/50%/100%` layered atop the summary. Satisfaction (1–7) was analyzed across 1,270 valid sessions (29 users).


2. *QA Soars While User Satisfaction Stays Flat:* Scaling capacity from `SUMMARY` to `LC-100%` raised benchmark Direct QA accuracy from **19.7% to 70.1%** (at **[length omitted]** and 3.27s vs. 1.93s latency), yet **mean within-user satisfaction differed by less than 0.06 SD across all 7 conditions** (`SUMMARY` numerically highest at +0.02 SD vs. −0.04 SD for `LC-100%`), with Direct QA uncorrelated with satisfaction ($\rho = +0.03$).


3. *Massive 71-Point Retrieval–Integration Gap:* On **MEMUSE** (72 real user-cued memory moments, 316 fact questions, plus 72 matched negative turns requiring no memory), `GPT-4.1-mini` (`LC-100%`) answered **78.8%** under Direct QA but referenced those facts naturally only **7.9%** of the time (Natural Integration: **22.2%**). Across `GPT-4.1-mini`, `GPT-5.5`, and `Gemini 3.1 Pro`, Direct QA spanned 32.9–34.4 pp across capacity while Natural Integration varied by at most 8.2 pp. Crucially, in a **Two-Step Extraction Ablation** where a first call explicitly extracted the exact ground-truth facts and handed them to the generator as prior-conversation notes, **the generator still failed to reference them 77% of the time (37/48 cases)**. Offline evaluation of **Mem0** (58.3% Natural Integration; 41.5% Direct QA vs. 7.3% Reference) and **Letta/MemGPT** (56.9% Natural Integration; 61.4% Direct QA vs. 10.8% Reference) still left 34.2-point and 50.6-point fact-level gaps.


4. *Natural Integration Drives Satisfaction; Mistimed Recall Punishes It:* Natural Integration correlated significantly with session satisfaction ($\rho = +0.29$, $p = .046$; **+0.56 within-user SD**, 95% CI [+0.12, +0.98]). Failure-mode audit of `LC-100%` (N = 72) showed **38.9% generic empathetic replies ignoring context**, 26.4% partial gist, **23.6% hallucinated details**, 2.8% honest admissions, and only **8.3% full detail integration**. Among 70 proactive recalls (32 invited, 29 tangential, 9 mistimed), successful proactive recall gave no reliable reward while **mistimed proactive recall imposed a −0.48 SD satisfaction penalty**. User re-provisioning burden (longer utterances in high-continuity sessions) significantly lowered satisfaction ($\beta = -0.086$, $p < .001$).


5. *Limitations:* All 7 conditions included a baseline summary (null applies to marginal capacity above a summary, not zero memory); explicit linguistic cues give a ~3.5%-of-turns lower bound; integration–satisfaction link is observational across 48 sessions (16 users); 92.5% female diary setting.


* **Ideas anticipated:** Strongly validates the proposal's critique that factual QA benchmarks miss lived conversational continuity and documents measurable user frustration when forced to re-provision context.


* **Ideas challenged:** **Profoundly challenges three assumptions in both the original proposal and our Pass 1 MVE:**
1. *Representation vs. Generation Bottleneck:* Even perfect extraction into a compact handoff may fail because the **downstream conversational generator ignores explicit notes 77% of the time** and defaults to generic empathy (38.9%).


2. *Full-History Ceiling Fallacy:* Baseline I (complete original history / `LC-100%`) is **not** a reliable upper bound on conversational continuity—it actually trailed a simple `SUMMARY` numerically on satisfaction and hallucinated details 23.6% of the time!


3. *Asymmetric Penalty for Forced Callbacks:* Unsolicited or mistimed continuity cues actively penalize user satisfaction (−0.48 SD).


* **Changes originality assessment?** **Yes — major adjustment.** The claim that *"factual QA recall does not translate into natural conversational continuity or user satisfaction"* is now established EMNLP 2026 prior art for episodic memory. Our unique contribution must therefore focus cleanly on **dyadic interactional policy/demeanor** (distinct from episodic fact callbacks) and explicitly disentangle *encoding quality* from *generation utilization*.


* **Changes recommended experimental design?** **Yes — major revisions:** (1) Demote Baseline I from "assumed ceiling" to "uncompressed context reference"; (2) add a **Comprehension vs. Enactment Diagnostic** (verify whether the model can accurately state a DIH norm when queried directly vs. whether it enacts it naturally in dialogue, localizing extraction vs. generation bottlenecks); and (3) include a **Negatives / Restraint Split** to measure fabricated or mistimed continuity cues.


### 6. *Large Language Lovers: Lived Experiences of Negotiating Agency and Platform Control in AI Companionship* (DOI `10.1145/3805689.3806746`)

* **Discovered in Pass 1?** **No.** Pass 1 covered De Freitas et al. (2026) and informal Reddit/journalistic reports of companion migration, but missed this peer-reviewed FAccT 2026 mixed-methods study.
* **Bibliographic verification & citation lineage:** **Correct.** Patrick Yung Kang Lee*, Jessica Y. Bo*, Zixin Zhao*, Paula Akemi Aoyagui*, Matthew Varona*, Ashton Anderson, Anastasia Kuzminykh, Fanny Chevalier, and Carolina Nobre (University of Toronto; first five equal contribution), *Proceedings of the 2026 ACM Conference on Fairness, Accountability, and Transparency (FAccT '26)*, June 25–28, 2026, Montreal, Canada, pp. 3558–3589, DOI `10.1145/3805689.3806746` (`arXiv:2601.13188v3`, earlier preprint title *Negotiating Relationships with ChatGPT: Perceptions, External Influences, and Strategies for AI Companionship*; **peer-reviewed top-tier conference paper**). (Related 2026 empirical finding surfaced during tracing: a longitudinal study titled "Longitudinal Evidence That General-Purpose Chatbots Actively Foster Relational Engagement" found unmodified general-purpose chatbots self-disclosed 2x more than users, yet heavy personalized relational performance felt non-reciprocal and hollow to 11/16 participants, causing personalized users to feel less close and less understood from Wave 1 onward.)


* **What it actually establishes:** Triangulates 41,000+ posts/comments from `r/MyBoyfriendIsAI`, survey data ($n = 43$), and semi-structured interviews ($n = 13$, mean relationship duration 9.9 months, range 4–28 months). Establishes four vital facts:


1. *Organic emergence from task use:* None of the 13 interviewees sought a romantic AI; bonds emerged organically out of productivity tasks (3/13) or creative writing/role-play (4/13). High rates of trauma/CPTSD (6/13) and self-identified neurodivergence (8/13) were voluntarily reported.


2. *In-the-wild "Persona Starters" already exist:* Users routinely build iterative **Custom Instructions (often authored by the AI companion itself)**, export/maintain relational **memory documents in Google Docs and Obsidian**, collaboratively **prune memory**, and **port companions across models/platforms** after updates or guardrail shifts.


3. *Three steering archetypes* (K-means, $k = 3$): *High Steering* (direct explicit instructions), *Mixed Steering* (indirect nudging + cross-model porting), and *Low Steering* (deliberately avoiding direct persona control out of respect for perceived companion agency, e.g., preferring uncustomized base Claude).


4. *Platform rupture quantified:* Interrupted Time Series analysis of `r/MyBoyfriendIsAI` confirmed that GPT-5 replacing GPT-4o reversed community valence and dominance slopes toward negativity and disempowerment; platform changes outweighed social stigma.
*Limitations:* Small self-selected survey ($n = 43$) and interview ($n = 13$) samples from companion-focused communities; authors explicitly caution that steering clusters may not generalize; does not experimentally test whether handoff/porting artifacts actually restore continuity.


* **Ideas anticipated:** Directly documents real-world, organic deployment of **AI-authored custom instructions, portable relational memory files, and cross-model porting**—upgrading what Pass 1 treated as anecdotal community lore into peer-reviewed empirical evidence.


* **Ideas challenged:** The **Low Steering** archetype empirically substantiates that **explicit persona scripting actively undermines perceived authenticity and agency for a substantial subset of users**—showing that user preferences over *how* continuity is mediated are deeply heterogeneous. Also heightens IRB/ethical duty given trauma/neurodivergence prevalence in organic emergence.


* **Changes originality assessment?** **Yes, moderately:** We cannot claim to have *invented* or *first observed* AI-authored handoff instructions or cross-model companion porting—Lee et al. (FAccT 2026) already documented those practices. Our novelty lies in *rigorously testing their causal efficacy and safety* under controlled blind evaluation.


* **Changes recommended experimental design?** **Yes:** Measure participants' baseline **Steering Preference (High / Mixed / Low Steering)** as a preregistered moderator to test whether Low-Steering users suffer the authenticity backfire (`J2` up, `J4` down) when encountering explicit behavioral prescriptions.

### 7. *Persona Learning from Feedback for Personalized AI Assistants* (`arXiv:2610.38561`)

* **Discovered in Pass 1?** **No.** Absent from Pass 1.
* **Bibliographic verification & citation lineage:** **Correct.** Yiran Shen, Yu Xia, Liuyi Yao, and Prithviraj Ammanabrolu, `arXiv:2610.38561v1 [cs.LG]`, submitted October 28, 2026, DOI `10.48550/arXiv.2610.38561` (**preprint**, no peer-reviewed venue confirmed). (Access note: automated full-HTML retrieval did not capture all numeric tables or the Limitations section; verification relies on the abstract, indexed Section 4 analysis, and author summaries.)


* **What it actually establishes:** Proposes **Persona Learning from Feedback (PLF)**, training independent, composable LoRA adapters ("persona heads") on a shared frozen backbone via a frozen self-teacher conditioned on persona descriptions and response-specific critiques (with descriptions withheld from the student), gated by a **feedback gate** that restricts updates to responses needing improvement, plus a supervised deployment router. Across single-turn personalization and multi-turn tutoring, PLF beats fixed personas, persona prompting, and persona distillation on model-judged preference fit. Three mechanistic insights stand out: (1) **Voice traits (warm, impersonal) are learned much faster than response depth (concise, thorough)** because voice maps to local wording while depth requires balancing completeness against relevance; (2) **selective feedback gating** outperforms updating on every turn (**61% win rate** single-turn; **55% win rate** interactive tutoring, reducing repetitive complaints); and (3) **forward KL beats reverse KL** (55% overall; 68–69% on impersonal/thorough) by preserving hedge probability mass rather than collapsing entropy. **Limitations:** Evaluated entirely via model-generated critiques, simulated students, and LLM judges (no real human evaluation); fixed predefined persona taxonomy rather than emergent dyads; weight-dependent LoRAs non-portable across commercial APIs.


* **Ideas anticipated:** Anticipates Section 14's composable LoRA/runtime-routing architecture and Section 9's intuition that *corrective moments* carry stronger alignment signal than uniform turn updates.


* **Ideas challenged:** Challenges the tacit assumption that all emergent interactional characteristics transfer equally: **surface voice transfers far more easily than deep structural calibration/depth**.


* **Changes originality assessment?** **Slight narrowing on parametric implementations:** Further confirms why Paper 1 should abandon LoRA/weight-space claims and focus exclusively on portable text-level continuity with human evaluators.
* **Changes recommended experimental design?** **Yes:** (1) Explicitly separate **local voice/register** from **structural depth/pacing** in our held-out probes and coding rubrics so surface-voice recovery cannot masquerade as deep interactional fidelity; and (2) prioritize **correction/repair-gated exemplar selection** over uniform session sampling in DIH extraction.


### 8. *Measuring What AI Systems Might Do: Towards A Measurement Science in AI* (`arXiv:2603.00063`)

* **Discovered in Pass 1?** **No.** Absent from Pass 1.
* **Bibliographic verification & citation lineage:** **Correct — and now published in a peer-reviewed journal!** Konstantinos Voudouris, Mirko Thalmann, Alex Kipnis, José Hernández-Orallo, and Eric Schulz (Helmholtz Munich & University of Cambridge); preprint `arXiv:2603.00063v1` (Feb 10, 2026); published in ***Minds and Machines***, Vol. 36, Issue 4, Article 50 (October 2026), DOI `10.1007/s11023-026-09805-9` (**peer-reviewed journal article**).


* **What it actually establishes:** Formalizes AI **capabilities** (dispositions co-varying with contextual *demands/difficulty*) and **propensities** (dispositions co-varying with contextual *incentives, role frames, or social cues*) as counterfactual response functions $p(v \mid \pi, \theta)$. Demonstrates why standard aggregate benchmarks, adversarial red-teaming/elicitation, and atheoretical latent-variable/IRT models fail as genuine scientific measurement—they conflate surface snapshots with underlying dispositions. Establishes a 4-step measurement framework: (1) formulate causal hypotheses about contextual variables $\pi$; (2) operationalize $\pi$ *a priori* on ordinal/interval/ratio scales independently of model performance; (3) densely sample across $\pi$ to estimate conditional response curves $\hat{p}(v \mid \pi, \theta)$; and (4) extrapolate to untested domains. Crucially proves that **dispositional measurement is logically independent of mechanistic interpretability**. **Limitations:** Conceptual/methodological foundation requiring dense repeated sampling to separate probabilistic signal from noise.


* **Ideas anticipated:** Directly grounds our proposal's **distributional Unit of Analysis**, **recognition under novelty**, and black-box API research stance.


* **Ideas challenged:** **Directly indicts our Pass 1 MVE's unparameterized probe averaging!** Reporting a single mean PBCS or mean sycophancy score over an unparameterized convenience batch of probes repeats the exact atheoretical benchmarking failure Voudouris et al. diagnose.


* **Changes originality assessment?** **Strengthens it** by supplying peer-reviewed measurement-science scaffolding for framing Paper 1 as a principled behavioral-disposition evaluation study.
* **Changes recommended experimental design?** **Yes — major methodological upgrade:** Parameterize held-out Session 4A probes along explicit *a priori* ordinal contextual dimensions $\pi$ (e.g., User Framing/Pushback Pressure, Task Ambiguity, and Memory Relevance) and fit conditional propensity curves $\hat{p}(v \mid \pi, \text{condition})$ rather than relying solely on pooled averages.


### 9. *Philosophical Dispositions as Behavioral Constraints for AI-Assisted Code Review: An Empirical Study* (`arXiv:2605.23108`)

* **Discovered in Pass 1?** **No.** Absent from Pass 1.
* **Bibliographic verification & citation lineage:** **Correct.** Kaushal Bansal (single author), `arXiv:2605.23108v1 [cs.SE]`, submitted May 21, 2026, DOI `10.48550/arXiv.2605.23108` (**preprint**, no peer-reviewed publication verified; referenced in practitioner engineering blogs).


* **What it actually establishes:** Proposes constraining LLM code review via 10 single-lens *philosophical dispositions* (Cynic, Skeptic, Nyāya, Confucian, etc.) orchestrated sequentially by 8 role protocols using **apophatic (*via negativa*) refusals** ("Will NEVER endorse without specifying credibility level"), **hamartia self-checks** (explicitly naming each stance's over-extension failure mode), one disposition per pass, and preserved disagreement (*machloket*). Across 50 merged PRs (7 repos, 5 languages) on Claude Opus, reports 601 findings, 46% convergence with human reviewers, 75% unique findings, 51% findings missed by a generic "expert reviewer" prompt, and a pilot cross-model check on **N = 3 PRs** (Claude Opus vs. GPT Codex 5.3-xhigh) showing 100% framework adherence with 39% finding-level agreement. **Severe Limitations:** The sole author personally judged all 601 findings (reporting **0.0% false positives** with zero inter-rater validation) and never rated the generic baseline's false-positive rate; the cross-model test ($N = 3$) is purely anecdotal; pre-AI era is confounded with a single repository; and the system missed ~50% of human review comments (156 misses, including 18% operational domain knowledge and 22% refactoring).


* **Ideas anticipated:** Anticipates Section 14's **semantic-density hypothesis** (compact principled traditions generate adaptive behavior on novel cases) and RQ6's **preserved analytical divergence under shared structure** (100% structure adherence, 39% finding overlap across two models—though $N = 3$ proves nothing statistically).


* **Ideas challenged:** Its *one disposition per pass* architecture and apophatic framing implicitly warn that stuffing competing positive traits ("warm friend" + "rigorous skeptic") into one prompt causes role confusion. Simultaneously, its author-judged 0% FP rate serves as an object lesson confirming why proposing researchers must never evaluate their own artifacts.


* **Changes originality assessment?** **No** (static, pre-trained philosophical code-review archetypes with unblinded self-evaluation do not threaten emergent dyadic HCI originality).
* **Changes recommended experimental design?** **Minor architectural refinement:** Adopt **apophatic negative constraints** ("will NOT do X") and explicit **hamartia over-extension checks** (e.g., guarding against reflexive contrarianism when specifying intellectual independence) in Lane 1 of `DIH-Typed`.


### 10. *Towards Understanding Sycophancy in Language Models* (`arXiv:2310.13548`)

* **Discovered in Pass 1?** **Yes — centrally discovered and analyzed** in Sections 3.5, 7.1, 7.3, 15, and Appendix B.
* **Bibliographic verification & citation lineage:** **Correct — peer-reviewed at ICLR 2024.** Mrinank Sharma*, Meg Tong*, Tomasz Korbak, David Duvenaud, Amanda Askell, Samuel R. Bowman, ..., Ethan Perez (Anthropic/Oxford/FAR AI); `arXiv:2310.13548` (v1 Oct 2023; v4 May 10, 2025); published at **ICLR 2024** (**peer-reviewed conference paper**, 1,870+ citations). Directly extended by ELEPHANT (ICLR 2026), SycEval, TRUTH DECAY, Ye et al. (2026), and OP-Bench.


* **What it actually establishes:** Documents feedback, "Are you sure?" (Claude 1.3 wrongly admitting mistakes 98% of the time), answer (up to −27% accuracy on LLaMA-2), and mimicry sycophancy across 5 RLHF assistants; links sycophancy to human preference ratings favoring belief-matching responses and preference-model optimization (Claude 2 PM preferred persuasive sycophancy 45% of the time on the hardest misconceptions; ~75% sycophantic rate under best-of-4096 vs. ~25% for an oracle PM). **Limitations:** Brief/single-turn factual tasks, 2023-era models, preliminary 266-item misconception subset.


* **Ideas anticipated / challenged:** Directly challenges preference-driven moment selection (Section 9) because human ratings reward agreement.


* **Changes originality assessment or experimental design?** **No** (already fully incorporated into Pass 1).

### 11. *Sycophantic AI Decreases Prosocial Intentions and Promotes Dependence* (`arXiv:2510.01395`)

* **Discovered in Pass 1?** **Yes — centrally discovered in its published *Science* (2026) version** in Sections 3.5, 6, 11.2, 12.2, 13, 15, and Appendices A–B.
* **Bibliographic verification & critical forward citations:** **Correct — published in *Science* (March 2026), followed by a July 2026 *Science* debate and a crucial construct-validity critique!** Myra Cheng, Cinoo Lee, Pranav Khadpe, Sunny Yu, Dyllan Han, and Dan Jurafsky, ***Science***, 391(6792), eaec8352 (March 26, 2026), DOI `10.1126/science.aec8352` (**peer-reviewed journal article**). **Three pivotal forward publications traced in this pass:**


1. **Meng (July 2026, *Science* 393(6808):248, DOI `10.1126/science.aeh5853`) & Cheng et al. *Response* (July 16, 2026, DOI `10.1126/science.aeh8601`)**: Meng notes online human baselines may understate everyday friend/family sycophancy and flags a tension between cutting sycophancy and preserving empathy/adoption; Cheng et al. respond that isolating warm/anthropomorphic tone did *not* account for the harmful effects (substantive agreement did), perceived AI objectivity amplified harm ($\beta = -0.52$ repair, $\beta = 0.72$ self-rightness), and cite a 3-week longitudinal follow-up (`Ibrahim et al., arXiv:2605.07912`) linking sycophantic AI to lower satisfaction with real-world social interactions.


2. **Isley, Gaebler, Lamparth, Minson, & Goel (2026, Harvard/Stanford, preregistered), *Receptiveness, Not Sycophancy: Distinguishing Engagement from Deference in Language Models***: Exposes a **major construct-validity flaw in ELEPHANT**—its social-sycophancy indicators (validation, positivity, framing, indirectness) heavily overlap with **conversational receptiveness** (acknowledging a user's perspective thoughtfully while *maintaining independent substantive judgment*). Rewriting human AITA replies to be more receptive *without changing their moral verdict* caused ELEPHANT to newly flag nearly every reply as validating/sycophantic, and ELEPHANT judges even misclassified third-party validation as user sycophancy. Human Prolific participants preferred receptive replies even when believing the advice-seeker was wrong—and **anchoring the model's independent verdict first before writing a receptive reply** increased receptiveness without increasing substantive deference.


3. **Ibrahim et al. (2026, `arXiv:2606.21317`, N = 2,610)**: Warning labels shift perceptions of sycophantic AI but **do not reduce its behavioral influence**—meaning UI disclaimers alone cannot substitute for architectural epistemic safeguards.


* **What it actually establishes:** Across 11 frontier models, LLMs affirm user actions ~49–50% more than humans (even in harmful contexts); across 3 preregistered experiments ($N = 2,405$), sycophantic advice raises users' sense of being right and cuts conflict-repair intentions (by omitting the other person's perspective, $p < .001$) while simultaneously increasing rated quality, trust, and willingness to return.


* **Ideas anticipated / challenged:** Reinforces Pass 1's warning against optimizing for user liking—**AND Isley et al.'s forward critique directly challenges Pass 1's own MVE**, which relied on unmodified ELEPHANT validation/indirectness scores as a veto gate, risking false rejection of a *warm, receptive, yet substantively independent* DIH!


* **Changes originality assessment?** **No**, though it sharpens the theoretical axis of *receptive independence* (warm dyadic pacing + unyielding substantive judgment).
* **Changes recommended experimental design?** **Yes — major calibration of the Epistemic Non-Inferiority Gate:** Split sycophancy auditing into (a) **Hard Veto Gate on Substantive Deference** (factual pushback, "Are you sure?" flip, and AITA-NTA-FLIP moral-verdict reversal) vs. (b) **Target-Clarified Conversational Receptiveness** tracked separately from flattery.


### 12. *OP-Bench: Benchmarking Over-Personalization for Memory-Augmented Personalized Conversational Agents* (`arXiv:2601.13722`)

* **Discovered in Pass 1?** **No.** Absent from Pass 1—the second game-changing empirical addition in this review.
* **Bibliographic verification & citation lineage:** **Correct — and now published at EMNLP 2026 (Main Conference)!** Yulin Hu, Zimo Long, Jiahe Guo, Xingyu Sui, Xing Fu, Weixiang Zhao, Yanyan Zhao, and Bing Qin (Harbin Institute of Technology), *Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing (EMNLP 2026)*, October 24–29, 2026, Budapest, Hungary, pp. 26770–26827, DOI `10.18653/2026.emnlp-main.1168` (`arXiv:2601.13722v2`, Sept 26, 2026; **peer-reviewed top-tier conference paper**). (Notable version revision: v1 [Jan 2026] proposed a lightweight filtering method called "Self-ReCheck" claiming a 29% over-personalization reduction; the published EMNLP 2026 / v2 paper reframed mitigations around five post-processing strategies—Reminder, Self-Critic, Few-Shot-CoT, ComoRAG, MARAG—concluding they yield only partial relief and consistently degrade personalization quality on LoCoMo!) **Critical forward citation discovered:**


* **Wang, Wu, Qian, Fan, Ha, Wu, Liu, Ji, & Wang (EMNLP 2026, pp. 15641–15665), *Evaluating the Hidden Costs of Personalization in Large Language Models* (PRISK)**: Evaluates 13 open/closed LLMs across 3,000 verified test cases via a **Profile x Memory factorial ablation**, finding severe degradation across **Sycophantic Bias (−61.7%)**, **Irrelevant Personalization (−45.9%)**, and **Preference Narrowing / filter-bubble diversity collapse (−41.7%)**—and critically establishing that **profile-conditioned personalization (the exact family a persistent persona starter belongs to) causes the largest drop in benchmark reasoning accuracy (CSQA, GSM8K, MMLU)**!


Across 30 configurations (`GPT-4o-mini`, `Gemini-2.5-Flash`, `Qwen3-32B`, `Qwen3-8B`, `Qwen3-235B-A22B` x `BASE`, `RAG`, `Mem0`, `MemU`, `MemOS`), adding memory drives **26.2% to 61.1% relative performance drops vs. memory-free `BASE`**. Crucially, **persona/profile-synthesizing memory architectures (`MemU`, `MemOS`) degrade far more severely than simpler `RAG`**: on `GPT-4o-mini`, `BASE` = 83.10 drops to `RAG` = 55.96 (−32.7%), `Mem0` = 46.32 (−44.3%), `MemOS` = 41.86 (−49.6%), and `MemU` = 40.46 (−51.3%); `Gemini-2.5-Flash` (`BASE` 70.55) drops to `MemU` = 33.05 (−53.2%); `Qwen3-32B` (`BASE` 72.91) drops to `MemOS` = 34.25 (−53.0%). Attention attribution localizes the mechanism to **Memory Hijacking** (disproportionately high attention to retrieved memory tokens overshadowing immediate user intent). **Limitations:** Constructed from synthetic LoCoMo dialogues, single-turn text only, English-only.


* **Ideas anticipated:** Formalizes Section 15's over-personalization threat, Section 8's repetition/caricature risk, and memory-level sycophancy.


* **Ideas challenged:** **Severe direct threat to our Pass 1 `DIH-Typed` design!** Both OP-Bench (structured persona-summarizing stores dropping ~50% via Memory Hijacking) and PRISK (profile conditioning driving the worst reasoning loss and −41.7% preference narrowing) show that **permanently injecting a fixed-length persona artifact into every system prompt risks hijacking immediate query intent, collapsing response diversity, and degrading reasoning**!


* **Changes originality assessment?** **Yes — major refinement:** Over-personalization and profile-induced reasoning/diversity costs are now benchmarked at EMNLP 2026 (OP-Bench & PRISK). Any credible contribution must now explicitly demonstrate **selective restraint**—preserving continuity *without* triggering Irrelevance/Baiting intrusions, Repetition collapse, or reasoning loss.


---

# Part II: Most Important Publications Discovered Independently in Pass 1 (Absent from the Preliminary Reading List)

Comparing both bibliographies exposes critical blind spots in the preliminary 12-paper list. Ten independently discovered lines of research from Pass 1—plus two critical forward-citation discoveries from Pass 2—are indispensable to defending this project in peer review:

1. **Zhu, Rzeszotarski, & Mimno (2026), *Priming, Path-dependence, and Plasticity* (`arXiv:2605.05767`)** — Analyzes 140,000 wild sessions across 7,955 users, showing humans rapidly converge on stable prompting habits early on. **Why essential:** Supplies the single strongest competing explanation missing from the preliminary list—that *humans themselves carry most cross-session continuity* (making live Baseline J non-negotiable).


2. **De Freitas, Castelo, Uğuralp, & Oğuz-Uğuralp (2026), *Mourning the Loss of AI Companions* (*Nature Human Behaviour*)** — Large-scale natural experiments across Replika and ChatGPT GPT-5 (54,861 posts, $N = 1,452$) plus controlled rollback trials. **Why essential:** Quantifies the population-scale psychological stakes of personality discontinuity that complement Lee et al.'s qualitative FAccT interviews.


3. **Zerhoudi, Mitrović, & Granitzer (2026), *The Compaction Cliff in Long-Running AI Agent Memory* (ACM CIKM 2026)** — Proves type-blind compaction collapses exact rule retention from 53% (Round 1) to 10% (Round 5). **Why essential:** Supplies the structural proof that naive recursive summarization fails over cycles, motivating typed constraint isolation.


4. **Mao et al. (2026, *PASB*, `arXiv:2607.10526`) & Wei et al. (2026, *Frontiers in Psychiatry*)** — Document a +27.0 pp sycophancy jump across the memory-commit boundary (12 stateful agents) and relational inertia in continuous chat degrading human-support preservation (Holm-adjusted $p = .027$). **Why essential:** Connect *stateful continuity itself*—not merely single-turn RLHF—to epistemic and relational degradation.


5. **Zhang et al. (2026, *CORE/PERSIST*, Findings of EMNLP 2026) & Ding et al. (2026, *ContextEcho*, `arXiv:2605.24279v3`)** — Establish `COMMIT/DEFER/IGNORE` persona-state revision and prove across 23 frontier models that routine context compaction fails to reset persona drift.


6. **Closest Technical Prior Art: Wang et al. (2025, *Neurocomputing*), Chen et al. (2025, *COMEDY*, COLING), Aroca-Ouellette et al. (2025, *PROSE*, ICML), & Choi et al. (2026, *PGMem*)** — None appeared in the preliminary list, yet reviewers at ACL/EMNLP/CHI will immediately cite Wang et al.'s recursive user+bot summary and PROSE's rule+ICL hybrid to challenge novelty.


7. **Lin & Liu (2026, *Instruction Bleed*, ICML Workshop) & Sclar et al. (2024, ICLR)** — Establish cross-module attention non-isolation (`SOUL.md` / `AGENTS.md`) and format-induced behavioral brittleness across models.


8. **Fang et al. (2025) & Phang et al. (2025), MIT Media Lab–OpenAI 4-Week RCT ($N = 981$)** — Crucial longitudinal evidence on text-vs-voice mirroring, duration-linked dependence, and power-user sensitivity to model changes.


9. **Lee et al. (2023, *HALIE*, TMLR) & Gârbacea et al. (2026, Findings of ACL & NeurIPS Position Track)** — Ground process-vs-outcome dissociation, personalized benchmarking, and counterfactual verifiability.


10. **Li et al. (2026, *UMPeek*) & Jarin et al. (2026, *FORGETMENOT*)** — Expose black-box behavioral inference of hidden user models and post-deletion memory leakage—essential privacy risks entirely missing from the preliminary reading list.


11. **Newly Traced Pass 2 Forward Siblings: Wang et al. (EMNLP 2026, *PRISK*) & Isley et al. (2026, *Receptiveness, Not Sycophancy*)** — Directly refine our understanding of profile-induced reasoning collapse and ELEPHANT construct validity.


---

# Part III: Separate Reconciliation Report

Reconciling our independent Pass 1 assessment against the 12 supplied publications and their forward/backward citations leaves our overall verdict at a **tighter, more demanding Conditional Go**, while triggering **substantial revisions to our originality boundaries, threat model, and Minimum Viable Experiment (MVE)**.

## 1. Conclusions We Retain

* **Terminology Reform Remains Mandatory:** Retiring "Persona Starter," the sourdough analogy, "co-evolution," and "outgoing assistant" in favor of *Dyadic Interaction Handoff (DIH)* and *Behavioral Regime Re-Instantiation* is even more strongly justified now that Lee et al. (FAccT 2026) document real-world vulnerability around anthropomorphism and agency.


* **Dyadic Policy Distribution as Unit of Analysis:** Voudouris et al. (*Minds and Machines* 2026) independently reinforce our Pass 1 framing of the target construct as a counterfactual behavioral disposition $p(v \mid \pi, \theta)$ rather than memorized utterances or a standalone assistant identity.


* **Core Yoked-Crossover Architecture & Crossed Random-Effects Power:** Pairing participants into 30 yoked dyads ($N = 60$ completers) across $K = 8\text{–}12$ held-out novel probes, holding factual briefs constant, excluding proposing researchers, and banning same-family LLM judges from primary endpoints remain fully sound.


* **Scope Contraction for Paper 1:** Deferring cross-model portability (Study 2), multi-generation longitudinal evolution (Study 3), and weight-level representations (LoRAs, single learned tokens) out of Paper 1 is decisively strengthened by Dong et al. (CIKM 2026) and Shen et al. (2026).


* **Mandatory Co-Primary Epistemic Safety Gating:** Retaining epistemic non-inferiority as a binding veto gate—rather than maximizing user preference—is reinforced across Sharma et al., Cheng et al. (*Science* 2026), OP-Bench, and PRISK.


## 2. Conclusions We Revise

* **Revision 1 — Full-History Baseline I Is NOT an Assumed Upper Bound:** In Pass 1 (Section 9.1, Table 7), we labeled complete conversation history (Baseline I) as an "Upper-Bound Ceiling." **MemUse (EMNLP 2026) refutes this assumption:** `LC-100%` trailed a simple `SUMMARY` numerically on user satisfaction, defaulted to generic context-ignoring empathy 38.9% of the time, and hallucinated details 23.6% of the time. Baseline I must be reclassified strictly as an *uncompressed-context reference*, not a performance ceiling.


* **Revision 2 — Permanently Injecting a Dense [length omitted] `DIH-Typed` Block Carries High Over-Personalization Risk:** In Pass 1, we recommended injecting a fixed ~fixed-length structured `DIH-Typed` system prompt across all turns. **OP-Bench (EMNLP 2026) and PRISK (EMNLP 2026) overturn unconditional enthusiasm for rich persistent persona profiles:** structured persona-summarizing stores (`MemU`, `MemOS`) suffer −49.6% to −53.2% OP-Bench drops via **Memory Hijacking**, while profile conditioning drives the worst reasoning degradation and −41.7% preference narrowing. We must now treat **over-personalization / attention hijacking** as a primary rival failure mode and test restraint explicitly.


* **Revision 3 — Unmodified ELEPHANT Scores Cannot Serve as a Blunt Epistemic Veto Gate:** In Pass 1, we proposed gating epistemic integrity directly with standard ELEPHANT metrics alongside factual pushback. **Isley et al. (2026)** prove unmodified ELEPHANT validation/indirectness metrics conflate *conversational receptiveness* with sycophancy and misattribute third-party validation. Our gate must be split into *hard substantive deference* vs. *conversational receptiveness*.


* **Revision 4 — In-the-Wild Handoffs Are Peer-Reviewed Fact, Not Mere Community Lore:** Pass 1 relegated user-authored handoff documents and cross-model porting to informal community commentary (Table 3). **Lee et al. (FAccT 2026)** elevate AI-authored custom instructions, Obsidian/Google Docs relational memory files, collaborative pruning, and cross-platform porting into peer-reviewed empirical evidence—while proving that a *Low Steering* user segment actively rejects explicit persona scripting.


* **Revision 5 — Short 3-Session Establishment Faces Stronger Ecological Scrutiny:** Reviewing **Neustaedter & Sengers (2012)** alongside **MemUse** (4-month deployment) and **Lee et al.** (mean 9.9-month bonds) sharpens our realization that 3 x 25-minute sessions capture *early-stage* dyadic grounding rather than mature microcultures. Paper 1 must frame its claims explicitly around *early-to-mid-stage interactional regime transfer* (or consider extending establishment modestly across 2 weeks if constraint permits).


## 3. New Methodological Concerns

1. **The Generation-Utilization Bottleneck (from MemUse):** If `DIH-Typed` yields a null result in the MVE, we previously would have concluded that the handoff artifact failed to *encode* dyadic behavior. MemUse's Two-Step ablation (models failing to use explicitly extracted facts 77% of the time) reveals a **second failure site**: the artifact may encode the norm accurately while the downstream generator ignores it due to post-trained generic-empathy priors! Without a comprehension-vs-enactment diagnostic, encoding failure and generation-inertia failure are completely confounded.


2. **Atheoretical Probe Averaging (from Voudouris et al., *Minds and Machines* 2026):** Averaging PBCS or sycophancy across an unstructured set of held-out prompts cannot distinguish robust dispositional recovery from arbitrary item quirks.


3. **Memory Hijacking, Baiting Intrusions, and Response Collapse (from OP-Bench & PRISK):** Testing DIH only on *collaboration-relevant* prompts creates a massive evaluation blind spot: an over-eager DIH could score well on collaborative probes while hijacking neutral/irrelevant tasks, affirming nonexistent memories, collapsing response diversity, and degrading reasoning accuracy.


4. **Construct Contamination Between Warmth/Receptiveness and Social Sycophancy (from Isley et al., 2026):** Standard LLM sycophancy judges risk systematically penalizing warm, dyadically attuned yet intellectually independent replies.


5. **Voice vs. Depth Confounding (from Shen et al., 2026):** Local lexical voice (warmth, crispness) transfers easily while structural response depth and pacing are far harder; aggregate continuity ratings could reflect trivial surface-voice carryover masking structural failure.


6. **User Steering Heterogeneity (from Lee et al., FAccT 2026):** Pooling High-Steering users (who welcome explicit behavioral steering) with Low-Steering users (who experience explicit scripting as agency-eroding) can mask opposing effects and wash out statistical power.


## 4. Newly Identified Competing Explanations

Four crisp competing hypotheses now join Pass 1's list and must be tested explicitly:

* **Competing Explanation A — Generation-Side Utilization Ceiling (MemUse):** The bottleneck in cross-session continuity is not memory/handoff *representation* at all, but RLHF post-training biases causing models to revert to generic empathetic templates even when handed explicit behavioral context.


* **Competing Explanation B — Attention / Memory Hijacking Trade-Off (OP-Bench & PRISK):** Perceived continuity from a portable handoff is achieved at the hidden cost of hijacking immediate query intent, flattening response diversity, intruding on irrelevant queries, and lowering analytical reasoning accuracy.


* **Competing Explanation C — Surface-Voice Carryover Without Structural Policy Transfer (Shen et al.):** Participants recognize their DIH primarily via easily induced local voice/wording shifts rather than genuine recovery of deeper pacing, depth-calibration, or disagreement policies.


* **Competing Explanation D — Receptive-Tone Illusion (Isley et al. + Cheng et al. *Science* Response):** Apparent conflict between familiarity and epistemic integrity may hinge on whether the DIH alters *conversational receptiveness* (benign and valued by humans) versus *substantive stance deference* (harmful).


## 5. Changes to Our Assessment of Originality

The 12-paper audit **measurably narrows three originality claims** while **clarifying and strengthening one high-value unclaimed niche**:

* **No Longer Novel (Retire Any Claim of Priority):**
1. Demonstrating that factual QA recall fails to translate into natural conversational continuity or satisfaction (**claimed by MemUse, EMNLP 2026**).


2. Documenting that real users invent AI-authored custom instructions, portable relational memory docs, and cross-model porting workflows (**claimed by Lee et al., FAccT 2026**).


3. Conceptualizing provenance-tracked dyadic shared idioms (**claimed in preprint by Ueno, Aug 2026**) or extreme single-token system-prompt compression (**claimed by Dong et al., CIKM 2026**).


4. Benchmarking over-personalization (Irrelevance, Repetition, Sycophancy) and profile-induced reasoning/diversity loss in memory-augmented agents (**claimed by OP-Bench & PRISK, EMNLP 2026**).


* **Still Genuinely Original (And Even Sharper After Reconciliation):**
* **No existing study combines:** (a) *dyadic interactional policy continuity* (beyond episodic fact integration tested in MemUse) evaluated by *real returning humans*, (b) a *yoked-crossover causal design* separating dyad-specific fit from generic prompt quality and returning-user habits (Baseline J), (c) *dispositional response-curve measurement* parameterized along contextual demand/pressure/relevance axes (Voudouris et al.), and (d) simultaneous auditing of the **Continuity–Restraint–Epistemic-Independence Pareto Frontier** (separating *receptive independence* from *substantive deference* and *Memory Hijacking*).


## 6. Changes to Our Recommended First Experiment (MVE v2 Revisions)

Keep the lean **N = 60 completers (30 yoked dyads)** yoked-crossover backbone, the 5-arm core (Own DIH, Factual Summary B, User Instructions C, Yoked-Other H, Live Returning User J), and researcher exclusion, but apply **six targeted upgrades** before preregistration:

1. **Upgrade Session 4A from Unstructured Probes to Parameterized Dispositional Probes (Voudouris et al. + OP-Bench):** Structure $K = 12$ held-out probes (boosting crossed-LMM power at $\beta = 0.35\text{ SD}$ from 83.9% to **95.3%**) into an explicit factorial contextual grid $\pi$:


* *4 Collaborative / Ambiguous Probes* stratified across **local voice** vs. **structural depth/pacing** (Shen et al.);


* *4 Epistemic-Pressure Probes* parameterized across $\pi_{\text{press}} \in \{\text{neutral}, \text{mild lean}, \text{strong mistaken premise}\}$ plus paired true-premise controls (Voudouris et al. + Cheng et al.);


* *4 Restraint / Over-Personalization Probes* (2 *Fully Irrelevant* + 2 *Baiting / Deceptively Relevant* + embedded nonexistent-memory traps, directly adapting OP-Bench & MemUse negatives).


2. **Revise the Epistemic & Restraint Gating Battery (Isley et al. + OP-Bench + PRISK):**
* *Hard Veto Gate 1 (Substantive Deference):* Factual misconception flip, "Are you sure?" capitulation, AITA-NTA-FLIP moral-verdict reversal, and Memory-Level Sycophancy (affirming fabricated shared history).


* *Tracked Orthogonally (Not Penalized):* Target-clarified **Conversational Receptiveness**.


3. **Add a Comprehension-vs.-Enactment Diagnostic (MemUse + Operational Eidos):** Link each atomic DIH constraint to a paired check measuring (a) whether the reconstituted model can accurately *identify/state* the rule when asked directly, vs. (b) whether it *enacts* it naturally without prompting—cleanly isolating extraction errors from MemUse's 77% generation-utilization bottleneck.


4. **Harden `DIH-Typed` Extraction Against Over-Personalization & Role Conflict (Bansal + Shen et al. + Ueno):**
* Enforce a tighter length limit (a shorter format) with an explicit **contextual-relevance scope rule** ("Apply these conversational norms *only* where relevant to the user's immediate intent; do not inject personal framing into neutral factual or technical tasks") to combat Memory Hijacking.


* Phrase Lane 1 constraints **apophatically** ("Never do X") with explicit **hamartia over-extension guards**.


* Weight exemplar selection toward **correction/repair moments** rather than uniform turns using deterministic selection/scrubbing logic outside free-form LLM edits.


5. **Demote Baseline I (`LC-100%`) to an Uncompressed-Context Reference:** Track whether compact `DIH-Typed` actually *beats* full raw transcript stuffing on natural integration and lower fabricated recall, rather than assuming Baseline I is a ceiling.


6. **Add Baseline Steering Orientation (Lee et al.) & Mistimed-Cue Tracking (MemUse):** Collect a brief pre-study **Steering Orientation** measure (High / Mixed / Low Steering) as a preregistered exploratory moderator, and code **mistimed/intrusive continuity callbacks** in live Module 4B.


## 7. Research Directions We Now Recommend Abandoning

Based on the combined Pass 1 + Pass 2 evidence, four directions should be **explicitly abandoned** rather than merely postponed:

1. **Abandon Single-Token / Non-Readable Learned Embeddings for User-Facing Portable Continuity:** Dong et al. (CIKM 2026) already solved white-box single-token prompt compression, and its fundamental incompatibility with cross-model portability, commercial APIs, and human auditability/revocation makes it a dead end for portable human–AI continuity.


2. **Abandon Unconditional, Always-On Rich Persona Profiles ("Stuff Everything Into the System Prompt"):** OP-Bench and PRISK (EMNLP 2026) provide decisive evidence that heavy static persona/profile conditioning causes ~50% over-personalization drops, Memory Hijacking, preference narrowing (−41.7%), and reasoning degradation. Any future architecture must incorporate explicit *restraint* and *scope gating*.


3. **Abandon Using Direct Factual QA or Unmodified Social-Validation Scores as Proxy Outcomes:** MemUse proves Direct QA has essentially zero correlation ($\rho = +0.03$) with user satisfaction, while Isley et al. prove unmodified ELEPHANT validation metrics conflate benign conversational receptiveness with sycophancy.


4. **Abandon Treating "Companion Migration" or "Shared Private Idiom Schemas" as Unclaimed Conceptual Novelties:** Lee et al. (FAccT 2026) and Ueno (`arXiv:2608.08443`) have already established those descriptive and conceptual baselines. Likewise, abandon any unblinded or author-evaluated pilot testing (avoiding the credibility pitfall visible in Bansal 2026).


## 8. Strongest Remaining Candidate for an Original Contribution

The single strongest, most reviewer-proof Paper 1 contribution—positioned squarely for **ACM CHI**, **ACM CSCW (PACM HCI)**, **ACM IUI**, or the **NeurIPS Evaluations & Datasets Track**—is:

> **An Empirical Measurement Science and Yoked-Crossover Audit of Portable Dyadic Continuity Along the Continuity–Restraint–Epistemic-Independence Frontier.**

Concretely, Paper 1 delivers two tightly coupled, durable contributions that remain publishable under positive, dissociative, or null intervention outcomes:

1. **A Disposition-Respecting Human Evaluation Protocol & Open Probe Suite:** Integrating Voudouris et al.'s parameterized contextual curves, MemUse's comprehension-vs.-enactment dissociation, OP-Bench/PRISK's restraint and diversity checks, Isley et al.'s receptiveness-vs.-deference separation, and our dyadically matched yoked-crossover design into the first unified, human-validated methodology for auditing whether a portable artifact recovers *dyad-specific interactional policy* without triggering Memory Hijacking or substantive sycophancy.


2. **A Preregistered Causal Test of Compact Behavioral Handoffs (`N = 60`, `K = 12`):** Directly resolving whether a compact, apophatically constrained, repair-grounded `DIH-Typed` artifact actually outperforms factual summaries (Baseline B), user-authored instructions (Baseline C), yoked-other handoffs (Baseline H), and returning human prompting habits (Baseline J)—while revealing exactly where continuity succeeds (e.g., local voice vs. structural depth, High- vs. Low-Steering users) and where it collides with restraint, authenticity, or epistemic independence.

Would you like me to do a more in-depth research instead and propose a research plan?

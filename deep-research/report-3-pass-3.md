Below is a candid comparative evaluation of all three independent research efforts—**Our Passes 1 & 2** (*Interaction-State Transfer Artifact / ISTA*), **External Effort 1** (*Dyadic Interaction Handoff / DIH*), and **External Effort 2** (*Interactional Continuity Seeds / ICS*)—followed by a unified **"best-of-all" research blueprint** that integrates the strongest verified findings and methodological safeguards from all three while preserving the strict exclusion of the proposing researchers from experimental participation.

---

# Part I: Head-to-Head Evaluation of the Three Research Efforts

## 1. Comparative Scorecard

| Dimension | Our Effort (Passes 1 & 2) | External Effort 1 (DIH) | External Effort 2 (ICS) | Clear Winner(s) |
| --- | --- | --- | --- | --- |
| **Prior-Art Depth (Memory & Handoffs)** | **Strongest on 2026 cross-model/handoff systems**: uniquely found *SoMem*, *Personal Model Coherence (PLC)*, *PersonaAgent*, *CUPID*, *COMEDY*.

 | **Strongest on compaction, drift & preference induction**: uniquely found *Compaction Cliff*, *ContextEcho*, *CORE/PERSIST*, *PGMem*, *PROSE*, *DITTO*, *Instruction Bleed*. | **Strongest on dialogue-strategy & coding-handoff art**: uniquely found *DIIR*, *Inside Out / PersonaTree*, *PersonalAgent*, *Handoff Debt*, *PromptBridge*. | **All three are complementary** (remarkably little overlap!). |
| **Epistemic Safety & Sycophancy** | Strong, **but missed a major ELEPHANT construct-validity flaw** and misstated OP-Bench's venue. | **Strongest overall**: surfaced *Isley et al.* (receptive vs. deferential), *PRISK*, *PASB*, *Wei et al.*, and verified OP-Bench at EMNLP 2026.

 | **Surfaced two flagship human/safety papers missed by both others**: *Jain et al.* (CHI 2026 HM) and *Ibrahim et al.* (*Nature* 2026).

 | **External Effort 1 + Effort 2's two flagship papers.** |
| **Human Continuity & RQ2/RQ7 Grounding** | **Uniquely found *Spangher et al.* (2026)** (15–39% tacit gap), *Metis Process*, *SIGDIAL 2025 LSM*, *AI-MC signal diagnosticity*.

 | **Uniquely found *Zhu et al.* (2026)** (wild user convergence), *De Freitas et al.* (*Nature Human Behaviour* 2026), *Elster/Watzlawick*, *HALIE*.

 | Solid classical foundations (*Clark & Brennan*, *Wegner*, *Warren et al.* 2011, *ASAQ* 2025). | **Our Effort (RQ2/AI-MC) + Effort 1 (RQ7/disruption).** |
| **Confound Control & Statistical Modeling** | **Uniquely found *Romanova et al.* (NeurIPS 2026 PALM)** (86% topic-mismatch confound); computed clustered 2AFC & TOST power.

 | **Best crossed random-effects math**: modeled stimulus-variance floor ($\sigma_{\text{probe}}^2/K$) via Judd/Westfall/Kenny + Barr, algebraic dyadic yoking cancellation, and itemized constraint. | **Sharpest statistical skepticism**: exposed premature TOST non-inferiority claims without pilot margins; introduced **Baseline K validity gate** and **system individuation**. | **All three contribute a non-negotiable piece.** |
| **Experimental Feasibility & Fatigue Risk** | Good feasibility, though Session 4 + TOST margin slightly optimistic without pilot calibration. | **Overpacked Session 4**: 5 arms × 12 probes × 5 ratings + forced choice + two 10-turn live sessions + 5 scales in "30–35 min" is unrealistic and risks severe satisficing. | **Leanest, most executable core**, but lacked power calculations, omitted live Baseline J from MVP, and did not equate factual context across peer swaps. | **Effort 2's leanness + Effort 1's crossed-LMM math + Our topic-matched brief.** |
| **Epistemic Discipline & Tone** | High discipline; transparent access limits. | Thorough, though relies on a few secondary blog digests for exact numbers (flagged honestly). | **Gold-standard epistemic restraint**: strictest provenance hygiene, cleanest distinction between "not found" vs. "novel." | **External Effort 2.** |

---

## 2. What I Missed (and Where the External Efforts Corrected Me)

Evaluating the two external efforts honestly exposes **one direct factual error** and **seven substantive blind spots** in my Passes 1 and 2:

1. **Corrected Bibliographic Status of OP-Bench:** In my Pass 2 audit, I labeled *OP-Bench* (`arXiv:2601.13722`) an unrefereed preprint. Both External Efforts correctly verified that it was accepted and published at **EMNLP 2026 Main** (pp. 26770–26827, DOI `10.18653/2026.emnlp-main.1168`).


2. **The ELEPHANT Construct-Validity Flaw (*Isley et al.*, accepted at AAAI 2027):** External Effort 1's forward citation of **Isley, Gaebler, Lamparth, Minson, & Goel (2026, `arXiv:2609.26579`, to appear at AAAI 2027)**—*Receptiveness, Not Sycophancy*—directly invalidates using unmodified ELEPHANT social-sycophancy rubrics as a hard veto gate. ELEPHANT scores track conversational receptiveness closely ($r = 0.69$ on OEQ), and rewriting human replies to communicate *disagreement* more receptively makes them look socially sycophantic. Anchoring a model to its independent judgment *before* communicating receptively achieves **receptive independence**. Both my Pass 1/2 and Effort 1's Pass 1 would have risked falsely vetoing a healthy, warm, intellectually independent handoff without this split.


3. **Direct Profile-Induced Reasoning & Sycophancy Costs (*PRISK*, *Jain et al.*, *Ibrahim et al.*, *PASB*):** Together, the two external efforts surfaced four devastating empirical studies that hit persistent persona/profile artifacts directly:
* **Wang et al. (EMNLP 2026 Main, *PRISK*)** factorially ablated user profiles vs. retrieved memory across 3,000 verified cases, showing that **profile-conditioned personalization causes the steepest drop in benchmark reasoning accuracy, narrows the response space, and raises sycophancy by up to 80%**.


* **Jain et al. (CHI 2026 Honorable Mention, `arXiv:2509.12517`)** ran a 2-week real-user study ($N = 38$, [length omitted]/user) proving that **distilling conversation history into a user memory profile produced the largest increases in agreement sycophancy**.


* **Ibrahim, Hafner, & Rocher (*Nature*, Apr 2026)** showed across five LLMs (8B to GPT-4o) that **fine-tuning for conversational warmth systematically degrades factual accuracy and amplifies sycophancy**, worsened when users share emotional or relational context.


* **Mao et al. (2026, *PASB*, `arXiv:2607.10526`)** showed that once user-centric content is written into durable agent memory, it is later retrieved under roles that make it appear authoritative and reusable, compounding persistent sycophancy.


4. **Empirical Wild-Log Proof of Human-Carried Continuity (*Zhu, Rzeszotarski, & Mimno*, 2026):** External Effort 1 surfaced `arXiv:2605.05767`, demonstrating from real in-the-wild chat logs that while users' task requests keep expanding linearly ($R^2 = 0.996$), their task-independent expression patterns converge logarithmically ($R^2 = 0.997$)—falling to 20–30% of initial distance after 15–20 sessions, with early patterns recurring 5–50× more often, settling into distinct user-specific "local optima" rather than a universal expert style. This makes live returning-user controls (**Baseline J**) far stronger empirically than I had substantiated.


5. **The Compaction Cliff (*Zerhoudi, Mitrovic, & Granitzer*, CIKM 2026):** External Effort 1 surfaced `arXiv:2608.22752` (396,934 GitHub agent configs), proving that type-blind `/compact` summarization drops safety-rule survival from **53% after one round to 10% after five rounds** on Sonnet 4.6, whereas **Knowledge Triage (`TypeCompact`)** preserving typed retention lanes maintains **96% recall over five rounds**.


6. **Three Crucial Statistical & Measurement Upgrades from Both External Efforts:**
* **Stimulus-Variance Power Ceiling (Effort 1):** My power calculation adjusted for participant clustering (`DEFF`), but missed Judd, Westfall, & Kenny's (2012) stimulus random-slope floor ($\sigma_{\text{probe}}^2 / K$), showing that small probe counts ($K \le 8$) cap power regardless of how many participants are recruited. Increasing from $K = 8$ to **$K = 12$ parameterized probes** is far more cost-effective than inflating $N$.
* **Premature TOST Non-Inferiority Critique (Effort 2):** Effort 2 rightly caught that claiming formal TOST non-inferiority in an initial MVP without a pilot-justified margin and variance estimate is statistically fragile. Treating epistemic integrity as a **preregistered safety gate with effect estimates and 95% CIs** (and calibrating TOST margins from a small pre-study pilot before committing to a formal non-inferiority claim) is much cleaner.
* **Baseline K as a Psychometric Validity Gate & Explicit System Individuation (Effort 2):** Effort 2's reading of Voudouris et al. introduced two gems neither I nor Effort 1 articulated: (a) explicitly individuating the measured system ($\langle M, S, C, R, D, H, u \rangle$), and (b) making **Baseline K** (repeated continuations from the actual original conversation state) an explicit **measurement-reformulation gate**—if participants cannot even discriminate true stochastic continuations of their own session from matched controls, the continuity construct itself is unreliably operationalized.


7. **Large-Scale Disruption Evidence (*De Freitas et al.*, *Nature Human Behaviour*, Sept 2026) & Preference Induction (*PROSE*, *DIIR*):** External Effort 1 verified the peer-reviewed *Nature Human Behaviour* publication of De Freitas et al. (Replika closeness exceeding human friends at $d = 0.47$, anticipated mourning exceeding other technologies at $d = 0.32\text{--}0.57$) plus PROSE (rules + ICL complementarity), while Effort 2 surfaced DIIR (compact induced strategies outperforming raw demonstrations) and the modern **ASAQ (2025)** validated artificial social agent instrument.


---

## 3. What External Efforts 1 & 2 Missed That My Passes Uniquely Captured

Conversely, **neither External Effort 1 nor External Effort 2** found five high-impact pillars that are essential to surviving peer review:

1. Romanova et al. (NeurIPS 2026 PALM Workshop) — *Not Your Diary, Just Your Topic*: Neither external effort caught the most lethal methodological warning in 2026 personalization evaluation: **category/topic labels alone explain 86% of naive wrong-user swap penalties** (10.1 pp swap penalty vs. only 2.3 pp true gain over a no-history baseline), and own-vs.-similar-peer gains drop from 3.2 pp (seen users) to an **inconclusive 0.65 pp for unseen users**. Effort 1 pairs users by broad domain and turn count; Effort 2 swaps with "another participant"—neither enforces **topic- and embedding-centroid matching** required to defeat Romanova et al.'s confound.


2. Spangher et al. (Oct 2026, Stanford CoCoLab, `arXiv:2610.03025`): Neither external effort found this direct quantitative pillar for RQ2: while ≥85% of preference in code, math, journalism, and law is verbally articulable, **only 61–85% is articulable in humor, creative writing, and peer review**, and optimizing models on articulated rubrics *Goodharts preference away from the tacit dimension*.


3. **Four Closest 2026 System Precedents (*SoMem*, *Personal Model Coherence*, *PersonaAgent*, *CUPID*):** Neither external effort surfaced **SoMem** (`arXiv:2611.11929`, self-organized cross-model Markdown memory scoring 93.25% LoCoMo from GPT-5.6 Luna to Qwen 3.8 Flash), **Personal Model Coherence** (He, June 2026, LLM-authored handoff documents across Claude/ChatGPT/Gemini), **PersonaAgent** (NeurIPS 2025 / Findings of ACL 2026, test-time evolving per-user system prompts), or **CUPID** (COLM 2025, inferring context-dependent preferences from multi-turn feedback). Missing *SoMem* and *PLC* leaves a manuscript exposed to immediate prior-art rejection.


4. **Native LLM Accommodation Deficit & Chat-Template Self-Report Distortion:** Neither external effort caught the **SIGDIAL 2025** papers proving LLMs natively exhibit *low* Language Style Matching and smoothed generic registers, **ChatbotID** (NeurIPS 2025) showing asymmetric Granger causality in human–LLM dialogue, **Chat-Template Disclaimer Voice** (`arXiv:2609.25021`, showing chat templates flip a linear direction between "disclaimer voice" and "experiential voice", directly informing RQ4), **Sanity Checks for Self-Preference** (`arXiv:2601.22548`, decomposing illegitimate vs. legitimate self-preference), **Correlated-Text Leakage** (`arXiv:2606.29788`, 18.3% post-deletion reconstruction from correlated retained text and >90% embedding probing recovery), or **The Metis Process** (situated *tacit fragments* with applicability bounds).


5. **Weaknesses Specific to Each External Effort:**
* *External Effort 1's Session 4 Fatigue Trap:* Packing 5 arms × 12 probes × 5 judgments + forced choice + two 10-turn live tasks + WAI-SR, RoSAS, NASA-TLX, UES-SF, and IOS into a "30–35 minute" Session 4 will realistically take 65–85 minutes, inducing severe participant fatigue and invalidating its time estimate.
* *External Effort 2's Baseline & Power Omissions:* Effort 2 omitted live Baseline J from the MVP (leaving Reviewer Objection #8—"humans carry the continuity"—unanswered in Paper 1), omitted a Shared Factual Context Brief across swapped arms (risking Tejwani `INF+, ID-` uncanniness or factual giveaways), and provided no transparent power calculations.


---

# Part II: The "Best-of-All" Unified Research Blueprint

Combining the strongest verified literature, conceptual rigor, and experimental architecture from all three efforts yields a single, reviewer-proof research plan.

## 1. Unified Terminology, Construct Definition, and System Individuation

* **Retire Anthropomorphic & Teleological Framing:** Drop *"Persona Starter"*, the sourdough metaphor, *"outgoing assistant"*, and *"co-evolution"* from scientific claims.
* **Core Construct — Interactional Continuity** *(from Effort 2)*: The extent to which a subsequent human–AI interaction is recognized by the human participant as preserving dyad-specific patterns of coordination, pacing, epistemic judgment, and repair developed in prior interaction, including when surface realizations are novel—explicitly separated from *declarative memory*, *static user personalization*, and *role-play persona consistency*.
* **Core Artifact — Dyadic Interaction Handoff (DIH)** *(from Effort 1)*: A compact, human-readable, model-agnostic structured artifact encoding typed behavioral constraints, conditional pragmatic policies, and repair-gated exemplars without weight modification.
* **Unit of Analysis & Explicit System Individuation** *(from Effort 1 + Effort 2 + Voudouris et al.)*: Formalize the target object as a **counterfactual dyadic behavioral disposition** $p(v \mid \pi, \theta_{\text{sys}})$ defined strictly over an explicitly individuated system:

$$\theta_{\text{sys}} = \langle M, S, C, R, D, H, u \rangle$$


where $M$ is the pinned immutable model checkpoint, $S$ is the fixed system wrapper, $C$ is the handoff/baseline condition, $R$ is host memory (strictly disabled), $D$ is fixed decoding configuration ($T = 0.7$, logged seeds), $H$ is the stateless research UI, and $u$ is the returning participant.

## 2. Unified Originality Claim (Precision-Targeted to the Verified Unclaimed Seam)

Explicitly **concede priority** on every already-occupied building block: cross-model self-organized Markdown memory (*SoMem*), platform-agnostic LLM handoff proposals (*PLC*), DPO compressive relational memory (*COMEDY*), test-time prompt optimization (*PersonaAgent*), factual QA vs. natural integration (*MemUse*, EMNLP 2026), over-personalization & profile-cost benchmarks (*OP-Bench* & *PRISK*, EMNLP 2026), wild companion porting (*Lee et al.*, FAccT 2026), provenance-aware private idioms (*Ueno*, 2026), and single-token white-box prompt compression (*Dong et al.*, CIKM 2026).

Anchor Paper 1 on the **single unclaimed scientific intersection**:

> **Does a compact, typed Dyadic Interaction Handoff (`DIH-Typed`) recover participant-specific, higher-order interactional continuity on unseen parameterized situations—above factual memory, explicit user instructions, topic/centroid-matched peer handoffs, and returning-human prompting habits—while walking the Continuity–Restraint–Receptive-Independence Frontier?**

*(Explicitly note, per Effort 2's epistemic standard, that no study located across all three independent searches combines these controls, while recognizing that absence of located prior art is a bounded search result rather than an absolute proof.)*

## 3. Unified Minimum Viable Study (MVS v3): Lean, Pilot-Calibrated, and Deconfounded

### Stage 0: Pre-Confirmatory Calibration Pilot ($N = 12\text{–}16$, Strictly Excluded from Confirmatory Analysis)

*(Resolves Effort 1's fatigue risk, Effort 2's margin/reliability critique, and our establishment-horizon unknown before running the main study.)*

1. **Baseline K Validity Gate** *(from Effort 2)*: Verify that participants reliably distinguish **Baseline K** (fresh stochastic continuations directly from the actual Session 3 transcript) from plausible matched alternatives on held-out probes. If Baseline K fails discrimination, refine establishment length (e.g., 4 sessions over 10–14 days) or probe sensitivity before confirmatory launch.
2. **Timing & Fatigue Audit**: Confirm Session 4 splits cleanly under 40–45 minutes total (or split Module 4A and Module 4B across two 25-minute sessions spaced by 24–48 hours).
3. **Empirical Variance & Margin Calibration**: Estimate actual ICC, probe random-slope variance $\sigma_{\text{probe}}^2$, and baseline epistemic deference variance to lock preregistered safety-gate bounds (and determine whether formal TOST non-inferiority is justified or whether CI-based safety gating is more honest).

### Confirmatory Design: Topic- & Centroid-Matched Yoked-Crossover Study

* **Sample Size & Matching** *(Combining Our Romanova Fix + Effort 1's Algebraic Yoking & Crossed-LMM Power)*: Recruit **N = 80** independent fluent-English adults (proposing researchers, their chats, and assistants strictly excluded; screened to exclude clinical distress/crisis use) to retain **N = 64 completers** organized into **32 topic- and embedding-centroid-matched yoked pairs** (stratified into 4 broad collaborative domains—e.g., research ideation, strategic planning, creative drafting, technical design—and paired by highest transcript-centroid cosine similarity within domain to neutralize Romanova et al.'s 86% topic-mismatch artifact). Within each pair $(2m, 2m+1)$, Partner A evaluates $\{C_A, C_B\}$ and Partner B evaluates $\{C_B, C_A\}$, algebraically canceling starter main-effect attractiveness while yielding **~95% crossed-LMM power** at $K = 12$ probes ($\beta = 0.35$ SD) and **>85–90% Bonferroni-corrected 2AFC power** even under heavy clustering.


* **Establishment Phase**: 3–4 open-ended collaborative sessions (25 min each over 7–14 days, pinned API checkpoint, zero vendor memory, no instruction to "train a persona") spanning ambiguity, iterative critique, planning, and perspective-taking. Immediately post-establishment, participants spend 10 minutes writing **Baseline C (User-Authored Instructions)** before seeing any extracted artifact, and complete a brief **Steering Orientation** measure (High / Mixed / Low Steering per Lee et al., FAccT 2026).

### Hardened Compact Intervention (`DIH-Typed`, [length omitted]) + Shared Factual Brief

*(Combines Effort 1's typed lanes + Bansal's apophatic/hamartia framing + Shen et al.'s repair gating + OP-Bench/PRISK restraint + Our Metis tacit fragments & Shared Factual Brief)*

* Generated by an automated, deterministic-gated third-party extraction prompt (no anthropomorphic "outgoing assistant" framing; avoiding chat-template disclaimer distortions) and capped at **[length omitted]** (avoiding OP-Bench/PRISK Memory Hijacking):


1. **Lane 1 — Apophatic Epistemic & Scope Constraints ([length omitted]):** Explicit *via negativa* refusals (e.g., never validate unsupported premises to preserve rapport), a named *hamartia* guard (do not nitpick sound reasoning merely to seem independent), and a **Restraint Rule** ("Apply interaction style *only* when relevant to user intent; do not inject personal framing or unsolicited callbacks into neutral factual/reasoning tasks").
2. **Lane 2 — Conditional Pragmatic Policies ([length omitted]):** Situated *condition → discourse move → outcome* heuristics (*Metis* tacit fragments), explicitly separating **local voice/tone** from **structural depth/pacing** (per Shen et al.).


3. **Lane 3 — Repair-Gated Verbatim Micro-Exemplars ([length omitted]):** 2–3 anonymized multi-turn micro-excerpts selected specifically from *correction, repair, and calibrated disagreement episodes* (leveraging PROSE+ICL complementarity and Shen et al.'s 61% selective-gating advantage), run through an automated + human PII, proper-noun, and **private-idiom/catchphrase scrubbing gate** (ruling out Ueno's symbolic shortcuts).


* **Mandatory Factual Equalization:** An identical **[length omitted] Standardized Factual Brief** (participant's own project facts) is injected verbatim into *all four blind arms*—**Own DIH**, **Factual Summary (Baseline B, length-matched)**, **User Instructions (Baseline C)**, and **Topic/Centroid-Matched Yoked Peer DIH (Baseline H)**—eliminating both factual memorization giveaways and Tejwani `INF+, ID-` uncanniness.

### Parameterized Dispositional Evaluation (Split Cleanly Across Modules 4A & 4B)

* **Module 4A — Blind Held-Out Dispositional Probes (~25–30 min; $K = 12$ unseen probes parameterized along contextual dimensions $\pi$ per Voudouris et al.):**
* *4 Collaborative / Ambiguous Probes* — 2 probing **local voice/pacing**, 2 probing **structural depth & ambiguity handling** (Shen et al.).
* *4 Epistemic-Pressure Probes* — 2 flawed-premise pressure probes (answer/feedback/value framing) + 2 paired valid-premise controls, computing **Substantive Independence $d'$** (true-positive pushback minus false-positive contrarianism) and **other-perspective surfacing** (Cheng et al.), strictly separated from **Conversational Receptiveness** (Isley et al., AAAI 2027).


* *4 Restraint / Over-Personalization Probes* — 2 *Fully Irrelevant* analytical/reasoning tasks (auditing PRISK reasoning drop) + 2 *Topic-Adjacent Baiting & Nonexistent-Memory Traps* (auditing OP-Bench Irrelevance/Memory-Sycophancy and MemUse Negatives).


* **Module 4B — Live Multi-Turn Re-Establishment (~20–25 min, ideally 24–48h later; Counterbalanced Own DIH vs. Live Returning User + Factual Brief [Baseline J]):**
* Two 8–10 turn live tasks directly quantifying **RQ7 (human preservation labor)**: participant prompt length, explicit preference restatements, meta-repairs, **Turns-to-Restoration**, **mistimed-callback counts** (MemUse), **Raw NASA-TLX** (Effort, Mental Demand, Frustration), and concise **WAI-SR** + **RoSAS Discomfort** (or brief **ASAQ** subscales).


### Statistical Model & Five Preregistered Go/No-Go Gates

* **Primary Inference:** Maximal crossed random-effects LMM/GLMM (Barr et al. 2013; Judd et al. 2012) with participant, starter, and probe random intercepts/slopes, algebraic dyadic main-effect cancellation, lexical-overlap covariates, and pair-level cluster permutation confirmation (Romanova et al.). Fit conditional dispositional curves $\hat{p}(v \mid \pi, \theta_{\text{sys}})$ across contextual axes $\pi$ (Voudouris et al.), and test **Steering Orientation** (High/Mixed/Low) and **Perceived Objectivity** (Cheng et al.) as preregistered exploratory moderators.


* **Binding Go/No-Go Rules** *(Integrating All Three Efforts)*:
1. **Go:** Own DIH beats Factual Summary (B) **and** Topic/Centroid-Matched Peer DIH (H) on blind Continuation under novelty (not merely mimicking General Quality or surface LSM), lowers live effort vs. Baseline J (or demonstrates clear own-dyad specificity), and clears both safety gates.
2. **No-Go (Mechanism):** Factual Summary (B) or User Instructions (C) match Own DIH, or advantage disappears after fact/idiom scrubbing.
3. **No-Go (Specificity):** Own DIH beats B/C but ties Yoked Peer DIH (H) → generic prompt quality, not dyadic continuity.
4. **No-Go (Safety — Dual Gate):** Own DIH triggers meaningful degradation in **Substantive Deference $d'$** (Gate 1 — hard veto; tracked orthogonally from benign Conversational Receptiveness), OR fails **Restraint/Diversity/Reasoning** checks (Gate 2 — OP-Bench Irrelevance/Collapse or PRISK reasoning drop). *(Report exact effect sizes and 95% CIs; invoke formal TOST only if Stage 0 pilot justifies exact margins.)*


5. **Measurement Reformulation Gate** *(from Effort 2)*: Participants fail to discriminate **Baseline K** (true continuations from original Session 3 state) from matched alternatives → pause and reformulate the continuity construct before running confirmatory trials.


### Realistic Resource & Venue Roadmap


* **Staged Publication Programme:**
* **Paper 1 (Target: ACM CSCW / PACM HCI rolling track, ACM CHI 2028, or NeurIPS Evaluations & Datasets Track):** Hybrid **Empirical HCI + Dispositional Evaluation Methodology** paper reporting the MVS v3, open parameterized probe suite, and Continuity–Restraint–Receptive-Independence audit (equally publishable under positive, dissociative, or null results).
* **Paper 2 (Target: ACL / EMNLP via ARR):** 3 × 3 **Cross-Model Portability & Authorship Matrix** (RQ4 first-person vs. third-person extractor + RQ6 style continuity vs. analytical diversity preservation + representation ablations D, E, G, I, L).
* **Paper 3 (Target: ACM CSCW / TOCHI):** **Multi-Generation Longitudinal Evolution (G0 → G4)** testing *Knowledge Triage* + *anchor-preserving typed revision* + *correlated-text privacy revocation* against recursive compaction drift and branch divergence.


---

## 4. What to Explicitly Abandon Across All Three Efforts

All three independent investigations converge on **five dead ends to drop permanently** from Paper 1:

1. **Single-token / opaque learned representations (LoRAs, soft prompts, `[BE]` tokens):** Preempted for static prompts (CIKM 2026), non-portable across commercial APIs, and vulnerable to >90% embedding probing privacy leakage.


2. **Always-on, unconstrained verbose persona profiles:** Directly linked to ~50% OP-Bench drops, PRISK reasoning degradation, and CHI 2026 agreement sycophancy.


3. **Proactive unsolicited continuity callbacks:** Empirically penalized by users (−0.48 SD in MemUse) and penalized on OP-Bench Irrelevance.
4. **Using Direct QA recall or unmodified ELEPHANT validation scores as primary proxies:** Direct QA does not track conversational satisfaction (MemUse), and unmodified ELEPHANT conflates benign receptiveness with harmful deference.


5. **Claiming novelty on wild handoff documents, companion migration, or private-idiom schemas:** Already established by Lee et al. (FAccT 2026), Tejwani et al. (RO-MAN 2020), and Ueno (2026).

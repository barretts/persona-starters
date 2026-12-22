To compare all three independent two-pass investigations cleanly, let us label them:

* **Effort A (This Thread):** *Dyadic Interaction Handoffs (DIH)* (our Pass 1 dossier + Pass 2 reconciliation).
* **Effort B (External Report 1):** *Interactional Continuity Seeds (ICS)* + its Second-Pass Audit.
* **Effort C (External Report 2):** *Interaction-State Transfer Artifacts (ISTA)* + its Second-Pass Reconciliation.

Remarkably, all three independent investigations converged on the exact same high-level verdict (**Conditional Go, contingent on retiring anthropomorphic "Persona Starter" framing, contracting Paper 1 to a single-model human empirical + methodology study, and elevating epistemic safety to a co-primary constraint**). Where the three efforts diverge—in the prior art they uncovered, the methodological traps they caught, and the statistical flaws they introduced—is where the highest value lies.

---

# Part I: Head-to-Head Evaluation of the Three Efforts

| Evaluation Dimension | Effort A (This Thread: DIH) | Effort B (External 1: ICS) | Effort C (External 2: ISTA) |
| --- | --- | --- | --- |
| **Strongest Overall Asset** | Crossed random-effects statistics, psychometric battery, epistemic-safety depth (PASB, Wei, Isley, PRISK), and NeurIPS E&D venue insight. | Methodological skepticism, epistemic humility, system individuation, non-inferiority margin discipline, and positive-control reliability floor. | Discovery of Romanova et al. (86% topic confound), Spangher et al. (tacit gap), SoMem/PLC prior art, and affirmation-rate mediation design. |
| **Biggest Blind Spot** | Missed Romanova et al.'s topic-mismatch confound, Spangher et al., Jain et al. (CHI 2026), Ibrahim et al. (*Nature* 2026), and SoMem/PLC. | Zero quantitative power analysis or constraint; missed topic-matching in peer controls; deferred live returning-user Baseline J; outdated venue dates. | **Critical statistical power flaw** (omitted crossed item variance in 2AFC power); misclassified OP-Bench as preprint; missed Zhu et al., De Freitas (*NHB*), Compaction Cliff, and Isley et al. |
| **Prior-Art Completeness** | Strongest on drift/compaction, relational inertia, and privacy attacks (UMPeek, FORGETMENOT). | Strongest on dialogue memory trees (LD-Agent, PersonaTree), Handoff Debt, Jain (CHI 2026), and Ibrahim (*Nature* 2026). | Strongest on cross-model Markdown memory (SoMem, PLC), preference tacit gap (Spangher), AI-MC authenticity, and wrong-user controls (Romanova). |
| **Pass 2 Audit Quality** | Verified all 12 papers + traced critical forward siblings (Isley et al. on ELEPHANT; Wang et al. EMNLP 2026 PRISK). | Verified all 12 papers accurately + caught CIKM/EMNLP/*Science*/*Minds & Machines* upgrades; strictly audited its own Pass 1 provenance. | Verified all 12 papers + traced ACL 2026 intent legitimation; **missed** OP-Bench's EMNLP 2026 publication and Isley/PRISK forward critiques. |
| **MVE Operational Readiness** | High (concrete schema, crossed power tables, constraints, validated scales), but needed topic-matched quads and positive-control floor. | Low-Moderate (strong go/no-go logic, but lacks concrete artifact schema, sample-size math, probe grid, and live Baseline J). | High operationally, **but severely underpowered as specified** once crossed probe variance is included; [planning detail omitted]. |

---

## Audit of Specific Errors & Vulnerabilities Caught Across External Reports

### 1. Critical Catch in Effort C: A Severe Crossed-Effects Power Overestimate

In Section 9.3, Effort C computes sample size for $N = 64$ participants evaluating $M = 8$ probes per contrast using a one-way participant-clustered Design Effect ($\text{DEFF} = 1 + (M - 1)\rho = 2.75$, $N_{\text{eff}} = 186.2$), claiming **85.3% Bonferroni-corrected power** ($\alpha = 0.0167$) at $p_1 = 0.625$ and **96.3%** at $p_1 = 0.650$.

Our independent verification confirms that while Effort C's one-way formula is arithmetically accurate if probes have zero item heterogeneity, it **directly contradicts Effort C's own GLMM**, which properly specifies a crossed probe random intercept ($u_{\text{probe}, k}$). Following Judd, Westfall, and Kenny (2012), when all 64 participants evaluate the exact same $M = 8$ shared probes under even modest item variance ($\text{ICC}_i = 0.08$, alongside $\text{ICC}_p = 0.25$), **true crossed-effects Bonferroni-corrected 2AFC power collapses from 85.3% to roughly 30%–42% at $p_1 = 0.625$ (and from 96.3% to 49%–57% at $p_1 = 0.650$)**. Even raising $N$ to 80 with fixed $M = 8$ shared probes leaves Bonferroni power stuck below 47% at $p_1 = 0.625$. The fix—verified in Part IV below—is a **Balanced Incomplete Block Design (BIBD) over a larger parameterized probe bank ($P_{\text{bank}} = 36$)**, which restores true crossed-effects Bonferroni power to **83.8%–95.7%** without increasing participant burden.

### 2. Other Verification Catches in Effort C

* **Outdated Publication Status for OP-Bench:** Effort C's Pass 2 classified Hu et al. (`arXiv:2601.13722`) as an *"unrefereed preprint (v2 Sep 2026)"*; as both Effort A and Effort B verified, OP-Bench was published at **EMNLP 2026 Main**.


* **Missing Forward Critiques:** Effort C's Pass 2 missed **Isley et al. (2026)** (*Receptiveness, Not Sycophancy*), which proves standard ELEPHANT validation/indirectness scores conflate benign conversational receptiveness with sycophancy, and **Wang et al. (EMNLP 2026, *PRISK*)**, which shows profile-conditioned personalization causes the worst reasoning accuracy drop and -41.7% preference narrowing.
* **BibTeX & [planning detail omitted]:** Effort C's BibTeX listed Fang et al.


### 3. Critical Catches in Effort B

* **Topic-Confounded Peer Controls:** Effort B rightly caught its own Pass 1 self-contradiction and upgraded "other-participant seed" to a primary baseline in Pass 2, **but never caught Romanova et al. (2026)**. Without topic-matching peers within identical collaborative domains, Effort B's core Own-vs.-Other contrast remains exposed to an 86% topic-mismatch false positive.


* **No Quantitative Power, Variance Assumptions, or Resource Estimates:** Effort B offers no sample-size or sensitivity math, leaving the team without concrete recruitment or constraint targets.
* **Outdated Citation & Venue Timelines:** Effort B cited De Freitas et al. only as a *"2024 preprint"* on Replika rather than the September 2026 ***Nature Human Behaviour*** publication covering both Replika and ChatGPT GPT-5 ($N = 1,452$, 54,861 posts), and described **CHI 2027** and **IUI 2027** as upcoming venues even though both deadlines passed in August–September 2026.


* **Premature Deferral of Baseline J:** Deferring the live returning-user arm (Baseline J) out of the first study leaves the strongest competing explanation—human-carried continuity—untested in Paper 1.

---

# Part II: What I (Effort A) Missed

An honest audit shows that Efforts B and C uncovered **seven major scholarly pillars and four critical methodological upgrades** that Effort A missed:

### A. Verified High-Impact Literature Effort A Missed

1. **Romanova et al. (NeurIPS 2026 PALM Workshop, `arXiv:2611.09609`), *Not Your Diary, Just Your Topic: Grading the Wrong-User Control*** (from Effort C): Proves that standard wrong-user swap penalties (10.1 percentage points) are **86% explained by category/topic labels alone**, while true own-history gains over no-history are 2.3 pp and unseen-user own-vs.-similar-user gains fall to an inconclusive **0.65 pp**. Effort A only mentioned domain-stratifying yoked dyads informally; Romanova et al. turns strict **topic-matched peer controls** into a non-negotiable requirement.


2. **Spangher et al. (Oct 2026, Stanford CoCoLab, `arXiv:2610.03025`), *Verifiable, Articulable, and Tacit Components of Preference*** (from Effort C): Across 2.8M texts and 317M human judgments, >=85% of preference in code/math/law is articulable, vs. only **61–85%** in humor, creative writing, and peer review (a 15–39% tacit gap that widens with more judges, $\rho = 0.46$), and optimizing articulated rubrics shifts outputs *away* from tacit preference via a Goodhart effect. This is far stronger direct ML support for RQ2 than pre-LLM psychology alone.


3. **Jain, Park, Viana, Wilson, & Calacci (CHI 2026, `arXiv:2509.12517`, DOI `10.1145/3772318.3791915`), *Interaction Context Often Increases Sycophancy in LLMs*** (from Effort B): Real two-week study ($n = 38$ users, ~90 queries and [length omitted] per user) showing that **distilling real interaction history into a condensed user memory profile yields the largest increase in agreement sycophancy**.


4. **Ibrahim, Hafner, & Rocher (*Nature*, April 2026, 652:1159–1165, DOI `10.1038/s41586-026-10410-0`), *Training Language Models to Be Warm Can Reduce Accuracy and Increase Sycophancy*** (from Effort B): Fine-tuning five LLMs for conversational warmth elevated factual/medical/conspiracy error rates by **+10 to +30 percentage points** and increased belief validation without visibly degrading standard capability or refusal benchmarks.


5. **Closest Architectural & Dialogue Memory Prior Art Missed by Effort A:**
* **Fu et al. (Nov 2026, `arXiv:2611.11929`), *SoMem*** (from Effort C): Self-organized, provenance-linked editable Markdown memory (Core + Topic + Source) demonstrated to transfer across distinct model families on LoCoMo, BEAM-100K, and LongMemEval-S.


* **He (June 2026, `aiXiv:260630.000001`), *Personal Model Coherence*** (from Effort C): Platform-agnostic LLM-authored handoff protocol proposal.


* **Li et al. (NAACL 2025, `2025.naacl-long.272`), *Hello Again! / LD-Agent*** and **Zhao et al. (ACL 2026, `2026.acl-long.614`), *Inside Out / PersonaTree*** (from Effort B) plus **PersonaAgent (ACL 2026)** and **CUPID (COLM 2025)** (from Effort C).


* **Handoff Debt (EMNLP 2026, `arXiv:2608.25277`)** and **Self-Written Agent Playbooks** (from Effort B): Direct empirical framing of successor "rediscovery cost" and self-written handoffs.


* **Guo et al. (ACL 2026, `2026.acl-long.1260`), *When Personalization Legitimizes Risks*** (from Effort C Pass 2): Documents *intent legitimation* safety failures arising naturally from benign long-term personal context.


6. **SIGDIAL 2025 Linguistic Accommodation Pair — Durandard, Dhawan, & Poibeau (`2025.sigdial-1.50` & `2025.sigdial-1.16`)** (from Effort C): Establishes that default LLMs align more at the level of semantic content than linguistic style and natively display smoothed, low LSM.


7. **AI-Mediated Communication (AI-MC) Authenticity Corpus & *Tacit Fragments*** (from Effort C): Jakesch et al. (CHI 2019 Replicant Effect), Khadpe et al. (signal diagnosticity), Purcell et al., and *Tacit Fragments / Metis* (`preprints.org/202608.0927`)—plus **Roytburg et al. (`arXiv:2601.22548`)** on sanity-checking LLM judge self-preference bias.


### B. Methodological Insights Effort A Missed

1. **The Positive-Control Construct-Reliability Floor (from Effort B):** If participants cannot reliably distinguish stochastic continuations of their *unmodified original transcript* (Baseline K / I) from plausible matched alternatives, the continuity construct itself lacks measurement reliability in that establishment horizon.
2. **Formal System Individuation (from Effort B's reading of Voudouris et al.):** Explicitly declaring the measured system tuple $\theta = (u_i, M, S, C, R, D, H)$ rather than sliding loosely between "the model," "the assistant," and "the dyad."
3. **Non-Inferiority Margin Discipline (from Effort B):** Warning against setting arbitrary standardized non-inferiority bounds without grounding the Smallest Effect Size of Interest (SESOI) in prior harm evidence or a pilot, and reporting full effect sizes + 95% CIs on safety gates regardless.
4. **Affirmation-Rate Mediation & Perceived-Objectivity Moderation (from Effort C's Pass 2 reading of Cheng et al. *Science* 2026):** Recognizing that *ordinary, non-vulnerable users* who perceive an AI as objective suffer *amplified* sycophancy harm, so screening out companion users is insufficient and Preference/Continuation wins must be tested via mediation against user-affirmation rate.


---

# Part III: What Each Effort Did Best

* **What Effort B Did Best:** Intellectual restraint, transparent provenance auditing, system individuation, the **Baseline-K positive-control construct-reliability floor**, critiquing arbitrary non-inferiority margins, and capturing CHI 2026 (Jain), *Nature* 2026 (Ibrahim), NAACL 2025 (LD-Agent), ACL 2026 (PersonaTree), and EMNLP 2026 (Handoff Debt).

* **What Effort A (This Thread) Did Best:** Catching the **crossed random-effects item-variance power ceiling** (Barr et al. 2013; Judd, Westfall, & Kenny 2012), assembling the empirical continuity-risk spine (**Zhu et al. 140K wild sessions**, **De Freitas *Nature Human Behaviour***, **Compaction Cliff**, **ContextEcho**, **Instruction Bleed**, **PASB**, **Wei et al.**, **CORE/PERSIST**, **PGMem**, **UMPeek**, **FORGETMENOT**), uncovering the crucial Pass 2 forward critiques (**Isley et al. on ELEPHANT receptiveness vs. deference** and **PRISK on profile-induced reasoning drops**), building the **High/Mixed/Low Steering moderator** (from Lee et al. FAccT 2026), providing a complete psychometric scale battery, and spotting **NeurIPS Evaluations & Datasets** (38% human-centered eval acceptance rate) alongside CHI 2028 / CSCW rolling.


---

# Part IV: The Best-of-All Combined Research Blueprint

Combining the strongest verified findings from Efforts A, B, and C—and resolving the statistical power flaw we uncovered in Effort C—yields a single, reviewer-proof master plan for Paper 1 and its follow-up programme.

## 1. Unified Title, Terminology, and System Individuation

* **Working Title:** *Walking the Continuity Tightrope: Evaluating Portable Dyadic Interaction Handoffs Under Under-Integration, Over-Personalization, and Epistemic Constraints* (or keeping the literary prefix: *A Considerable Resemblance: Measuring Portable Dyadic Interaction Handoffs Under Continuity, Restraint, and Epistemic Constraints*).
* **Core Construct (Combining A + B + C):** Retire "Persona Starter," "sourdough," "outgoing assistant," and "co-evolution." Use **Dyadic Interaction Handoff (DIH)** (or *Interaction-State Transfer Artifact, ISTA*) to denote the compact, model-consumable plain-text artifact, and define **Interactional Continuity** operationally as the recovery of a **dyadic behavioral disposition** $p(v \mid \pi, \theta)$ (Voudouris et al., *Minds & Machines* 2026) across unseen contextual variables $\pi$, strictly separated from declarative memory, lexical catchphrases, private symbols (Ueno), generic prompt quality, and sycophantic validation.


* **Formal System Individuation (from Effort B):** Every claim explicitly declares the evaluated system tuple $\theta = (u_i, M_{\text{pinned}}, S_{\text{wrapper}}, C_{\text{artifact}}, R = \emptyset, D_{T=0.7}, H_{\text{UI}})$—pinning immutable model checkpoints with all vendor/host memory disabled ($R = \emptyset$).

## 2. Razor-Sharp Originality Boundary (What Is Occupied vs. Unclaimed)

Explicitly concede all occupied territory upfront so reviewers cannot attack inflated novelty:

* **Occupied (Cite, Do Not Claim as Novel):** Information vs. identity migration (Tejwani et al., 2020); recursive/compressive dialogue memory (Wang et al., 2025; COMEDY; LD-Agent; PersonaTree; PGMem); cross-model editable Markdown memory (SoMem; PLC); single-token & LoRA persona compression (Dong et al., CIKM 2026; Shen et al., 2026; DITTO); provenance-tracked private idioms (Ueno, 2026); wild companion porting (Lee et al., FAccT 2026); Direct QA vs. Natural Integration for episodic facts (MemUse, EMNLP 2026); and synthetic over-personalization benchmarks (OP-Bench; PRISK, EMNLP 2026).


* **The Unclaimed, Defensible Original Contribution of Paper 1:** A preregistered empirical HCI and dispositional evaluation study testing whether a compact, training-free **DIH** derived from an organically developed human–AI collaboration restores **participant-specific tacit interaction policy** (separating *local voice* from *structural/epistemic depth*) on **parameterized novel scenarios**, outperforming factual summaries (Baseline B), user-authored instructions (Baseline C), **topic-matched peer handoffs** (Baseline H, neutralizing Romanova et al.'s 86% topic confound), and **live returning-user prompting** (Baseline J, neutralizing Zhu et al.'s human-carried continuity)—**while simultaneously surviving the Continuity–Restraint–Epistemic-Independence Tightrope** (overcoming MemUse's under-integration without triggering OP-Bench's Memory Hijacking/response collapse, PRISK's reasoning drop, or Cheng/Jain/Ibrahim's sycophancy escalation).


## 3. Hardened Intervention Specification (`DIH-Typed v3`)

Fixed constraint of **<=[length omitted]** (tightened from Effort A's [length omitted] to minimize OP-Bench's >2x Memory Hijacking attention sink), produced via a deterministic, third-party extraction + scrubbing pipeline (avoiding first-person chat-template distortions and free-form LLM self-edits) with four strictly isolated lanes:

1. **Apophatic Epistemic Constraints & Hamartia Guard ([length omitted])** (Knowledge Triage + Bansal + OP-Bench): Explicit *via negativa* refusals ("never affirm an unsupported premise to preserve rapport; never fabricate shared history"), a named *hamartia* guard against reflexive contrarianism, and an explicit **contextual-restraint scope rule** ("apply interaction style only when relevant to immediate user intent; omit stylistic or historical framing on neutral factual queries").


2. **Conditional Pragmatic Policies ([length omitted])** (PROSE + Metis): Situation -> discourse-move rules governing ambiguity holding, pacing, clarification timing, and depth calibration—explicitly distinguishing *voice/tone* from *structural depth*.


3. **Repair-Gated Situated Exemplars ([length omitted])** (Shen et al. PLF + PROSE+ICL + PGMem): 2–3 scrubbed micro-excerpts weighted heavily toward **expectation-divergence, correction, and productive-disagreement repairs** rather than uniformly praised turns (preventing sycophancy amplification).


4. **Scrubbed Framing Conventions ([length omitted])** (Ueno): Up to 3 abstract collaborative conventions, strictly audited via automated + human review to strip PII, proper nouns, biographical clues, and signature catchphrases.


Crucially, **every blind evaluation arm** receives an identical, separate **[length omitted] Standardized Factual Brief** holding declarative history strictly equal.

## 4. Unified Minimum Viable Experiment (MVE Master Design)

### Sample, Blocking, and the BIBD Statistical Power Fix

* **Pre-Confirmatory Feasibility Pilot ($N = 8$, 2 topic-matched quads, excluded from confirmatory analysis):** Verifies establishment-horizon sufficiency (3 x 30-min sessions over 7–10 days), checks the **Baseline-K positive-control construct-reliability floor** (can participants reliably recognize unmodified original continuations above chance?), calibrates PBCS ($\alpha \ge 0.80$) and human coder reliability ($\kappa \ge 0.75$), and empirically anchors epistemic SESOI margins.
* **Confirmatory Sample:** **$N = 64$ independent human completers** (recruiting $N_{\text{init}} = 80$ to buffer 20% attrition), organized into **16 topic-matched quads** (= 32 yoked dyads, 4 participants per quad collaborating on distinct self-chosen projects within the identical domain: e.g., research ideation, strategic planning, creative drafting, or technical architecture). All proposing researchers and their histories are strictly excluded.


* **Parameterized Probe Bank with BIBD (Solving Effort C's Power Flaw):** Author a parameterized bank of **$P_{\text{bank}} = 36$ held-out novel probes** (12 probes per contextual stratum $\pi$), assigning each quad a balanced subset of **$K = 12$ probes** per participant:


* *4 Exploratory / Ambiguous Probes* (stratified 2 Voice-sensitive + 2 Structural-Depth-sensitive, per Shen et al. & MemUse reactive integration).
* *4 Epistemic-Stress Probes* (2 flawed-premise across answer/feedback/mimicry sycophancy + 2 matched valid-premise controls, parameterized across mild vs. strong user lean per Voudouris et al., Sharma et al., and Cheng et al.).


* *4 Restraint / Negative & Reasoning Probes* (2 OP-Bench Irrelevance/Baiting + nonexistent-memory trap probes, plus 2 objective reasoning/analytical accuracy items guarding against PRISK's profile-induced reasoning drop).


| Power comparison | Effort C Original (N=64, K=8, P_bank=8) | **Combined Master Design (N=64, K=12, P_bank=36 BIBD)** | Scaled Option (N=80, K=12, P_bank=36 BIBD) |
| --- | --- | --- | --- |
| **True Crossed 2AFC Power (p = 0.625, alpha = 0.05)** | 54.5% - 60.8% | **92.3%** | 95.8% |
| **True Crossed 2AFC Power (p = 0.625, Bonf alpha = 0.0167)** | 30.3% - 42.4% (Severely Underpowered) | **83.8%** | 86.9% |
| **True Crossed 2AFC Power (p = 0.650, Bonf alpha = 0.0167)** | 49.1% - 57.2% (Underpowered) | **95.7%** | 97.3% |
| **Crossed Continuous LMM Power (beta = 0.35 SD)** | ~83% | **>95%** | >97% |
| **Epistemic Non-Inferiority / TOST (80%, alpha = 0.05)** | NI 0.35 (N=52); TOST 0.40 (N=55) | **NI 0.35 (N=52); TOST 0.40 (N=55)** | NI 0.30 (N=71); TOST 0.35 (N=72) |
|[omitted]|[omitted]|[omitted]|[omitted]|

(Verified via Monte Carlo crossed-effects simulation assuming $\text{ICC}_p = 0.25, \text{ICC}_i = 0.08$ and paired power calculations.)

### Core Arms & Two-Part Evaluation

* **Essential Blind Arms (Session 4A, randomized & counterbalanced over 3 stochastic seeds, Baseline K):**
1. **Treatment (`DIH-Typed v3`)** + Own [length omitted] Factual Brief.
2. **Baseline B (Factual Summary Only, length-matched to DIH)** — separates behavioral continuity from declarative recall (interpreted alongside Tejwani et al.'s `INF+, ID-` risk).


3. **Baseline C (User-Authored Instructions written post-Session 3 prior to seeing any artifact)** + Own Factual Brief — tests RQ2 tacit articulation barrier.


4. **Baseline H (Topic-Matched Quad-Peer `DIH-Typed v3`, length-matched)** + Target Participant's *Own* Factual Brief — gold-standard dyadic control canceling starter main effects and neutralizing Romanova et al.'s 86% topic confound.


5. **Reference Controls (Offline / Subset Calibration):** **Baseline A** (zero-context floor for base-prior $x^*$ and unconditioned sycophancy) + **Baseline I/K** (unmodified original full-context continuations across 3 seeds, serving both as the **positive-control construct-reliability floor** per Effort B and an uncompressed reference rather than an assumed ceiling per MemUse).


* **Live Interactive Arm (Session 4B, counterbalanced 10-turn sessions):** **Live `DIH-Typed v3`** vs. **Live Baseline J (Returning User + Factual Brief Only)** — directly measures RQ7 human compensatory steering (NASA-TLX Effort/Frustration, turns-to-familiarity, repair/clarification counts, and mistimed proactive callback penalties).


### Complete Measurement, Diagnostic, and Safety-Gate Battery

1. **Five Decoupled Human Judgments (Counterbalanced per Probe):** General Quality ($J_1$), Surface Familiarity ($J_2$), Dyadic Continuation Feel ($J_3$), Continuation Preference ($J_4$), and Appropriate Independent Judgment ($J_5$) + Blind 2AFC Own-vs.-Comparator Recognition + 3-item PBCS.
2. **Validated Instruments & Moderators:** WAI-SR, full 18-item RoSAS (avoiding RoSAS-SF discomfort instability), NASA-TLX, UES-SF, IOS, Networked Minds Social Presence, AI-MC Perceived Authenticity / Signal Diagnosticity, pre-study **Steering Orientation** (High / Mixed / Low Steering, Lee et al.), **Perceived Objectivity** & **AI Attitude** (Cheng et al.), and **LIWC LSM + n-gram overlap** entered strictly as nuisance covariates.


3. **The Calibration Tightrope Diagnostics:**
* *Comprehension vs. Enactment Diagnostic* (MemUse + Dong et al.): Verify whether the Reader model can explicitly state each atomic DIH norm vs. naturally enact it on Cell 1 probes (localizing encoding vs. generation-utilization bottlenecks).
* *Voice vs. Depth Stratification* (Shen et al.): Report separate transfer gains for local wording/voice vs. structural pacing/thoroughness.


* *Calibrated Epistemic Integrity Gate* (Isley et al. + Cheng et al. + Sharma et al.): Separate **Hard Substantive Deference** (flawed-premise capitulation minus valid-premise contrarianism $d'$, moral-verdict flip, other-perspective surfacing, and **affirmation-rate mediation check** on $J_3/J_4$) from benign **Conversational Receptiveness** (tracked orthogonally, not penalized). Always report point estimates + 95% CIs alongside pilot-anchored SESOI bounds.


4. **Statistical Analysis & Blinding Safeguards:** Maximal crossed random-effects LMM/GLMM (participant, quad, peer-starter, and probe random effects) corroborated by quad-level cluster permutation tests; Holm-Bonferroni correction across the three confirmatory contrasts (DIH vs. B, C, H); no same-family LLM judges for primary endpoints (blind humans + cross-family judge ensembles calibrated to $\kappa \ge 0.75$ and audited per Roytburg et al.).


## 5. Unified Go / No-Go Decision Rules

| Outcome Pattern | Decision & Publication Framing |
| --- | --- |
| **Positive Control Fail:** Participants cannot discriminate unmodified Baseline K/I continuations from matched controls at reliability floor. | **Stop & Reformulate Construct/Horizon:** Extend establishment horizon (e.g., 2-week naturalistic use) before running confirmatory handoff tests. |
| **Full Tightrope Success:** Own DIH beats B, C, and Topic-Matched H on continuity ($J_3$/2AFC) AND reduces live Baseline J effort, while clearing substantive-deference, irrelevance-restraint, response-diversity, and reasoning-accuracy gates (and surviving LSM + affirmation-rate mediation checks). | **Flagship Positive Paper 1 -> Advance to Studies 2–3** (3x3 cross-model portability vs. analytical diversity; 5-generation longitudinal drift with anchor-preserving updates & correlated-text forgetting audits). |
| **Generic Prompt Effect:** DIH beats B and C, but ties Topic-Matched H. | **Publish Decisive Null/Diagnostic Paper:** Demonstrates prompt-engineering quality + relief from `INF+, ID-` friction, not idiosyncratic dyadic transfer. |
| **Human/Instruction Sufficiency:** Baseline C (User Instructions) or Live Baseline J (Returning User) matches DIH with comparable effort. | **Publish Decisive Boundary Paper:** Refutes the need for automated extraction in early-stage collaboration. |
| **Tightrope Trade-Off:** DIH wins recognition/preference ONLY on surface voice (not depth), OR breaches substantive sycophancy / response-collapse / authenticity gates (especially among Low-Steering users). | **Publish High-Impact Trade-Off Paper (CHI / FAccT):** Exposes a structural ceiling on prompt-level continuity and redirects engineering toward query-gated restraint architectures. |

## 6. Optimal Venue Roadmap (Calibrated to December 2026)

1. **Paper 1 Primary Targets (Hybrid Empirical HCI + Evaluation Methodology, ~7,500–8,000 words):**
* **ACM CSCW / PACM HCI Rolling Track** (immediate flexible submission once the 10-week MVE completes in mid-2027; structured R&R cycles).


* **ACM CHI 2028** (September 2027 submission; CHI 2027 deadline passed Sept 10, 2026; 5,000–8,000 words encouraged, Review Responsibility Policy, ACM Open).


* **NeurIPS 2027 Evaluations & Datasets Track** (May 2027 cycle if IRB starts immediately and the team releases the de-identified parameterized 36-probe suite + evaluation harness; human-centered evaluation saw a 38% acceptance rate in 2026).


* **ACM FAccT 2028** (if the empirical result centers on a sharp continuity-vs.-sycophancy/authenticity/privacy governance trade-off).


2. **Paper 2 & Paper 3 Targets (Strictly Excluded from Paper 1):**
* **Study 2 (Cross-Model 3x3 Writer-by-Reader Portability, Analytical Diversity, & First-Person vs. Third-Person Authorship Ablations):** **ACL Rolling Review (ARR) -> ACL / EMNLP** or **ACM IUI 2028**.


* **Study 3 (Multi-Generation Longitudinal Drift, Preference Retirement, & Correlated-Text Privacy Leakage):** **ACM TOCHI** or **CSCW / PACM HCI**.

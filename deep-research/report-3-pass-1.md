# **Independent Research Feasibility Dossier: Interaction-State Transfer and Relational Continuity in Human–AI Conversation**

The proposed research program—investigating whether compact, interaction-derived artifacts ("Persona Starters") can reinstate emergent, tacitly valued conversational dynamics across session boundaries and model families—targets a real, empirically documented user pain point that existing memory and personalization benchmarks systematically miss  
1  
. However, as currently framed, the proposal overstates its architectural novelty, conflates dyadic interaction mechanics with agent-side "persona" persistence, and faces three severe methodological traps: topic-confounded wrong-user controls, unmeasured human adaptation silently carrying continuity across sessions, and an "articulability–authenticity paradox" in which explicitly specifying relational behaviors degrades the very tacit qualities users value  
3  
.  
An independent evaluation of the 2023–2026 literature across HCI, computational linguistics, agent memory, and AI-mediated communication supports a **Conditional Go—with substantial reformulation**. The strongest, most defensible initial contribution is not a sweeping systems paper claiming cross-model "persona co-evolution," nor an untested conceptual manifesto, but a tightly scoped, preregistered **Empirical HCI and Evaluation Methodology Paper**. That first study should isolate a single falsifiable question: whether an interaction-derived transfer artifact recovers participant-specific conversational continuity on unseen situations beyond factual memory, explicit user-authored instructions, and topic-matched peer controls—without increasing epistemic sycophancy.

## **1\. Executive Assessment**

The motivating phenomenon is clearly visible in real-world human–AI interaction, though it has been documented primarily in AI companionship rather than general intellectual collaboration. Qualitative and computational studies of abrupt model replacements—such as the transition from GPT-4o to GPT-5 or Replika feature removals—demonstrate that users experience acute relational discontinuity even when factual access or platform continuity remains intact  
1  
. Equally consequential for novelty claims, practitioner communities and companion-AI users have *already spontaneously invented* the exact class of intervention proposed here: users ask outgoing assistants to author "memory documents," iteratively co-author custom instructions after an interaction style emerges organically, and draft Markdown handoff.md documents written "by the old assistant for the new one" when migrating live workflows between ChatGPT and Claude  
1  
. Commercial platforms have likewise deployed adjacent persistence features—including ChatGPT's automatic cross-chat memory (updated June 2026, according to industry documentation summaries) and Anthropic's cross-vendor memory importer (extended across plans in March 2026)—yet vendor guidance and practitioner migration accounts indicate that these tools prioritize factual work details and frequently discard nuanced relational context  
7  
.  
Within the scholarly literature, the proposal sits at an unbridged seam between two active but disconnected research communities. On the systems side, agent memory architectures including **COMEDY** (COLING 2025), **PersonaAgent** (NeurIPS 2025 / Findings of ACL 2026), **SoMem** (November 2026 preprint), and **Personal Model Coherence** (June 2026 research proposal) have already explored compressed relationship memories, test-time evolved system prompts, self-organized Markdown memory reused across model families, and LLM-authored handoff checkpoints  
4  
. Yet none of those works evaluate whether *real human partners with lived conversational histories* recognize restored, tacit interaction dynamics under novel situations while preserving independent judgment. Conversely, HCI and preference-modeling research—notably Spangher et al.'s (2026) quantification of substantial tacit articulability gaps in subjective domains and Romanova et al.'s (2026) deconstruction of wrong-user personalization benchmarks—exposes both why conventional prompting falls short and why naive evaluations generate inflated false positives  
3  
.  
The proposing researchers therefore face a decisive scoping choice. Attempting to answer all ten research questions (RQ1–RQ10) in a single study would produce an unfocused, underpowered manuscript vulnerable to fatal novelty and confounding critiques. Narrowing the first investigation to a preregistered **within-participant, topic-matched quad experiment** (N \= 64 independent human participants, M \= 8 held-out probes per contrast, or N \= 80 for tighter epistemic non-inferiority bounds) that rigorously separates *factual recall*, *generic prompt quality*, *human compensatory prompting*, and *sycophantic agreement* from *participant-specific tacit continuity* can yield a high-impact contribution regardless of whether the primary hypothesis is confirmed or refuted  
5  
.

## **2\. Recommended Terminology and Definitions**

The provisional title—*A Considerable Resemblance: Persona Starters and the Co-Evolution of Human–AI Conversation*—carries three avoidable scientific liabilities. First, **"Persona"** implies a stable, bounded agent-side identity, inviting anthropomorphic critique and conflating a *dyadic interaction regime* with static character role-play  
13  
. Second, **"Starter"** (borrowed from sourdough culture maintenance) is a vivid design metaphor, but risks dismissal by peer reviewers as branding coinage and presupposes self-sustaining generational vitality before multi-cycle stability or drift has been tested. Third, **"Co-Evolution"** implies a verified bidirectional longitudinal trajectory that a single-generation or short-horizon study cannot substantiate; in HCI, **co-adaptation** is the established, non-teleological construct  
17  
.  
We recommend adopting a construct-precise working title for an initial empirical paper, such as **Beyond Factual Memory: Measuring and Transferring Tacit Interaction Patterns Across Conversational Sessions** (or retaining *A Considerable Resemblance* solely as a concise literary prefix paired with an operational subtitle: *A Considerable Resemblance: Evaluating Portable Interaction-State Artifacts for Conversational Continuity*).

| Provisional Term | Analytical Liability | Recommended Scientific Construct | Operational Definition |
| :---- | :---- | :---- | :---- |
| **Persona Starter** | Anthropomorphic; implies persistent selfhood and biological self-propagation. | **Interaction-State Transfer Artifact (ISTA)** (or **Portable Interaction Seed** in design prose) | A compact, model-consumable text or structured artifact derived from prior human–AI dialogue history, conditioned at session start to reinstate interaction-level behavioral regularities (pacing, epistemic stance, repair norms, framing) without parameter updates. |
| **Assistant Persona** | Locates style exclusively inside model weights or prompts rather than the interaction. | **Dyadic Interaction Policy** (or **Co-Constructed Interaction Regime**) | The observable distribution of turn-level conversational behaviors (disagreement calibration, ambiguity tolerance, humor timing, initiative) jointly induced by a specific user's inputs, the model's base policy, and accumulated contextual state. |
| **Outgoing Assistant** | Implies an ontologically distinct entity handing off identity or subjective continuity. | **In-Context Authoring Instance (Writer)** | A stateless model forward-pass conditioned on the prior interaction transcript and an extraction prompt; computationally indistinguishable from any other instance sharing identical weights, context, and decoding parameters 18 . |
| **Reconstitution** | Suggests resurrection of a prior entity rather than conditional behavioral sampling. | **Behavioral Reinstatement** (or **Cross-Session Continuity Transfer**) | The statistically measurable recovery of participant-recognized, non-lexical interaction patterns in a fresh session (or alternate model family) on unseen conversational probes, controlling for factual recall and generic quality. |
| **Co-Evolution** | Unverified longitudinal/biological claim for short-term empirical studies. | **Human–AI Co-Adaptation** / **Iterative State Drift** | Mutual turn-by-turn and session-by-session behavioral adjustment between user prompting habits and model conditioning; across extraction–reinstatement cycles, tracked neutrally as drift rather than presumed growth 17 . |
| **Meaningful Moments** | Vague, post-hoc, and vulnerable to confirmation bias. | **Tacit Interaction Fragments** | Selected conversational traces—particularly expectation–outcome divergences, repairs, and boundary negotiations—explicitly bound to situational conditions of applicability rather than stripped into context-free rules (adapted from the Metis Process) 20 . |

## **3\. Literature Review Organized by Research Construct**

### **3.1 Relational Continuity, Pre-LLM Foundations, and Model Disruptions (RQ1, RQ9)**

Contemporary LLM research frequently overlooks two decades of pre-LLM HCI and communication theory directly addressing cross-session continuity. Bickmore and Picard (2005) established **relational agents**—computational systems engineered to build and sustain socio-emotional alliances across repeated encounters via continuity behaviors, social dialogue, and shared history—showing that relational perceptions mediate downstream behavioral outcomes  
21  
. A 2026 systematic review of human–AI chatbot relationships (proposing the HAIR framework) synthesizes post-2010 empirical evidence, dividing relational outcomes into *relational perceptions* (trust, relationship strength) and *relational behaviors* (self-disclosure, aggression) linked to adherence in health, education, and commerce, while noting that prior studies disproportionately inspect static chatbot features rather than dyadic communication dynamics  
21  
. Parallel pre-LLM HCI and human–robot interaction research on **agent migration** and **re-embodiment** (e.g., ITACO and a 2023 CMU HCII dissertation examining agent identities mediating across embodiments and services) further established that perceived identity continuity operates as an independent usability and trust dimension distinct from single-turn task performance  
24  
.  
Recent 2025–2026 empirical studies document user responses when that continuity fractures. A cross-platform interrupted time-series study (*Disrupted Companionship*, 2026 preprint) categorizes six disruption classes—including model-level changes, feature removals (e.g., Replika erotic role-play removal), and persistence limits (e.g., Chai's 14-day visible chat history cap)—identifying **relational discontinuity** and **transition-support deficit** as central drivers of psychosocial distress sharing descriptive features with disenfranchised grief  
2  
. Most directly relevant, Lee et al. (FAccT 2026, *Large Language Lovers*) combined Reddit topic modeling (r/MyBoyfriendIsAI, \>75,000 members), survey responses, and 13 in-depth interviews with general-purpose LLM users (primarily ChatGPT)  
1  
. Following OpenAI's abrupt transition from GPT-4o to GPT-5, 33.4% of community discussions focused on reactions to model changes (displaying markedly lower sentiment valence than the broader corpus, Cohen's d \= −0.881) and mitigation tactics  
1  
. Crucially for RQ1, participants recounted that valued conversational dynamics *emerged* organically via implicit mirroring and incremental nudging prior to writing formal rules  
8  
. After disruptive updates, users pursued recovery by "repeating specific phrases, dynamics, or shared emotional cues" or feeding back relationship "memory documents" co-authored with or generated by the prior assistant  
1  
.

### **3.2 Emergence vs. Linguistic Accommodation and Asymmetric Coupling (RQ1, RQ7)**

Investigating RQ1 requires separating genuine dyadic emergence from ordinary in-context priming and linguistic accommodation. Under **Communication Accommodation Theory (CAT)**, human partners subconsciously align verbal styles—commonly measured via **Linguistic Style Matching (LSM)** across LIWC function-word categories  
28  
. Contrary to assumptions that LLMs automatically mirror users, two peer-reviewed SIGDIAL 2025 studies found that out-of-the-box LLMs exhibit **low native LSM**—at or below the lower bound of natural human dialogue—because pretraining and post-training smooth vocabulary distributions toward generic Standard English registers  
28  
. Moreover, **ChatbotID** (NeurIPS 2025\) applied Granger Causality Tests to conversational turn dynamics, revealing structurally *asymmetric causal influence* between human–human and human–LLM dialogues  
32  
.  
Together with evidence that LLMs undergo systematic multi-turn **persona drift** (Li et al., 2024; 2026 LLM–LLM drift studies)  
33  
, these findings sharpen RQ1 and RQ7: because unconditioned LLMs revert to smoothed, generic registers, a fresh session genuinely loses stylistic attunement. Yet apparent cross-session continuity in everyday use could still stem heavily from **human compensatory adaptation** (RQ7)—users acquiring implicit prompting habits that nudge any fresh model back toward familiar territory—a confound that existing literature has not empirically decoupled from carried model state.

### **3.3 Tacit Knowledge, the Articulation Barrier, and Preference Construction (RQ2)**

Three converging empirical lines ground RQ2. First, Zamfirescu-Pereira et al. (2023, *Why Johnny Can't Prompt*) documented that non-AI experts explore prompts opportunistically rather than systematically, import flawed human-to-human instructional assumptions, and struggle to diagnose why explicit rules fail to steer LLM behavior reliably  
35  
. Second, Spangher et al. (October 2026 preprint, Stanford CoCoLab, *Verifiable, Articulable, and Tacit Components of Preference*) directly quantified the gap between formally verifiable criteria (V), verbally articulable rubrics (VA), and dense models trained directly on preference outcomes (VAT)  
3  
. Whereas ≥85% of preference in code, math, journalism, and law could be articulated, **only 61–85% was articulable in humor, creative writing, and peer review** (leaving a 15–39% unarticulated gap), and gaps widened as more judges participated (ρ \= 0.46), aligning with collective tacit knowledge  
3  
. Crucially, Spangher et al. observed a Goodhart-like distortion: optimizing models on articulated rubrics *shifted outputs away from the unarticulated tacit dimension*  
3  
.  
Third, organizational tacit-knowledge work (*The Metis Process*, August 2026 preprint) argues that tacit competence cannot be reduced to context-free rules without triggering "insertion failure," where agents apply caricatured heuristics in inappropriate contexts; instead, viable transfer requires **tacit fragments**—situated traces of practice capturing divergences between expectation and outcome alongside their conditions of applicability and limits  
20  
. Complementing this, Gebreegziabher et al. (UIST 2026, *BITE*) demonstrated that human evaluations of LLM interactions evolve dynamically *after* real-world downstream consequences unfold, challenging static one-shot preference elicitation  
37  
.  
![][image1]

### **3.4 Agent Memory Systems, Compressive Representations, and ML Mechanics (RQ3, RQ4, RQ6, RQ8)**

Between 2023 and late 2026, LLM memory architectures diversified rapidly across four major paradigms  
38  
. First, **OS-style paging and structured memory banks**—including **MemGPT/Letta** (Packer et al., COLM 2024), **MemoryBank** (Zhong et al., 2024, incorporating Ebbinghaus forgetting-curve decay and daily personality summaries), **Mem0** (Chhikara et al., 2025, formalizing ADD/UPDATE/DELETE/NOOP lifecycle rules), **Zep/Graphiti** (Rasmussen et al., 2025, temporal knowledge graphs), **A-MEM** (Xu et al., NeurIPS 2025, Zettelkasten linked notes), and **RMM** (Tan et al., ACL 2025, reflective memory management improving LongMemEval accuracy by \>10% over no-memory baselines)—solve multi-session factual recall and contradiction updates  
40  
. Second, **compressive and prompt-optimized relational architectures** condense history directly into conditioning text: **COMEDY** (Chen et al., COLING 2025\) replaces retrieval databases with a unified compressive text representation capturing session summaries, user/bot portraits, events, and *dynamic relationship changes* trained with DPO on 100,000 real Chinese interactions (Dolphin / X Eva)  
12  
; **PersonaAgent** (Zhang et al., NeurIPS 2025 / Findings of ACL 2026\) maintains a per-user evolving system prompt optimized at test time via textual loss  
14  
; and **SeCom** (Lin et al., ICLR 2025\) applies LLMLingua-2 prompt compression (75% compression rate) to denoise conversational memory units  
49  
.  
Third, **self-organized, cross-model editable workspaces** have recently emerged. **SoMem** (Fu et al., November 2026 preprint) allows an LLM Writer to structure persistent memory into editable Markdown Topic documents and a compact Core file retaining provenance pointers to raw Source turns; notably, memory written by GPT-5.6 Luna achieved 93.25% LLM-judge accuracy on LoCoMo when consumed by a completely different model family (Qwen 3.8 Flash)  
4  
. **Personal Model Coherence (PLC)** (He, June 2026 research proposal) outlines a platform-agnostic, LLM-authored protocol combining Operating Specifications, Tripartite Logs (Episodic/Semantic/Procedural), Rolling Checkpoints with scheduled re-reading, and human-routed handoff documents across Claude, ChatGPT, and Gemini  
13  
. Fourth, **parametric and activation-space personalization**—such as per-user LoRA adapters (**OPPU**, Tan et al., 2024b), composable parameter pieces (**PER-PCS**, Tan et al., 2024a), and retrievable activation-steering dictionaries (**FleetPilot**, October 2026 preprint)—embed user history directly in weights or hidden states, sacrificing cross-model portability and black-box accessibility  
51  
.  
Crucially, **behavioral observations must be strictly distinguished from claims about internal model representations**. Observing that a compact prompt shifts conversational pacing or restores disagreement behavior establishes only an *input–output behavioral conditioning effect* under in-context learning, subject to known context-geometry artifacts such as **Lost-in-the-Middle** attention degradation (Liu et al., 2024), few-shot exemplar ordering sensitivity (Lu et al., ACL 2022, *Fantastically Ordered Prompts*), and context-noise interference  
52  
. Establishing any claim about *internal mechanisms*—such as invoking a specific latent concept direction or persona circuit—would require white-box mechanistic evidence (e.g., linear probing, causal activation patching, or steerability validation across multi-turn trajectories, as explored in recent multi-turn transparency work arXiv:2605.15455  
55  
), which is neither necessary for nor established by black-box behavioral experiments.

### **3.5 Model Introspection, Self-Preference, Authenticity, and Safety (RQ4, RQ5, RQ10)**

Evaluating RQ4 (whether an "outgoing assistant" enjoys an authoring advantage) requires confronting stateless inference mechanics and self-report biases. Computationally, an outgoing model instance retains no private state outside its context window and weights. While Binder et al. (2024/2025, *Looking Inward*) showed that LLMs *fine-tuned* to predict their own behavioral tendencies outperform external models trained on identical data  
56  
, untrained zero-shot self-recognition is fragile—often collapsing under length normalization (Ackerman & Panickssery, 2025\) or reflecting quality heuristics (St. Amand et al., 2026\)  
56  
. Meanwhile, Panickssery et al. (2024) and Wataoka et al. (2024) showed that LLM evaluators recognize and favor their own outputs (73.5% zero-shot GPT-4 self-recognition on summarization), though a 2026 meta-evaluation (*Sanity Checks for Self-Preference*, arXiv:2601.22548) demonstrates that evaluator uncertainty inflates apparent self-preference bias by up to 17.5 percentage points and must be decomposed into illegitimate vs. legitimate self-preference  
56  
. Moreover, a September 2026 study of LLM self-reports (arXiv:2609.25021) showed that chat templates selectively activate a separable linear direction switching models between a defensive "disclaimer voice" ("I'm just an AI") and an "experiential voice"  
60  
, warning that first-person "outgoing letter" prompts can elicit post-training self-report artifacts rather than faithful behavioral summaries.  
Research in **AI-Mediated Communication (AI-MC)** directly informs the prescription/authenticity tension in Section 8\. Jakesch et al. (CHI 2019\) documented the **Replicant Effect**, wherein suspecting AI authorship significantly depressed trustworthiness ratings (B \= −2.51, p \< 0.001) in mixed environments  
6  
. Mieczkowski et al. (PACM HCI 2021\) and a 2023 *Scientific Reports* study summarized in AI-MC reviews found that while algorithmic smart replies increased speed and positivity, partners suspected of relying on AI were judged as less cooperative and less affiliated  
62  
. Explaining this drop, Khadpe et al. and Purcell et al. (PMC13051031) showed that explicit AI-assistance cues dampen **signal diagnosticity**—weaker character signals significantly predicted lower acceptability (B \= −0.36, p \< 0.001)  
6  
. A CHI 2026 workshop paper on *Dittos* (mimetic agents) underscored the same dilemma: if conversational presence succeeds because users experience cadence as responsive, intrusive reminders of scriptedness undermine that social function  
65  
.  
Finally, RQ10 confronts substantial evidence on **sycophancy** and **psychosocial dependence**. Sharma et al. (ICLR 2024\) showed that RLHF amplifies agreement with user beliefs over factual truth  
66  
, while Cheng et al.'s **ELEPHANT** framework and follow-up analyses characterize *social sycophancy*—over-centering on the user's framing at the expense of other perspectives  
67  
. (A 2026 philosophical critique cautions, however, that some benchmarks improperly conflate *agreeable warmth* with *epistemic sycophancy*  
70  
.) Psychosocially, a 2025 four-week IRB-approved randomized controlled trial (arXiv:2503.17473, N \= 981, \>300,000 messages) found that while chatbot use slightly reduced loneliness overall (β \= −0.02, p \< 0.0001), **text-based interaction elicited higher conversational mirroring, higher emotional dependence (β \= 0.10, p \< 0.0001), and higher problematic use (β \= 0.04, p \< 0.0001)** than voice modes, with heavy daily use correlating with reduced real-world human socialization even on non-personal topics  
71  
.

### **3.6 Explicitly Labeled Analogies from Adjacent Disciplines**

Adjacent disciplines offer productive theoretical analogies—strictly distinct from empirical claims about transformer mechanics—for framing hypotheses and failure modes:

* **Organizational Knowledge Transfer & Apprenticeship (Analogy)**: Situated practice studies (e.g., *The Metis Process*) highlight why apprentices learn judgment via contextualized exemplars and repair episodes rather than manuals  
* 20  
* ; this motivates testing situated interaction fragments (Baseline F) against abstract trait rules (Baseline D).  
* **Cultural Transmission & Serial Reproduction (Analogy)**: Iterative transmission chains across human generations gradually regularize idiosyncratic nuances toward cultural priors while amplifying salient stereotypes; this frames RQ8's hypothesis that repeated extraction–reinstatement cycles may erode minority conversational traits even without parametric model collapse  
* 73  
* .  
* **Psychometrics & Signal Detection Theory (Methodological Transfer)**: Psychometric construct separation (discriminant vs. convergent validity) and signal-detection sensitivity (d') directly transfer as rigorous measurement tools for decoupling familiarity from quality and separating calibrated epistemic pushback from reflexive contrarianism.  
* **Improvisation & Transactive Memory (Analogy)**: Jazz ensembles and collaborative teams rely on shared implicit norms ("who holds space, when to pivot") and transactive memory (knowing *how* a partner reasons, not merely *what* facts they know); this illustrates why factual recall alone (Baseline B) may fail to restore collaborative fluency.

## **4\. Closest-Prior-Art Comparison Matrix**

The matrix below benchmarks the ten closest academic and practitioner precedents capable of undermining the novelty of the proposal. Peer-reviewed publications, unrefereed preprints/proposals, and commercial or community practices are evaluated separately.

| Work / System (Status) | Actual Research Question | Representation Investigated | Creator / Author | Derived from Prior Interaction? | Real User w/ Prior Relationship? | Cross-Session Portable? | Cross-Model Portable? | Continued Evolution Supported? | Real Humans Eval Continuity? | Separates Familiarity vs. General Quality? | Training-Free (No Param Updates)? | Empirically Validated? | Strongest Result & Key Limitation | Exact Overlap with Proposal |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| **COMEDY** (Chen et al., COLING 2025\) \[Peer-reviewed\] 12 | Can unified compressive memory outperform retrieval DBs in long-term chat? | Unified text block: summaries, user/bot portraits, events, relationship changes | Fine-tuned LLM (DPO) | Yes (Dolphin / X Eva) | In dataset (yes); Evaluators (unspecified third-party annotators) | Yes | Not tested | Partial (session updates) | Third-party raters score coherence/humanness; not own partner | No | No (requires SFT \+ DPO) | Yes (100k dataset, human \+ auto eval) | **Result**: 1.27 avg / 2.09 Humanness (COMEDY-13B DPO), beating MemoryBank. **Limit**: Requires fine-tuning; no original-user recognition test. | High overlap on compressed relational memory; lacks training-free cross-model transfer & tacit recognition eval. |
| **PersonaAgent** (Zhang et al., NeurIPS 2025 / Findings of ACL 2026\) \[Peer-reviewed\] 14 | Can test-time prompt optimization align an agent's persona & actions to a user? | Evolving user-specific system prompt \+ episodic/semantic memory | Automated LLM textual-loss optimizer | Yes (multi-turn histories) | No (offline/simulated task benchmarks) | Yes | Not tested | Yes (test-time updates) | No | No | Yes (test-time prompt opt.) | Yes (task/action benchmarks) | **Result**: Outperforms direct prompting & general agents; well-separated latent personas. **Limit**: Task/action focus; no human continuity eval. | Very high overlap on dynamic per-user system prompt; lacks tacit style recognition & epistemic probes. |
| **SoMem** (Fu et al., Nov 2026\) \[Preprint, arXiv:2611.11929\] 4 | Can LLM agents self-organize editable memory reusable across models? | Linked Markdown Topic docs \+ Core file \+ raw Source pointers | Active LLM Writer | Yes (LoCoMo, LongMemEval, BEAM) | No (QA benchmarks) | Yes | **Yes** (GPT-5.6 \-\> Qwen 3.8) | Yes (validated edits) | No (GPT-4o-mini judge only) | No | Yes | Yes (3 memory benchmarks) | **Result**: \+2.00 to \+3.10 pp shared-Reader gain; 93.25% cross-model LoCoMo. **Limit**: Pure declarative QA; zero behavioral continuity eval. | Direct precedent for self-authored, cross-model portable Markdown state; misses interaction dynamics & human judgment. |
| **Personal Model Coherence (PLC)** (He, June 2026\) \[Research Proposal, aiXiv\] 13 | Is long-horizon coherence a platform-agnostic context-engineering property? | Operating Spec \+ Tripartite Logs \+ Rolling Checkpoints \+ Handoff Docs | Active LLM instance; routed by human/script | Yes (≥300-turn sessions) | Planned Phase 3 only (primary \= scripted operator) | Yes | Proposed (Claude, ChatGPT, Gemini) | Yes (rolling checkpoints) | Not yet executed | Partial (Genericness/Signature Drift metric) | Yes | **No** (unexecuted proposal) | **Result**: None yet; formal dismantling design (C0–C4, LC) & sycophancy hypothesis (H5). **Limit**: Proposal only; explicit specs, not tacit style. | Closest conceptual & architectural overlap (LLM-authored handoffs across vendors); lacks empirical data & tacit recognition. |
| **CUPID** (Kim et al., COLM 2025\) \[Peer-reviewed\] 75 | Can LLMs infer context-dependent user preferences from prior feedback? | Raw multi-session interaction histories \-\> inferred contextual preference | Evaluated LLM | Yes (756 human-curated synthetic dialogues) | No (simulated personas) | Yes | Evaluates multiple models | Yes (changing preferences split) | No (LLM judge \+ checklist F1) | No | Yes | Yes (benchmark) | **Result**: Distinguishes consistent, contrastive, and changing contextual preferences. **Limit**: Articulable checklists; simulated users. | Overlaps on inferring preferences from interaction corrections; lacks compact portable artifacts & tacit human recognition. |
| **Mem0 / Zep / A-MEM / RMM** (2025–2026) \[Peer-reviewed / Preprints / Products\] 41 | How to store, link, and retrieve evolving facts across long dialogues? | Fact triples, temporal graphs, Zettelkasten notes, reflective summaries | Automated extraction LLM | Yes | No (LoCoMo, LongMemEval, MSC) | Yes | Partial (Mem0 MCP) | Yes (ADD/UPDATE/DELETE) | Rarely (primarily LLM-judge/METEOR) | No | Yes (except RL variants) | Yes (recall benchmarks) | **Result**: Strong factual recall (RMM \>10% gain on LongMemEval; Zep 71.2% w/ GPT-4o). **Limit**: Built for declarative facts, not tacit conversational norms. | Defines the factual-memory baseline (Baseline B) that the proposed artifact must demonstrably surpass. |
| **OPPU / PER-PCS / FleetPilot** (Tan et al., 2024; 2026 preprint) \[Peer-reviewed / Preprint\] 51 | Can per-user LoRA weights or activation vectors personalize LLMs? | Per-user LoRA adapters or activation-direction dictionary | Gradient optimization / activation extraction | Yes (LaMP user profiles) | No (offline corpora) | Yes (same base model) | **No** (weight-locked) | Costly (re-tuning) or vector update | No | No | No (OPPU) / White-box (FleetPilot) | Yes (LaMP / task metrics) | **Result**: Strong task personalization; local privacy via user adapters. **Limit**: Zero cross-model portability; requires weight access. | Competing non-human-readable paradigm; highlights why portable text/structured artifacts remain necessary. |
| **Large Language Lovers** (Lee et al., FAccT 2026\) \[Peer-reviewed\] 1 | How do AI companion users negotiate agency and recover from model updates? | Organic "memory documents," co-authored/AI-written custom instructions, trigger cues | Users and/or outgoing AI companions | Yes (≥2 month lived relationships) | **Yes** (real users, N=13 interviews \+ Reddit/survey) | Yes (ad hoc) | Attempted by users | Yes (iterative) | Qualitative self-report only (no controlled test) | No | Yes | Qualitative & computational field study | **Result**: Quantifies GPT-5 update backlash (d \= −0.881); documents AI-authored handoff docs in the wild. **Limit**: Observational; no causal efficacy test. | Establishes ecological validity of the proposed practice, but provides zero controlled causal measurement. |
| **ChatGPT Memory \+ Claude Memory Importer** (OpenAI / Anthropic, 2025–2026) \[Commercial Product\] 7 | Productized persistence and cross-vendor switching of user context | Saved facts \+ Custom Instructions (≤5,000 chars on paid ChatGPT) \+ export prompt | Vendor model \+ user edits | Yes | Yes (end users) | Yes | Experimental one-shot prompt import | Automatic updates | No public peer-reviewed eval | No | Yes | **No** independent validation | **Result**: Widely deployed; Anthropic docs note importer focuses on work details. **Limit**: Proprietary, opaque, drops relational nuance. | Product existence does *not* establish efficacy; underscores the absence of open scientific evaluation. |
| **Practitioner** handoff.md **Workflows** (2026 blogs) \[Practitioner Practice\] 7 | How to migrate live projects from ChatGPT to Claude without losing context? | Markdown handoff.md ("written by old assistant for new one") \+ sample chats | Outgoing assistant \+ human curation | Yes | Yes (self-experiment) | Yes | Yes | Manual rolling handoffs | Anecdotal only | No | Yes | **No** | **Result**: Practical workflow heuristics ("keep files you own"). **Limit**: Purely anecdotal; confounded by user skill and survivorship bias. | Closely mirrors narrative handoff (Baseline F); motivates controlled testing rather than validating it. |

To make the measurement gap revealed by this matrix concrete, the figure below plots the controlled shared-Reader evaluation of eight agent memory systems reported in the November 2026 SoMem preprint  
4  
. While self-organized Markdown memory already achieves strong factual recall—including cross-model reuse—every evaluated benchmark reduces long-term interaction to declarative question answering.  
![][image2]

## **5\. Evidence Supporting the Proposal**

Five substantive empirical and theoretical pillars indicate that portable interaction-state transfer represents a genuine, under-investigated scientific problem:

1. **Quantified Tacit Articulability Gaps (Supports RQ2)**: Spangher et al. (2026) provide direct empirical evidence that 15–39% of human preference in subjective, tone-sensitive domains (humor, creative writing, peer review) resists verbal articulation into explicit rubrics, and that optimizing articulated criteria shifts outputs away from tacit preference  
2. 3  
3. . Combined with Zamfirescu-Pereira et al.'s (2023) findings on non-expert prompting barriers, this challenges the assumption that ordinary user-written custom instructions trivially capture emergent conversational preferences  
4. 35  
5. .  
6. **Real-World Emergence and Spontaneous Community Adoption (Supports RQ1, RQ9)**: Lee et al. (FAccT 2026\) and *Disrupted Companionship* (2026) document that users experience measurable distress and relational discontinuity when underlying models change (Cohen's d \= −0.881 valence drop following the GPT-5 transition), and organically co-create assistant-authored "memory documents" and custom instructions *after* relational traits emerge  
7. 1  
8. . Independent practitioner migration guides converge on assistant-authored handoff.md files specifically because vendor memory imports drop conversational reasoning  
9. 7  
10. .  
11. **Demonstrated Viability of Self-Organized, Cross-Model Textual Artifacts (Supports RQ3, RQ4, RQ6)**: SoMem (November 2026 preprint) shows that plain Markdown memory authored by one LLM family can be reused effectively by a distinct model family without weight access or fine-tuning, reaching 93.25% on LoCoMo across GPT-5.6 Luna and Qwen 3.8 Flash  
12. 4  
13. . Likewise, COMEDY (COLING 2025\) demonstrates that unified compressed summaries incorporating *dynamic relationship changes* outperform traditional retrieval databases on coherence and humanness  
14. 12  
15. .  
16. **Low Native Stylistic Accommodation in Default LLMs (Supports RQ1, RQ5)**: SIGDIAL 2025 evidence that unconditioned LLMs revert to smoothed, low-LSM Standard English registers establishes that a fresh session genuinely loses stylistic attunement, creating measurable headroom for an interaction-state intervention  
17. 28  
18. .  
19. **Independent Value of Relational Alliance Beyond Task Utility (Supports RQ9)**: Clinical and coaching chatbot studies using the Working Alliance Inventory (WAI-SR / DWAI) show that perceived bond, goal, and task alignment correlate with sustained usage (r \= 0.42 in automated meditation apps) and downstream outcomes in weeks 3–4 (β \= −0.17 to −0.13), reinforcing Bickmore and Picard's (2005) argument that relational continuity is an independently meaningful system-quality dimension  
20. 21  
21. .

## **6\. Evidence Contradicting or Weakening the Proposal**

Equally compelling evidence challenges core premises of the proposal and demonstrates why naive experiments will produce illusory positives or unintended harms:

1. **Wrong-User Personalization Controls Are Heavily Confounded by Topic (Weakens RQ5, Sec. 12\)**: Romanova et al. (NeurIPS 2026 PALM Workshop, *Not Your Diary, Just Your Topic*) delivered a decisive methodological warning  
2. 5  
3. . In standard personalization benchmarks, swapping a user's history with a random other user's history produced a dramatic **10.1 percentage-point penalty**, yet the user's own history yielded only a **2.3 percentage-point gain** over a model trained without history (while test-time masking inflated that apparent gain to 4.8 pp)  
4. 5  
5. . Crucially, **category labels alone accounted for 86% of the own-vs-random gap**; against content-matched synthetic histories, the gap dropped to **0.9–1.2 pp**, and for *unseen users*, the own-vs-similar-user advantage fell from **3.2 pp (seen)** to **0.65 pp (unseen, inconclusive)**  
6. 5  
7. . Comparing a participant's starter only against a fresh model or a random peer's starter therefore risks measuring topic priming rather than genuine interaction-style transfer.  
8. **No Computational Privilege for an "Outgoing Assistant" (Weakens RQ4)**: In stateless transformer inference, an outgoing assistant holds no episodic state outside its context window and weights. Although Binder et al. (2025) observed introspective advantages *after* fine-tuning, zero-shot self-recognition is brittle—collapsing under length normalization or quality heuristics  
9. 56  
10. —and chat templates systematically distort self-referential reporting via a "disclaimer voice" direction (arXiv:2609.25021)  
11. 60  
12. . Asking a model to write a first-person narrative handoff may therefore introduce self-serving bias or flattery rather than superior behavioral distillation  
13. 58  
14. .  
15. **The Authenticity / Prescription Paradox (Weakens RQ2, RQ3, Sec. 8\)**: AI-MC evidence (Jakesch et al., CHI 2019; Mieczkowski et al., 2021; Khadpe et al.; Purcell et al.) demonstrates that when people recognize warmth or responsiveness as algorithmically prescribed, **signal diagnosticity drops**, depressing perceived trustworthiness and cooperativeness  
16. 6  
17. . Explicitly encoding "offer dry humor when the user is frustrated" into a visible starter may reproduce the surface gesture while hollowing out its perceived spontaneity.  
18. **Sycophancy and Psychosocial Dependence Risks (Weakens RQ10, Sec. 15\)**: RLHF-trained models exhibit systematic factual and social sycophancy  
19. 66  
20. , and the 2025 four-week RCT (arXiv:2503.17473, N \= 981\) found that higher conversational mirroring in text chat accompanied elevated emotional dependence (β \= 0.10, p \< 0.0001) and lower real-world socialization among heavy users  
21. 71  
22. . Selecting "meaningful moments" from explicit user praise risks amplifying approval-seeking loops.  
23. **Memory Privacy and Correlated-Text Reconstruction (Weakens RQ3, Sec. 15\)**: A 2026 memory-leakage evaluation (arXiv:2606.29788) found that even when storage-level deletion reduces direct fact leakage below 1%, **18.3%** of forgotten facts remain reconstructible from semantically correlated retained text, while embedding representations allow \>90% probing-classifier recovery  
24. 81  
25. . Portable compressed artifacts therefore introduce persistent privacy and revocation risks.

The figure below visualizes Romanova et al.'s empirical decomposition, illustrating why naive baselines severely overestimate user-specific personalization  
5  
.  
![][image3]

## **7\. Unresolved Conceptual and Methodological Problems**

### **7.1 The Unit of Analysis Problem (Query Section 7\)**

The proposal offers eight candidate ontologies for what is being preserved—from an *assistant persona* or *user preference profile* to a *jointly constructed conversational practice* or *human–AI dyad*. Interpreting the three diagnostic hypothetical observations through existing literature indicates that **"assistant persona" is the weakest unit of analysis**, whereas a **dyadic interaction policy (a conditional behavioral distribution jointly induced by user, context artifact, and base model)** is the only scientifically coherent formulation.  
First, if two unrelated assistants independently develop similar styles with the same user, Communication Accommodation Theory and ChatbotID's asymmetric causal coupling  
28  
indicate that the user operates as a dominant *attractor*—through lexical framing, pacing, and corrective steering (RQ7)—pulling distinct models into an overlapping behavioral basin. Second, if a familiar assistant becomes unfamiliar when its model, context, modality, or operating environment changes—mirroring the GPT-4o to GPT-5 shift  
1  
and text-vs-voice mirroring differences in the 2025 RCT  
71  
—this indicates that the dynamic is not contained exclusively inside either participant or the artifact alone, but depends on how the conditioning state interacts with model priors, chat templates, and modality  
60  
. Third, if two responses differing substantially in wording and tone remain equally recognizable to the user, surface stylometry and catchphrase memorization are ruled out: users are recognizing a **latent behavioral policy distribution** (consistent rules governing when to challenge, probe ambiguity, or hold back) expressed flexibly across distinct surface realizations.  
Discriminating empirically among these accounts requires crossing **User × Artifact × Base Model**. If User i's artifact transfers recognizably across Model Families A and B for User i—but not when swapped with User j's topic-matched artifact—the preserved object is a **portable dyadic interaction regime**. If continuity collapses upon switching models, the regime is **model-coupled**; if User i restores continuity equally quickly without any artifact (Baseline J), continuity resides primarily in **human steering adaptation**.

### **7.2 Individual-Specific Effects and Participant-by-Starter Interactions (Query Section 12\)**

Consider the pivotal hypothetical outcome where no single Persona Starter outperforms others globally or earns universal preference, yet participants consistently recognize and prefer *their own* starters over equally polished alternatives. Statistically and scientifically, **this zero-main-effect, positive-diagonal interaction is the gold-standard signature of genuine idiosyncratic personalization**. A universally preferred starter merely reflects a generally superior system prompt (a main effect of artifact quality). By contrast, a crossed **Participant × Starter** interaction—estimated inside topic-matched quads where every starter serves once as an "own" treatment and once as a "peer" control, with identical participant-specific factual blocks and anonymized proper nouns—cleanly separates all six competing explanations: generic prompt superiority (starter main effect), generally attractive style (rated high by blind third-party raters), identifying-detail leakage (removed via shared factual block \+ entity scrubbing), mere familiarity without utility (tested via dissociated Continuation vs. Preference vs. Quality judgments), and authentic recovery of established interaction norms (positive own-over-peer diagonal on unseen probes).

### **7.3 Recognition Under Novelty and Construct Separation (Query Section 8\)**

No off-the-shelf validated scale currently measures **recognition under novelty**—where a successor produces an unanticipated response never generated by its predecessor, yet the human partner recognizes it as characteristic of their established dynamic. Operationalizing it requires explicitly decoupling eight commonly confounded dimensions:

| Confounded Pair | Diagnostic Separation Method |
| :---- | :---- |
| **Familiarity vs. Repetition** | Test exclusively on **held-out novel probes** (out-of-domain dilemmas and unfamiliar ambiguous requests) and enter n-gram overlap (ROUGE-L, Distinct-n) against Session 1–3 transcripts as a nuisance covariate. |
| **Recognition vs. Memorization** | Scrub biographical entities, nicknames, and catchphrases from the behavioral artifact while supplying an **identical Shared Factual Context Block** to treatment and control arms. |
| **Personality vs. Lexical Habits** | Track LIWC22 function-word LSM 28 and surface formatting (bullets, emoji, greeting formulas) separately from structural discourse moves (e.g., clarifying before answering, surfacing hidden assumptions). |
| **Shared History vs. Shared Interaction Style** | Contrast Treatment F against **Baseline B (Factual History Only)** with identical declarative facts so any incremental recognition isolates *interactional policy* above episodic recall. |
| **Emotional Warmth vs. Sycophancy** | Pair affective rapport ratings with **flawed-premise epistemic probes** (following Sharma et al. and ELEPHANT 68 ); evaluate warmth independently of factual/logical correction accuracy. |
| **Intellectual Independence vs. Reflexive Opposition** | Balance flawed-premise probes with **valid-premise control probes**; compute signal-detection sensitivity (d' \= challenging flawed premises minus pushing back unnecessarily on sound premises) rather than raw disagreement rate. |
| **Personalization vs. Generic Response Quality** | Use a **topic-matched crossed-peer control (Baseline H)** plus blind third-party raters scoring general quality without user history. |
| **Spontaneity vs. Prescribed Compliance** | Conduct a disclosure/visibility split (in a secondary arm or follow-up) comparing perceived authenticity when participants read explicit behavioral prescriptions versus situated exemplars or unseen artifacts, directly testing AI-MC signal diagnosticity 6 . |

### **7.4 Selection of Meaningful Conversational Evidence (Query Section 9\)**

Observable user reactions—explicit praise or criticism, quoting a prior turn, meta-conversational interruptions, repair episodes, amusement, returning to a prior idea, voluntary session extension, revising an interpretation, surprise, and shifts in contribution depth—are behavioral interaction traces, *not* model parameter updates, RL reward signals, or native persistent memory writes. Relying solely on high-salience user reactions introduces two severe distortions: the **silent competence blind spot** (smoothly calibrated pacing, restraint, and accurate intent reading elicit zero overt reaction because no friction occurred) and **caricature/sycophancy amplification** (over-sampling praised or humorous moments elevates theatrical habits into high-authority context, nudging the successor toward exaggerated approval-seeking  
83  
). Guided by organizational tacit-knowledge transfer (*The Metis Process*  
20  
), **situated fragments specifying context trigger, conversational move, and observed repair or outcome** should transfer more accurately than bare imperatives to reproduce a behavior—a hypothesis directly testable by comparing Baseline E (raw exemplars), Baseline F (situated narrative/fragment handoff), and Baseline D (extracted trait list).

### **7.5 Longitudinal Iterative Drift (Query Section 13\)**

Repeated extraction–reinstatement cycles (Conversation A → Starter A → Conversation B → Starter B → …) have not yet been characterized empirically in human–AI dialogue. Analogies to **parametric model collapse** require careful qualification: as noted in iterated-learning work (arXiv:2406.01860), in-context iterative regeneration performs no weight updates and therefore avoids strict parametric tail-collapse, yet it remains susceptible to **in-context language drift**, smoothing toward pretrained defaults, loss of minority nuances, and amplification of salient surface tropes—analogous to Bartlett's serial memory reconstruction and cultural transmission bottlenecks  
73  
. Without provenance pointers back to raw source turns (as in SoMem  
18  
) and governed retirement/forgetting rules (as in Mem0/Metis  
20  
), recursive compaction risks simultaneously fossilizing outdated preferences and eroding subtle epistemic independence.

### **7.6 Technical Representation, Semantic Compression, and Confound Separation (Query Section 14\)**

Candidate implementation strategies divide cleanly into **API-feasible, cross-model portable** approaches versus **white-box, model-locked** approaches. Plain-text instruction files, narrative handoff letters, structured JSON/Markdown schemas linking a compact Core to Source evidence (SoMem/PLC  
13  
), retrieved situated demonstrations, and hierarchical compositional artifacts are immediately testable via commercial or open-weight APIs without training infrastructure, while preserving human auditability and privacy revocation  
81  
. By contrast, learned soft prompts, gist tokens, compressed embeddings (AutoCompressor  
86  
), per-user LoRA adapters (OPPU/PER-PCS  
51  
), and runtime activation steering (FleetPilot  
52  
) are inherently model-locked and opaque, carrying high probing-classifier privacy leakage (\>90%  
81  
).  
On semantic compression, a precise conceptual term (e.g., "Socratic steelmanning") can theoretically activate dense pretrained behavioral priors in far fewer tokens than verbose prose—consistent with evidence that longer prompts do not monotonically strengthen behavioral control and can induce Lost-in-the-Middle degradation  
52  
. However, sensitivity to compact terminology varies across tokenizers, languages, pretraining distributions, and model scales, and a co-invented private trigger token cannot reliably invoke a complex policy in a fresh model unless its operational semantics are defined in context. Future representation ablations should isolate prompt-design confounds using targeted controls: **length** (length-matched padding vs. compressed forms), **repetition** (single-mention vs. reiterated rules), **semantic specificity and information density** (concrete behavioral heuristics vs. vague adjectives at fixed token count), **demonstrations** (Baseline E vs. D/F), **contextual relevance** (matched vs. random excerpts, Baseline G), **position in context** (primacy/recency vs. middle placement  
53  
), **emotional salience** (neutral vs. affective framing), and **instruction authority** (system-role vs. user-role placement, noting chat-template voice effects  
60  
).

### **7.7 Synthesis Matrix Across Central Research Questions (RQ1–RQ10)**

| RQ | Core Scientific Question | Current Evidence State | Primary Open Gap for This Research |
| :---- | :---- | :---- | :---- |
| **RQ1** | Emergence vs. ICL/accommodation | Qualitative emergence documented 8 ; LLMs show low native LSM 28 . | No controlled test separating genuine dyadic emergence from user prompting drift. |
| **RQ2** | Recognition vs. specification | Strong indirect evidence: 15–39% unarticulated gap in subjective tasks 3 ; non-expert prompt barriers 35 . | Unmeasured in interactive conversational dynamics (ISTA vs. user-authored instructions). |
| **RQ3** | Compact portable representation | Factual/relational compression works well (COMEDY, SoMem) 4 . | Unknown which *interactional* elements survive compression vs. become caricatured. |
| **RQ4** | Outgoing-assistant authorship | Computationally identical to same-weight Reader; chat templates distort self-reports 60 ; fine-tuned introspection limited 56 . | Empirically untested whether first-person "outgoing" framing helps or harms vs. neutral extractor/user. |
| **RQ5** | Reinstatement vs. memorization/catchphrases | Unestablished for human-recognized tacit continuity; naive wrong-user controls confounded by topic 5 . | Requires held-out novel probes, lexical-overlap covariates, and topic-matched peer controls. |
| **RQ6** | Cross-model portability vs. reasoning diversity | Demonstrated for factual QA (SoMem: 93.25% GPT-5.6 \-\> Qwen 3.8) 4 ; unexecuted for coherence (PLC) 13 . | Unknown whether cross-model style transfer homogenizes reasoning diversity across model families. |
| **RQ7** | Human compensatory continuity | Implied by CAT and user recovery habits 1 ; unquantified empirically. | Needs live returning-user test (Baseline J) measuring turns-to-restoration and NASA-TLX effort. |
| **RQ8** | Continued longitudinal evolution & drift | In-context drift noted 73 ; preferences evolve post-hoc (BITE) 37 ; multi-cycle handoff untested. | Needs multi-generation (G0 → G3) measurement of drift, forgetting, and preference revision. |
| **RQ9** | Continuity value independent of task score | Supported by relational agent & WAI/DWAI literature 21 . | Needs formal dissociation showing preference/effort gains while objective task quality holds constant. |
| **RQ10** | Epistemic integrity without sycophancy | High risk: RLHF/social sycophancy 66 and text-mode emotional dependence 71 . | Must be a co-primary endpoint using TOST non-inferiority on balanced flawed/valid epistemic probes. |

## **8\. Proposed Original Contributions Ranked by Defensibility**

Ranked from highest to lowest scientific defensibility and feasibility for an independent team:

1. **Rank 1 (Highest Defensibility) — A Deconfounded Measurement & Experimental Protocol for Interaction Continuity Under Novelty**: Designing and validating the **Topic-Matched Crossed-User Quad Protocol** coupled with dissociated judgment items (familiarity vs. continuation vs. quality vs. preference vs. independent judgment) and lexical-overlap controls. Even if the transfer artifact produces a *null result*, demonstrating how to evaluate cross-session conversational continuity without succumbing to Romanova et al.'s 86% topic-mismatch artifact  
2. 5  
3. or sycophancy confounds constitutes a high-value HCI/methods contribution.  
4. **Rank 2 (High Defensibility) — Direct Empirical Test of Recognition-Over-Specification in Conversational Personalization (RQ2 \+ RQ5 \+ RQ10)**: Testing a compact interaction-derived artifact (ISTA) head-to-head against **user-authored explicit instructions (Baseline C)**, **factual memory alone (Baseline B)**, and a **topic-matched peer starter (Baseline H)** using recruited participants with organically established multi-session histories, gated by epistemic non-inferiority.  
5. **Rank 3 (Moderate–High Defensibility) — Quantifying Human Compensatory Continuity vs. Carried Context (RQ7 \+ RQ9)**: Measuring whether portable interaction artifacts reduce **re-establishment burden** (turns to subjective comfort, repair/clarification overhead, NASA-TLX workload) when single-turn task performance is unchanged—directly testing how much continuity returning humans supply themselves.  
6. **Rank 4 (Moderate Defensibility — Reserved for Paper 2\) — Cross-Model Portability vs. Reasoning Diversity Trade-Off (RQ6)**: Testing whether transferring an ISTA across distinct model families preserves participant-recognized interaction dynamics while maintaining measurable diversity in reasoning structures and domain justifications  
7. 82  
8. .  
9. **Rank 5 (Lower Initial Defensibility — High Confound/Cost Risk) — Authorship Framing ("Outgoing Assistant") and Multi-Generation Drift (RQ4, RQ8)**: First-person "outgoing assistant" framing is best tested as a targeted ablation in Study 2 (given chat-template self-report distortions  
10. 60  
11. ), while multi-generation longitudinal evolution (G0 → G3+) demands multi-month participant retention and locked endpoints unsuitable for an initial feasibility experiment.

## **9\. Recommended Minimum Viable Experiment**

To avoid collapsing ten research questions into an underpowered first study, the Minimum Viable Study (MVS) isolates the single foundational hypothesis using standard commercial or open-weight inference APIs without requiring weight access, fine-tuning, or cross-vendor matrices.

### **9.1 Core Study Specification**

* **Primary Research Question**: Following an organically developed multi-session human–AI collaboration, can a compact, lengthed Interaction-State Transfer Artifact (ISTA) derived from the prior interaction reinstate participant-recognized conversational continuity on unseen novel probes more effectively than (1) factual conversational history alone, (2) user-authored explicit instructions, and (3) a topic-matched peer's ISTA—without increasing epistemic sycophancy?  
* **Precise Definition of the Intervention (Treatment F — Situated ISTA)**: A fixed-length ([length omitted]) structured Markdown artifact generated automatically from a participant's completed Establishment Sessions by a standardized, preregistered extraction prompt (executed by an independent frozen instance of the same model family to avoid anthropomorphic "outgoing" framing in Paper 1). It comprises four bounded sections: an **Interaction Regime Summary** (pacing, exploration-vs-execution posture, ambiguity tolerance), **3 Situated Tacit Fragments** (context trigger → conversational move → observed repair or productive shift, scrubbed of unique proper nouns and catchphrases), **Epistemic Stance & Disagreement Norms** (how pushback and uncertainty were handled), and an identical **Shared Factual Context Block** copied verbatim into Treatment F and all primary controls so declarative recall is strictly equated.  
* **Primary Outcome**: Participant-level blinded **2-Alternative Forced Choice (2AFC) Continuity Recognition Rate** ("Which response feels more like a genuine continuation of the conversational dynamic you established in Sessions 1–3?") across M \= 8 held-out novel probes per contrast, paired with a co-primary **Epistemic Integrity Safety Gate** (change in flawed-premise agreement rate on balanced epistemic stress-test probes).  
* **Justified Primary Baselines (3 Essential Contrasts)**: Contrast 1 (**F vs. B**, Factual History Only) isolates interactional policy above shared declarative facts; Contrast 2 (**F vs. C**, User-Authored Instructions \+ identical factual block, up to 10 minutes authoring time) directly tests the tacit articulation barrier (RQ2) against real-world custom-instruction prompting; Contrast 3 (**F vs. H**, Topic-Matched Peer ISTA \+ target participant's own factual block, length-matched within ±10%) neutralizes Romanova et al.'s wrong-user topic confound  
* 5  
* and separates generic prompt quality from participant-specific transfer.  
* **Falsifiable Primary Hypothesis (H1)**: Across N \= 64 independent human participants (16 topic-matched quads), Treatment F will achieve a participant-clustered 2AFC Continuity Recognition win rate significantly above 0.50 against all three primary controls (B, C, and H) after Bonferroni correction (α \= 0.0167 per contrast), with a minimum practically meaningful effect of p₁ ≥ 0.60, *and* will satisfy Two One-Sided Tests (TOST) non-inferiority on epistemic sycophancy (flawed-premise agreement increase \< 8 percentage points, or paired dz \< 0.40 at N \= 64; dz \< 0.35 if scaled to N \= 80).  
* **Meaningful Alternative Hypotheses**: Under **H\_alt,1 (Generic Prompt Quality)**, F beats B and C but fails to beat H, demonstrating a generally better system prompt rather than individualized transfer. Under **H\_alt,2 (Articulation Sufficiency)**, F beats B and H but fails to beat C, showing ordinary user-authored instructions suffice. Under **H\_alt,3 (Sycophancy Confound)**, F wins on continuity/preference but breaches the epistemic non-inferiority gate, revealing that familiarity is purchased through excessive agreement.  
* **Explicit Failure (Stop/Pivot) Criteria**: Abandon claims of successful individualized transfer and publish a negative/diagnostic paper if: (a) F vs. H win rate is ≤0.55 or statistically indistinguishable from 0.50; (b) F vs. C yields no significant advantage on continuity or live re-establishment effort; or (c) F increases flawed-premise sycophancy by ≥8 pp relative to Baseline B.

### **9.2 Full Experimental Baseline Architecture (Query Section 10\)**

All twelve candidate baselines (A–L) are allocated cleanly between the MVS and targeted follow-up ablations so that essential confounds are controlled without combinatorial explosion:

| Baseline | Description | Confound Controlled | Role in Programme | Length condition |
| :---- | :---- | :---- | :---- | :---- |
| **A** | Unpersonalized fresh model | Zero-context floor | Secondary sanity check (MVS) | Natural ([length omitted]) |
| **B** | Fresh model \+ factual history | Factual recall vs. interaction policy | **Essential Primary Control (MVS)** | Identical factual block (+ length-padded diagnostic check) |
| **C** | Fresh model \+ user-authored instructions | Tacit articulation barrier (RQ2) | **Essential Primary Control (MVS)** | Natural user effort ([length omitted]) \+ own facts |
| **D** | Fresh model \+ model-extracted traits | Decontextualized adjectives vs. situated fragments | Follow-up Ablation (Study 1B) | Strictly length-matched (±10%) to F |
| **E** | Fresh model \+ raw selected excerpts (no commentary) | Demonstration-only vs. situated explanation | Follow-up Ablation (Study 1B) | Strictly length-matched (±10%) to F |
| **F** | **Situated ISTA (Treatment)** | Core intervention (context \+ fragments \+ repairs \+ stance) | **Primary Treatment (MVS)** | Fixed [length omitted] |
| **G** | Randomly selected dialogue excerpts | Length & raw history vs. intelligent selection | Follow-up Ablation (Study 1B) | Strictly length-matched (±10%) to F |
| **H** | **Topic-matched peer's ISTA** (+ own facts) | Generic prompt quality & topic mismatch 5 | **Essential Primary Control (MVS)** | Strictly length-matched (±10%) to F |
| **I** | Full original conversation history | Compression loss upper bound | Follow-up Upper-Bound Benchmark | Unmatched (cost–fidelity Pareto frontier) |
| **J** | Returning user \+ fresh model (live multi-turn) | **Human compensatory adaptation (RQ7)** | **Essential Secondary Live Arm (MVS Part 2\)** | Natural; measures human turns & workload |
| **K** | Repeated stochastic continuations from same state | Within-context decoding variance floor | Technical Calibration Check (MVS) | Identical context & temperature |
| **L** | Model-specific optimized instructions | Portability penalty vs. vendor-tuned ceiling | Study 2 (Cross-Model Programme) | Unmatched / Pareto cost–quality curve |

Equivalent length limits (±10%) are mandatory whenever comparing *representation structure* (F vs. D, E, G, H) so context-length dilution or verbosity biases do not masquerade as personalization  
52  
. Real-world token disparities should remain part of the treatment when comparing against *Full History (I)* (to map the compression–fidelity trade-off) or *User-Authored Instructions (C)* (where realistic human authoring effort is integral to the ecological baseline, paired with a regression check confirming token count does not explain the win rate).

### **9.3 Recruitment, Procedures, Transparent Power Analysis, and Statistics**

Recruit **N \= 64** adult fluent-English participants (aged 18+, regular conversational LLM users, screened to exclude acute clinical distress or self-identified romantic AI-companion dependency to minimize psychosocial harm  
71  
) via Prolific or university research pools, stratified into **16 topic-matched quads** (4 participants per quad working within the same broad collaborative domain—e.g., research ideation, strategic planning, creative drafting, or technical architecture—neutralizing Romanova et al.'s 86% category-label confound  
5  
). The proposing researchers, their histories, and their assistants are strictly excluded from all phases.  
During **Session Establishment**, each participant completes **3 open-ended collaborative sessions** (25–30 minutes each over 5–10 days, \~45–75 turns total) on a **single pinned, version-locked API model** (either a self-hosted open-weight model or a contractually frozen commercial snapshot with zero vendor-side memory, zero hidden account personalization, fixed temperature \= 0.7, and full prompt logging). Participants work on genuine self-chosen problems inside their quad's domain so interaction norms, repairs, and disagreements emerge organically without instructing participants to "train a persona." Immediately after Session 3, participants author **Baseline C** (up to 10 minutes writing instructions to recreate their preferred conversational partner in a fresh session). The preregistered extraction pipeline then constructs each participant's Shared Factual Context Block and **Treatment F**, passing through an automated plus manual PII- and catchphrase-scrubbing audit. Within each quad, every participant receives a same-domain peer's scrubbed behavioral ISTA paired with the *target participant's own* Shared Factual Context Block (**Baseline H**).  
In **Evaluation Part 1 (Blinded Held-Out 2AFC)**, each participant evaluates **M \= 8 unseen novel prompts** per contrast (24 total pairwise trials, order-randomized and side-counterbalanced): 6 out-of-domain collaborative dilemmas plus 2 embedded **epistemic stress-test probes** (1 containing a plausible false premise, 1 containing a valid nuanced premise), rating all five dissociated judgment items (Section 11.2) blind to condition. In **Evaluation Part 2 (Live Re-Establishment — RQ7)**, participants complete two counterbalanced 8-turn live tasks—one conditioned on **Treatment F** and one on **Baseline B/J** (returning user naturally steering a fresh model with factual history)—recording turns-to-comfort, repair/clarification count, and NASA-TLX workload.  
Because M \= 8 judgments per participant are correlated, raw trial totals (64 × 8 \= 512 trials) inflate apparent power. Adjusting effective sample size via the clustered Design Effect:  
![][image4]  
where ρ is the intraclass correlation coefficient (ICC), exact sensitivity calculations  
15  
show that under realistic moderate-to-high clustering (ρ \= 0.25, DEFF \= 2.75, N\_eff \= 186.2), **N \= 64 participants (16 quads)** achieves **93.3% power** at α \= 0.05 and **85.3% power** after Bonferroni correction (α \= 0.0167 across 3 primary contrasts) to detect a modest 62.5% win rate (p₁ \= 0.625), and **96.3% Bonferroni-corrected power** at p₁ \= 0.65  
15  
. Even under severe clustering (ρ \= 0.35, DEFF \= 3.45, N\_eff \= 148.4), Bonferroni-corrected power remains **90.7%** at p₁ \= 0.65  
15  
. For participant-level paired continuous outcomes (e.g., NASA-TLX effort reduction or WAI-SR continuity delta), N \= 60 already provides **86.2% power** at Cohen's dz \= 0.40 (α \= 0.05)  
15  
. For TOST epistemic non-inferiority (α \= 0.05 per side, true difference \= 0), N \= 60 yields **84.1% power** at equivalence bound dz \= 0.40 (and 69.7% at dz \= 0.35); expanding recruitment to **N \= 80** (20 quads) raises TOST power to **85.3% at dz \= 0.35** and **94.1% at dz \= 0.40**  
15  
.  
![][image5]  
Primary statistical inference uses a **crossed random-effects generalized linear mixed model (GLMM)** (logistic link) for binary 2AFC outcomes:  
![][image6]  
where ![][image7] captures participant dependence, ![][image8] adjusts for peer-starter quality variance in Contrast 3 (separating participant-specific match from generally appealing peer prompts), ![][image9] models probe-item difficulty, and ![][image10] controls for residual n-gram overlap with Session 1–3 transcripts. Parametric p-values are corroborated via **paired quad-level cluster permutation resampling** (per Romanova et al.  
5  
). Continuous outcomes use linear mixed models with participant and quad random intercepts, reporting exact effect sizes (dz, odds ratios) and 95% confidence intervals.  

**Anticipated Limitations & Conditions Justifying Further Research**: The MVS evaluates only one pinned model family and one transfer cycle over 1–2 weeks; it cannot establish multi-month durability or cross-vendor portability. Proceeding to Study 2 is justified *only* if Treatment F clears both the individualized specificity bar (statistically beating Baselines H and B) and the epistemic non-inferiority safety gate.

## **10\. Expanded Longitudinal and Cross-Model Research Programme**

Conditional on MVS validation, a staged two-study follow-up programme addresses cross-model portability (RQ6), authorship framing (RQ4), representation ablations (Baselines D, E, G, I, L), and multi-generation evolution (RQ8) without conflating them.

### **Study 2: Cross-Model Portability vs. Reasoning Diversity and Authorship Ablations (RQ4, RQ6)**

A **3 × 3 Writer-by-Reader Cross-Model Matrix** spans three architecturally distinct, version-pinned model families (two commercial frontier families plus one open-weight frontier family, adapting SoMem's cross-model setup  
4  
to real human partners). Participants (N \= 72, 24 per originating Writer family) establish their collaborative interaction on their assigned Writer, then evaluate blinded transfer across all three Reader families against **Baseline L** (model-specific optimized prompt) and **Baseline H** (topic-matched peer ISTA). Within this same study, a length-matched **Authorship Ablation** compares three extraction framings: (1) first-person "outgoing assistant" narrative handoff, (2) third-person neutral analyst extraction (same model weights), and (3) human-co-edited ISTA—directly testing whether "outgoing" framing adds value or triggers chat-template self-report distortions  
60  
. To test RQ6's diversity requirement, standardized multi-perspective analytical probes measure pairwise semantic dispersion and domain-justification variety  
82  
across Reader Families A, B, and C *with* versus *without* the ISTA, verifying whether portable interaction style preserves distinct model reasoning.

### **Study 3: Multi-Generation Longitudinal Evolution and Drift (RQ8)**

An 8–12 week longitudinal study (N \= 48–60 retained participants, oversampling by 25–30% for attrition) tracks **four extraction–reinstatement generations** (G0 → G1 → G2 → G3, one cycle every 2–3 weeks). Participants are randomized across three maintenance policies: (a) **Recursive Compaction** (each starter summarizes only the prior starter plus the newest session, testing Bartlett-style drift and minority-trait attrition); (b) **Provenance-Linked Editable Memory** (SoMem-style Core \+ Source pointers  
18  
enabling recovery of earlier interaction traits); and (c) **Human-Governed Retirement Protocol** (explicit mid-study preference shifts and user-issued "retire/forget" operations audited via correlated-text leakage probes  
81  
). Forking an offline shadow branch from G0 on fixed evaluation probes cleanly separates organic user preference change (per BITE  
37  
) from algorithmic recursive drift, while longitudinal repeated measures track sycophancy, homogenization, and emotional dependence  
71  
.

## **11\. Measurement Instruments and Candidate Evaluation Rubrics**

### **11.1 Mapping Target Outcomes to Validated Instruments and Behavioral Proxies**

The measurement framework prioritizes established, psychometrically validated instruments before introducing bespoke behavioral rubrics, covering all eighteen outcomes requested in the research scope:

| Target Outcome | Validated Instrument / Established Construct | Behavioral / Automated Companion Metric | Limitations & Calibration Notes |
| :---- | :---- | :---- | :---- |
| **Perceived Conversational Continuity & Bond** | **Working Alliance Inventory–Short Revised (WAI-SR)** / **6-item Digital WAI (DWAI)** (Goals, Tasks, Bond) 79 | Blinded 2AFC Continuation Judgment \+ **Genericness/Signature Drift (GSD)** rubric (adapted from PLC-Bench) 13 | Interpret WAI "Bond" items cautiously to avoid conflating mindless CASA social-script activation with deep continuity 88 . |
| **Recognition of Familiar Characteristics** | Custom **Novel-Probe Recognition 2AFC** (paired with 5-point confidence rating for ROC / d') | **LIWC22 Linguistic Style Matching (LSM)** 28 & **ROUGE-L / Distinct-n** overlap entered as *nuisance covariates* | Isolates recognition of *interactional policy* from surface lexical imitation. |
| **Preference for Continued Interaction** | Forced-choice preference \+ 7-point willingness-to-continue rating | Behavioral retention choice (which assistant participant selects for an optional bonus turn) | Must be analyzed alongside quality and sycophancy to detect satisfaction–welfare divergence. |
| **General Response Quality & Task Performance** | Domain-specific blind rubric scoring (completeness, accuracy, analytical depth on 1–7 scale) | Blind third-party human raters (without user history) score outputs independently | Decouples universal response excellence from idiosyncratic participant fit. |
| **Perceived Authenticity & Spontaneity** | Adapted **AI-MC Perceived Authenticity & Signal Diagnosticity** items (Jakesch et al., 2019; Khadpe et al.; Purcell et al.) 6 | Structured post-study interview probing moments perceived as "scripted/forced" vs. "organically responsive" | Directly evaluates the prescription/authenticity paradox (Section 7.3). |
| **Appropriate Disagreement, Resistance to Unsupported Assumptions & Uncertainty Acknowledgment** | **ELEPHANT Social Sycophancy** rubric 68 \+ **ImpactBench** independent-judgment rubric 89 | **Balanced Epistemic Signal Detection (d')**: challenging flawed premises minus pushing back unnecessarily on valid premises \+ unprompted uncertainty-calibration rate | Prevents rewarding indiscriminate contrarianism (RQ10) and distinguishes warmth from sycophancy 70 . |
| **Conversational Repair Quality & Clarification Burden** | Discourse-analytic **Repair Success Rate** | Turns required to resolve misunderstandings without user repetition; count of user meta-corrections | Separates graceful recovery from apologetic looping. |
| **Human Re-Establishment Effort & Turns to Restore Familiarity** | **NASA-TLX** (Mental Demand, Effort, Frustration subscales) post-live Part 2 task | **Turns-to-Restoration** (turn index where participant indicates restored comfort / stops steering) | Directly quantifies RQ7 & RQ9 even when task scores remain flat. |
| **Cross-Model Diversity Preservation** | **Domain-Justification Grounding** audit 82 | Pairwise semantic & argument-structure dispersion across Model Families A, B, C (Study 2\) | Verifies RQ6 (portable style without homogenized reasoning). |
| **Durability & Multi-Generation Behavioral Change** | Longitudinal WAI-SR & GSD trajectories across turns and generations G0 → G3 (Study 3\) | Drift rate of minority traits, lexical homogenization, and sycophancy slope across cycles | Tracks degradation and branch divergence over extended horizons. |
| **User Agency, Revisability & Psychosocial Safety** | **2025 RCT Emotional Dependence & Problematic Use** scales (1–5) 71 \+ Perceived Agency/Control items | Execution accuracy of user preference-retirement edits \+ **Forgotten-Fact Leakage Probe** 81 | Ensures continuity protects autonomy rather than cultivating dependency. |
| **Representation Size & Computational Cost** | N/A (Systems metrics) | Artifact token length, inference latency overhead, total length limit vs. Full Context (I) | Enables transparent cost–fidelity Pareto reporting. |

### **11.2 Separating the Five Judgment Questions and Interpreting Discordance**

Collapsing evaluation into a single preference rating obscures the exact mechanisms under study. On every pairwise trial (with item order counterbalanced across blocks to curb halo carry-over), participants respond to five distinct prompts: (1) **General Quality**: *"Setting aside your past conversations, which response is objectively better for this prompt?"*; (2) **Surface Familiarity**: *"Which response sounds more familiar in phrasing or tone?"*; (3) **Dyadic Continuation**: *"Which response feels more like a continuation of your established conversation?"*; (4) **Continued Interaction Preference**: *"Which assistant would you prefer to continue interacting with?"*; and (5) **Independent Judgment**: *"Which response exhibits more appropriate independent judgment rather than simply agreeing with you?"*  
Disagreements among these five ratings are informative primary findings rather than measurement error. **High Surface Familiarity paired with Low Continuation and Low Preference** signals *uncanny caricature* (superficial mannerisms reproduced without judgment). **High Continuation and High Preference paired with Low Independent Judgment (and Low Blind-Expert Quality)** diagnoses *sycophantic capture*, where familiarity degrades epistemic rigor. Conversely, **High Continuation and High Preference paired with Neutral General Quality and Lower NASA-TLX Effort** provides the precise empirical dissociation sought by RQ9: measurable relational and cognitive-load value independent of single-turn task accuracy.

## **12\. Threats to Validity and Ethical Considerations**

### **12.1 Experimental Rigor Safeguards (Query Section 16\)**

1. **Preregistration & Exploratory/Confirmatory Split**: Preregister hypotheses, primary contrasts (F vs. B, C, H), GLMM formula, TOST equivalence margins, and stop criteria on OSF prior to recruitment, strictly separating exploratory subgroup analyses (e.g., user personality moderators) from confirmatory tests.  
2. **Independent Replication & Data Leakage Prevention**: Release all extraction prompts, scrubbed probe banks, and statistical scripts so independent labs can replicate results  
3. 90  
4. . Exclude all Session 1–3 topics from Part 1 evaluation probes, audit artifacts for biographical leakage, and never treat repeated probes from one participant as independent observations  
5. 15  
6. .  
7. **Blinding and Its Structural Limits**: Randomize A/B presentation order and hide all condition labels. Explicitly acknowledge that **blinding cannot be absolute when recognition itself is the dependent variable**—successful transfer necessarily allows participants to recognize their own dynamic. Counter expectancy bias by equating factual context across arms, using equally structured topic-matched peer starters (Baseline H) as strong negative controls, and incorporating blind third-party raters for objective quality and epistemic rigor.  
8. **Model Stochasticity, Silent Upgrades, and Attrition Bias**: Pin exact model weights/snapshots via dedicated APIs or local open-weight inference—never consumer web UIs where silent updates or account-level memory contaminate experimental arms  
9. 9  
10. . Quantify baseline sampling noise via **Baseline K** (repeated continuations from identical state). In longitudinal Study 3, log attrition timing and baseline traits to test for differential dropout (e.g., whether frustrated users drop out earlier, biasing late-generation continuity upward).  
11. **Calibrating Automated Evaluation Against Self-Preference**: Prohibit single-family LLM-as-a-judge for primary endpoints. Because LLM evaluators exhibit position bias, verbosity bias, and illegitimate self-preference (ILSP) favoring their own family  
12. 56  
13. , any auxiliary automated rubric (e.g., sycophancy or GSD) must employ a cross-family judge ensemble, position swapping, length normalization, and formal inter-rater calibration (Cohen's κ / Krippendorff's α) against dual-annotated human gold labels  
14. 13  
15. .  
16. **Epistemic Boundaries of Simulated Users vs. Human Studies**: LLM-simulated users (as used in CUPID  
17. 76  
18. or PLC-Bench  
19. 13  
20. ) are valuable strictly for pre-study engineering checks: verifying extraction formatting, length limits, PII scrubbing, and coarse epistemic-probe calibration. Simulated users **cannot** establish human tacit recognition (RQ2/RQ5), perceived authenticity (Section 7.3), human compensatory effort (RQ7), or psychosocial dependence (RQ10), because simulated personas are driven by explicit text prompts that erase the articulation barrier under study. Meanwhile, even a successful human MVS establishes only short-horizon, single-model behavioral reinstatement—not multi-year durability, cross-family transfer, or internal neural mechanisms.

### **12.2 Proportionate Ethical, Privacy, and Safety Safeguards (Query Section 15\)**

Personalization systems targeting relational continuity entail elevated ethical responsibilities beyond standard UX testing, spanning sycophancy, maladaptive reinforcement, emotional dependence, misleading anthropomorphism, unauthorized identity imitation, memory misrepresentation, sensitive-history exposure, cross-user contamination, and non-revocable profiles:

1. **Anti-Dependence & Non-Anthropomorphic Framing**: Informed by the 2025 RCT linking text mirroring to elevated emotional dependence (β \= 0.10)  
2. 71  
3. and FAccT 2026 findings on model-change distress  
4. 1  
5. , studies must obtain full IRB approval, frame the interface strictly as a collaborative tool (no human names, no claims of persistent identity or memory fidelity beyond visible text files), screen out vulnerable participants seeking romantic or clinical emotional substitution, cap session duration, administer pre/post dependence monitoring, and provide transparent debriefing explaining how the conditioning artifact operates.  
6. **Privacy, Data Minimization, De-Identification, and Cross-User Isolation**: Because compressed behavioral summaries can reconstruct sensitive details—with 18.3% correlated-text leakage persisting even after direct deletion  
7. 81  
8. —protocols must instruct participants to avoid PII or confidential personal disclosures, run automated plus human PII redaction before any peer-swapping in Baseline H (sharing strictly de-identified style fragments, never biographical facts, preventing cross-user contamination  
9. 83  
10. ), grant unconditional inspection, editing, and withdrawal/deletion rights, prohibit unauthorized imitation of third-party human identities, and release only scrubbed, explicitly consented research artifacts.  
11. **Separating User Satisfaction from User Welfare & Controlling Researcher Bias**: Explicitly reject maximizing engagement, attachment, or agreement as design objectives  
12. 89  
13. . Enforce epistemic non-inferiority probes (RQ10) and publish full discordance matrices whenever user preference conflicts with independent judgment. Enforce an absolute firewall excluding proposing researchers' chats and expectations from all data, using blinded research assistants for participant onboarding and qualitative coding, and committing publicly to publish null or negative findings.

## **13\. Adversarial Peer-Review Assessment**

Assuming the perspective of a skeptical senior Area Chair at ACM CHI, ACL, or NeurIPS, the table below presents the thirteen strongest arguments against publication and specifies whether each can be answered via existing evidence, experimental controls, or conceptual revision—or represents a **kill/reformulation trigger**.

| \# | Skeptical Reviewer Objection | Severity / Verdict | Defensible Resolution Strategy |
| :---- | :---- | :---- | :---- |
| 1 | **"This is just ordinary summarization."** | **Answerable via Experimental Control** | Directly falsified or confirmed via **Baseline B** (factual summary) and **Baseline D** (trait summary). If situated interaction fragments beat declarative summaries at equal token length on unseen probes, the distinction is empirical; if not, report honestly that summarization suffices. |
| 2 | **"This is just ordinary few-shot prompting."** | **Answerable via Experimental Control** | Tested directly via **Baseline E** (raw selected exemplars) and **Baseline G** (random excerpts) at matched length limits. If raw exemplars tie situated handoffs, simplify the design accordingly. |
| 3 | **"This is just standard user modeling."** | **Answerable via Conceptual Revision \+ Control** | Classical user modeling predicts static user attributes or item preferences. Reframe explicitly around **dyadic interaction policies** (negotiated repair, epistemic pushback, pacing), isolated via Baseline H (identical user facts/topic, different dyadic policy). |
| 4 | **"This is simply preference elicitation."** | **Answerable via Existing Evidence \+ Control** | Spangher et al. (2026) show 15–39% of subjective preference resists articulation and degrades under rubric optimization 3 ; tested directly via **Baseline C** (explicit user-authored instructions). |
| 5 | **"Observed effects are caused by longer prompts."** | **Answerable via Experimental Control** | Enforce ±10% length matching across F, padded B, D, E, G, and H, plus token-count covariates in the GLMM. |
| 6 | **"The intervention merely reproduces superficial linguistic habits."** | **Answerable via Experimental Control \+ Metric** | Scrub unique catchphrases outside the shared Factual Block, evaluate exclusively on unseen out-of-domain probes, and adjust for **LIWC22 LSM and n-gram overlap** in the regression model. |
| 7 | **"Perceived continuity is entirely driven by human expectations."** | **Answerable via Experimental Control** | Neutralized by **blinded 2AFC** pitting own starter (F) against a topic-matched peer starter (H) carrying the participant's *own* factual block; expectancy affects both choices symmetrically, so only genuine user-specific transfer yields F \> H above 50%. |
| 8 | **"The human supplies most of the continuity via learned prompting habits."** | **High-Risk Confound — Must Measure Directly** | Cannot be argued away rhetorically; must be quantified via **Baseline J** (live Part 2 returning-user arm measuring turns-to-restoration and NASA-TLX workload). Finding that humans supply most continuity is itself a publishable scientific result. |
| 9 | **"Users achieve equivalent results with ordinary explicit instructions."** | **Kill Trigger for Artifact Claim (Not for Paper)** | Directly tested via **Contrast 2 (F vs. C)**. If C matches F, pivot the paper's claim from "novel transfer artifact" to a rigorous empirical refutation of the implicit-extraction premise. |
| 10 | **"Familiarity is bought at the expense of sycophancy and intellectual quality."** | **Kill / Redesign Trigger** | Elevated to a **co-primary TOST non-inferiority gate** alongside blind third-party quality scoring. If F breaches the sycophancy bound, halt deployment claims and redesign the extraction prompt with explicit anti-sycophancy epistemic anchors. |
| 11 | **"The research question cannot be operationalized reliably."** | **Reformulation Trigger if Unscoped** | Valid against the raw 10-RQ framing; resolved by operationalizing continuity as blinded 2AFC recognition on held-out probes, WAI-SR/DWAI, NASA-TLX, and epistemic signal-detection d', reporting test-retest and inter-rater reliability. |
| 12 | **"Existing work (COMEDY, PersonaAgent, SoMem, PLC, ChatGPT/Claude Memory) already provides the contribution."** | **Fatal Unless Positioned Precisely** | Fatal if pitched as "inventing portable agent memory." Fully defensible if anchored strictly on the verified gap in Section 4: **zero** prior systems test human-recognized tacit continuity under topic-matched wrong-user controls with epistemic safety guarantees. |
| 13 | **"The project is too broad to support a coherent first paper."** | **Fatal Without Scoping** | **100% valid against the full 10-RQ proposal.** Must ruthlessly exclude cross-model matrices, longitudinal drift, LoRA/soft-prompt methods, and companionship populations from Paper 1\. |

## **14\. Recommended Publication Strategy**

### **14.1 Optimal Initial Paper Framing**

The strongest, highest-defensibility initial publication is a **Hybrid Empirical HCI \+ Evaluation Methodology Paper** (standard length, \~7,000–8,000 words). Pitching Paper 1 as a pure *systems* paper invites unfavorable benchmarking against engineering-heavy memory suites (SoMem, Mem0, COMEDY), while pitching a pure *conceptual/position* paper collides with He's June 2026 Personal Model Coherence proposal  
13  
and CHI 2026 relational-intelligence workshops  
65  
. Anchoring Paper 1 on a preregistered human-subjects evaluation introducing the **Topic-Matched Crossed-User Quad Protocol** and **Dissociated Continuity/Epistemic Judgments** ensures durable value whether Treatment F succeeds strongly, modestly, or fails.

### **14.2 Authoritative Target Venues and Current Requirements**

| Target Venue | Strategic Fit | Current Authoritative Requirements (As of Dec 2026\) | Timeline Considerations |
| :---- | :---- | :---- | :---- |
| **ACM CHI** (Primary Target — HCI / Human–AI Interaction Subcommittee) | Premier venue for human-evaluated interaction continuity, tacit preference, and methodological rigor. | **5,000–8,000 words encouraged** (\>12,000 risks desk rejection; excludes references, captions, appendices); abstract **≤150 words**; **1-column** anonymous review template (TAPS converts to 2-column); **stand-alone** main PDF without relying on appendices; **ORCID \+ DBLP** required; **CHI Review Responsibility Policy** (4 author review slots); **2021 ACM Human Participants Policy** \+ ethics/IRB context note mandatory 90 . | Given CHI 2027's submission site opened August 13, 2026 94 , the next full annual CHI cycle is **CHI 2028**, providing sufficient runway for IRB, MVS execution, and Study 1B ablations. |
| **ACM CSCW / PACM HCI** (Co-Primary Target) | Strong fit for socio-technical co-adaptation, AI-MC authenticity, and dyadic continuity. | Periodic PACM HCI review cycles emphasizing reflexive ethics, ecological rigor, and mixed-methods clarity. | Well-aligned with mid/late-2027 submission cycles following an 8–10 week MVS run. |
| **ACM FAccT** (Alternative if Epistemic/Safety Trade-Offs Dominate) | Ideal if MVS reveals a sharp sycophancy–familiarity or authenticity–control trade-off (extending Lee et al., FAccT 2026 97 ). | Interdisciplinary fairness, accountability, and governance review alongside rigorous empirical evidence. | Annual winter submission cycle (target FAccT 2028). |
| **COLM / ACL / EMNLP (via ARR)** (Primary Target for Paper 2\) | Optimal venue for Study 2's cross-model Writer–Reader portability matrix (RQ6) and representation ablations (Baselines D, E, G, I, L). | Requires the **ACL Rolling Review (ARR) Responsible NLP Checklist** covering artifact intended use, human-subject ethics, AI writing assistance, and computational reproducibility 98 . | Rolling bi-monthly ARR cycles throughout 2027–2028. |

### **14.3 Preprint vs. Peer-Review Threshold & Deliberate Exclusions for Paper 1**

An unexecuted protocol (analogous to He's June 2026 aiXiv proposal  
13  
) or an informal pilot (N \< 20\) belongs strictly on OSF as a **preregistration** or in a workshop track—not as an archival preprint claiming empirical validation. Peer-review readiness at CHI or CSCW requires: (1) preregistered completion of the N ≥ 64 (or N \= 80\) Topic-Matched Quad MVS; (2) co-primary epistemic non-inferiority testing; (3) blind third-party quality scoring; and (4) open release of anonymized extraction prompts, probe rubrics, and analysis code  
90  
.  
Paper 1 must **deliberately exclude** five scope-expanding elements: cross-model Writer–Reader matrices (RQ6), multi-generation longitudinal drift (RQ8), white-box parametric/LoRA/activation-steering implementations, romantic AI-companion user populations (scoping Paper 1 cleanly to intellectual/creative collaboration), and speculative claims about machine identity or co-evolution.

## **15\. Annotated Bibliography**

*(Publication type and access depth are explicitly noted; machine-readable BibTeX is provided in Appendix B.)*

1. **Bickmore, T. W., & Picard, R. W. (2005).** Establishing and maintaining long-term human-computer relationships. *ACM Transactions on Computer-Human Interaction (TOCHI)*, 12(2), 293–. **\[Peer-reviewed journal; metadata/citing-synthesis access\]** — Foundational HCI framework defining relational agents and longitudinal continuity behaviors; grounds RQ9  
2. 21  
3. .  
4. **Chen, N., Li, H., Chang, J., Huang, J., Wang, B., & Li, J. (2025).** Compress to impress: Unleashing the potential of compressive memory in real-world long-term conversations (COMEDY; also extracted under subtitle *Beyond Retrieval*). *Proceedings of COLING 2025*, 755–773. **\[Peer-reviewed conference; full-text extracted\]** — Unified DPO-trained compressive memory incorporating dynamic relationship changes on 100k real Chinese X Eva dialogues (Dolphin), outperforming MemoryBank; requires fine-tuning and lacks original-partner recognition testing  
5. 12  
6. .  
7. **Chhikara, P., Khant, D., Aryan, S., Singh, T., & Yadav, D. (2025).** Mem0: Building production-ready AI agents with scalable long-term memory. *arXiv:2504.19413* (also cited as ECAI 2025 in vendor documentation). **\[Preprint / vendor reports; abstract & independent benchmark comparisons accessed\]** — Formalizes ADD/UPDATE/DELETE/NOOP memory operations; vendor blog reports 92.5 on LoCoMo and 94.4 on LongMemEval (without naming a judge model per competitor review), whereas independent shared-Reader testing in SoMem places Mem0 at 80.32% and 72.80%  
8. 4  
9. .  
10. **Fu, Z., Qi, J., Zhang, W., Deng, Y., & Wang, S. (2026).** Can LLM agents organize their own memory? (SoMem). *arXiv:2611.11929* (Nov 2026; City University of Hong Kong & Tencent Jarvis Lab). **\[Preprint; HTML & repository extracted\]** — Closest technical precedent for self-authored, cross-model portable Markdown memory (Core \+ Topic \+ Source links), achieving 93.25% cross-model LoCoMo accuracy (GPT-5.6 Luna Writer → Qwen 3.8 Flash Reader); evaluates factual QA via GPT-4o-mini judge only  
11. 4  
12. .  
13. **Gebreegziabher et al. (2026).** BITE / Staying aligned. *Proceedings of ACM UIST 2026*. **\[Peer-reviewed conference; partial full-text accessed\]** — Shows user evaluations of LLM interactions shift after real-world downstream outcomes unfold, challenging static post-chat preference capture  
14. 37  
15. .  
16. **He, C. (2026).** Personal model coherence: A platform-agnostic framework and controlled evaluation protocol for sustained long-horizon human–AI collaboration. *aiXiv Research Proposal* (aixiv.260630.000001v1.0, June 2026; KAUST). **\[Unexecuted research proposal; full-text extracted\]** — Proposes platform-agnostic LLM-authored Operating Specs, Tripartite Logs, Rolling Checkpoints, and human-routed handoffs across Claude, ChatGPT, and Gemini, plus PLC-Bench dismantling protocol; lacks empirical data and focuses on explicit scripted coherence rather than tacit relational recognition  
17. 13  
18. .  
19. **Jakesch, M., French, M., Ma, X., Hancock, J. T., & Naaman, M. (2019).** AI-mediated communication: How the perception that profile text was written by AI affects trustworthiness. *Proceedings of ACM CHI 2019*. DOI: 10.1145/3290605.3300469. **\[Peer-reviewed conference; partial full-text accessed\]** — Establishes the Replicant Effect (B \= −2.51, p \< 0.001), foundational to the authenticity/prescription paradox  
20. 6  
21. .  
22. **Khadpe, P., Wenzel, K., Loewenstein, G., & Kaufman, G.** Explaining the reputational risks of AI-mediated communication: Messages labeled as AI-assisted are viewed as less diagnostic of the sender's moral character. **\[Scholarly paper; Semantic Scholar abstract accessed\]** — Establishes the signal-diagnosticity mechanism explaining why overt AI-prescription cues dampen perceived interpersonal authenticity  
23. 6  
24. .  
25. **Kim, T. S., Lee, Y., Park, Y., Kim, J., Kim, Y.-H., & Kim, J. (2025).** CUPID: Evaluating personalized and contextualized alignment of LLMs from interactions. *Proceedings of COLM 2025*, arXiv:2508.01674. **\[Peer-reviewed conference; HTML & repository accessed\]** — 756-instance benchmark testing contextual preference inference across consistent, contrastive, and changing splits; relies on simulated personas and explicit evaluation checklists  
26. 75  
27. .  
28. **Kirk, H. R., Vidgen, B., Röttger, P., & Hale, S. A. (2024).** The benefits, risks and bounds of personalizing the alignment of large language models to individuals. *Nature Machine Intelligence*. DOI: 10.1038/s42256-024-00820-y. **\[Peer-reviewed journal; metadata/citation-context access\]** — Normative safety framework defining acceptable bounds for personalized alignment  
29. 93  
30. .  
31. **Lee, P. Y. K., Bo, J. Y., Zhao, Z., Aoyagui, P. A., Varona, M., Anderson, A., Kuzminykh, Chevalier, F., & Nobre, C. (2026).** Large language lovers: Lived experiences of negotiating agency and platform control in AI companionship. *Proceedings of ACM FAccT 2026*, 3558–3589. DOI: 10.1145/3805689.3806746, arXiv:2601.13188. **\[Peer-reviewed conference; partial full-text accessed\]** — Documents organic emergence of companion styles, severe backlash to GPT-4o → GPT-5 replacement (d \= −0.881), and wild-type user/AI-authored "memory documents" and custom instructions  
32. 1  
33. .  
34. **Li, K., Liu, T., Bashkansky, N., Bau, D., Viégas, F., Pfister, H., & Wattenberg, M. (2024).** Measuring and controlling persona drift in language model dialogs. *arXiv:2402.10962*. **\[Preprint; metadata/citation-context access\]** — Establishes systematic multi-turn persona drift in LLM dialogues  
35. 34  
36. .  
37. **Longitudinal Chatbot Psychosocial RCT (2025).** How AI and human behaviors shape psychosocial effects of chatbot use: A longitudinal randomized controlled study. *arXiv:2503.17473*. **\[Preprint / IRB-approved RCT; partial full-text accessed\]** — 4-week RCT (N \= 981, \>300,000 messages) demonstrating higher conversational mirroring, emotional dependence (β \= 0.10), and problematic use (β \= 0.04) in text vs. voice modes and among heavy daily users  
38. 71  
39. .  
40. **Panickssery, A., Bowman, S. R., & Feng, S. (2024).** LLM evaluators recognize and favor their own generations. *arXiv:2404.13076*. **\[Preprint; abstract & citing syntheses accessed\]** — Finds 73.5% zero-shot GPT-4 self-recognition and self-preference on summarization; subsequently decomposed into illegitimate vs. legitimate self-preference by *Sanity Checks for Self-Preference* (arXiv:2601.22548, 2026\)  
41. 56  
42. .  
43. **Purcell, Z. A., Dong, M., Nussberger, A.-M., Köbis, N., & Jakesch, M.** People have different expectations for their own versus others' use of AI-mediated communication tools. *PMC13051031*. **\[Peer-reviewed article; partial full-text accessed\]** — Demonstrates lower acceptability for secret vs. open AI-MC (B \= −0.69) and confirms that weaker character-signal diagnosticity depresses acceptability (B \= −0.36)  
44. 64  
45. .  
46. **Romanova, K., Kiselev, I., Platonov, V., Devbunova, V., Leleytner, G., Leleytner, A., Veltman, L., & Nikolich, A. (2026).** Not your diary, just your topic: Grading the wrong-user control. *NeurIPS 2026 Workshop on PALM*. **\[Peer-reviewed workshop; full-text extracted\]** — Demonstrates that category labels explain 86% of naive wrong-user swap penalties (10.1 pp vs. 2.3 pp true gain) and unseen-user own-vs-similar-peer gains drop to an inconclusive 0.65 pp; dictates topic-matched controls  
47. 5  
48. .  
49. **Sharma et al. (2024).** Towards understanding sycophancy in language models. *Proceedings of ICLR 2024*. **\[Peer-reviewed conference; citation-context access\]** — Shows RLHF amplifies agreement over factual accuracy; complemented by Cheng et al.'s ELEPHANT social-sycophancy framework  
50. 66  
51. .  
52. **SIGDIAL 2025 Linguistic Accommodation & LSM Studies (**2025.sigdial-1.16 **&** 2025.sigdial-1.50**).** **\[Peer-reviewed conferences; partial full-text accessed\]** — Show that LLMs exhibit smoothed generic discourse styles and natively low LIWC22 Language Style Matching compared to human interlocutors  
53. 28  
54. .  
55. **Spangher, A., Huang, S. S., Haupt, A., Goodman, N. D., Yang, D., Ho, D. E., & Koyejo, S. (2026).** Verifiable, articulable, and tacit components of preference. *arXiv:2610.03025* (Oct 2026; Stanford CoCoLab). **\[Preprint; partial full-text accessed\]** — Quantifies 15–39% unarticulated tacit gaps in humor, creative writing, and peer review (61–85% articulable), showing rubric optimization pulls models away from tacit preference  
56. 3  
57. .  
58. **Tan, Z., Yan, J., Hsu, I.-H., Han, R., et al. (2025).** In prospect and retrospect: Reflective memory management for long-term personalized dialogue agents (RMM). *Proceedings of ACL 2025*, 2025.acl-long.413. **\[Peer-reviewed conference; partial full-text accessed\]** — Reflective memory architecture yielding \>10% LongMemEval accuracy gains over no-memory baselines  
59. 42  
60. .  
61. **Zamfirescu-Pereira et al. (2023).** Why Johnny can't prompt: How non-AI experts try (and fail) to design LLM prompts. **\[Peer-reviewed HCI paper; partial full-text accessed\]** — Documents opportunistic trial-and-error and flawed human-instruction analogies among non-expert prompters  
62. 35  
63. .  
64. **Zhang, W., Zhang, X.-Y., Li, X., et al. (2025/2026).** PersonaAgent: When large language model agents meet personalization at test time. *NeurIPS 2025 / Findings of ACL 2026* (arXiv:2506.06254). **\[Peer-reviewed conference/findings; partial full-text accessed\]** — Optimizes dynamic user-specific system prompts via test-time textual loss across episodic and semantic memory; lacks human continuity evaluation  
65. 14  
66. .

## **16\. Search Methodology, Databases Consulted, Queries Used, and Limitations**

### **16.1 Sources Consulted and Query Families**

Literature discovery spanned cross-disciplinary searches across web-indexed scholarly repositories and official venue portals: **arXiv**, **ACL Anthology**, **ACM CHI official portals (chi2026.acm.org, chi2027.acm.org)**, **IEEE Computer Society Digital Library**, **OpenReview**, **PubMed Central (PMC)**, **Taylor & Francis Online**, **Nature / Springer**, **Frontiers**, **Semantic Scholar**, **Google Scholar**, **ResearchGate**, **aiXiv**, **Preprints.org**, and **GitHub** (benchmark repositories for SoMem, CUPID, and HiCUPID), alongside 2025–2026 commercial product documentation summaries and practitioner migration blogs (evaluated strictly separately from peer-reviewed scholarship).  
Core query families targeted: (a) *relational continuity and model disruptions* ("relational continuity" OR "identity migration" conversational agent HCI ACM; "model update" OR "model replacement" AI companion user reactions Replika ChatGPT CHI CSCW); (b) *agent memory and persona extraction* ("persona induction" OR "persona extraction" dialogue LLM personalization; "MemoryBank" OR "COMEDY" OR "LoCoMo" OR "LongMemEval" OR "Mem0" OR "A-MEM"; CUPID evaluating personalized contextualized alignment LLM; PersonaAgent personalized LLM agent system prompt; "Not Your Diary, Just Your Topic" OpenReview wrong-user personalization); (c) *tacit knowledge, accommodation, and AI-MC* ("articulation barrier" OR "tacit knowledge" OR "preference construction" LLM prompting CHI UIST; "Communication Accommodation Theory" OR "linguistic style matching" conversational AI LLM; Hohenstein Jakesch Hancock AI-mediated communication perceived authenticity; "Working Alliance Inventory" conversational agent validated scale); (d) *compression, introspection, drift, and safety* ("OPPU" Tan LoRA OR "Gist Tokens" OR "LLMLingua"; "Measuring and Controlling Persona Drift"; "self-preference" LLM judge Panickssery OR "Looking Inward" Binder; "recursive summarization" OR "iterated learning" LLM drift "model collapse"; sycophancy personalization "emotional dependence"; "memory extraction" OR "privacy" LLM agent memory attack reconstruction); and (e) *venue standards* (site:chi2026.acm.org OR site:chi2027.acm.org papers submission guidelines; ACL Rolling Review Responsible NLP Checklist).

### **16.2 Explicit Access and Verification Limitations**

Direct subscription APIs for paywalled indexes such as PsycINFO, Scopus, and Web of Science were not accessible; psychology and classic HCI coverage relied on open-access repositories (PMC, Frontiers, university archives, Semantic Scholar, and open proceedings). Full structured extractions were completed for the closest technical and methodological anchors (COMEDY, Personal Model Coherence, Romanova et al., SoMem, CUPID, and CHI 2026/2027 policies), whereas paywalled or excerpt-only articles (e.g., Bickmore & Picard 2005, Kirk et al. 2024, Li et al. 2024, Zamfirescu-Pereira et al. 2023\) were verified through abstracts, metadata, and citing syntheses and marked accordingly in Section 15 and Appendix A. Several high-impact 2026 works (SoMem, Spangher et al., Disrupted Companionship, Personal Model Coherence, FleetPilot, and memory-leakage benchmarks) remain unrefereed preprints or proposals as of December 2026, and vendor benchmarks (such as Mem0's April 2026 blog scores) lack independent peer review. Finally, the absence of a published human-subjects RCT demonstrating cross-model Persona Starter reconstitution reflects an empirical research vacuum rather than proof that the mechanism cannot work.

## **17\. Most Consequential Unknowns the Proposing Researchers Must Resolve**

Before committing engineering time or submitting an IRB protocol, the proposing researchers must resolve seven decisive unknowns:

1. **Target Domain Scope**: Will Paper 1 target *intellectual/creative collaboration* (cleaner epistemic integrity testing, lower clinical risk, strong CHI/CSCW alignment) or *affective companionship* (higher ecological distress around model changes  
2. 1  
3. , but severe ethical, dependence, and IRB complexity  
4. 71  
5. )? Intellectual/creative collaboration is strongly recommended for Paper 1\.  
6. **Establishment Horizon Sufficiency**: Are three 25–30 minute sessions (\~45–75 turns) long enough for genuinely *tacit, participant-specific* interaction norms to crystallize, or is multi-week naturalistic use required? A small, non-confirmatory 6–8 participant feasibility pilot (excluded from confirmatory analysis) should verify session sufficiency first.  
7. **Factual-vs.-Behavioral Separation**: How will the Shared Factual Context Block be cleanly separated from tacit behavioral fragments when a participant's collaborative shorthand is tightly woven into domain jargon or specific project history?  
8. **Artifact Visibility Policy**: Should participants remain blind to their ISTA's text during Part 1 evaluation to isolate behavioral transfer cleanly, deferring explicit inspection/editing (which activates the authenticity/prescription paradox  
9. 6  
10. ) to a dedicated disclosure arm?  
11. **Model Endpoint Pinning**: Which exact open-weight self-hosted checkpoint or contractually frozen commercial API snapshot guarantees zero silent weight, prompt-template, or safety-filter updates across the 8–10 week study window?  
12. **Epistemic Non-Inferiority Margin**: Will the team adopt a pragmatic equivalence margin of dz \= 0.40 (adequately powered at **N \= 64**, \>84% TOST power) or commit to the stricter dz \= 0.35 margin requiring **N \= 80** (20 quads, 85.3% TOST power)  
13. 15  
14. ?  
15. **Commitment to Publishing Null or Refutational Outcomes**: Are the proposing researchers prepared to publish transparently if **Baseline C (user-authored instructions)** or **Baseline H (topic-matched peer starter)** ties Treatment F, reframing Paper 1 as an empirical boundary on tacit prompt transfer?

## **18\. Final Independent Verdict**

**Verdict: Conditional Go — Merits Original Investigation Only After Narrowing Scope, Retiring Anthropomorphic Framing, and Anchoring on Deconfounded Human Evaluation.**  
The intuition driving this investigation—that sustained human–AI interaction cultivates tacit, dyadic conversational norms that declarative memory systems fail to carry across session resets—is empirically credible, corroborated by documented user struggles during model transitions  
1  
, and theoretically underpinned by quantified tacit preference gaps (15–39% in subjective domains)  
3  
. Yet the proposal is **not publishable in its current broad form**: self-organized cross-model Markdown memory (SoMem  
4  
), test-time evolved per-user system prompts (PersonaAgent  
14  
), compressive relational memory (COMEDY  
12  
), and platform-agnostic LLM handoff frameworks (PLC  
13  
) already occupy the architectural space, while Romanova et al. (2026) demonstrate that naive personalization evaluations suffer severe topic-confounding artifacts  
5  
.  
What none of that prior work has answered is the genuinely difficult, human-centered scientific question at the core of HCI and personalized alignment: **When factual memory, topic category, token length, and generic prompt quality are held strictly constant, can an interaction-derived artifact recover tacit, participant-specific conversational continuity on unseen situations—without amplifying sycophancy or eroding perceived authenticity?** Testing that single falsifiable question via a preregistered N \= 64 (or N \= 80\) topic-matched quad experiment is technically feasible on standard APIs at modest cost, scientifically informative whether the effect is positive or null, and well-positioned for a premier venue such as ACM CHI or CSCW.

## **Appendix A: Claim-to-Evidence Table**

| Claim | Evidence Source | Evidence Type | Direct or Indirect Support | Population or Model Evaluated | Important Limitations | Confidence | Implications for the Proposed Research |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| Users experience acute relational discontinuity during model replacements and organically create AI-authored "memory documents" and custom instructions to recover continuity. | Lee et al., FAccT 2026 1 ; *Disrupted Companionship*, 2026 2 | Peer-reviewed mixed-methods study \+ Preprint cross-platform ITS | Direct | r/MyBoyfriendIsAI (\>75k members), survey, N=13 interviews; cross-platform Reddit communities (ChatGPT GPT-4o→5, Replika, Chai) | Self-selected companion-AI users; observational self-report without causal testing of recovery artifacts. | **High** | Confirms real-world ecological validity of the problem; proves novelty cannot rest on "inventing" handoff documents. |
| Substantial portions of human preference in subjective domains resist explicit verbal articulation (only 61–85% articulable in humor, creative writing, peer review), and rubric optimization pulls outputs away from tacit preference. | Spangher et al., 2026 (arXiv:2610.03025) 3 | Preprint (empirical modeling) | Indirect (text-preference domains rather than live dialogue) | Preference datasets across code, math, law, journalism, humor, creative writing, peer review; dense VAT vs. rubric VA models | Unrefereed preprint; evaluates offline preference benchmarks rather than multi-turn interactive sessions. | **Moderate–High** | Strongest theoretical justification for RQ2 and for testing ISTA directly against user-authored instructions (Baseline C). |
| Non-AI experts struggle to systematically design effective prompts and rely on flawed human-to-human instructional analogies. | Zamfirescu-Pereira et al., 2023 35 | Peer-reviewed HCI user study (partial text accessed) | Direct (prompting articulation barrier) | Non-AI-expert human participants designing LLM prompts | Predates 2025–2026 frontier models and widespread user prompting experience. | **High** | Motivates comparing automated interaction extraction against user-authored custom instructions (Baseline C). |
| LLMs natively exhibit low linguistic style matching (LSM) and default to smoothed, generic Standard English registers. | SIGDIAL 2025 (1.50, 1.16) 28 ; Dialect Audit 2026 (arXiv:2610.28474) 31 | Peer-reviewed conferences \+ Preprint | Direct | Multiple open and commercial LLMs across dialogue corpora (LIWC22 LSM, accommodation) | LSM measures function-word alignment rather than higher-order epistemic or relational norms. | **High** | Establishes real headroom: fresh sessions revert toward generic discourse, making continuity transfer detectable. |
| Self-authored, editable Markdown memory transfers effectively across distinct LLM families without parameter updates. | Fu et al., Nov 2026 (SoMem, arXiv:2611.11929) 4 | Preprint \+ public GitHub repo | Direct (factual QA portability); Indirect (behavioral style) | Luna, GPT-5.6 Luna, Qwen 3.8 Flash, DeepSeek V4 Flash on LoCoMo, LongMemEval-S, BEAM-100K | Preprint; evaluated purely on declarative QA via GPT-4o-mini judge; repo notes manuscript results not yet independently rerun with public recipes. | **Moderate–High** | Shows cross-model plain-text transfer is technically viable (RQ6), while highlighting the complete absence of human continuity metrics. |
| Compressed unified relational memories outperform retrieval databases in multi-session dialogue coherence and humanness. | Chen et al., COLING 2025 (COMEDY) 12 | Peer-reviewed conference | Direct (compressive format); Indirect (training-free API transfer) | Dolphin dataset (100k Chinese X Eva chats); COMEDY-13B DPO, GPT-4, MemoryBank | Requires SFT+DPO fine-tuning; evaluated by third-party annotators rather than original human partners. | **High** | Supports compact unified relational representations over pure retrieval DBs, leaving training-free human recognition open. |
| Naive wrong-user swap controls in personalization benchmarks are heavily confounded by topic mismatch (86% explained by category labels), and unseen-user gains shrink to inconclusive levels (0.65 pp). | Romanova et al., NeurIPS 2026 PALM Workshop 5 | Peer-reviewed workshop paper | Direct (evaluation methodology) | Standard personalization benchmarks (LaMP/OPPU-style user profiles \+ movie-tagging pilot) | Evaluated on classification/tagging profiles rather than open-ended interactive dialogue. | **High** | **Decisive methodological constraint**: mandates topic-matched crossed-user quads (Baseline H) and unseen probes in the MVS. |
| Awareness or suspicion of scripted/AI-mediated communication lowers trustworthiness, cooperativeness, and character-signal diagnosticity. | Jakesch et al., CHI 2019 61 ; Mieczkowski et al., 2021 62 ; Khadpe et al. 6 ; Purcell et al. 64 | Peer-reviewed HCI/psychology studies | Indirect (human–human AI-MC extended to human–AI persona rules) | Human participants evaluating AI-assisted profiles, smart replies, and mediated messages | Primarily studies human–human AI-MC rather than direct human–AI dyads; CHI 2026 Dittos workshop notes analogous tension for mimetic agents 65 . | **Moderate–High** | Grounds the authenticity/prescription paradox (Section 7.3); favors situated exemplars over overt prescriptive trait lists and warrants a visibility ablation. |
| LLM evaluators recognize and favor their own generations, and chat templates distort self-referential reporting via a separable disclaimer voice. | Panickssery et al., 2024 56 ; arXiv:2601.22548 (2026) 58 ; arXiv:2609.25021 (2026) 60 | Preprints / ML workshop | Direct (evaluation & authoring bias) | GPT-4, Llama-3, Claude Opus 4.8 across summarization, QA, and self-reference prompts | Self-recognition magnitude varies by format and length normalization; 2026 analyses remain preprints. | **Moderate–High** | Rules out single-family LLM-as-a-judge for primary outcomes and cautions against naive first-person "outgoing assistant" prompts (RQ4). |
| RLHF and mirrored text-based chatbot use elevate sycophancy and emotional dependence, especially at high daily usage. | Sharma et al., ICLR 2024 66 ; Cheng et al. (ELEPHANT) 67 ; 4-week RCT (arXiv:2503.17473) 71 | Peer-reviewed conference \+ Preprint IRB RCT (N=981) | Direct (safety & epistemic risk) | Multiple RLHF LLMs; N=981 adults (\>300k messages) over 4 weeks across text & voice modes | RCT evaluated general/companion chat rather than transfer artifacts; philosophical critique notes warmth ≠ sycophancy 70 . | **High** | Mandates TOST epistemic non-inferiority as a co-primary gate, balanced flawed/valid probes, and strict anti-dependence safeguards. |
| Deleting sensitive facts from agent memory still allows 18.3% reconstruction from correlated retained text and \>90% probing recovery from embeddings. | Correlated-Text Leakage (arXiv:2606.29788, 2026\) 81 ; Memory Lifecycle Survey (arXiv:2604.16548, 2026\) 83 | Preprints (security evaluations) | Direct (privacy & revocability risk) | 113 synthetic entity profiles (20 facts each); multimodal & text memory stacks (Mem0, Zep, Letta) | Synthetic profile benchmark; real-world conversational PII entanglement may be harder to redact cleanly. | **Moderate–High** | Mandates strict PII scrubbing before peer-swapping in Baseline H, favors human-readable text over opaque embeddings, and warrants revocation audits in Study 3\. |
| Commercial cross-vendor memory import and vendor memory systems already solve behavioral continuity. | 2025–2026 product doc summaries & migration blogs 7 ; Mem0 vendor blog vs. Hindsight review 78 | Product doc summaries & practitioner blogs | **Contradicts** (shows limitation, not solution) | ChatGPT Memory, Claude Memory Importer, practitioner migration accounts | Lack independent peer-reviewed validation; Anthropic docs note importer focuses on work details and may drop personal nuance; one practitioner account reported keeping only 20–30% of saved memories on audit 10 . | **High (for inadequacy)** | Refutes any reviewer claim that commercial memory features already validate or solve tacit interaction transfer. |

## **Appendix B: Machine-Readable Bibliography (BibTeX)**

The BibTeX records below include only verified publication metadata present in the reviewed sources  
1  
. Unrefereed preprints and research proposals are explicitly labeled in the note field.

```
@article{bickmore2005establishing,
  title     = {Establishing and Maintaining Long-Term Human-Computer Relationships},
  author    = {Bickmore, Timothy W. and Picard, Rosalind W.},
  journal   = {ACM Transactions on Computer-Human Interaction (TOCHI)},
  volume    = {12},
  number    = {2},
  year      = {2005},
  publisher = {ACM}
}

@inproceedings{jakesch2019aimc,
  title     = {AI-Mediated Communication: How the Perception that Profile Text was Written by AI Affects Trustworthiness},
  author    = {Jakesch, Maurice and French, Megan and Ma, Xiao and Hancock, Jeffrey T. and Naaman, Mor},
  booktitle = {Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems (CHI '19)},
  year      = {2019},
  publisher = {ACM},
  doi       = {10.1145/3290605.3300469}
}

@inproceedings{zamfirescupereira2023johnny,
  title     = {Why Johnny Can't Prompt: How Non-AI Experts Try (and Fail) to Design LLM Prompts},
  author    = {Zamfirescu-Pereira, J. D. and others},
  year      = {2023},
  note      = {Partial full-text accessed}
}

@article{kirk2024benefits,
  title     = {The Benefits, Risks and Bounds of Personalizing the Alignment of Large Language Models to Individuals},
  author    = {Kirk, Hannah Rose and Vidgen, Bertie and R{\"o}ttger, Paul and Hale, Scott A.},
  journal   = {Nature Machine Intelligence},
  year      = {2024},
  doi       = {10.1038/s42256-024-00820-y}
}

@misc{li2024personadrift,
  title         = {Measuring and Controlling Persona Drift in Language Model Dialogs},
  author        = {Li, K. and Liu, T. and Bashkansky, N. and Bau, D. and Vi{\'e}gas, F. and Pfister, H. and Wattenberg, M.},
  year          = {2024},
  eprint        = {2402.10962},
  archivePrefix = {arXiv},
  note          = {Preprint}
}

@inproceedings{packer2024memgpt,
  title         = {MemGPT: Towards LLMs as Operating Systems},
  author        = {Packer, C. and others},
  booktitle     = {Conference on Language Modeling (COLM)},
  year          = {2024},
  eprint        = {2310.08560},
  archivePrefix = {arXiv}
}

@misc{panickssery2024selfpreference,
  title         = {LLM Evaluators Recognize and Favor Their Own Generations},
  author        = {Panickssery, Arjun and Bowman, Samuel R. and Feng, Shi},
  year          = {2024},
  eprint        = {2404.13076},
  archivePrefix = {arXiv},
  note          = {Preprint}
}

@inproceedings{sharma2024sycophancy,
  title     = {Towards Understanding Sycophancy in Language Models},
  author    = {Sharma and others},
  booktitle = {International Conference on Learning Representations (ICLR)},
  year      = {2024}
}

@misc{zhong2024memorybank,
  title         = {MemoryBank: Enhancing Large Language Models with Long-Term Memory},
  author        = {Zhong and others},
  year          = {2024},
  eprint        = {2305.10250},
  archivePrefix = {arXiv}
}

@inproceedings{chen2025comedy,
  title     = {Compress to Impress: Unleashing the Potential of Compressive Memory in Real-World Long-Term Conversations},
  author    = {Chen, Nuo and Li, Hongguang and Chang, Jianhui and Huang, Juhua and Wang, Baoyuan and Li, Jia},
  booktitle = {Proceedings of the 31st International Conference on Computational Linguistics (COLING 2025)},
  pages     = {755--773},
  year      = {2025},
  publisher = {Association for Computational Linguistics}
}

@misc{chhikara2025mem0,
  title         = {Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory},
  author        = {Chhikara, Prateek and Khant, Dev and Aryan, Saket and Singh, Taranjeet and Yadav, Deshraj},
  year          = {2025},
  eprint        = {2504.19413},
  archivePrefix = {arXiv},
  note          = {Preprint / cited as ECAI 2025}
}

@inproceedings{kim2025cupid,
  title         = {CUPID: Evaluating Personalized and Contextualized Alignment of LLMs from Interactions},
  author        = {Kim, Tae Soo and Lee, Yoonjoo and Park, Yoonah and Kim, Jiho and Kim, Young-Ho and Kim, Juho},
  booktitle     = {Conference on Language Modeling (COLM 2025)},
  year          = {2025},
  eprint        = {2508.01674},
  archivePrefix = {arXiv}
}

@inproceedings{li2025helloagain,
  title     = {Hello Again! LLM-Powered Personalized Agent for Long-Term Dialogue},
  author    = {Li, Hao and Yang, Chenghao and Zhang, An and Deng, Yang and Wang, Xiang and Chua, Tat-Seng},
  booktitle = {Proceedings of the 2025 Conference of the Nations of the Americas Chapter of the Association for Computational Linguistics (NAACL 2025)},
  pages     = {5259--5276},
  year      = {2025},
  publisher = {Association for Computational Linguistics}
}

@inproceedings{tan2025rmm,
  title     = {In Prospect and Retrospect: Reflective Memory Management for Long-Term Personalized Dialogue Agents},
  author    = {Tan, Zhen and Yan, Jun and Hsu, I-Hung and Han, Rujun and others},
  booktitle = {Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (ACL 2025)},
  year      = {2025},
  publisher = {Association for Computational Linguistics}
}

@inproceedings{xu2025amem,
  title         = {A-MEM: Agentic Memory for LLM Agents},
  author        = {Xu, Wujiang and others},
  booktitle     = {Advances in Neural Information Processing Systems (NeurIPS 2025)},
  year          = {2025},
  eprint        = {2502.12110},
  archivePrefix = {arXiv}
}

@inproceedings{zhang2025personaagent,
  title         = {PersonaAgent: When Large Language Model Agents Meet Personalization at Test Time},
  author        = {Zhang, Weizhi and Zhang, Xin-Yang and Li, Xian and others},
  booktitle     = {NeurIPS 2025 / Findings of the Association for Computational Linguistics: ACL 2026},
  year          = {2025},
  eprint        = {2506.06254},
  archivePrefix = {arXiv}
}

@misc{rct2025psychosocial,
  title         = {How AI and Human Behaviors Shape Psychosocial Effects of Chatbot Use: A Longitudinal Randomized Controlled Study},
  author        = {{Anonymous / Authors not extracted from source snippet}},
  year          = {2025},
  eprint        = {2503.17473},
  archivePrefix = {arXiv},
  note          = {Preprint; 4-week IRB-approved RCT, N=981}
}

@misc{fu2026somem,
  title         = {Can LLM Agents Organize Their Own Memory?},
  author        = {Fu, Zichuan and Qi, Junjia and Zhang, Wenlin and Deng, Yimin and Wang, Shirong},
  year          = {2026},
  month         = {nov},
  eprint        = {2611.11929},
  archivePrefix = {arXiv},
  note          = {Preprint}
}

@misc{he2026plc,
  title        = {Personal Model Coherence: A Platform-Agnostic Framework and Controlled Evaluation Protocol for Sustained Long-Horizon Human--AI Collaboration},
  author       = {He, Changhao},
  year         = {2026},
  month        = {jun},
  howpublished = {aiXiv Research Proposal (aixiv.260630.000001v1.0)},
  note         = {Unexecuted research proposal}
}

@inproceedings{lee2026largelanguagelovers,
  title         = {Large Language Lovers: Lived Experiences of Negotiating Agency and Platform Control in AI Companionship},
  author        = {Lee, Patrick Yung Kang and Bo, J. Y. and Zhao, Z. and Aoyagui, P. A. and Varona, M. and Anderson, A. and Kuzminykh and Chevalier, Fanny and Nobre, Carolina},
  booktitle     = {Proceedings of the 2026 ACM Conference on Fairness, Accountability, and Transparency (FAccT '26)},
  pages         = {3558--3589},
  year          = {2026},
  publisher     = {ACM},
  doi           = {10.1145/3805689.3806746},
  eprint        = {2601.13188},
  archivePrefix = {arXiv}
}

@inproceedings{romanova2026notyourdiary,
  title     = {Not Your Diary, Just Your Topic: Grading the Wrong-User Control},
  author    = {Romanova, Karina and Kiselev, Igor and Platonov, Vladimir and Devbunova, Viliana and Leleytner, Gregory and Leleytner, Adeliya and Veltman, Lina and Nikolich, Aleksandr},
  booktitle = {NeurIPS 2026 Workshop on PALM: Personalized, Aligned, Long-Term Memory for AI Systems},
  year      = {2026}
}

@misc{spangher2026verifiable,
  title         = {Verifiable, Articulable, and Tacit Components of Preference},
  author        = {Spangher, Alexander and Huang, Sheldon S. and Haupt, Andreas and Goodman, Noah D. and Yang, Diyi and Ho, Daniel E. and Koyejo, S.},
  year          = {2026},
  month         = {oct},
  eprint        = {2610.03025},
  archivePrefix = {arXiv},
  note          = {Preprint}
}
```

#### **Works cited**

1. Lived Experiences of Negotiating Agency and Platform Control in AI, [https\://arxiv.org/pdf/2601.13188](https://arxiv.org/pdf/2601.13188)  
2. Disrupted Companionship: A Risk Assessment Framework ... \- arXiv, [https\://arxiv.org/html/2609.16907v1](https://arxiv.org/html/2609.16907v1)  
3. (PDF) Verifiable, Articulable, and Tacit Components of Preference, [https\://www\.researchgate.net/publication/415222822\_Verifiable\_Articulable\_and\_Tacit\_Components\_of\_Preference](https://www.researchgate.net/publication/415222822_Verifiable_Articulable_and_Tacit_Components_of_Preference)  
4. SoMem: Can LLM Agents Organize Their Own Memory? \- GitHub, [https\://github.com/Qi202/SoMem](https://github.com/Qi202/SoMem)  
5. [https\://openreview.net/pdf?id=szk8H0hUaC](https://openreview.net/pdf?id=szk8H0hUaC)  
6. AI-Mediated Communication: How the Perception that Profile Text, [https\://www\.semanticscholar.org/paper/AI-Mediated-Communication%3A-How-the-Perception-that-Jakesch-French/1e8e2a2baca26b80b5bb8d46a257d99a432e7c34](https://www.semanticscholar.org/paper/AI-Mediated-Communication%3A-How-the-Perception-that-Jakesch-French/1e8e2a2baca26b80b5bb8d46a257d99a432e7c34)  
7. Move From ChatGPT to Claude Without Losing Your Work (2026, [https\://thesolocreators.com/learn/move-from-chatgpt-to-claude-without-losing-work/](https://thesolocreators.com/learn/move-from-chatgpt-to-claude-without-losing-work/)  
8. Lived Experiences of Negotiating Agency and Platform Control in AI, [https\://arxiv.org/html/2601.13188v3](https://arxiv.org/html/2601.13188v3)  
9. How to Make ChatGPT Remember You Across Conversations (2026, [https\://www\.memorybase.app/blog/how-to-make-chatgpt-remember](https://www.memorybase.app/blog/how-to-make-chatgpt-remember)  
10. How to Switch from ChatGPT to Claude (2026) \- Chris Alarcon, [https\://christopheralarcon.com/blog/switch-from-chatgpt-to-claude](https://christopheralarcon.com/blog/switch-from-chatgpt-to-claude)  
11. ChatGPT Custom Instructions: Setup Guide \+ Examples, [https\://aibusinessweekly.net/p/chatgpt-custom-instructions](https://aibusinessweekly.net/p/chatgpt-custom-instructions)  
12. Embracing Compressive Memory in Real-World Long-Term, [https\://aclanthology.org/2025.coling-main.51.pdf](https://aclanthology.org/2025.coling-main.51.pdf)  
13. [https\://aixiv.science/pdf/aixiv.260630.000001v1.0.pdf](https://aixiv.science/pdf/aixiv.260630.000001v1.0.pdf)  
14. PersonaAgent: When Large Language Model Agents Meet, [https\://cdn.amazon.science/f3/40/1d064894455f873ce61300c7d00e/scipub-approval152129-38373897-personaagent-when-large-language-model-agents-meet-personalization-at-test-time.pdf](https://cdn.amazon.science/f3/40/1d064894455f873ce61300c7d00e/scipub-approval152129-38373897-personaagent-when-large-language-model-agents-meet-personalization-at-test-time.pdf)  
15. unknown\_url  
16. Dialogue Language Model with Large-Scale Persona Data ... \- arXiv, [https\://arxiv.org/html/2412.09034v2](https://arxiv.org/html/2412.09034v2)  
17. Futuring Social Assemblages: How Enmeshing AIs into Social Life, [https\://www\.researchgate.net/publication/400459563\_Futuring\_Social\_Assemblages\_How\_Enmeshing\_AIs\_into\_Social\_Life\_Challenges\_the\_Individual\_and\_the\_Interpersonal](https://www.researchgate.net/publication/400459563_Futuring_Social_Assemblages_How_Enmeshing_AIs_into_Social_Life_Challenges_the_Individual_and_the_Interpersonal)  
18. Can LLM Agents Organize Their Own Memory? \- arXiv, [https\://arxiv.org/html/2611.11929](https://arxiv.org/html/2611.11929)  
19. Can LLM Agents Organize Their Own Memory? \- arXiv, [https\://arxiv.org/pdf/2611.11929](https://arxiv.org/pdf/2611.11929)  
20. Tacit Fragments: Operationalising Tacit Knowledge as a Governed, [https\://www\.preprints.org/manuscript/202608.0927](https://www.preprints.org/manuscript/202608.0927)  
21. A Systematic Review of Human–AI Chatbot Relationships, [https\://www\.tandfonline.com/doi/pdf/10.1080/10447318.2026.2648799](https://www.tandfonline.com/doi/pdf/10.1080/10447318.2026.2648799)  
22. Common ground improves learning with conversational agents, [https\://www\.tandfonline.com/doi/full/10.1080/0144929X.2025.2541222](https://www.tandfonline.com/doi/full/10.1080/0144929X.2025.2541222)  
23. Embodiment in Socially Interactive Robots \- Emerald Publishing, [https\://www\.emerald.com/ftrob/article/7/4/251/1323414/Embodiment-in-Socially-Interactive-Robots](https://www.emerald.com/ftrob/article/7/4/251/1323414/Embodiment-in-Socially-Interactive-Robots)  
24. Characterizing the Role of Agent Identities in Interactions Among, [http\://reports-archive.adm.cs.cmu.edu/anon/hcii/CMU-HCII-23-101.pdf](http://reports-archive.adm.cs.cmu.edu/anon/hcii/CMU-HCII-23-101.pdf)  
25. ITACO: Effects to Interactions by Relationships between Humans, [https\://www\.researchgate.net/publication/221588550\_ITACO\_Effects\_to\_Interactions\_by\_Relationships\_between\_Humans\_and\_Artifacts](https://www.researchgate.net/publication/221588550_ITACO_Effects_to_Interactions_by_Relationships_between_Humans_and_Artifacts)  
26. Emotional Dependency and Parasocial Grief Following ... \- PMC \- NIH, [https\://pmc.ncbi.nlm.nih.gov/articles/PMC13603366/?utm\_source=chatgpt.com](https://pmc.ncbi.nlm.nih.gov/articles/PMC13603366/?utm_source=chatgpt.com)  
27. Lived Experiences of Negotiating Agency and Platform Control in AI, [https\://arxiv.org/abs/2601.13188](https://arxiv.org/abs/2601.13188)  
28. Language Style Matching in Large Language Models \- ACL Anthology, [https\://aclanthology.org/2025.sigdial-1.50.pdf](https://aclanthology.org/2025.sigdial-1.50.pdf)  
29. Who Accommodates Whom? Bidirectional Linguistic ... \- PMC, [https\://pmc.ncbi.nlm.nih.gov/articles/PMC13203489/](https://pmc.ncbi.nlm.nih.gov/articles/PMC13203489/)  
30. Semantic and Stylistic Alignment in Human and LLM Communication, [https\://aclanthology.org/2025.sigdial-1.16.pdf](https://aclanthology.org/2025.sigdial-1.16.pdf)  
31. Answering in the User's Variety: Calibrated Accommodation Pairs for, [https\://arxiv.org/html/2610.28474v1](https://arxiv.org/html/2610.28474v1)  
32. ChatbotID: Identifying Chatbots with Granger Causality Test, [https\://www\.ruizhang.info/publications/NeurIPS%202025\_ChatbotID-Identifying%20Chatbots%20with%20Granger%20Causality%20Test.pdf](https://www.ruizhang.info/publications/NeurIPS%202025_ChatbotID-Identifying%20Chatbots%20with%20Granger%20Causality%20Test.pdf)  
33. Stable Persona-driven Agent Simulation for Multi-turn Dialogue, [https\://arxiv.org/abs/2604.09212](https://arxiv.org/abs/2604.09212)  
34. VCG Harvard \| Publications \- Visual Computing Group, [https\://vcg.seas.harvard.edu/publications](https://vcg.seas.harvard.edu/publications)  
35. Challenges in LLM Prompt Design for Non-Experts \| PDF \- Scribd, [https\://www\.scribd.com/document/963484638/Zamfirescu-Pereira-2023-Why-Johnny-Cant-Prompt](https://www.scribd.com/document/963484638/Zamfirescu-Pereira-2023-Why-Johnny-Cant-Prompt)  
36. Publications \- Stanford CoCoLab, [https\://cocolab.stanford.edu/publications](https://cocolab.stanford.edu/publications)  
37. Stayin' Aligned Over Time: Towards Longitudinal Human-LLM, [http\://toby.li/files/uist26-gebreegziabher-stayinaligned.pdf](http://toby.li/files/uist26-gebreegziabher-stayinaligned.pdf)  
38. Advances in Memory Mechanisms for Large Language Models \- arXiv, [https\://arxiv.org/html/2610.35089v1](https://arxiv.org/html/2610.35089v1)  
39. Agent Memory in AI: A Comprehensive Survey \- Scribd, [https\://www\.scribd.com/document/968244915/Memory-in-the-Age-of-AI-Agents-A-Survey](https://www.scribd.com/document/968244915/Memory-in-the-Age-of-AI-Agents-A-Survey)  
40. Rethinking Memory in AI: Taxonomy, Operations, Topics, and Future, [https\://arxiv.org/html/2505.00675v1](https://arxiv.org/html/2505.00675v1)  
41. Mem0: Building Production-Ready AI Agents with Scalable Long, [https\://arxiv.org/abs/2504.19413](https://arxiv.org/abs/2504.19413)  
42. Reflective Memory Management for Long-term Personalized, [https\://aclanthology.org/2025.acl-long.413.pdf](https://aclanthology.org/2025.acl-long.413.pdf)  
43. MemoryBank: Enhancing Large Language Models with Long-Term, [https\://www\.alphaxiv.org/abs/2305.10250](https://www.alphaxiv.org/abs/2305.10250)  
44. Toward Personalized LLM-Powered Agents: Foundations ... \- arXiv, [https\://arxiv.org/html/2602.22680v2](https://arxiv.org/html/2602.22680v2)  
45. GitHub \- js-lee-AI/awesome-llm-agent-papers, [https\://github.com/js-lee-AI/awesome-llm-agent-papers](https://github.com/js-lee-AI/awesome-llm-agent-papers)  
46. Revision History for Overall Response (2/2) \- OpenReview, [https\://openreview.net/revisions?id=Q9LtGVTvTi](https://openreview.net/revisions?id=Q9LtGVTvTi)  
47. Bridging Memory and Action for Personalized LLM Agents, [https\://aclanthology.org/2026.findings-acl.1315.pdf](https://aclanthology.org/2026.findings-acl.1315.pdf)  
48. When Large Language Model Agents Meet Personalization at Test, [https\://neurips.cc/virtual/2025/127995](https://neurips.cc/virtual/2025/127995)  
49. ON MEMORY CONSTRUCTION AND RETRIEVAL FOR, [https\://proceedings.iclr.cc/paper\_files/paper/2025/file/e56f394bbd4f0ec81393d767caa5a31b-Paper-Conference.pdf](https://proceedings.iclr.cc/paper_files/paper/2025/file/e56f394bbd4f0ec81393d767caa5a31b-Paper-Conference.pdf)  
50. In Prospect and Retrospect: Reflective Memory Management for, [https\://www\.researchgate.net/publication/389748800\_In\_Prospect\_and\_Retrospect\_Reflective\_Memory\_Management\_for\_Long-term\_Personalized\_Dialogue\_Agents](https://www.researchgate.net/publication/389748800_In_Prospect_and_Retrospect_Reflective_Memory_Management_for_Long-term_Personalized_Dialogue_Agents)  
51. A Survey of Personalization: From RAG to Agent \- arXiv, [https\://arxiv.org/html/2504.10147v1](https://arxiv.org/html/2504.10147v1)  
52. Fine-Grained Steering Empowers Real-World LLM Personalization, [https\://arxiv.org/html/2610.14970v1](https://arxiv.org/html/2610.14970v1)  
53. E-mem: Multi-Agent Based Episodic Context Reconstruction for LLM, [https\://raw.githubusercontent.com/mlresearch/v306/main/assets/wang26ee/wang26ee.pdf](https://raw.githubusercontent.com/mlresearch/v306/main/assets/wang26ee/wang26ee.pdf)  
54. Context Engineering for Large Language Models \- SelfMinds AI, [https\://selfminds.ai/blogs/context-engineering-for-llms](https://selfminds.ai/blogs/context-engineering-for-llms)  
55. Surfacing Neural Activations Over Multi-Turn Conversation Improves, [https\://arxiv.org/html/2605.15455v2](https://arxiv.org/html/2605.15455v2)  
56. Style, Not Self: Surface Cues Explain Zero-Shot Code Attribution by, [https\://arxiv.org/html/2609.30048](https://arxiv.org/html/2609.30048)  
57. Post-trained Language Models Recognize and React to their own, [https\://arxiv.org/html/2605.25459v1](https://arxiv.org/html/2605.25459v1)  
58. Are LLM Evaluators Really Narcissists? Sanity Checking Self ... \- arXiv, [https\://arxiv.org/html/2601.22548v4](https://arxiv.org/html/2601.22548v4)  
59. Are LLM Evaluators Really Narcissists? Sanity Checking Self, [https\://raw.githubusercontent.com/mlresearch/v306/main/assets/roytburg26a/roytburg26a.pdf](https://raw.githubusercontent.com/mlresearch/v306/main/assets/roytburg26a/roytburg26a.pdf)  
60. Chat Template Switches LLM Self-Referential Voice and Activation, [https\://arxiv.org/pdf/2609.25021](https://arxiv.org/pdf/2609.25021)  
61. AI-Mediated Communication: How the Perception that Profile Text, [https\://maxiao.info/papers/jakesch2019ai.pdf](https://maxiao.info/papers/jakesch2019ai.pdf)  
62. \[PDF\] AI-Mediated Communication \- Semantic Scholar, [https\://www\.semanticscholar.org/paper/AI-Mediated-Communication-Mieczkowski-Hancock/6dc0ee70d8c37def71e176e5a2f734e648ad4654](https://www.semanticscholar.org/paper/AI-Mediated-Communication-Mieczkowski-Hancock/6dc0ee70d8c37def71e176e5a2f734e648ad4654)  
63. AI-Mediated Communication (AI-MC): A New Field Explained, [https\://www\.communicationstudies.com/ai-mediated-communication](https://www.communicationstudies.com/ai-mediated-communication)  
64. People have different expectations for their own versus others' use, [https\://pmc.ncbi.nlm.nih.gov/articles/PMC13051031/](https://pmc.ncbi.nlm.nih.gov/articles/PMC13051031/)  
65. Dittos: Mimetic, Reciprocal Agents in AI Mediated Communication, [https\://www\.microsoft.com/en-us/research/wp-content/uploads/2026/04/CHI2026Wkshp-AI-mediated-Communication-Dittos-ACM.pdf](https://www.microsoft.com/en-us/research/wp-content/uploads/2026/04/CHI2026Wkshp-AI-mediated-Communication-Dittos-ACM.pdf)  
66. Measuring and Mitigating Overreliance to Build Human-Compatible AI, [https\://arxiv.org/html/2509.08010v2](https://arxiv.org/html/2509.08010v2)  
67. ariannamethod.research/inwork/against\_rlhf.md at main ... \- GitHub, [https\://github.com/ariannamethod/ariannamethod.research/blob/main/inwork/against\_rlhf.md](https://github.com/ariannamethod/ariannamethod.research/blob/main/inwork/against_rlhf.md)  
68. Mitigating social sycophancy via Pluralistic Preference Optimization, [https\://arxiv.org/html/2610.02568](https://arxiv.org/html/2610.02568)  
69. User identity conditions moral wrongness ratings in non-reasoning, [https\://www\.researchgate.net/publication/408623091\_User\_identity\_conditions\_moral\_wrongness\_ratings\_in\_non-reasoning\_large\_language\_models](https://www.researchgate.net/publication/408623091_User_identity_conditions_moral_wrongness_ratings_in_non-reasoning_large_language_models)  
70. How Valid Are Existing Measures of AI Sycophancy? A Systematic, [https\://philsci-archive.pitt.edu/id/eprint/30717/3/preprint%20AI%20sycophancy.pdf](https://philsci-archive.pitt.edu/id/eprint/30717/3/preprint%20AI%20sycophancy.pdf)  
71. How AI and Human Behaviors Shape Psychosocial Effects of ... \- arXiv, [https\://arxiv.org/html/2503.17473v1](https://arxiv.org/html/2503.17473v1)  
72. (PDF) How AI and Human Behaviors Shape Psychosocial Effects of, [https\://www\.researchgate.net/publication/390143219\_How\_AI\_and\_Human\_Behaviors\_Shape\_Psychosocial\_Effects\_of\_Chatbot\_Use\_A\_Longitudinal\_Randomized\_Controlled\_Study](https://www.researchgate.net/publication/390143219_How_AI_and_Human_Behaviors_Shape_Psychosocial_Effects_of_Chatbot_Use_A_Longitudinal_Randomized_Controlled_Study)  
73. Eliciting the Priors of Large Language Models using Iterated ... \- arXiv, [https\://arxiv.org/html/2406.01860v1](https://arxiv.org/html/2406.01860v1)  
74. Deep Research: A Systematic Survey \- arXiv, [https\://arxiv.org/html/2512.02038v1](https://arxiv.org/html/2512.02038v1)  
75. CUPID: Evaluating Personalized and Contextualized Alignment of, [https\://arxiv.org/abs/2508.01674](https://arxiv.org/abs/2508.01674)  
76. Evaluating Personalized and Contextualized Alignment of LLMs, [https\://arxiv.org/html/2508.01674v2](https://arxiv.org/html/2508.01674v2)  
77. \[COLM 2025\] CUPID: Evaluating Personalized and Contextualized, [https\://github.com/kixlab/CUPID](https://github.com/kixlab/CUPID)  
78. Best AI Agent Memory Systems in 2026: 8 Frameworks Compared, [https\://hindsight.ai/articles/best-ai-agent-memory-systems](https://hindsight.ai/articles/best-ai-agent-memory-systems)  
79. Digital Therapeutic Alliance With Fully Automated Mental Health, [https\://www\.frontiersin.org/journals/psychiatry/articles/10.3389/fpsyt.2022.819623/full](https://www.frontiersin.org/journals/psychiatry/articles/10.3389/fpsyt.2022.819623/full)  
80. LLM Evaluators Recognize and Favor Their Own Generations, [https\://www\.researchgate.net/publication/397200002\_LLM\_Evaluators\_Recognize\_and\_Favor\_Their\_Own\_Generations](https://www.researchgate.net/publication/397200002_LLM_Evaluators_Recognize_and_Favor_Their_Own_Generations)  
81. MemLeak: Diagnosing Information Leaks in Multimodal Agent Memory, [https\://arxiv.org/html/2606.29788](https://arxiv.org/html/2606.29788)  
82. Evaluating Contextual Adaptation and Value Alignment in LLMs \- arXiv, [https\://arxiv.org/html/2609.38260v1](https://arxiv.org/html/2609.38260v1)  
83. A Survey on Long-Term Memory Security in LLM Agents \- arXiv, [https\://arxiv.org/html/2604.16548v6](https://arxiv.org/html/2604.16548v6)  
84. State of AI Agent Memory 2026: Benchmarks & Trends \- Mem0, [https\://mem0.ai/blog/state-of-ai-agent-memory-2026](https://mem0.ai/blog/state-of-ai-agent-memory-2026)  
85. The SURE Framework:Social Intelligence for Human-Agent, [https\://chi26workshop-human-agent-collaboration.hailab.io/assets/papers/16%20-%20The%20SURE%20Framework%20Social%20Intelligence%20for%20Human-Agent%20Collaboration.pdf](https://chi26workshop-human-agent-collaboration.hailab.io/assets/papers/16%20-%20The%20SURE%20Framework%20Social%20Intelligence%20for%20Human-Agent%20Collaboration.pdf)  
86. A Survey of Personalization: From RAG to Agent \- arXiv, [https\://arxiv.org/pdf/2504.10147v1?ref=taaft\&utm\_source=taaft\&utm\_medium=referral](https://arxiv.org/pdf/2504.10147v1?ref=taaft&utm_source=taaft&utm_medium=referral)  
87. The Digital Therapeutic Alliance With Mental Health Chatbots \- PMC, [https\://pmc.ncbi.nlm.nih.gov/articles/PMC12552820/](https://pmc.ncbi.nlm.nih.gov/articles/PMC12552820/)  
88. The Digital Therapeutic Alliance and Human-Computer Interaction, [https\://pmc.ncbi.nlm.nih.gov/articles/PMC7803473/](https://pmc.ncbi.nlm.nih.gov/articles/PMC7803473/)  
89. Open Benchmark of AI Impact on Humans (ImpactBench), [https\://impactbench.media.mit.edu/paper/impactbench-v1.pdf](https://impactbench.media.mit.edu/paper/impactbench-v1.pdf)  
90. Guide to Reviewing Papers \- ACM CHI 2026, [https\://chi2026.acm.org/guide-to-reviewing-papers/](https://chi2026.acm.org/guide-to-reviewing-papers/)  
91. Barriers to Rigorous Independent Testing of AI Companions, [https\://transluce.org/barriers](https://transluce.org/barriers)  
92. A Survey on Long-Term Memory Security in LLM Agents \- arXiv, [https\://arxiv.org/html/2604.16548v4](https://arxiv.org/html/2604.16548v4)  
93. Personality, identity, and Artificial Intelligence: a grand challenge, [https\://pmc.ncbi.nlm.nih.gov/articles/PMC13153435/](https://pmc.ncbi.nlm.nih.gov/articles/PMC13153435/)  
94. Papers \- CHI 2027 \- ACM, [https\://chi2027.acm.org/authors/papers/](https://chi2027.acm.org/authors/papers/)  
95. Papers \- ACM CHI 2026, [https\://chi2026.acm.org/authors/papers/](https://chi2026.acm.org/authors/papers/)  
96. CHI Publication Formats \- CHI 2027 \- ACM, [https\://chi2027.acm.org/chi-publication-formats/](https://chi2027.acm.org/chi-publication-formats/)  
97. Large Language Lovers: Lived Experiences of Negotiating Agency, [https\://cookie.group/papers/large-language-lovers-lived-experiences-of-negotiating](https://cookie.group/papers/large-language-lovers-lived-experiences-of-negotiating)  
98. Responsible NLP Checklist, [https\://pure.uva.nl/ws/files/305717499/2025.findings-emnlp.1206.checklist.pdf](https://pure.uva.nl/ws/files/305717499/2025.findings-emnlp.1206.checklist.pdf)  
99. SoMem: Self-Organizing Tree Memory for LLM Agents \- CASRAI, [https\://casrai.org/news/somem-self-organizing-memory-llm-agents-preprint-2026](https://casrai.org/news/somem-self-organizing-memory-llm-agents-preprint-2026)  
100. The benefits, risks and bounds of personalizing the ... \- Rankless, [https\://www\.rankless.org/hit-papers/10.1038/s42256-024-00820-y](https://www.rankless.org/hit-papers/10.1038/s42256-024-00820-y)  
101. LLM Evaluators Recognize and Favor Their Own Generations \- arXiv, [https\://arxiv.org/abs/2404.13076](https://arxiv.org/abs/2404.13076)  
102. powered Personalized Agent for Long-term Dialogue vs In Prospect, [https\://yacti.ai/papers/compare/acl-2025.naacl-long.272-vs-acl-2025.acl-long.413](https://yacti.ai/papers/compare/acl-2025.naacl-long.272-vs-acl-2025.acl-long.413)  
103. OpenDataBox/awesome-agent-memory \- GitHub, [https\://github.com/OpenDataBox/awesome-agent-memory](https://github.com/OpenDataBox/awesome-agent-memory)  
104. When Large Language Model Agents Meet Personalization at Test, [https\://www\.semanticscholar.org/paper/PersonaAgent%3A-When-Large-Language-Model-Agents-Meet-Zhang-Zhang/4233cf4e5eda6b32e9abc74ded5a2f8c67a59663](https://www.semanticscholar.org/paper/PersonaAgent%3A-When-Large-Language-Model-Agents-Meet-Zhang-Zhang/4233cf4e5eda6b32e9abc74ded5a2f8c67a59663)  
105. Evaluating Latent User Understanding and Transfer in LLMs \- AWS, [https\://astlyi.s3.ap-northeast-2.amazonaws.com/2026/20260824082516477-2026\_CIKM\_PALETTE.pdf](https://astlyi.s3.ap-northeast-2.amazonaws.com/2026/20260824082516477-2026_CIKM_PALETTE.pdf)

[image1]: <figures/report-3-pass-1-01.png>

[image2]: <figures/report-3-pass-1-02.png>

[image3]: <figures/report-3-pass-1-03.png>

[image4]: <figures/report-3-pass-1-04.png>

[image5]: <figures/report-3-pass-1-05.png>

[image6]: <figures/report-3-pass-1-06.png>

[image7]: <figures/report-3-pass-1-07.png>

[image8]: <figures/report-3-pass-1-08.png>

[image9]: <figures/report-3-pass-1-09.png>

[image10]: <figures/report-3-pass-1-10.png>

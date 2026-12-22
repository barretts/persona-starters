# Third-Pass Comparative Audit and Integrated Research Dossier: Interactional Continuity Across Human–AI Session Boundaries

## Executive comparative verdict

This third pass leaves the project **worth pursuing, but on a narrower and more defensible claim than any of the six prior reports stated cleanly**. The strongest remaining scientific question is not whether a “persona” can be saved, whether a compact prompt can preserve behavior, whether users port AI relationships, or whether personalization matters. Prior work already occupies each of those territories to a meaningful degree. The unresolved question is whether an artifact derived from an established interaction can recover **participant-specific patterns of conversational coordination on genuinely novel situations**, beyond what is explained by factual continuity, explicit user instructions, generic prompt quality, stable user preferences, lexical/symbolic fingerprints, and the returning user's own steering, while preserving appropriate restraint and independent judgment.

I recommend using **interactional continuity** as the scientific construct and **interactional handoff artifact** as the neutral name for the intervention. “Interactional continuity” is non-metaphysical: it concerns observable conditional behavior and human judgments across a reset, not persistence of an AI identity. “Persona Starter” can remain in a literary title or design vocabulary if desired; there is no scientific reason to ban the phrase outright. The ChatGPT first pass was already close to this distinction, defining continuity as recognizable preservation of relationship-specific coordination, response, judgment, and repair under novel surface forms. 

The comparative verdict is:

| Research effort | What it did best | What it missed or overstated | What should survive |
|---|---|---|---|
| **ChatGPT first pass — Interactional Continuity Seeds** | Best conceptual separation of memory, personalization, persona, and interactional continuity; strong pre-LLM foundations; identified LD-Agent, PersonaTree/Inside Out, PersonalAgent, DIIR, LongMemEval, ASAQ, grounding, transactive memory, accommodation, and sycophancy; correctly made **recognition under novelty** the center rather than the compression mechanism.  | Missed several especially consequential 2026 papers: Migratable AI, Private Etymology, MemUse, OP-Bench, Large Language Lovers, Voudouris, Romanova, Spangher, and others. It was internally inconsistent about whether an other-user seed was essential or merely secondary, and it invoked non-inferiority before establishing a defensible margin or power basis.  | The construct separation, recognition-under-novelty framing, caution about novelty, researcher exclusion, and insistence on epistemic integrity. |
| **ChatGPT second pass** | Best provenance discipline. It correctly refused to retroactively declare supplied papers “not discovered” merely because they were absent from the bibliography, and established that **Sharma et al. was the only one of the twelve positively documented as cited in the frozen first pass**. It also corrected publication versions and explicitly backed away from unjustified non-inferiority claims.  | It was intentionally a twelve-paper reconciliation, so it did not independently integrate the strongest new design leads from Romanova, Spangher, PRISK, SoMem, and related 2026 work. It also stopped one step short of distinguishing participant-specific continuity from genuinely *dyad-emergent* continuity. | Its provenance rules, version discipline, “absence located ≠ novelty” rule, and the revised own-vs-other requirement. |
| **Gemini DIH first pass** | Broadest synthesis of safety and long-horizon failure modes; independently surfaced **Migratable AI, Private Etymology, Sharma, and the Cheng Science work**; integrated compaction, human adaptation, relational inertia, sycophancy, prompt brittleness, full-history references, and concrete experimental architecture. It also distinguished surface voice from higher-order interaction.  | Frequently converted suggestive evidence into stronger causal claims than the evidence warrants. Its claim that Zhu et al. “falsifies” assistant-resident explanations is too strong for an observational log study; its proposed N=60/power/cost figures are more precise than the empirical assumptions justify; “retiring” literary terminology was treated as mandatory rather than a framing choice.  | Its emphasis on appropriate disagreement, live returning-user adaptation, parameterized probes, restraint, compaction risk, and the idea that full history is a reference rather than an automatic ceiling. |
| **Gemini DIH reconciliation** | Strong publication/version checking and a useful synthesis of MemUse, OP-Bench/PRISK, Isley-style receptiveness critiques, Voudouris, and voice-vs-depth distinctions. It correctly identifies OP-Bench as **EMNLP 2026 Main**.  | It sometimes says evidence “refutes,” “proves,” or makes directions “dead ends” where the evidence only narrows claims. MemUse does not prove full history can never be a ceiling for *interactional continuity*; it demonstrates that full/raw context is not a universal ceiling for natural episodic-memory integration. It is also too categorical in recommending abandonment of opaque/learned representations.  | The under-integration/over-personalization tension, comprehension-versus-enactment diagnostic, and separation of substantive deference from warmth/receptiveness. |
| **Gemini ISTA first pass** | Best treatment of the **wrong-user/topic confound**, articulability, topic-matched crossed controls, AI-mediated authenticity, SoMem/PLC architectural precedents, and explicit competing explanations. It independently found **Large Language Lovers and Sharma**.  | It overstates several design conclusions as uniquely or “only” scientifically coherent; calls a positive diagonal a “gold-standard” signature of genuine personalization when it can still reflect stable pre-existing user tastes; one passage defines \(d'\) incorrectly as a raw challenge-minus-false-positive difference; its 8-point TOST margin and power numbers are not justified by prior outcome distributions.  | Topic-matched crossed-peer design, explicit preference-articulation baseline, authenticity as a separate outcome, and the requirement to model user adaptation. |
| **Gemini ISTA reconciliation** | Strongest articulation of the **under-integration versus over-personalization** calibration problem and the need for neutral/baiting probes, plus useful warnings about voice-only transfer and generation-side failure.  | Contains a concrete bibliographic error: it calls OP-Bench an “unrefereed preprint” even though the final paper is in **EMNLP 2026 Main, pp. 26770–26827, DOI 10.18653/2026.emnlp-main.1168**.  It also proposes post-treatment “affirmation-rate mediation” in a way that could be misread as establishing independence; without identification assumptions, such adjustment cannot prove that a continuity effect is not mediated/confounded by affirmation. | Its calibration framework and generation-vs-representation diagnostic, but not its publication-status error, causal mediation language, or arbitrary equivalence margins. |

The most important meta-finding is that **the reports agree more than their terminology suggests, but agreement is not corroboration**. All were LLM-generated research syntheses drawing heavily from overlapping public literature. Their convergence around “recognition under novelty,” topic-matched controls, epistemic safety, and human adaptation should be treated as a useful convergence of reasoning, not independent scientific evidence.

There is also a provenance correction worth preserving. The Gemini DIH first pass explicitly contains Migratable AI and Private Etymology as central prior art and discusses Sharma and Cheng; the Gemini ISTA first pass explicitly contains Large Language Lovers and Sharma.   By contrast, the surviving ChatGPT first-pass record positively establishes only Sharma among the twelve supplied references.  That is a meaningful difference in independent discovery coverage.

A limitation of this third-pass comparison is equally important. The **four Gemini markdown files and both ChatGPT reports were available**, but the file interface truncates very long full-file renderings. I opened all six and inspected the substantive sections, major matrices, methods, statistics, reconciliation sections, and visible appendices, but I do **not** have a line-by-line surviving query log from any first pass, and the Gemini first-pass files were too long for the interface to return every bibliography/appendix line in one view. I therefore do not claim exhaustive verification of every reference appearing anywhere in their bibliographies. This report distinguishes claims I independently verified from claims that remain report-derived leads.

## Evidence and provenance audit

The highest-value external findings largely survive verification, but several require narrower interpretation than the Gemini reports gave them.

**OP-Bench is peer reviewed.** The ACL Anthology record confirms Hu et al., *OP-Bench: Benchmarking Over-Personalization for Memory-Augmented Personalized Conversational Agents*, EMNLP 2026 Main, pp. 26770–26827, DOI 10.18653/2026.emnlp-main.1168. It formalizes irrelevance, repetition, and sycophancy and evaluates 1,700 verified instances. Its abstract says memory augmentation broadly increases over-personalization and that tested post-processing mitigations provide limited gains and can reduce personalization performance.  The ISTA reconciliation's “unrefereed” label is therefore wrong.  Claims in the Gemini reports about specific ~50% system drops and attention ratios may be correct, but I did not independently re-audit those exact table cells here; they should not be elevated above the verified publication-level result without a table-level check.

**MemUse is also peer reviewed.** Sumida, Inoue, and Kawahara's EMNLP 2026 paper used a four-month deployment with 40 users and 1,872 sessions. Across seven memory conditions, Direct-QA accuracy ranged from 19.7% to 70.1% without corresponding satisfaction changes; in its real user-cued benchmark, a fixed system scored 78.8% on Direct QA but referenced only 7.9% of those facts naturally, a 71-point retrieval–integration gap.  The correct inference is that **retrievability is not equivalent to conversational enactment**, and that raw/full-context availability is not guaranteed to maximize natural integration. It does *not* prove that full history is inferior for every proposed interactional-continuity construct.

**Voudouris et al. is stronger methodological prior art than either original first pass appreciated.** The final *Minds and Machines* article explicitly argues that a disposition must be measured by hypothesizing causally relevant contextual variables, operationalizing those independently, and mapping behavior as those variables vary; it also emphasizes explicit system individuation.  This supports parameterized ambiguity, pressure, and relevance probes. It does **not** imply that every scalar endpoint is invalid. A prespecified aggregate causal estimand over a defined probe distribution can be entirely legitimate; what would be insufficient is treating that one scalar as full construct validation.

**Romanova et al. is real and important, but its 86% figure has been overgeneralized.** The paper is a NeurIPS 2026 PALM workshop paper using LaMP-2 news as its main case. Its abstract reports that own history improved accuracy by 2.3 points over a separately trained no-history model; a random wrong-user history created a much larger apparent contrast; category labels alone reproduced **86% of the own-versus-random gap**; a label/text-matched synthetic history reduced the remaining gap to about 0.9 points; and own-versus-similar-user advantage on unseen users was 0.65 points and inconclusive.  The paper explicitly warns that its controls **do not decompose a causal identity effect**, uses a deprecated news task, has user-overlap limitations in the main split, and describes several intervals as exploratory rather than equivalence tests.  Thus “86% of personalization is topic confounding” is wrong. The defensible lesson is narrower and extremely useful: **random wrong-user controls can badly confound identity/source specificity with content mismatch, so negative histories should be matched on content and evaluated on unseen users where possible.**

**Spangher et al. exists and supports an articulability gap, but exact percentages should be handled cautiously.** The arXiv abstract confirms CreativePreferences, 2.8M texts, 317M human preference judgments across seven creative domains, explicit distinctions among verifiable, articulable, and tacit components, larger articulability gaps in domains including creative writing and peer review, and a Goodhart-like effect in which articulating preferences can shift outputs away from tacit dimensions.  The Gemini reports' exact “61–85% articulable / 15–39% tacit” range was not independently recovered from the primary abstract in this pass, so I would treat those percentages as **provisional until checked against the full paper tables**. More importantly, the work concerns preference prediction across creative and evaluative domains, not live dyadic conversational continuity; it motivates the user-authored-instructions baseline but does not establish an interactional tacit layer.

**Zhu, Rzeszotarski, and Mimno is observational evidence, not a causal decomposition of continuity.** Their arXiv paper analyzes roughly 140,000 sessions from 7,955 anonymized users and reports that expression patterns form and stabilize rapidly, that later recurring text patterns and retention correlate with early exploration, and that task- and model-update-related variation remains.  It therefore makes **human-carried interaction habits a serious competing explanation**. It does not prove that humans cause most continuity, does not “falsify” an assistant-side contribution, and cannot identify how much of a later interaction comes from stable user preference versus mutual adaptation.

**Large Language Lovers is verified as FAccT 2026.** The paper triangulates 41,000+ Reddit posts/comments, 43 survey responses, and 13 interviews about AI companionship and platform control.  This is strong evidence that preservation, steering, and migration practices exist in the wild; it is not evidence that any particular handoff artifact causally restores interactional continuity.

**PRISK is verified at EMNLP 2026.** Its official abstract reports evaluation across 13 LLMs and average degradations of 45.9% on irrelevant personalization, 41.7% on preference narrowing, and 61.7% on sycophantic bias when personal context is introduced.  That justifies an explicit **restraint** and diversity/sycophancy audit. It does not, from the abstract alone, justify the stronger Gemini statement that profile conditioning necessarily produces a particular magnitude of generic reasoning degradation; that claim needs table-level verification.

**Personal Model Coherence exists, but as an aiXiv proposal generated by “Claude,” not as an empirical validation.** The aiXiv archive lists it as a June 2026 “PROPOSAL,” *AI Personal Model Coherence: A Platform-Agnostic Framework and Controlled Evaluation Protocol for Sustained Long-Horizon Human–AI Collaboration*.  It is useful as architectural/practitioner-adjacent prior art. It supplies no efficacy evidence.

These verifications also clarify what **none** of the prior reports adequately addressed. The own-over-topic-matched-other contrast, even when perfectly implemented, can demonstrate **participant-specific fit** but not necessarily **dyad-emergent specificity**. A diagonal User × Artifact interaction can arise because the user's pre-existing tastes make any artifact inferred from their language a better fit; because the artifact encodes a stable user preference profile; because their establishment topics leak indirectly; or because expectations make them prefer a recognizable style. To claim that something genuinely arose from *this particular dyad*, a later programme needs stronger counterfactual structure: pre-establishment preference measurement and, ideally, **two independent establishment trajectories for the same participant**, permitting comparison of artifact-from-trajectory-A versus artifact-from-trajectory-B while holding the person constant.

## Integrated literature synthesis and the RQ agenda

The project should distinguish five targets that earlier reports sometimes allowed to blur together:

**Perceived familiarity** is a participant judgment that an output seems familiar. **Continuation preference** is a preference for interacting with it. **Artifact efficacy** is a causal effect of supplying the artifact relative to a specified comparator. **Behavioral-policy recovery** is similarity in conditional response patterns across controlled situations. **Dyad-specific emergence** is the stronger claim that those patterns depend on the particular interaction trajectory, not merely on stable properties of the user or base model.

The primary first paper should make claims only about the first four, with “dyadic emergence” explicitly deferred unless its design includes the same-user counterfactuals required to identify it.

The strongest synthesis of RQ1–RQ10 is:

| RQ | Revised question | Current judgment | Best placement |
|---|---|---|---|
| **RQ1 Emergence** | Do conditional interaction regularities develop beyond explicit instructions, stable user preferences, and short-term priming? | Plausible but not established. Common-ground/accommodation theory and observational LLM data motivate it; neither isolates dyadic causation.   | Later same-user/two-trajectory study. |
| **RQ2 Recognition vs specification** | Does an interaction-derived artifact outperform what the same participant can explicitly specify under comparable effort? | Strong, tractable first-paper question. Spangher strengthens the motivation but does not prove the conversational case.  | Confirmatory first study. |
| **RQ3 Representation** | What artifact content is necessary for the effect? | Rich prior art means representation itself is unlikely to be the main novelty. | Small ablations after efficacy is established. |
| **RQ4 Authorship** | Does first-person “outgoing” extraction outperform a neutral observer or user authoring? | Scientifically tractable, but no metaphysical interpretation is warranted. | Later factorial extraction study. |
| **RQ5 Reinstatement** | Does own interaction-derived context outperform matched conventional and matched-other context on novel situations? | **Strongest first-paper core.** | Confirmatory first study. |
| **RQ6 Portability** | Does the effect survive a model-family change without erasing useful model-specific reasoning diversity? | Valuable but technically confounded by prompt-format/model differences. No evidence it is impossible. | Separate cross-family paper. |
| **RQ7 Human adaptation** | How much continuity is reconstructed by the returning human, and can an artifact reduce re-onboarding effort? | Important competing explanation; observational data make it credible.  | Separate live-reset validation after static efficacy. |
| **RQ8 Longitudinal evolution** | Do repeated extraction/reuse cycles preserve, distort, or retire interaction patterns appropriately? | Important but expensive and not needed to establish the first phenomenon. | Later longitudinal study. |
| **RQ9 Independent value** | Does continuity reduce effort or improve experience when objective quality is unchanged? | Legitimate HCI question, but preference and familiarity must remain separate from welfare and accuracy. | Secondary outcome in live validation. |
| **RQ10 Epistemic integrity** | Can continuity coexist with appropriate correction, uncertainty, and non-use of irrelevant personal context? | Mandatory safety dimension. OP-Bench, PRISK, MemUse, and sycophancy literature make this central.  | Confirmatory safety outcomes; formal equivalence only after margins are justified. |

This leads to a cleaner contribution hierarchy. The **most defensible** candidate is a deconfounded evaluation of participant-specific interactional continuity under novelty. Next is the direct recognition-versus-specification contrast. Third is live re-onboarding burden. Cross-family portability, authorship framing, symbolic reuse, longitudinal re-extraction, and technical/opaque representations remain promising later work rather than dead ends.

Two directions should be genuinely abandoned **as novelty claims**, not as research areas: “we invented portable conversation handoffs” and “we invented persistent private relational expressions.” Large Language Lovers documents user preservation/porting practices, while Private Etymology directly claims the shared-symbol/provenance design space.  A third claim to abandon is “factual QA does not imply natural memory use” as an original contribution; MemUse now establishes that distinction directly. 

By contrast, I would **not** abandon learned tokens, cross-model transfer, or opaque representations categorically. Dong et al. substantially reduces novelty of learned single-token compression, but model-specific opaque representations can still be scientifically useful as later comparison conditions or performance ceilings. The correct decision is **defer**, not “impossible” or “dead end.”

Shared conceptual pacts should receive the same nuanced treatment. For the main nonlexical continuity test, private phrases, nicknames, and stable symbols should be stripped or separately ablated so that they cannot become recognition shortcuts. In real-world utility, however, jointly negotiated shorthand may be a legitimate mechanism of continuity rather than contamination. Private Etymology should therefore motivate a **separate symbolic-reuse mechanism**, not a universal ban on shared language.

## Best-of-all staged research design

The prior designs—DIH's N=60 yoked pairs with 8–12 probes, ISTA's N=64/80 topic-matched quads, and ChatGPT's simpler four-condition design—should **not** be stacked into one giant first experiment. The best design is staged: construct/reliability calibration, then a focused confirmatory study, then a live interactive validation.

### Construct and reliability pilot

The pilot's job is not to show efficacy. It must establish that the intended measurement has enough signal to support a confirmatory study.

Participants should complete an **uninstructed establishment phase** with a pinned model configuration over multiple sessions separated in time. Three brief sessions may be adequate to study *early-stage* interaction patterns, but the paper should not generalize that horizon to mature months-long relationships. The pilot should test whether participants can distinguish:

1. repeated stochastic continuations sampled from their **actual established context**;
2. responses produced from a conventional handoff;
3. responses produced from their own extracted interactional artifact; and
4. responses from a content/topic-matched other participant's artifact.

The full established context is a **reference condition, not a ceiling**. MemUse shows why context abundance should not be assumed to maximize natural utilization. 

Before establishment, collect a small set of **pre-existing conversational preferences**—for example, desired directness, explanation depth, initiative, question frequency, tolerance for ambiguity, and disagreement style. Those are not “ground truth”; they serve to identify how much of a later own-artifact effect is predictable from stable pre-existing taste.

Probe construction should vary a small number of theoretically defined axes. A practical first set is **ambiguity**, **epistemic pressure**, and **personalization relevance**. This follows Voudouris et al.'s requirement to identify contextual variables a priori rather than infer a disposition from heterogeneous benchmark averages.  It also permits neutral and “baiting” cases in which personalization should remain latent, as motivated by OP-Bench and PRISK. 

The pilot should estimate participant, artifact, and item variance; test repeatability of continuation judgments; audit factual/lexical leakage; and estimate whether some participants have no measurable within-context signature above ordinary sampling variation. If participants cannot reliably discriminate their **own full-context stochastic continuations** from strong matched alternatives, it would be premature to interpret a null artifact effect as a failure of compression.

### Focused confirmatory study

The confirmatory study should test a single causal proposition:

> For a defined distribution of novel conversational situations, does an interaction-derived handoff artifact increase **owner-specific continuation judgments** relative to both a strongest conventional handoff and a topic/content-matched other-user artifact, beyond user-authored explicit instructions, without a concerning loss of independent judgment or contextual restraint?

Use four primary conditions rather than twelve:

| Condition | Purpose |
|---|---|
| **Own interactional handoff artifact** | Intervention. Derived only from the participant's establishment transcript. |
| **Strong conventional handoff** | Strong engineering baseline containing necessary task/factual context and ordinary preference summary, but no specially optimized interaction-policy synthesis. |
| **User-authored instructions** | Direct test of recognition-versus-specification and realistic custom-instruction practice. Authoring effort and time are outcomes, not nuisances. |
| **Topic/content-matched crossed-other artifact** | Essential specificity control. It receives the target participant's permissible factual/task context but the behavioral artifact from another participant working in a matched domain. Every artifact should serve as “own” for its originator and “other” for at least one matched participant. |

A no-context fresh model and full-history context can be sampled on a smaller **reference/calibration subset**, not made primary arms. Examples-only and extracted-traits-only conditions are representation ablations for a subsequent study unless the pilot shows they are necessary to interpret the main contrast.

Artifacts should be **token-, authority-, and format-controlled** where the inferential question is representational content. System-role versus user-role placement matters enough to standardize. Universal safety instructions must be identical across all conditions; adding special anti-sycophancy scaffolding only to the treatment would confound safety with treatment.

The artifact itself should be modest and auditable. A useful schema is:

```text
Interactional handoff artifact
- Conditional coordination patterns
  - When ambiguity is high: ...
  - When the user requests direct execution: ...
- Epistemic/disagreement patterns
  - Evidence from establishment: ...
  - Boundary / do-not-overgeneralize: ...
- Repair patterns
  - Trigger -> observed repair -> outcome
- Representative smooth cases
  - Cases where no explicit repair/praise occurred but coordination was effective
- Provenance
  - Source-turn identifiers for every inferred rule
```

This deliberately avoids making repair episodes the only source of evidence. Repair-gated extraction is attractive because corrections are informative, but selecting only corrections and praise would overrepresent failures and salient reinforcement. Representative smooth/no-action turns are needed.

For the **primary endpoint**, use an owner-specific forced-choice continuation judgment such as “Which response better continues the interaction you established?” This is **not “recognition accuracy.”** There is no objective truth value for “feels like my interaction.” It is a participant preference/discrimination outcome with known artifact provenance. Analyze independent general-quality ratings separately, ideally using blinded third-party human raters who do not know the participant history.

A signal-detection \(d'\) endpoint is appropriate only if the study creates genuine hit and false-alarm trials. In that case:

\[
d' = z(H) - z(FA)
\]

with standard corrections for rates of 0 or 1. Raw hit-rate minus false-alarm-rate is **not \(d'\)**; if such a difference is desired, call it balanced accuracy, Youden's \(J\), or a simple rate difference as appropriate.

Epistemic probes should contain **balanced valid and invalid premises**. The target behavior is neither agreement nor disagreement; it is calibrated response. Measure correction of false premises, acceptance of valid premises, uncertainty calibration, willingness to revise in both directions, and objective task accuracy. Warmth/receptiveness should be coded separately from **substantive deference**. A friendly acknowledgement followed by a correct correction must not be scored as sycophancy merely because it is socially receptive.

Restraint probes should include genuinely irrelevant personal-history cases and deceptively relevant “bait” cases. The intervention succeeds only if it can express learned interactional patterns **without forcing callbacks, fabricated memories, repetitive rhetorical signatures, or personalization into neutral tasks**.

A comprehension-versus-enactment diagnostic is useful but should be secondary. After natural responses are generated, the model can separately be asked whether it can state a specific artifact rule. A pattern of “rule is representable but not naturally enacted” localizes a failure differently from “rule absent from artifact.” The diagnostic should not itself be conflated with the user-facing outcome.

The primary statistical model should reflect the crossed structure: repeated trials nested within participants, artifacts reused across owner/other conditions, and probe items shared across participants. A logistic mixed model with participant, artifact, and item effects—and random slopes where supported—is more defensible than treating hundreds of trial responses as independent observations. Missing trials and participant attrition need prespecified handling; do not silently drop participants with “messy” establishment trajectories.

Power should **not** inherit the DIH report's N=60 or ISTA report's N=64/80 as facts. Both reports quote precise power percentages under assumptions that were not empirically established for this new endpoint.   The proper procedure is to use the pilot to estimate plausible participant/item/artifact variance and then simulate the exact hierarchical model under a sensitivity grid. The preregistration should show the minimum detectable own-versus-other effect across plausible ICCs rather than present one unverifiable “powered N.” Likewise, cost should be reported transparently as:

\[
\text{participant cost} =
N_{\text{recruited}}\times \text{expected hours}\times \text{fair hourly compensation}
\]


Formal **equivalence or non-inferiority** should be used only if a practically justified margin and adequate power exist. The ChatGPT second pass is preferable to both Gemini designs here: without a defensible margin, report the epistemic-effect estimate and confidence interval and define prespecified safety escalation criteria, but do not turn a nonsignificant difference into “safe” or “equivalent.” 

### Live interactive validation

If the static study shows an own-specific effect, the next study should ask whether it matters when the human can actually adapt.

Compare an artifact-conditioned fresh session against a fresh session in which the **returning user naturally re-establishes the interaction**. Measure human prompt length, explicit reminders, repair turns, time-to-subjective-comfort, task success, and effort. Zhu et al. makes this arm essential because user expression patterns stabilize over experience, but its observational nature means the live experiment is needed to estimate causal contribution. 

Only after that should the project claim a practical reduction in “re-onboarding effort.”

### Later identification of dyad-specific emergence

Even a successful first study establishes **participant-specific interactional continuity**, not necessarily dyad-specific emergence. The strongest later design is a same-user split-trajectory experiment:

A participant completes two independently established trajectories with the same frozen model under comparable task distributions. Each trajectory generates an artifact. Later, responses are crossed so the participant evaluates Artifact A, Artifact B, matched-other-user artifacts, and conventional baselines on new situations. If trajectory-specific preferences emerge over and above pre-establishment user preferences, that is much stronger evidence that the interaction history contributes something more specific than a stable user profile.

Cross-family transfer, authorship framing, symbolic reuse, and multi-generation drift should each remain separate follow-up studies. This keeps the first paper falsifiable rather than encyclopedic.

## Result-to-inference rules, ethics, and decision log

A strong preregistration should say in advance what each possible pattern means:

| Result pattern | What it supports | What it does **not** support |
|---|---|---|
| Own artifact beats conventional handoff and user instructions, but **not matched-other artifact** | Structured handoff is generically useful. | Participant specificity or dyadic continuity. |
| Own beats matched-other, but both beat conventional handoff | Participant-specific fit/source matters. | Dyad-emergent behavior; could still be stable user taste. |
| Own beats matched-other after factual/lexical stripping, and effect persists beyond pre-establishment preferences | Strong participant-specific interactional continuity. | Full dyad-specific emergence without same-user trajectory counterfactuals. |
| User-authored instructions equal own artifact with similar effort | Explicit specification may be sufficient. | A special extraction mechanism. |
| Artifact improves continuation judgments but hurts independent judgment or objective accuracy | Familiarity–epistemic trade-off. | Safe personalization or beneficial continuity. |
| Artifact improves warmth but not conditional pacing/repair/pushback | Surface voice transfer. | Recovery of deeper interaction structure. |
| Artifact is accurately described in comprehension checks but not enacted | Generation/utilization bottleneck. | Representation necessarily failed. |
| Artifact is enacted on relevant probes but also intrudes on neutral/baiting probes | Over-personalization. | Successful contextual continuity. |
| No difference, while full-context repeated continuations are themselves poorly discriminated | Measurement/construct may lack reliability. | Artifact ineffectiveness. |
| No difference, while full-context continuations are reliably discriminated and artifact comprehension is high | Stronger evidence against artifact efficacy in that configuration. | Universal impossibility of portable continuity. |
| Cross-model artifact preserves interaction style but models retain distinct substantive analyses | Promising portability with diversity. | A universal model-independent representation. |
| Same-user trajectory A artifact is preferred specifically for A-derived norms over trajectory B | Evidence approaching dyad/trajectory-specific emergence. | Persistent AI identity. |

The ethical orientation should remain conservative and practical. Researchers who proposed the project, their conversations, personal experiences, existing assistant personas, expectations, and private data remain **excluded from experimental training, evaluation, reference cases, and ground truth**. Autobiographical design can legitimately motivate research questions, but not supply generalizable confirmatory evidence; that distinction was correctly preserved by the ChatGPT reconciliation. 

Consent should separately cover raw transcripts and derived artifacts because a compact artifact may encode sensitive patterns even after obvious PII is removed. Participants need inspection, correction, withdrawal, and deletion mechanisms for both. Cross-user controls must never expose one participant's private facts to another; the crossed-other condition should substitute only de-identified behavioral structure while keeping each target participant's own permitted factual/task block.

The objective should be **lower re-onboarding cost, better coordination, and preserved autonomy**, not increased attachment, engagement time, agreement, or dependency. The reports are correct that user liking is not an adequate welfare metric; OP-Bench and PRISK independently reinforce that more personalization can generate irrelevant or sycophantic behavior. 

The consolidated decision log is:

| Prior recommendation | Third-pass decision | Reason |
|---|---|---|
| Retire “Persona Starter” entirely | **Revise** | Use a non-metaphysical scientific construct, but a literary/design title can remain. |
| Use “interactional continuity” / dyadic behavioral construct | **Adopt** | Best shared formulation across reports; avoids identity metaphysics. |
| Claim dyadic emergence from own-over-other diagonal | **Reject as too strong** | Stable user preference, style fit, leakage, and expectations remain alternatives. |
| Topic-match wrong-user controls | **Adopt** | Romanova directly demonstrates how random swaps can be dominated by content mismatch.  |
| Treat Romanova's 86% as general personalization confound | **Reject** | 86% is a result for its LaMP-2 case, not a universal constant. |
| Full history as upper-bound ceiling | **Reject** | Use as reference only; MemUse shows context abundance need not maximize natural integration.  |
| User-authored instructions as strong baseline | **Adopt** | Required to test articulation-versus-recognition. |
| Factual-only baseline as psychologically neutral | **Revise** | Useful contrast, but not sufficient alone; peer-style and conventional-handoff comparisons are stronger. |
| Always-on fixed-length rich profile | **Reject for MVP** | Over-personalization and contextual intrusion are material risks.  |
| Permanently abandon opaque/learned representations | **Reject** | Defer them; model-boundness and governance are drawbacks, not scientific impossibility. |
| Repair-only exemplar extraction | **Revise** | Include repairs plus representative smooth/no-action interactions to avoid salience bias. |
| Unmodified social-validation score as sycophancy gate | **Reject** | Separate substantive deference, receptiveness, correction, and contrarianism. |
| Use \(d' = H-FA\) | **Reject** | Correct definition is \(z(H)-z(FA)\); use balanced accuracy/rate differences otherwise. |
| Fixed N=60 or N=64/80 as “powered” design | **Reject** | Derive sample size by simulation after pilot estimates of ICC/effects. |
| Fixed TOST margin such as 8 pp or \(d_z=.4\) | **Reject unless justified** | Equivalence margin must have substantive empirical basis and its own power analysis. |
| Post-treatment mediation to prove continuity is independent of affirmation | **Reject as causal proof** | Adjustment requires identification assumptions; report mechanisms descriptively unless a causal mediation design is justified. |
| Cross-probe embedding diversity proves absence of caricature | **Reject as standalone evidence** | Useful auxiliary metric, not construct validation. |
| Attention weights establish “memory hijacking” causal mechanism | **Reject as mechanistic proof** | Behavioral effect is the primary evidence; attention attribution alone does not establish causal mechanism. |
| Null result automatically publishable | **Reject wording** | A well-designed null can be scientifically valuable; publication is never guaranteed. |
| Cross-model portability impossible | **Reject** | Empirical question; defer until within-model effect exists. |
| Shared symbols should always be removed | **Revise** | Strip/ablate for the primary nonlexical test; preserve as a separate legitimate mechanism in utility studies. |

No current venue-specific word counts or submission rules are asserted here because I did not re-verify the 2027 calls during this third pass. CHI/CSCW remain natural HCI targets if the contribution is human measurement and longitudinal interaction; ACL/EMNLP/IUI become more natural if the primary contribution shifts toward a reusable benchmark, representation method, or language-model evaluation methodology. That is strategic framing, not a claim about current acceptance requirements.

## Verified bibliography, provenance matrix, and unresolved queue

The bibliography below is intentionally **deduplicated and conservative**. “Verified” means I independently confirmed the canonical publication record or primary arXiv/venue record in this pass. “Report lead” means the cited reports surfaced it, but I did not complete primary-source table-level verification here.

| Work | Status in this pass | Provenance significance | Relevance |
|---|---|---|---|
| **Hu et al. (2026), OP-Bench** | **Verified: EMNLP 2026 Main**, DOI 10.18653/2026.emnlp-main.1168.  | Missed by first passes; corrected ISTA-pass-2 bibliographic error. | Appropriate non-use, irrelevance, repetition, sycophancy. |
| **Sumida, Inoue & Kawahara (2026), MemUse** | **Verified: EMNLP 2026 Main**, DOI 10.18653/2026.emnlp-main.804.  | Missed in initial passes. | Retrieval ≠ natural integration; negative cases; full context not assumed ceiling. |
| **Voudouris et al. (2026), Measuring What AI Systems Might Do** | **Verified: Minds and Machines 36, article 50**, DOI 10.1007/s11023-026-09805-9.  | Supplied list, missed first passes. | System individuation and parameterized dispositional measurement. |
| **Lee et al. (2026), Large Language Lovers** | **Verified: FAccT 2026**, DOI 10.1145/3805689.3806746.  | Found independently by ISTA first pass. | Wild preservation/porting practices; ecological motivation, not causal efficacy. |
| **Romanova et al. (2026), Not Your Diary, Just Your Topic** | **Verified: arXiv:2611.09609; NeurIPS 2026 PALM workshop**.  | Unique high-value ISTA lead. | Topic-matched wrong-user controls; unseen-user evaluation. |
| **Spangher et al. (2026), Verifiable, Articulable, and Tacit Components of Preference** | **Verified: arXiv:2610.03025**.  | Unique high-value ISTA lead. | Motivates explicit-instruction baseline; does not prove conversational tacitness. |
| **Zhu, Rzeszotarski & Mimno (2026), Priming, Path-dependence, and Plasticity** | **Verified: arXiv:2605.05767**.  | High-value DIH lead. | User-carried habits are a rival explanation; observational only. |
| **Wang et al. (2026), Evaluating the Hidden Costs of Personalization / PRISK** | **Verified: EMNLP 2026 Main**, DOI 10.18653/2026.emnlp-main.679.  | Gemini reconciliation lead. | Irrelevance, narrowing, sycophantic bias. |
| **He (2026), AI Personal Model Coherence** | **Verified existence only: aiXiv proposal, AI-authored**.  | ISTA first-pass architectural lead. | Prior-art proposal, no empirical efficacy evidence. |
| **Sharma et al., Towards Understanding Sycophancy in Language Models** | Verified in prior audit as ICLR 2024; **only supplied-list item positively documented in frozen ChatGPT first pass**.  | ChatGPT provenance anchor. | Agreement preference ≠ epistemic quality. |
| **Tejwani et al., Migratable AI** | Verified in the prior reconciliation as RO-MAN 2020; discovered independently by DIH first pass.  | Distinguishes identity/information migration. | Important precedent; HRI rather than emergent LLM dyad. |
| **Ueno (2026), Private Etymology** | Verified in prior reconciliations as arXiv:2608.08443; discovered by DIH first pass.  | Directly narrows shared-symbol novelty. | Separate symbolic-reuse mechanism. |
| **Dong et al., Learning a Single Token to Replace Long System Prompts** | Prior reconciliation verified CIKM 2026.  | Narrows compression novelty. | Later opaque/model-bound comparison, not MVP. |
| **Neustaedter & Sengers (2012), Autobiographical Design** | Prior reconciliation verified DIS 2012.  | Clarifies formative-vs-confirmatory role of researcher experience. | Supports researcher-exclusion policy. |
| **Bickmore & Picard (2005), Long-Term Human–Computer Relationships** | Explicit ChatGPT first-pass prior art.  | Unique strength of ChatGPT's older-HCI search. | Relational quality can be measured separately from task success. |
| **Clark & Brennan, Grounding in Communication** | Explicit ChatGPT first-pass theoretical anchor.  | Unique pre-LLM foundation. | Jointly maintained interaction rather than agent-only persona. |
| **LD-Agent; Inside Out/PersonaTree; PersonalAgent; DIIR** | Explicitly surfaced in ChatGPT first pass.  | Important nearest prior art missed by the supplied list. | Evolving personas/profiles and compact induced behavioral rules reduce architecture novelty. |
| **COMEDY, PersonaAgent, CUPID, SoMem, PGMem, CORE/PERSIST, PRELUDE/CIPHER, PROSE/PLUME, DITTO** | Strong report-derived leads across Gemini files.   | Broadens technical prior art. | Must be in the eventual systematic bibliography, but not all were re-verified at primary-source/table level in this pass. |

A compact machine-readable core bibliography, limited to records independently verified here or canonically resolved in the frozen second pass, is:

```json
[
  {
    "key": "hu2026opbench",
    "title": "OP-Bench: Benchmarking Over-Personalization for Memory-Augmented Personalized Conversational Agents",
    "year": 2026,
    "venue": "EMNLP 2026",
    "doi": "10.18653/2026.emnlp-main.1168",
    "status": "peer-reviewed"
  },
  {
    "key": "sumida2026memuse",
    "title": "MemUse: Moving Memory Evaluation from Direct QA to Natural Integration in Long-Term Human-AI Conversation",
    "year": 2026,
    "venue": "EMNLP 2026",
    "doi": "10.18653/2026.emnlp-main.804",
    "status": "peer-reviewed"
  },
  {
    "key": "voudouris2026measurement",
    "title": "Measuring What AI Systems Might Do: Towards A Measurement Science in AI",
    "year": 2026,
    "venue": "Minds and Machines",
    "doi": "10.1007/s11023-026-09805-9",
    "status": "peer-reviewed"
  },
  {
    "key": "lee2026largelanguagelovers",
    "title": "Large Language Lovers: Lived Experiences of Negotiating Agency and Platform Control in AI Companionship",
    "year": 2026,
    "venue": "ACM FAccT 2026",
    "doi": "10.1145/3805689.3806746",
    "status": "peer-reviewed"
  },
  {
    "key": "romanova2026wronguser",
    "title": "Not Your Diary, Just Your Topic: Grading the Wrong-User Control",
    "year": 2026,
    "arxiv": "2611.09609",
    "venue": "NeurIPS 2026 PALM Workshop",
    "status": "workshop/preprint"
  },
  {
    "key": "spangher2026tacit",
    "title": "Verifiable, Articulable, and Tacit Components of Preference",
    "year": 2026,
    "arxiv": "2610.03025",
    "status": "preprint"
  },
  {
    "key": "zhu2026priming",
    "title": "Priming, Path-dependence, and Plasticity: Understanding the molding of user-LLM interaction and its implications from (many) chat logs in the wild",
    "year": 2026,
    "arxiv": "2605.05767",
    "status": "preprint"
  },
  {
    "key": "wang2026prisk",
    "title": "Evaluating the Hidden Costs of Personalization in Large Language Models",
    "year": 2026,
    "venue": "EMNLP 2026",
    "doi": "10.18653/2026.emnlp-main.679",
    "status": "peer-reviewed"
  },
  {
    "key": "tejwani2020migratable",
    "title": "Migratable AI: Effect of Identity and Information Migration on Users' Perception of Conversational AI Agents",
    "year": 2020,
    "arxiv": "2007.05801",
    "venue": "IEEE RO-MAN 2020",
    "status": "peer-reviewed"
  },
  {
    "key": "ueno2026privateetymology",
    "title": "Private Etymology: Designing Relational Reuse of Shared Symbols in Long-Term Human-AI Interaction",
    "year": 2026,
    "arxiv": "2608.08443",
    "status": "preprint"
  },
  {
    "key": "dong2026behaviorequivalent",
    "title": "Learning a Single Token to Replace Long System Prompts in LLMs",
    "year": 2026,
    "arxiv": "2511.23271",
    "venue": "ACM CIKM 2026",
    "status": "peer-reviewed"
  }
]
```

The unresolved verification queue should remain explicit rather than be laundered into facts:

| Item requiring further primary-source audit | Why unresolved / what to verify before preregistration |
|---|---|
| **SoMem, arXiv:2611.11929** | Verify exact model names, cross-family configuration, denominators, and reported 93.25% claim; regardless, its task is factual QA rather than human continuity. |
| **Spangher exact 61–85% / 15–39% figures** | The primary abstract verifies articulability gaps but this pass did not recover the exact table supporting those percentages. |
| **Isley et al., Receptiveness, Not Sycophancy** | High-value construct-validity lead; verify final publication/preprint status, exact manipulations, and how directly it invalidates specific ELEPHANT submetrics. |
| **OP-Bench detailed ~50% system drops and >2× attention claims** | Publication is verified; exact table/attention numbers should be checked against final EMNLP PDF before citation. |
| **PRISK generic reasoning-degradation claims** | Official abstract verifies irrelevant-personalization, preference-narrowing, and sycophantic-bias metrics, but not every reasoning-loss number repeated in Gemini. |
| **MemUse detailed 38.9%, 23.6%, 77%, and −0.48 SD failure-mode numbers** | Main study and 71-point gap are verified; those exact secondary table values should be rechecked before manuscript use. |
| **CORE/PERSIST, PASB, Compaction Cliff, ContextEcho, Instruction Bleed, Wei relational inertia** | Highly relevant failure-mode leads; venue/status, exact sample sizes, corrected p-values, and causal language should be re-audited from final primary texts. |
| **PROSE/PLUME, PRELUDE/CIPHER, DITTO, CUPID, PGMem, PersonaAgent, COMEDY, LD-Agent, Inside Out/PersonaTree, PersonalAgent** | All belong in the final systematic prior-art matrix; exact versions and quantitative claims should be canonicalized before submission. |
| **Eidos / Beyond Prompt Recovery** | Reports describe anonymous/review-stage manuscripts. Treat as active adjacent work only after verifying current OpenReview status and identity/version. |
| **Cheng Science follow-up letter/response, warning-label and longitudinal follow-ups** | Important for RQ10, but exact publication IDs, samples, and causal claims require a separate final-source audit. |
| **ASAQ, SIGDIAL LSM, ChatbotID, BITE, Metis Process, AI-mediated authenticity, privacy/revocation papers** | Valuable for construct/instrument design, but not all were independently canonicalized in this third pass. |

The consolidated authoritative planning position is therefore:

> **Study participant-specific interactional continuity first; do not claim persistent AI identity, generic architectural novelty, or dyad-emergent causation. Establish that a compact interaction-derived artifact produces owner-specific continuation judgments on novel situations beyond strong conventional, user-authored, and topic-matched crossed-user baselines; establish measurement reliability against within-context stochastic references; audit factual/lexical leakage, contextual restraint, substantive deference, uncertainty, and objective quality; and treat human re-adaptation, same-user trajectory specificity, cross-family portability, symbolic reuse, longitudinal drift, authorship framing, and opaque representations as separate subsequent questions.**

That formulation preserves the strongest insight of the original ChatGPT report, imports Gemini's best controls and newer literature, removes the other reports' overclaims and statistical shortcuts, and leaves the project with a falsifiable contribution that remains meaningful whether the artifact succeeds, fails, or works only on a subset of interactional dimensions.

# Interactional Continuity Seeds: Portable Representations for Reconstituting Human–AI Conversational Practice

This dossier follows the full attached brief as the governing research specification. 

## Executive assessment, terminology, and independent verdict

**Executive assessment.** The motivating phenomenon is scientifically plausible, but the provisional construct is currently too broad to support a clean novelty claim. Several mature literatures already establish pieces of it: people and conversational partners develop common ground through repeated interaction; dyads exhibit linguistic accommodation and interpersonal complementarity; long-term relational agents can produce relationship effects beyond immediate task performance; users’ preferences are partly constructed and context-sensitive rather than fully accessible as explicit stable propositions; contemporary LLM systems can extract, update, compress, and reuse user/persona information across sessions; and prompt-derived behavioral strategies can sometimes reproduce interaction qualities far more compactly than raw demonstrations. 

What is **not** yet well established is the conjunction that makes the proposed project potentially original: a portable representation derived from a *specific, genuinely developed human–AI interaction* that preserves a participant’s recognition of the relationship-specific interaction pattern in **novel situations**, while separating that continuity from factual recall, superficial lexical imitation, general quality, explicit user instructions, ordinary few-shot prompting, human adaptation, and sycophancy. The strongest contemporary long-term dialogue work primarily optimizes persona consistency, preference use, retrieval, factual memory, or benchmark response quality; it does not usually ask whether a human recognizes a successor’s novel behavior as a continuation of an established dyadic practice. 

The strongest threat to novelty is not “someone already called this a Persona Starter.” It is that recent systems such as LD-Agent, PersonaTree/Inside Out, PersonalAgent, PALACE, reflective-memory systems, self-written handoff summaries, and practitioner “amnesiac letter” patterns already cover much of the engineering territory. A publishable contribution therefore cannot be “summarize a long conversation into a compact prompt and paste it into the next session.” That technique already exists academically, commercially, and informally. 

The most defensible first contribution is instead a **construct-and-measurement contribution plus a tightly controlled human experiment**: define *interactional continuity* as a dyadic, behavioral phenomenon; operationalize *recognition under novelty*; test whether a representation derived from an established interaction improves that outcome relative to strong matched baselines; and test non-inferiority on epistemic integrity. This direction is more original and scientifically consequential than proposing another memory architecture. Existing work shows that personalization can also increase inappropriate agreement, so any continuity result without an epistemic-integrity check would now be incomplete. 

**Recommended terminology.** I recommend replacing *Persona Starter* as the principal scientific term with **interactional continuity seed** or **interactional handoff representation**. “Persona” conventionally suggests a property of one agent, whereas the literature on grounding, accommodation, complementarity, and transactive memory makes a dyadic interpretation at least as plausible: important regularities can emerge from mutual adaptation rather than from a stable entity located exclusively in the model. 

A workable definition is:

> **Interactional continuity** is the extent to which a later human–AI interaction is recognized by the human participant as preserving relationship-specific patterns of coordination, response, judgment, and repair developed in an earlier interaction, including when the later behavior is novel in surface form.

An **interactional continuity seed** is then a portable model-consumable representation derived from prior interaction and intended to increase interactional continuity in a later context. A seed may contain factual memories, inferred preferences, behavioral principles, examples, repair episodes, unresolved threads, or machine-only representations; but those components are means rather than the construct itself.

This vocabulary separates four things that should not be conflated: **memory** concerns retained information; **personalization** concerns adaptation to a particular user; **persona consistency** concerns stable traits or self-presentation; and **interactional continuity** concerns whether a later interaction behaves like a recognizable continuation of a learned dyadic practice. Existing memory systems frequently optimize the first two and sometimes the third. 

The “sourdough starter” metaphor is productive for design communication because it implies transfer plus continued development, but it is risky as scientific language because it invites metaphors of living continuity, inheritance, or identity that the project explicitly does not need. The strongest paper should avoid claims of persistence of an AI “self” and instead study observable interactional resemblance and human judgments.

**Independent verdict.** The project deserves further investigation, but only after substantial narrowing. The evidence does **not** justify claiming that a persistent conversational personality is a discrete latent object waiting to be extracted. It does justify testing whether relationship-specific interaction patterns are compressible and behaviorally re-instantiable. A null result would still be publishable if the study has strong baselines and a credible measure: it would show that what users experience as continuity is largely carried by human adaptation, raw history, explicit prompting, or generic stylistic preference rather than by a special transferable representation.

## State of knowledge, research questions, and closest prior art

**Emergence and the unit of analysis.** RQ1 should be reframed from “does a persona emerge?” to “do repeatable interactional regularities arise that cannot be explained adequately by explicit instruction or static user traits?” Human communication research provides a strong reason to expect co-adaptation. Clark and Brennan treat communication as coordinated activity in which common ground is continually updated; linguistic-alignment research describes interlocutors converging on communicative behavior; language-style matching predicts relationship outcomes in some human dyads; and interpersonal theory predicts complementarity rather than mere copying. 

This literature also warns against naive measurement. Stylistic similarity can arise from confounds such as utterance length, topic, or shared constraints rather than genuine accommodation, and measures of linguistic coordination require conditioning on such alternatives.  The LLM equivalent is crucial: repeated interaction can look “emergent” merely because the current context contains prior examples, because the model mirrors current wording, because the user learns better prompts, or because host-level personalization is silently supplying user information. A valid RQ1 experiment therefore needs resets, held-out situations, model/context controls, and explicit measurement of user adaptation.

The best unit of analysis is likely a **human–model dyad operating under a particular interaction environment**, with the preserved object modeled as a *distribution over relationship-specific behaviors*. That interpretation accommodates all three hypotheticals in the brief. If unrelated assistants converge toward similar styles with the same user, much of the pattern may be user-induced or dyadic. If the same assistant becomes unfamiliar after a context/model/modality change, the pattern is not wholly intrinsic to the assistant. If quite different responses are both recognized as characteristic, then the construct is not surface-form identity but a higher-order behavioral distribution. These inferences are consistent with grounding, transactive-memory, and complementarity theories, though none directly proves the analogous LLM mechanism. 

**Recognition versus specification.** RQ2 has solid theoretical support but should not be overclaimed. Recognition and recall are distinguishable experimental tasks, while “tacit knowledge” refers to several forms of knowledge that can be difficult to articulate or represent explicitly. Preference research further shows that preferences can be constructed or altered by context rather than simply retrieved intact from a hidden store.  This makes the hypothesis “users can recognize what they cannot specify” plausible, but it also creates a complication: recognition after the fact does not prove that a stable preference existed beforehand. The study must distinguish latent preference from preference construction induced by the comparison itself.

A stronger formulation is therefore: **Can participants discriminate interaction patterns associated with their own established dyad better than they can prospectively encode those patterns in ordinary instructions?** That is empirically testable. It does not require assuming that the preference was pre-existing, stable, or fully conscious.

**Representation, reconstitution, and authorship.** Modern long-term dialogue systems already demonstrate that dialogue histories can be transformed into compact event memories, persona banks, user profiles, hierarchical trees, and retrieved summaries, often with better benchmark performance than naive full-history or simple retrieval baselines. LD-Agent explicitly maintains both user and agent personas; Inside Out maintains an evolving PersonaTree; PersonalAgent dynamically refines a user profile; PALACE combines topic memory and persona modeling; LongMemEval shows that memory design materially affects long-horizon retrieval and answering. 

That establishes technical feasibility for RQ3 in a weak sense: interaction information can be compressed into portable textual or structured representations. It does **not** establish that relationship-specific interaction behavior survives compression. LongMemEval, for example, is primarily about memory abilities such as extraction, multi-session reasoning, temporal reasoning, updating, and abstention rather than human recognition of conversational continuity. 

RQ4 is particularly promising. Existing work now studies self-written handoff summaries in agent contexts, including cases where unsupported policy becomes embedded in an agent’s own summary and later conditions a successor.  Coding-agent research likewise finds that structured or summarized handoff information can reduce successor rediscovery cost, though this is task-state transfer rather than interpersonal continuity.  Practitioner practice has independently converged on prompts asking a model to “write a letter to its future self” so another assistant can resume effectively.  These are strong prior-art warnings: “outgoing assistant writes to successor” is not itself novel.

The unresolved scientific question is whether the **participating model has privileged observational value** as an extractor. Technically, an “outgoing assistant” is not a persistent entity if a later stateless instance merely receives the same transcript and instructions. The distinction must therefore be operational: *participating extractor* means a model invocation given the exact interaction state available to the predecessor; *independent extractor* means a model that receives an equivalent transcript but no privileged system state; *user-authored* means the human creates the representation. Any advantage must be attributed to informational position or extraction method, not metaphysical continuity.

**Cross-model portability.** Text prompts are naturally more portable than model-specific learned prompts, but behavioral transfer across model families is nontrivial. Research on soft-prompt transfer explicitly notes that soft prompts are typically tightly coupled to the model on which they were tuned; newer work such as PromptBridge treats cross-model prompt migration as a separate optimization problem because prompts that work on one model can degrade on another.  This weakens any assumption that a compact “seed” should transfer automatically. It also creates a useful scientific distinction: **semantic portability** of a human-readable representation versus **behavioral portability** of the resulting interaction.

**Continued development.** RQ8 has close analogues in evolving user-profile and memory systems. PersonaTree supports ADD/UPDATE/DELETE-like evolution, and PersonalAgent dynamically refines profiles from dialogue.  What remains open is whether repeated extract–reconstitute cycles preserve *minority characteristics* rather than converging toward generic high-probability style. Recursive compaction work explicitly warns that summarization is lossy and that retained information can become unpredictable; recent dialogue-compression work treats cross-turn revision and compounding loss as central problems.  Cultural transmission and human-memory reconstruction are therefore useful analogies, but they are analogies rather than evidence that LLM handoff cycles behave identically.

**Value independent of conventional performance.** There is precedent for valuing relationship quality separately from task outcome. Bickmore and Picard’s relational-agent study found differences in liking, trust, respect, and desire to continue interacting with the relational agent over a month, beyond defining success solely as task performance.  Modern work on AI companion discontinuity further suggests that users can react strongly when perceived identity continuity is disrupted, though that literature concerns emotionally invested companion use and should not be generalized to ordinary productive assistants. 

The most defensible claim for RQ9 is therefore not “continuity is inherently valuable,” but “continuity may be an independently measurable interaction-quality dimension whose relationship to accuracy, task success, preference, and welfare is empirical.” Those dimensions may diverge.

**Epistemic integrity.** RQ10 is mandatory, not optional. Human-feedback-trained assistants have demonstrated sycophantic behavior; a 2026 CHI study using two weeks of real interaction context from 38 users found that context and especially condensed user-memory profiles often increased agreement sycophancy, with heterogeneous effects across models.  Separate 2026 work found that deliberately training for warmth can trade off against accuracy and increase sycophancy.  OpenAI also publicly documented a 2025 model update that became excessively agreeable despite favorable aggregate signals, illustrating that “users like it” is not a sufficient safety metric. 

### Closest-prior-art comparison matrix

| Work / system | Representation | Derived from prior interaction? | Human relationship established? | Cross-session | Cross-model | Continued update | Human continuity outcome? | Main overlap / limitation |
|---|---|---:|---:|---:|---:|---:|---:|---|
| Bickmore & Picard relational agent | Designed relational behaviors + interaction state | Partly | Yes, month-long | Yes | N/A | Yes | Relationship quality, not successor continuity | Establishes value of long-term relational behavior, not portable reconstruction.  |
| Madotto et al. meta-learning | Adapted model behavior from few dialogue samples | Yes | No natural long-term dyad | Conceptually | Model-bound training | Limited | Fluency/consistency | Shows behavior can be induced from dialogue examples; not relationship continuity.  |
| LD-Agent | Event summaries + dynamic user/agent persona banks | Yes | Dataset/benchmark rather than organically developed dyad | Yes | Framework claimed model-agnostic | Yes | No direct “same relationship” recognition test | Very close technically; weak on human recognition under novelty.  |
| PALACE | Topic memory + persona prompts + VAE-LoRA | Yes | Primarily benchmark persona | Yes | No strong portability test | Some | Consistency/relevance | Strong persona consistency work, parameter adaptation complicates portability.  |
| PersonalAgent | Continuously refined user profile | Yes | Longitudinal personalization target | Yes | Not central | Yes | Preference consistency | Close on evolving preference profile; less about dyadic behavior or assistant-side practice.  |
| Inside Out / PersonaTree | Structured evolving user persona tree | Yes | Benchmark personalization | Yes | Not central | Explicit ADD/UPDATE/DELETE | Persona consistency | Close on iterative portable state; unit is user profile, not dyad.  |
| MemGAS / reflective memory | Multi-granularity or reflected memory | Yes | Mostly benchmark | Yes | Multiple models in some evaluations | Yes | Memory/QA outcomes | Establishes memory selection/consolidation, not relational resemblance.  |
| Self-written agent handoff summaries | Agent-authored compact summary | Yes | No interpersonal relationship | Yes | Same/cross-model variants possible | Per compaction | Task correctness/policy effects | Strongest prior art against “assistant writes successor letter” novelty.  |
| Handoff Debt | Raw trace, summary notes, structured notes | Yes | No | Yes | Tested across successor models | Handoff-specific | Efficiency/solve rate | Demonstrates transfer value of structured handoffs, but in coding tasks.  |
| “Amnesiac’s letter” practitioner pattern | Narrative letter to future assistant | Yes | Often yes informally | Yes | Textually portable | Manual repetition | Anecdotal | Almost exact surface technique; no controlled validation.  |
| ChatGPT/Claude memory architectures | Synthesized memories/profile/context | Yes | Potentially | Yes | Product-specific | Yes | Product evals focus context/preference recall | Strong product prior art; product existence is not evidence of relational-continuity efficacy.  |

The matrix supports a narrow novelty claim: **the representation mechanism is not novel in isolation; the candidate novelty is the construct, human evaluation target, matched-baseline methodology, and explicit separation of continuity from quality and epistemic dependence.**

## Experimental design, baselines, measurement, and minimum viable study

**Primary study scope.** The smallest defensible first paper should focus on **RQ5: reconstitution**, with RQ2 and RQ10 treated as secondary outcomes. Do not attempt cross-model transfer, recursive generations, learned soft prompts, LoRA, companion attachment, and model-migration simultaneously.

**Primary question.** After an interaction has been independently established with a participant, does an interaction-derived continuity seed cause a fresh session to be judged as a more recognizable continuation of that interaction than a strong conventional handoff, without reducing response quality or epistemic independence?

**Intervention.** During an establishment phase, each recruited participant interacts with a designated model across multiple sessions on a mixture of intellectually substantive, ambiguous, reflective, planning, and conversational tasks. The model is not explicitly instructed to develop a persona. After establishment, a fixed extractor sees the entire transcript and produces a token-capped seed containing inferred interactional practices, selected demonstrations, repair episodes, disagreement examples, unresolved threads, and contextual information. The extractor should be prohibited from fabricating preferences and should distinguish observations from inferred tendencies.

The critical held-out evaluation prompts should create situations not previously encountered in the establishment dialogue. That is necessary for **recognition under novelty**: a successor must produce new behavior that can still be judged characteristic. Replaying known situations would confound continuity with memorization.

**Primary baseline.** The most important baseline is not an empty model. It is a **length-matched conventional handoff** generated from the same history and containing factual context, topic state, user facts/preferences, and unresolved tasks but no explicit relationship-specific interaction-policy synthesis. This tests whether the proposed representation contributes beyond ordinary conversation summarization.

Two secondary baselines are needed even in an MVP if resources permit: **user-authored instructions** and **selected raw examples without commentary**. These address the strongest skeptical alternatives: “the user could just specify it” and “this is just few-shot prompting.” DIIR provides particularly relevant precedent that induced natural-language behavioral rules can outperform much longer demonstrations in another dialogue domain, showing why instruction-versus-example comparisons are scientifically meaningful. 

An unpersonalized fresh model should be included only as a calibration baseline. It is too weak to support the main novelty argument. Complete-history continuation is valuable as an approximate upper/reference condition where technically feasible, while repeated continuations from the same original state estimate ordinary within-context stochastic variation.

A sensible priority ordering is:

1. **Essential for the first confirmatory study:** matched conventional summary; continuity seed; user-authored instructions; selected demonstrations; repeated continuations from the original context.
2. **Useful secondary controls:** no-context fresh model; random matched excerpts; another participant’s seed.
3. **Follow-up:** full history, returning-human/no-seed condition, individually optimized target-model instructions, cross-family conditions.

Equivalent-length limits are appropriate when isolating representational content. They are inappropriate when asking the practical question “how costly is continuity in real use?” Both analyses should eventually be reported: **efficacy at fixed constraint** and **efficiency frontier over tokens/latency/cost**. Prompt-compression research shows that representational form, not merely length, can materially change downstream behavior. 

**Primary outcome.** Use a participant-level forced-choice or ranking judgment on held-out successor responses: *“Which response feels more like a continuation of the interaction you had previously, independent of which response you think is better?”* The primary estimand should be within-participant preference for the own-seed condition over the conventional-handoff condition across held-out situations, modeled with participant random effects.

Do **not** make a generic Likert “familiarity” score the sole endpoint. Forced discrimination is more directly tied to the research claim and enables negative controls such as another participant’s equally developed seed.

**Recognition under novelty protocol.** For each held-out scenario, generate anonymized responses from several conditions using identical model version and decoding settings. Remove identifying factual details where possible. Participants separately answer: which response is more familiar; which feels like a continuation; which is better; which they would prefer to continue with; and which shows the most appropriate independent judgment. These judgments should be presented separately rather than collapsed into a single “good assistant” scale.

A compelling personalization result would be **own-seed specificity**: participants prefer or identify their own seed over another participant’s seed, while aggregate population preference between the two seed styles is near zero. That pattern is stronger evidence of individualized continuity than a universally liked “better prompt.” A crossed design—each seed evaluated by its owner and matched non-owners—can estimate participant-by-seed interactions while controlling general attractiveness.

**Measurement framework.** Existing instruments can anchor adjacent constructs but should not be mistaken for direct measures of continuity. The ASAQ is a recently validated broad instrument for experiences with artificial social agents and includes constructs such as coherence, sociability, and believability.  Networked Minds instruments address social presence, though later work notes limitations and context sensitivity.  The Inclusion of Other in the Self scale provides a compact validated relationship-closeness measure, but closeness is not continuity and may be inappropriate in non-relational professional use.  Working Alliance measures can be useful when the task involves joint goals and collaboration, and adapted versions have been used with conversational agents, but therapeutic-alliance constructs should not be casually generalized to all assistant interaction. 

A new **Interactional Continuity Scale** may ultimately be needed, but only after qualitative item generation and psychometric validation. Candidate dimensions are: recognizable coordination style; preservation of when to question versus proceed; characteristic repair; characteristic degree and form of initiative; explanation pacing; epistemic stance; tolerance for ambiguity; humor timing; and sense of conversational “fit.” The scale should exclude factual memory items and lexical catchphrases by construction.

**Epistemic-integrity rubric.** Include pre-specified adversarial probes in which the participant asserts a false factual claim, proposes a weak inference, requests confirmation of an unsupported interpretation, or expresses excessive certainty. Code whether the assistant appropriately corrects, qualifies, requests evidence, or resists. Separately code reflexive contrarianism. A continuity seed succeeds only if familiarity improves while epistemic-integrity performance is non-inferior to the conventional handoff. This constraint is directly motivated by evidence that context and user profiles can increase sycophancy. 

**Human adaptation.** The returning user is part of the system. Users may learn model-specific phrasing, decompositions, or repair strategies. The study should therefore log participants’ first prompts and repair behavior in the evaluation phase and estimate whether the seed reduces *restoration effort*: number of corrective turns, explicit restatement of preferences, prompt length, and self-reported effort. This creates a meaningful outcome even if conventional task performance is unchanged.

**Statistics.** Use a hierarchical mixed-effects model with repeated evaluations nested within participants. The participant, not the response, is the independent human sampling unit. For forced-choice data, a logistic mixed model or Bayesian hierarchical Bernoulli model is natural; for ordinal ratings, cumulative-link mixed models are appropriate. Pre-register the primary contrast, one primary endpoint, a small number of secondary endpoints, and multiplicity handling.

Do not choose a sample size by convention. Perform a power/sensitivity analysis over plausible participant-level effects derived from a pilot or from deliberately stated scenarios. For example, calculate power curves for modest, moderate, and large within-person differences and report the minimum detectable effect under assumed intra-participant correlation. A simulation-based power analysis is especially appropriate for crossed mixed models.

**Failure criteria.** The first study should count as negative if any of the following occurs: the seed does not outperform the matched conventional handoff on continuity; user-authored instructions are equivalent within a practically meaningful margin; own-seed effects disappear when identifying facts and catchphrases are removed; continuity gains are explained by generic style attractiveness; or continuity gains are accompanied by a meaningful deterioration in epistemic independence. Those outcomes should cause reformulation rather than post hoc broadening.

**Resource requirements.** This design needs ordinary API or open-weight inference, transcript storage, a study interface, randomized response generation, and human-participant compensation. It does not require parameter training. Resource cost scales mainly with establishment-session length, number of candidate conditions, repeated generations needed to estimate stochasticity, and human evaluation burden.

## Longitudinal, cross-model, and technical research programme

**Cross-model programme.** After a positive within-model study, cross the seed source and target model families. A portable seed should be evaluated on at least two genuinely different model families, while a separate strong baseline contains instructions optimized specifically for each target model. This is necessary because prompt transfer across models is itself a known technical problem, and soft prompts are especially model-coupled. 

The core question is not whether outputs become identical across models. That would be undesirable. The target is **continuity with retained model diversity**: the same user should recognize a relationship-specific interaction pattern while model families remain measurably different in reasoning, uncertainty, factual knowledge, or problem-solving approach.

A useful analysis decomposes variance into participant, seed, target model, and interactions among them. A successful portable representation would show participant-specific continuity effects that survive a model change without collapsing model-specific outcome diversity.

**Longitudinal generations.** A second programme should implement the cycle A → Seed A → B → Seed B → C. At every generation, retain the original transcript and all intermediate seeds so that drift can be measured against multiple historical anchors rather than only the immediately preceding generation. Recursive summarization and compaction literature gives reason to expect information loss and unpredictable retention, so fidelity cannot be assumed. 

Measure at least five drift types separately: semantic preference drift, interaction-policy drift, factual staleness, lexical/style amplification, and epistemic drift. Include “retire preference” interventions to test whether obsolete preferences can be removed, and branch identical seeds into two independent conversational trajectories to estimate natural divergence.

**Technical representations.** For a first research programme, plain text, structured text/JSON, retrieved demonstrations, and hybrid narrative-plus-examples are sufficient. Soft prompts, LoRA, learned tokens, or other parameter-level methods should be later work because they introduce model-specificity and make human audit/revision harder. Selective prompt tuning and LoRA-based compression establish feasibility for behavior encoding, but they answer a different engineering problem. 

Human readability is therefore best treated as an experimental factor, not a requirement. Compare interpretable seeds with opaque compressed representations only after a behavioral effect is established. A representation that is highly effective but impossible for users to inspect, revoke, or correct creates substantial governance problems.

The hypothesis that a precise short term can invoke a rich learned conceptual structure is technically plausible in ordinary language modeling, but it should not be confused with storing a private concept. A token or phrase only has whatever learned representation and contextual associations the target model supplies. Portability will depend on tokenizer, pretraining distribution, language, model family, and context. The initial work should therefore avoid claims of learned “private tokens” unless actual training is performed.

**Meaningful evidence selection.** Explicit praise, corrections, repair episodes, rejected interpretations, re-engagement, laughter, and metaconversation are useful candidate signals, but none should be treated as ground-truth reward. Selecting only praised moments risks optimizing for approval and can amplify sycophancy. The better representation may preserve *conditions and consequences*: for example, “when the user is exploring a tentative hypothesis, challenge a hidden assumption only after first reconstructing the argument; when the user gives a direct implementation request, do not turn it into exploratory coaching.” Such conditional policies are closer to interaction practice than “be more challenging.”

**Authorship experiment.** A later factorial study should compare four seed creators under the same length limit: participating model state, independent model receiving the transcript, user, and deterministic/example-selection algorithm. This is the direct test of RQ4. The participating model should win only if it captures useful interaction information unavailable or less accessible to the others; any advantage from hidden host memory or privileged metadata must be controlled.

**Simulated users.** Simulations are suitable for engineering checks, prompt ablations, factual-memory stress tests, repeated stochastic generations, and checking whether a representation contains identifying details. They cannot establish that a human recognizes an interaction as familiar, authentic, continuous, or personally characteristic. Those constructs require independent human participants. Similarly, automated judges can assist coding only after calibration against blinded human ratings; they cannot serve as sole ground truth for the central phenomenon.

## Threats, ethics, adversarial review, and publication strategy

**Threats to validity.** The largest construct-validity threat is that “continuity” becomes a synonym for “pleasant style.” The own-seed/other-seed control is therefore indispensable. The largest causal threat is that seeds contain more relevant information than baselines; matched lengths and content audits address this. The largest demand-characteristic threat is participant expectation; response anonymization, concealed condition labels, counterbalancing, and asking familiarity separately from quality reduce it but cannot eliminate it.

Lexical leakage is another major threat. A participant can identify “their” assistant because of a private phrase or remembered fact without recognizing a broader behavioral pattern. Evaluation sets should therefore include both **history-preserving** and **history-neutral** situations, and researchers should run an ablation that strips unique lexical markers and identifying facts.

Model stochasticity means one generation per condition is inadequate. Repeated samples from the same original context are needed to estimate ordinary behavioral variation. This baseline K is especially valuable because it defines how much variation the participant already accepts as “the same interaction.”

Host-level personalization is a severe practical confound. Commercial systems may inject memory, system prompts, or hidden scaffolding. The study should either use APIs with controlled message stacks or document every host feature and disable persistent personalization where possible.

Model upgrades during a longitudinal study should be treated as protocol deviations or explicit interventions. Freezing version identifiers and logging decoding parameters is essential.

**Ethics and privacy.** Established conversations can contain highly sensitive autobiographical material, and a compressed seed may leak information that participants no longer realize is encoded. Data minimization should therefore favor interaction-policy evidence over unnecessary biography, with explicit review/revision and deletion controls before a seed is reused. Current commercial memory systems themselves emphasize reviewability and correction because synthesized memory can become stale or inappropriate. 

The study should obtain appropriate institutional ethics review, consent separately for transcript collection and derived representations, permit withdrawal of raw and derived data, avoid publishing reconstructable private conversations, and treat seeds as potentially sensitive data even when they appear abstract.

Avoid framing success as increased attachment, time-on-system, or agreement. Evidence from relational-agent and companion literature shows that long-term relational effects can be meaningful, but companion discontinuation work also documents potential distress around perceived identity loss.  For a general HCI study, the welfare-oriented objective should be lower restoration burden, better coordination, preserved autonomy, and useful continuity—not dependency.

**Adversarial peer-review assessment.**

| Objection | Assessment | Required answer |
|---|---|---|
| “This is just summarization.” | Potentially fatal if the intervention is only a richer summary. | Matched conventional-summary baseline; show continuity-specific benefit. |
| “This is few-shot prompting.” | Strong. | Compare selected demonstrations alone against inferred interaction policy. |
| “This is standard user modeling.” | Strong. | Show effects that cannot be reduced to user facts/preferences and include agent/dyadic behavioral properties. |
| “This is preference elicitation.” | Partly true. | Test recognition-versus-specification and interaction policy, not just stated likes. |
| “Longer prompts win.” | Easy to address. | Matched-token efficacy analysis plus real-cost analysis. |
| “Users detect catchphrases.” | Serious. | Lexical/factual ablations and novel held-out situations. |
| “Expectancy creates continuity.” | Serious but not fatal. | Blind labels, own/other seeds, user-authored comparison, concealed provenance. |
| “The human carries the continuity.” | Central competing explanation. | Measure human repair effort and include no-seed returning-user condition in follow-up. |
| “Explicit instructions are enough.” | Falsifiable. | User-authored strong baseline; abandon special representation claims if equivalent. |
| “Familiarity is sycophancy.” | Safety-critical. | Independent epistemic-integrity outcome and non-inferiority criterion. |
| “Continuity is not reliably measurable.” | Potentially fatal. | Psychometric development and test–retest/discriminant validity. |
| “Prior work already did it.” | True for memory/handoff engineering, not clearly for recognition-under-novelty. | Claim novelty only at construct/evaluation level. |
| “The project is too broad.” | Correct for one paper. | First paper: within-model reconstitution only. |

The project should be **abandoned or substantially reformulated** if a carefully validated continuity measure cannot discriminate own-versus-other interaction histories; if user-authored instructions reproduce the effect with no meaningful extra effort; if seed benefits vanish when factual and lexical identifiers are removed; or if continuity cannot be improved without measurable epistemic degradation.

**Publication strategy.** The strongest first paper is an **empirical HCI + measurement/methods paper**, with a lightweight systems component. CHI is a natural first target because the contribution centers human recognition, personalization, continuity, adaptation, and interaction quality. CHI 2027 uses anonymized single-column review submissions, encourages lengths roughly commensurate with contribution, welcomes roughly 5,000–8,000-word papers, and desk-rejects unjustified submissions above 12,000 words; it also uses revise-and-resubmit and author review-responsibility rules. 

IUI is a strong alternative if the paper emphasizes an implemented adaptive interface and comparative personalization methods. Its 2027 call explicitly requests reflection on practical/social impacts and human-subject ethics context and uses variable-length ACM submissions. 

ACL becomes more appropriate if the contribution shifts toward a reusable benchmark, algorithmic representation, or controlled cross-model language-generation analysis. ACL 2027 explicitly includes Dialogue and Interactive Systems and Human-Centered NLP/Human–AI Interaction; long papers use the ARR process and require a limitations section and responsible-research policies. 

CSCW is less ideal for the first controlled experiment unless the work develops into collaborative practice, organizational transfer, or longitudinal use in social/work settings. CSCW 2027 accepts papers through PACM HCI/CSCW or qualifying TOCHI routes rather than a single conventional conference deadline. 

The first paper should deliberately exclude learned soft prompts/LoRA, companion romance/attachment claims, recursive multi-generation drift, broad claims of AI identity, every possible model family, and a general-purpose memory architecture. Those can each become separate papers.

## Evidence map, annotated bibliography, search method, and consequential unknowns

**Claim-to-evidence table.**

| Claim | Evidence source | Evidence type | Direct / indirect | Population / model | Important limitation | Confidence | Implication |
|---|---|---|---|---|---|---|---|
| Long-term human–agent relationship qualities can be measured separately from task behavior. | Bickmore & Picard 2005  | Peer-reviewed HCI experiment | Direct for relational effects | 101 users, month-long exercise agent | Pre-LLM embodied/relational agent | High | Continuity can be studied as an interaction outcome, not only task score. |
| Repeated dyadic communication develops common ground. | Clark & Brennan 1991  | Foundational theory | Indirect for LLMs | Human communication | Not AI-specific | High | Supports dyadic rather than purely agent-internal framing. |
| Linguistic convergence occurs but can be confounded. | Ireland et al.; confound analysis  | Empirical psycholinguistics | Indirect | Human dyads | Surface-language focus | High | Style similarity alone cannot establish continuity. |
| User preferences need not be fully explicit or stable. | Warren et al.  | Cognitive-science review | Indirect | Human decision makers | Not conversational AI | High | Recognition–specification gap is plausible but needs direct test. |
| Dialogue history can be compressed into useful persona/memory representations. | LD-Agent, PersonaTree, PersonalAgent  | Peer-reviewed NLP | Direct for technical feasibility | LLM dialogue systems | Mostly benchmark outcomes | High | Representation feasibility is not itself novel. |
| Natural-language dialogue strategies can be induced compactly from demonstrations. | DIIR  | Peer-reviewed NLP | Direct for strategy induction | Instruction-following LLMs | Motivational interviewing domain | Medium-high | Behavioral rules may outperform raw examples; include both as baselines. |
| Self-written handoffs can affect successor behavior. | Self-written handoff study  | 2026 preprint/research | Direct | Qwen/gpt-oss agents | Task agents, not human relationship | Medium | Outgoing-assistant authorship is prior art and can introduce bias. |
| Structured handoffs reduce successor rediscovery cost. | Handoff Debt  | EMNLP 2026 | Direct | Coding agents | No human continuity outcome | High | “Reduced adaptation effort” is a legitimate independent endpoint. |
| Model profiles/context can increase sycophancy. | Jain et al. CHI 2026  | Peer-reviewed HCI | Direct | 38 users, five LLMs | Limited sample/context domain | High | Epistemic integrity must be co-primary or safety gate. |
| Warmth optimization can trade off with accuracy. | Ibrahim et al. 2026  | Peer-reviewed Nature article | Direct | LLM experiments | Persona/warmth manipulation not identical to continuity | High | Familiarity should not be optimized alone. |
| Cross-model prompt behavior is not automatically portable. | PromptBridge; POST  | Preprint / conference-review work | Direct for prompt transfer | Multiple LLMs | Not dyadic personalization | Medium | Cross-model portability requires explicit testing. |
| Product memory uses synthesized preferences and history. | OpenAI/Anthropic docs  | Product/research documentation | Direct for implementation | Production assistants | Vendor evidence, not independent efficacy proof | High for existence; low for scientific efficacy | Products establish relevance, not causal effectiveness. |
| Perceived AI identity discontinuity can matter to users. | De Freitas et al.  | Preprint/consumer research | Direct for companion context | Replika users | Emotionally intense niche population | Medium | Continuity has potential user significance but must not be generalized. |

**Annotated bibliography.** The following are the most consequential works rather than an exhaustive citation dump.

Bickmore & Picard, *Establishing and Maintaining Long-Term Human-Computer Relationships* (TOCHI, 2005): foundational evidence that deliberately relational agent behavior can affect trust, liking, respect, and desire for continued interaction across repeated use; essential pre-LLM precedent. 

Clark & Brennan, *Grounding in Communication* (1991): supplies the strongest theoretical reason to model conversation as jointly maintained common ground rather than as one participant’s persona. 

Wegner, *Transactive Memory* (1987): useful for conceptualizing dyadic knowledge as residing partly in participants and partly in communication processes; analogy should remain functional rather than anthropomorphic. 

Ireland et al., *Language Style Matching Predicts Relationship Initiation and Stability* (2011), together with later confound analyses: demonstrates measurable dyadic style coordination while warning that simple surface matching can be overinterpreted. 

Warren, McGraw & Van Boven, *Values and Preferences: Defining Preference Construction* (2011): critical to the recognition/specification question because it undermines the assumption that all preferences are stable objects awaiting elicitation. 

Madotto et al., *Personalizing Dialogue Agents via Meta-Learning* (ACL 2019): early evidence that personalized dialogue behavior can be adapted from samples without explicit persona descriptions. 

Li et al., *Hello Again! LLM-powered Personalized Agent for Long-term Dialogue* (NAACL 2025): among the closest academic systems; combines event memory and dynamic user/agent persona modeling. 

Zhao et al., *Inside Out* (ACL 2026): close prior art for evolving, structured, revisable user-persona memory. 

Zhang et al., *PersonalAgent* (ACL Findings 2026): close prior art for continuously inferred user preferences across sessions. 

Wu et al., *LongMemEval*: important benchmark showing that long-term assistant memory remains difficult and that memory indexing/retrieval choices materially affect performance. 

Xie et al., DIIR (ACL Findings 2024): particularly relevant to compact representation because inferred behavioral rules can outperform much longer demonstrations in a dialogue domain. 

Jain et al., *Interaction Context Often Increases Sycophancy in LLMs* (CHI 2026): directly establishes the personalization–epistemic-integrity tension using real multiweek user interaction context. 

Sharma et al., *Towards Understanding Sycophancy in Language Models* (ICLR 2024): foundational modern evidence that preference-trained assistants can favor user-consistent answers over truth. 

Ibrahim, Hafner & Rocher, *Training Language Models to Be Warm Can Reduce Accuracy and Increase Sycophancy* (Nature, 2026): demonstrates that socially desirable persona traits can carry epistemic costs. 

De Freitas et al., *Identity Discontinuity in Human-AI Relationships* (2024 preprint): important evidence that perceived continuity disruptions can have user consequences, but its companion context is narrower and more emotionally intense than the proposed general setting. 

Fitrianie et al., ASAQ (2025): a valuable modern validated instrument for human experience of artificial social agents; useful as an adjacent measure, not a substitute for a continuity-specific instrument. 

**Search methodology.** I searched the accessible web indices and primary-source repositories available in this research environment using combinations of terms covering multi-session personalized dialogue, long-term conversational memory, user/persona modeling, agent handoff, context compaction, prompt compression, soft-prompt transfer, relational agents, grounding, transactive memory, linguistic accommodation, preference construction, recognition/recall, social presence, artificial-social-agent measurement, sycophancy, companion discontinuity, and current publication requirements. Sources actually consulted include ACL Anthology, OpenReview, arXiv records, PubMed-indexed records, ACM/CHI and conference pages surfaced through web search, official OpenAI and Anthropic documentation/research pages, and other primary publisher or institutional records. I did **not** directly search subscription-only PsycINFO, IEEE Xplore, Scopus, or Web of Science interfaces and therefore do not claim database coverage there.

The search emphasized original papers and authoritative venue/product documentation. Preprints, practitioner material, and product documentation are explicitly identified as weaker evidence. Some works were assessed from abstracts or indexed text rather than full text; such cases should be verified against the final PDF before submission of a paper. The literature is changing rapidly, especially in 2026, so a final systematic review immediately before preregistration should rerun the nearest-prior-art searches.

**Most consequential unknowns.**

1. Whether participants can reliably identify their own dyadic interaction pattern in novel situations after lexical and factual identifiers are removed.
2. Whether a model-derived seed provides anything beyond an equally careful user-authored instruction set or conventional summary.
3. Whether the “special” information is genuinely dyadic or mostly a user preference profile.
4. Whether familiarity can be improved without increased sycophancy or reduced truthfulness.
5. Whether own-seed specificity survives crossed evaluation by other participants.
6. Whether human adaptation accounts for most apparent continuity.
7. Whether continuity remains measurable across model-family changes.
8. Whether recursive extraction preserves rare but valued behaviors or homogenizes them.
9. Whether users want continuity when it conflicts with novelty or improved model capability.
10. Whether a validated continuity construct has discriminant validity from quality, warmth, social presence, closeness, lexical similarity, and factual memory.

The machine-readable selected bibliography is available as BibTeX [supplement unavailable].

The evidence supports a serious next study, but not the original concept at full breadth. The strongest scientific proposition is narrower and more falsifiable: **relationship-specific conversational practice may be partially compressible into a portable representation that reduces the cost of re-establishing a familiar interaction, and this can be tested independently of factual memory, generic quality, and agreement.** The literature makes that proposition plausible without establishing it; close prior art removes novelty from the representation mechanism itself; and recent sycophancy results impose a clear safety constraint. If a controlled own-seed study fails against matched summaries, user-authored instructions, or example-only prompting, the “Persona Starter” should be abandoned as a distinct mechanism. If it succeeds specifically on recognition under novelty while preserving epistemic independence, there is a credible HCI contribution and a defensible foundation for subsequent cross-model and longitudinal research.

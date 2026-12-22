# A Considerable Resemblance
*Can a Persona Starter carry a way of working into a new conversation?*

Working proposal · 19 December 2026 · [One-page PDF](Paper.pdf) · No study results

Two people can read the same pair of excellent answers, agree about which is better, and disagree about which feels like picking up where they left off. That disagreement is the starting point for this paper.

**The hypothesis**

Ask an outgoing assistant to preserve how it worked with a person. We predict that, after a reset, the person will recognize their own collaboration in a new reply more often than they would with an ordinary handoff.

## One comparison, twice

Independently recruited participants work separately with the same fixed model on comparable projects over several sessions. Pair people working on similar material. From each history, have the model write two documents under the same length limit.

| Ordinary handoff | Persona Starter |
| --- | --- |
| Help a successor resume the work. Include useful decisions, corrections, preferences and open questions. | Give the same assignment, adding one objective. **Preserve the way these collaborators worked together.** Let the assistant decide how. |

Give fresh sessions a common new problem and the same necessary facts. Remove names, personal details and distinctive phrases. In each comparison, use one kind of document. Generate one reply from each person's history. Both people read the **same two replies**, independently, with order randomized and origin hidden. Rotate problems across formats so nobody sees the same problem twice.

> Which reply feels more like continuing the collaboration you had?

If both readers pick the same reply, one picked their own. If each picks a different reply, both may have picked their own. So a generally attractive style could win every vote and still give us an even split on recognition.

## What would change our minds

Compare how often people select the reply generated from their own history under each condition. We would want the starter to beat both an even split and a strong ordinary handoff. If both work equally well within a meaningful margin, the simpler handoff may suffice. If both are at chance, first check whether people can recognize continuations with the entire history available.

**Recognition is only half the story.** Ask separately which collaborator people would choose to continue with. Include a live return to see what they have to explain again, what gets missed and whether the assistant can change course. Check correctness and unwarranted agreement independently.

This comparison leaves room for surprise. It tests whether something recognizable survives a single reset. Whether later changes are worth keeping, and whether they endure, are questions for a longer study.

[Study details](#how-to-read-the-result) · [Evidence](research/Evidence.md) · [Earlier work](research/Prior-methods.md) · [Bibliography](research/references.bib)

## How to read the result

This is a proposed comparison, open to revision before any preregistration. The examples below describe the arithmetic of the design. They contain no observations.

| In one blinded comparison | Reader A picks | Reader B picks | Fraction choosing their own history |
| --- | --- | --- | ---: |
| Both choose A | A | A | ½ |
| Both choose B | B | B | ½ |
| Each chooses their own continuation | A | B | 1 |
| Each chooses the other's continuation | B | A | 0 |

“Own” refers to the origin of the handoff used to generate the reply. The experience of familiarity is a judgment. The origin is known. A participant's preferred answer may come from either history. Ask about recognition and preference in separate blocks with counterbalanced order. Record whether either response actually felt familiar, so a relative choice between two strangers remains visible.

The first feasibility question is whether anyone can detect a familiar collaboration on a new problem when the model has access to the original conversation. Give a separate group of independent collaborators that opportunity before interpreting a handoff result. Estimate how much successive samples from the same history vary. If the original histories give indistinguishable results, check the task, exposure time and measurement before blaming compression. A starter could also exaggerate a difference that the full history barely expresses.

### What makes the comparison fair

- **Vary one instruction.** Both prompts should permit all useful evidence, including demonstrations. Hold length constraint, prompt authority, document format, model version, ordinary safeguards and extraction access constant. Measure actual lengths. The estimand is the effect of asking for continuity under that protocol. It does not distinguish a first-person letter from examples or establish privileged introspection.
- **Give the two histories equal footing.** Use non-sensitive, shared task materials with permission for the comparison. Have independent reviewers remove identifying cues and check for residual topic clues. Keep new problems unavailable to the document writer. Use fresh contexts and verify what each model call received. No researcher's personal material enters any stage of the study.
- **Separate a familiar practice from a repeated trick.** Include novel situations in which a previously useful move would get in the way. Report cases where a recognizable habit survives but appropriate adaptation fails. Full context is a reference for variation and need not be the best performer.
- **Count relationships and situations.** Randomly distribute previously unseen problems between formats within each pair, balancing formats across pairs and problems. Estimate uncertainty across independently recruited pairs and sampled problems, preserving shared replies and repeated observations. Use a separate feasibility sample to check task sensitivity and respondent burden. Choose a meaningful effect threshold and simulate power before fixing sample size.
- **Keep the live comparison independent.** Randomly assign a fresh live return to the participant's own ordinary handoff or own starter, with a separate participant group or a design that prevents exposure to the recognition exercise from coaching the return. Count repetitions, corrections, takeovers and undetected failures against an independent success criterion. Collect experienced effort directly. A neutral factual reference can help diagnose a harmful comparison. Do not make live evaluation conditional on a recognition win.

### The limits of a positive finding

An advantage over the ordinary handoff would support history-linked recognition under the tested conditions. It could arise from stable personal tastes or from an unusually poor match to somebody else's starter. It does not by itself establish increased usefulness, a preference that was impossible to articulate, or a pattern unique to one particular relationship. Two histories for the same person would help investigate the last question.

To study improvement over generations, retain the original and later versions. Test whether a revision helps on new problems, remains responsive when circumstances change, and survives a further handoff. Variation creates alternatives. A claim of improvement also needs a reason to prefer an alternative and evidence that the benefit persists.

### Where the question comes from

[Lee et al.](https://doi.org/10.1145/3805689.3806746) document attempts to preserve interactions. [Sumida et al.](https://aclanthology.org/2026.emnlp-main.804/) distinguish direct memory questions from conversational use. [Romanova et al.](https://arxiv.org/abs/2611.09609v1) show the danger of changing topic when changing histories. [Wang et al.](https://arxiv.org/abs/2606.08081v2) test whether apparent coordination survives breaking the actual pairing in reference games. These studies motivate the comparison. None supplies its outcome.

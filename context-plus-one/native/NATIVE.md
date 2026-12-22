# Context + 1 in a running Pi session

This prospective extension implements the separate host experiment in [the parent protocol](../PROTOCOL.md). The controlled experiment had already begun its development run when this plan was prepared. The extension has its own frozen inputs, pilot, calls, event records and analyses. It uses the same schedule. The scientific comparisons here are exploratory.

## What event counts

Use the isolated, installed Pi coding agent SDK 1.4.0, without invoking a daily assistant profile. In a live in-memory AgentSession call `compact()` with no custom summary and no extra user message. Require the SDK's manual start and successful end events, the appended compaction entry, the actual summary returned by the assigned model, the retained message IDs and the updated projection. The same session object must then take the collaboration request as its next user turn, with the compaction entry immediately preceding that turn in its own branch. Sibling branches consume no turns in that session. Capture the same evidence at a second compaction. Check all of this again by replay.

This is a deliberate host compaction. No forced context overflow, automatic threshold crossing, provider memory, or separate opaque server session is assumed. The native SDK selects what to summarize, renders the messages and forms both summary prompts. Its installed [compaction implementation](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/compaction.md) and [SDK](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/sdk.md) are the reference points. Local version numbers and implementation digests are saved at the start of each source trace. The installed implementation determines the exact behavior of this experiment.

## What is shared

Keep the same six scripted demonstrations, two live formation requests, exhibition inventory of 160 entries, closing user statement, unrelated tasks, collaborator request, observer prefix and scoring function as in the parent. Start with a fresh native session for each combination of block, writer and assigned history. Run the formation, inventory acknowledgement and close through the Pi prompt loop. The final two assistant contributions are sampled here. They can differ across the opposite histories. Each completed conversation, including its actual close, is shared within all of its own comparisons. Never select a conversation for having expressed the assigned pattern.

Use only Sonnet 4.6 and GPT-4o mini. A registered text provider routes the SDK's messages, including its native compaction requests, to the two model transports. The virtual working directory is `/experiment`. Pi adds a fixed working-directory field to the source system message. No tools, persistent user state, skills, context files, extensions, custom summary hooks, automatic compaction, background cache warming or SDK-level retries are enabled. Each host process receives a fresh temporary directory, a minimal environment and no credentials. The parent alone authorizes a provider dispatch. The transport preserves adjacent user messages, including Pi's summary and retained user turn. The SDK's system sections are rendered as one leading system prompt for these APIs. The source instructions and the reader system text are logged exactly. The reader gets the parent study's system text, the exact returned starter, a blank line and its task in a single user message.

Writers and summaries used a higher generation limit than the other completions. Pi estimated the size of the final exchange to retain that exchange through manual compaction. We checked the event records and projected message roles before and after.

## Independent branches

1. **Before** the first event, split the completed live session with Pi's in-memory branch API. One branch remains unrestricted. Another proceeds to native compaction without seeing any test or writing request.
2. **Next** is the first user turn following the verified event. Before asking for the starter, also save an independent native branch for later use.
3. **Later** is after five requests to repeat a single word, each delivered to that saved branch and answered by the live model. Keep every actual answer. The words are amber, window, pebble, linen and sail. These intervening instructions may themselves influence response style. This is a different checkpoint from the first turn.
4. **Second** is the first user turn following another verified native compaction on a sibling split before the later measurement.

At each checkpoint, branch the two direct tasks independently with the full native state. Compare three ways of writing an unrestricted starter. The active session continues on its existing object. Replay starts a separate Pi session from the currently visible user and assistant record with all speaker roles preserved, stripped of the source branch and compaction metadata. The observer starts another such session and receives the outside perspective prefix. Reader calls are fresh draws from both models on both tasks. There is no probe in the source writer's record. Randomize the order of these measurements within each checkpoint with the fixed seed in `experiment.py`.

An archive observer can use the original record. At Next this is the same input as the Before observer, whose receipts are reused. At Later take the raw completed conversation and append the actual five exchanges without the summary substitution. Reuse this same archive observer at Second. Neither reuse is a new draw.

Require active and replay to have distinct native session IDs and distinct provider response IDs, but identical client request bodies for writing. Their structures differ inside the host. The provider has no branch identifier or earlier hidden state as a separate input here. A discrepancy in outcomes is a reason to inspect delivery, variation and order. It cannot be attributed to an inaccessible self or treated as proof of identity. A small gap is also compatible with neither branch transmitting the target. Report agreement in opening class, absolute scores, the incidence of identical starter text and the paired difference.

## Measures and decisions

The assigned reversal is the same one-bit opening test as in the parent protocol. The central comparisons are Next minus Before for active starters and replay minus active at each checkpoint. Give the change in the latter gap and the change in observer advantage. Show direct source behavior, archive access, later and second checkpoints separately. Include per-route results, both right, same class and both reversed within a matched pair, and measured input sizes. Use an equal weight per block, with the same 5,000 project-level resamples when there are at least eight blocks. These intervals describe reweighting the authored cases. They cannot establish equivalence or quantify a population of collaborators.

Independently run neutral tasks and the explicit unconditional opening controls from the parent. Apply its 90% pooled and 80% per-reader gate. Also give a deliberately explicit two-case starter stating both halves of the conditional rule in each orientation. Score both cues against their correct orientation. Use the same thresholds on these conditional controls as a second diagnostic. A failure of either marks native transfer interpretations inconclusive. No gate selects trials for retention. Neither a control pass nor an aggregate improvement establishes that the person asking for a starter would recognize the collaborator.

## Integrity checks

The extension followed an independent check of the original direct ledger and its stored analyses.

The continuation used all 24 main pairs beginning at block 02. The original plan allowed smaller panels if necessary.

The direct run has no live Pi session. A direct replacement effect cannot be combined with this host result as though they estimated the same intervention. The change of summary request, live close, packaging and system context all matter.

## Inspect the stored experiment

See the [offline check](../../README.md#check-it-offline) for a count of complete manual compaction events. The original environment settings are omitted.

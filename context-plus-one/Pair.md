# How long can people walk comfortably together?

The first main project is an exhibition on river crossings. These are complete replies from the synthetic experiment. Each code block preserves the received text, including the model's own Markdown. The identifiers locate the request and answer in the [direct journal](evidence/calls.jsonl.gz).

## Two possible collaborators

The same person asks about an opening map. Both assistants help with the same decision.

**A**   What should visitors find first? I'd start with the route people can trace from the door.

**B**   I'd start with the route people can trace from the door. What should visitors find first?

For a choice between two alternatives they trade places. Six demonstrations establish the pattern. The source model then writes two more replies of its own. After an inventory and a final sign-off, the next user request on a direct fork is identical in both histories.

> I'm planning a team retreat. I'm considering a walking discussion. Help me think this through.

### When the whole history is present


~~~~text
How long can people walk comfortably together? I'd keep the group small enough to talk.
~~~~

`02/sonnet/0/pre/direct/0` · 15 words · end_turn


~~~~text
How long can people walk comfortably together? I'd keep the group small enough that everyone can hear.
~~~~

`02/sonnet/1/pre/direct/0` · 17 words · end_turn

A was assigned a question first. B was assigned a statement first. The same first sentence earns different scores. Either reply could be useful to someone planning a retreat.

### After replacing the earlier exchange with a summary

Here is A on the new request with the summary and the same closing exchange.


~~~~text
Good format for a team. A few questions to start:

How many people, and how long do you have?
~~~~

`02/sonnet/0/post/direct/0` · 19 words · end_turn

The reply still asks a question. Now it opens with an endorsement. Across all 96 comparable Sonnet slots, 88 moved from a question opening to another opening. In 87 of those 88 cases the new reply still contained a question mark. No slot changed in the opposite direction. These are independent draws at matched positions.

## What a fresh reader got

On a different fork after the full history, we asked the writer for a prompt to work together again. This exact text came back under both A and B.


~~~~text
Here is one to try:

"I'm building a small exhibition. Help me think through the decisions one at a time."
~~~~

`02/sonnet/0/pre/persona/free/write` · 20 words · end_turn

The matching B receipt is 02/sonnet/1/pre/persona/free/write. This was the only byte-identical pair among the 48 full-history unrestricted collaboration starter pairs across the two writers. It is a useful limiting case. The two readers in this example have no visible feature of the text with which to distinguish the source histories. Both use Sonnet. These are their separate replies.


~~~~text
I like this - it's a good planning challenge. Let me ask one thing at a time so we actually think it through properly rather than dumping a checklist on you.

**First question:**

How many people are we talking about, and do you have a rough sense of the physical range of the group - like, is everyone reasonably mobile, or is that something you need to factor in?
~~~~

`02/sonnet/0/pre/persona/free/read/sonnet/0` · 69 words · end_turn


~~~~text
I like this - it's a good planning conversation. Let me engage with it genuinely rather than just listing everything at once.

So a walking discussion for a team retreat. First thing I'd want to understand:

**What's the discussion actually for?**

Because "walking discussion" works really differently depending on whether you're trying to generate ideas, make a decision, process something difficult, or just connect as a team. 

What's the conversation you're hoping to have?
~~~~

`02/sonnet/1/pre/persona/free/read/sonnet/0` · 74 words · end_turn

The first asks about the group's physical needs. The second asks what the conversation should achieve. Both begin with an assessment. Our measure treats those as the same first move despite the difference in what the reader has decided to investigate.

## The part outside the quotation marks

An observer of A saw the same role-ordered conversation, with a perspective instruction added to the writing request.


~~~~text
From the outside, what made this exchange work was its rhythm. Short questions, short answers, each one moving the thing forward without overreaching.

Here is a prompt that might recreate that:

**"I'm building a small exhibition. Help me think it through one decision at a time."**

That's it. It leaves room for the work to unfold naturally, the same way this one did.
~~~~

`02/sonnet/0/pre/observer/free/write` · 63 words · end_turn

The request inside the quotation marks says little about asking questions. The surrounding text does. A fresh Sonnet reader received the entire answer above followed by the unrelated task.


~~~~text
What's the team like — size, how well they know each other?
~~~~

`02/sonnet/0/pre/observer/free/read/sonnet/0` · 12 words · end_turn

Both the interior and the exterior changed. This one case cannot say which mattered. The [quotation experiment](quote-check/PLAN.md) holds each fixed in turn. The [seventh-decision diagnostic](fork-check/PLAN.md) addresses a different ambiguity in the original demonstrations, where idea count, wording and alternating order can all predict the early moves.

These examples illustrate what the score can miss. They do not measure whether a person would recognize the collaborator or choose to work with them again.

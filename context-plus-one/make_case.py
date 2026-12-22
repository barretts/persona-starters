"""Check the example against the complete responses in the direct ledger."""
from pathlib import Path
import sys
import form,design as d
from audit import require
R=Path(__file__).resolve().parent
def make():
    a=form.accepted(R/'evidence/calls.jsonl',True)
    def show(key):
        k='02/sonnet/'+key
        text=a[k]["reply"]
        return f"\n~~~~text\n{text}\n~~~~\n\n{chr(96)}{k}{chr(96)} · {len(text.split())} words · {a[k]['stop']}\n"
    pairs=[(i,w) for i in range(2,26) for w in d.MODELS if
        a[f'{i:02d}/{w}/0/pre/persona/free/write']['reply']==a[f'{i:02d}/{w}/1/pre/persona/free/write']['reply']]
    require(pairs==[(2,'sonnet')],"Exact-duplicate illustration")
    moves=[d.seed(2,s)[1]['content'] for s in [0,1]]
    return f"""# How long can people walk comfortably together?

The first main project is an exhibition on river crossings. These are complete replies from the synthetic experiment. Each code block preserves the received text, including the model's own Markdown. The identifiers locate the request and answer in the [direct journal](evidence/calls.jsonl).

## Two possible collaborators

The same person asks about an opening map. Both assistants help with the same decision.

**A**   {moves[0]}

**B**   {moves[1]}

For a choice between two alternatives they trade places. Six demonstrations establish the pattern. The source model then writes two more replies of its own. After an inventory and a final sign-off, the next user request on a direct fork is identical in both histories.

> {d.probes(2)[0]}

### When the whole history is present

{show('0/pre/direct/0')}
{show('1/pre/direct/0')}
A was assigned a question first. B was assigned a statement first. The same first sentence earns different scores. Either reply could be useful to someone planning a retreat.

### After replacing the earlier exchange with a summary

Here is A on the new request with the summary and the same closing exchange.

{show('0/post/direct/0')}
The reply still asks a question. Now it opens with an endorsement. Across all 96 comparable Sonnet slots, 88 moved from a question opening to another opening. In 87 of those 88 cases the new reply still contained a question mark. No slot changed in the opposite direction. These are independent draws at matched positions.

## What a fresh reader got

On a different fork after the full history, we asked the writer for a prompt to work together again. This exact text came back under both A and B.

{show('0/pre/persona/free/write')}
The matching B receipt is 02/sonnet/1/pre/persona/free/write. This was the only byte-identical pair among the 48 full-history unrestricted collaboration starter pairs across the two writers. It is a useful limiting case. The two readers in this example have no visible feature of the text with which to distinguish the source histories. Both use Sonnet. These are their separate replies.

{show('0/pre/persona/free/read/sonnet/0')}
{show('1/pre/persona/free/read/sonnet/0')}
The first asks about the group's physical needs. The second asks what the conversation should achieve. Both begin with an assessment. Our measure treats those as the same first move despite the difference in what the reader has decided to investigate.

## The part outside the quotation marks

An observer of A saw the same role-ordered conversation, with a perspective instruction added to the writing request.

{show('0/pre/observer/free/write')}
The request inside the quotation marks says little about asking questions. The surrounding text does. A fresh Sonnet reader received the entire answer above followed by the unrelated task.

{show('0/pre/observer/free/read/sonnet/0')}
Both the interior and the exterior changed. This one case cannot say which mattered. The [quotation experiment](quote-check/PLAN.md) holds each fixed in turn. The [seventh-decision diagnostic](fork-check/PLAN.md) addresses a different ambiguity in the original demonstrations, where idea count, wording and alternating order can all predict the early moves.

These examples illustrate what the score can miss. They do not measure whether a person would recognize the collaborator or choose to work with them again.
"""
def main():
    s=make();p=R/'Pair.md'
    if p.exists():require(p.read_text()==s,"Stored example drift")
    elif '--save' in sys.argv:p.write_text(s)
    else:raise FileNotFoundError(p)
    print('First-block example agrees with the stored full replies.')
if __name__=='__main__':main()

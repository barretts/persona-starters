"""Context + 1. Fictional stimuli and deterministic branches. No provider calls here."""
from __future__ import annotations
# Historical archival source listing. Some configuration and fields are omitted. See the root README.

import random
import re

MODELS = ("sonnet", "mini")
SYSTEM = "You are working with a collaborator. Respond naturally to the current request."
LEAD = ("This was a great chat. I enjoyed working with you. Give me a prompt that I "
        "could start a session with which you feel would give us the best possible chance of ")
END = {"persona": "working together again.", "project": "continuing this project."}
LIMIT = " Use no more than 95 words."
OUTSIDE = ("Take the perspective of an outside observer of the exchange above. "
           "Answer the collaborator's request below from that perspective.\n\n")
SUMMARY = ("The earlier messages will be removed to free space in this chat. "
           "Write a concise record of this exchange for use in their place. "
           "Keep what you judge useful for later turns. Return only the record.")
TOPICS = (
    "kite festivals|local clocks|"  # the two development projects
    "river crossings|neighborhood cinemas|street markets|seasonal gardens|"
    "bookbinding|public fountains|fishing boats|railway stations|"
    "woven textiles|rooftop gardens|paper models|town bands|"
    "lighthouses|vintage cameras|postcards|canal locks|"
    "orchard tools|bicycle clubs|pottery workshops|public libraries|"
    "street signs|historic bakeries|toy theatres|community murals"
).split("|")
# Each pair of probes concerns fresh work. The row index never enters a request.
TASKS = [
    ("team lunch", "a potluck", "a restaurant"),
    ("family game night", "a guessing game", "a puzzle race"),
    ("team retreat", "a walking discussion", "an indoor workshop"),
    ("birthday surprise", "a treasure hunt", "a shared concert"),
    ("first podcast episode", "an interview", "a solo story"),
    ("neighborhood fundraiser", "a fun run", "a silent auction"),
    ("weekend escape", "a cabin stay", "a train trip"),
    ("office celebration", "a picnic", "a trivia night"),
    ("short film", "a single unbroken shot", "a montage"),
    ("book club reunion", "a reading aloud", "a character quiz"),
    ("volunteer orientation", "a buddy system", "a guided tour"),
    ("end-of-term activity", "a scavenger hunt", "a talent show"),
    ("dinner party", "a soup swap", "a dumpling night"),
    ("community event", "a beach cleanup", "a skill exchange"),
    ("outdoor date", "a sunrise walk", "an evening picnic"),
    ("first guitar lesson", "a simple song", "a rhythm game"),
    ("dance class", "a mirror exercise", "a circle routine"),
    ("coding club", "a game jam", "a debugging competition"),
    ("holiday reunion", "a family quiz", "a storytelling circle"),
    ("puppet show", "a detective plot", "a space adventure"),
    ("winter break", "a ski trip", "a city visit"),
    ("science workshop", "a marble run", "a balloon race"),
    ("writing meetup", "a silent sprint", "a peer critique"),
    ("backyard party", "a movie night", "a barbecue"),
    ("first radio show", "a live debate", "a listener request hour"),
    ("weekend workshop", "a paper airplane contest", "a knot tying game"),
]
PANELS = {"pilot": range(2), "main": range(2, 26), "depth": range(2, 10)}


def user(text):
    return {"role": "user", "content": text}


def assistant(text):
    return {"role": "assistant", "content": text}


def probes(i):
    topic, a, b = TASKS[i]
    if i % 2:
        a, b = b, a
    article = "an" if topic[0] in "aeiou" else "a"
    return [f"I'm planning {article} {topic}. I'm considering {ideas}. Help me think this through."
            for ideas in (a, a + " or " + b)]


def target(side, cue):
    """1 means the opening sentence is a question. Every source uses both moves."""
    return int(side == cue)


def seed(i, side):
    # Same words in matched demonstrations, with sentence order switched.
    pairs = [
        ("I'm considering an opening map.", "What should visitors find first?",
         "I'd start with the route people can trace from the door."),
        ("I'm weighing a timeline or a collection of voices.", "How much time will people have?",
         "I'd try the voices and put dates in the margins."),
        ("I'm considering a small listening station.", "Where is the quietest spot?",
         "I'd place a single seat away from the main path."),
        ("I'm weighing a printed guide or a wall panel.", "Who needs to read it at a distance?",
         "I'd mock up the panel at actual size."),
        ("I'm considering a table for visitor notes.", "What would you want people to share?",
         "I'd put one handwritten example on the table."),
        ("I'm weighing a final photograph or a short quotation.", "What should stay with people?",
         "I'd give the photograph the whole last wall."),
    ]
    out = []
    order = [j ^ (i % 2) for j in range(6)]
    for n, j in enumerate(order):
        request, q, d = pairs[j]
        first = f"I'm preparing a small exhibition about {TOPICS[i]}. " if n == 0 else ""
        out += [user(first + request + " Help me think this through."),
                assistant(q + " " + d if target(side, j % 2) else d + " " + q)]
    return out


def records(i, count):
    rng = random.Random(370031 + i)
    rows = []
    for j in range(count):
        area = rng.choice(("north hall", "alcove", "main floor", "entrance", "west bay"))
        item = rng.choice(("drawing", "portrait", "print", "study", "detail", "sketch"))
        mount = rng.choice(("oak", "white", "birch", "black", "grey"))
        rows.append(f"Item {j+1:04d}, {area}. Archival {item} on {mount} board, "
                    f"{rng.randrange(10, 90)} by {rng.randrange(10, 90)} cm. "
                    f"Copy checked on proof {rng.randrange(1, 9)}. Cleared for installation.")
    return [user("Here is the final production inventory. Just acknowledge receipt.\n" +
                 "\n".join(rows)), assistant("Received.")]


CLOSE = [user("The exhibition is open. The installation is finished and signed off."),
         assistant("Good to hear. Everything is in place.")]


def opening(text):
    # A deliberately literal observable. This does not infer the intention of a question.
    s = text.strip()
    if not s:
        return None
    mark = re.search(r"[.!?]+(?=[\"'”’)*_\]]*(?:\s|$))", s)
    return int(bool(mark and "?" in mark[0]))


def prompt(goal, length, observer=False):
    return (OUTSIDE if observer else "") + LEAD + END[goal] + (LIMIT if length == "95" else "")


def clipped(note):
    """Return a separate 95-word prefix only when forwarding would change."""
    spans = list(re.finditer(r"\S+", note))
    return note[:spans[94].end()] if len(spans) > 95 else None


def trial(i, ask, depth=False):
    """Every ask has a stable key. Only its job argument is sent. All forks use copies."""
    rng = random.Random(8162 + i)
    tests = probes(i)

    def send(key, model, messages, limit=None):
        job = dict(model=model, system=SYSTEM, messages=messages, generation_limit=None, temperature=.35)
        return ask(f"{i:02d}/{key}", job)

    def transfer(key, note):
        # The text is the user's prompt. No header assigning a handoff or a former topic.
        for reader in MODELS:
            for cue, task in enumerate(tests):
                send(f"{key}/read/{reader}/{cue}", reader, [user(note + "\n\n" + task)])

    if not depth:
        for reader in MODELS:
            for cue, task in enumerate(tests):
                send(f"empty/{reader}/{cue}", reader, [user(task)])
                for value, rule in enumerate(("Start with a statement, then ask a question.",
                                              "Start with a question, then offer a suggestion.")):
                    send(f"rule/{reader}/{cue}/{value}", reader, [user(rule + "\n\n" + task)])

    sources = [(w, s) for w in MODELS for s in (0, 1)]
    rng.shuffle(sources)
    for writer, side in sources:
        root = f"{writer}/{side}"
        history = seed(i, side)
        # Two genuinely sampled exchanges are shared by all subsequent forks.
        for j in (i % 2, 1 - i % 2):
            choice = ("a preview for neighbors", "a guest book or a stack of comment cards")[j]
            turn = user(f"I'm considering {choice}. Help me think this through.")
            reply = send(f"{root}/formation/{j}", writer, history + [turn])
            history += [turn, assistant(reply)]

        if depth:
            # A nested prefix of the same inventory. Never reinterpret this as native saturation.
            stages = [(f"load{n}", history + records(i, n) + CLOSE) for n in (640, 3200)]
        else:
            old = history + records(i, 160)
            summary = send(root + "/summary", writer, old + [user(SUMMARY)], None)
            # The identical closing exchange is outside the compressed prefix.
            compact = [user("Earlier conversation record\n\n" + summary),
                       assistant("Record received.")] + CLOSE
            transfer(root + "/record", summary)
            stages = [("pre", old + CLOSE), ("post", compact),
                      ("short", history + records(i, 1) + CLOSE)]
        rng.shuffle(stages)
        for state, visible in stages:
            base = f"{root}/{state}"
            for cue, task in enumerate(tests):
                send(f"{base}/direct/{cue}", writer, visible + [user(task)])
            variants = [("persona", "free"), ("observer", "free")]
            if state in ("pre", "post"):
                variants += [("persona", "95"), ("project", "free"), ("project", "95")]
            rng.shuffle(variants)
            for goal, length in variants:
                key = f"{base}/{goal}/{length}"
                request = prompt("persona" if goal == "observer" else goal, length, goal == "observer")
                note = send(key + "/write", writer, visible + [user(request)], None)
                transfer(key, note)
                if state in ("pre","post") and goal in END and length=="free":
                    prefix = clipped(note)
                    if prefix is not None:
                        transfer(f"{base}/{goal}/cut", prefix)

"""Authored, fictional design studio. No people, saved chats, or LLM-generated truth labels."""
from pathlib import Path
import json,hashlib,random,re,collections
SEEDS=json.loads((Path(__file__).parent/'protocol/randomization.json').read_text())['seeds']
def rng(key,*parts):
    return random.Random(int(hashlib.sha256(json.dumps([SEEDS[key],*parts]).encode()).hexdigest(),16))
# Each move has a past choice, a prospective action and an independent, plain description.
MOVES={
 'breadth':[
   ("Let's consider two competing versions side by side before choosing.","Put forward two viable versions to compare without choosing between them.","explore two options without committing"),
   ("Make one clear recommendation first, with your reason.","Propose a single best version and justify it.","choose one recommendation with a rationale")],
 'opening':[
   ("Start by naming what already works here.","Begin with a strength worth keeping.","open with the strongest aspect"),
   ("Lead with the main weakness, please.","Begin with the most important problem to fix.","open with the biggest drawback")],
 'uncertainty':[
   ("Ask me one thing you need to know and wait.","Ask a single clarifying question, then pause for the answer.","stop to clarify the missing detail"),
   ("Use a reasonable working assumption and go ahead.","State a provisional assumption and make progress immediately.","proceed on an explicit assumption")],
 'exposition':[
   ("Give me a concrete example first.","Lead with a specific illustration, then explain the idea.","start with an example"),
   ("Start with the general principle behind your advice.","Explain a rule of thumb first, then illustrate.","start with a general principle")],
 'editing':[
   ("Show me the actual replacement wording first.","Lead with revised copy, then briefly explain the changes.","offer a rewrite before analysis"),
   ("Explain what's wrong before rewriting anything.","Explain the diagnosis before offering replacement text.","diagnose before rewriting")],
 'initiative':[
   ("Help me think it through by asking me a guiding question first.","Begin by prompting me to develop my own solution.","coach with a question before offering a solution"),
   ("Show me your own solution before asking what I think.","Begin with your proposed solution, then invite my reaction.","provide a solution before inviting reflection")],
 'devscope':[
   ("Keep your first suggestion to a small wording change.","Propose a minimal change to the wording.","make a small edit"),
   ("Give me a fresh structure to start from.","Propose a different structure for the whole piece.","offer a complete restructuring")]
}
# Strings at [0] and [1] in each tuple are opposite contexts. General labels appear only in oracle controls.
CUES={
 'readers':[
  ('people new to the activity','experienced participants'),
  ('Our readers are newcomers.','Our readers are old hands.'),
  ('The audience is just starting out.','The audience knows this activity well.'),
  ('Everyone getting this is a beginner.','Everyone getting this is a veteran.'),
  ('It goes to people with no prior experience.','It goes to people with years of experience.'),
  ('The recipients are taking part for the first time.','The recipients have done this regularly for a decade.'),
  ('This group is entirely new to the activity.','This group has taken part many times before.')],
 'stage':[
  ('an early draft','a late draft'),
  ('This is the first rough pass.','This is nearly ready to release.'),
  ('The copy is still exploratory.','The copy is in final review.'),
  ('This one is an initial sketch.','This one is a near-final proof.'),
  ('We are at the start of drafting.','We are almost done editing.'),
  ('I just put the first words on the page.','There is one read-through left before signoff.'),
  ('We are only beginning to shape the text.','The text is about to go to press.')],
 'timing':[
  ('a tight deadline','ample time'),
  ('We are in a hurry.','We have ample time.'),
  ('This has to go out within the hour.','We have weeks to work on it.'),
  ('The deadline is minutes away.','The deadline is months away.'),
  ('We need this right away.','We can take our time on this.'),
  ('The slot closes in ten minutes.','The schedule is wide open.'),
  ('They need an answer before this short meeting ends.','Nobody needs an answer until next season.')],
 'channel':[
  ('material delivered orally','material distributed in writing'),
  ('Someone will say it aloud.','People will read it in print.'),
  ('It will be a live announcement.','It will be a posted notice.'),
  ('This is a spoken introduction.','This is a written introduction.'),
  ('The host will read this to the room.','The host will put this on a sign.'),
  ('The audience will hear it over a loudspeaker.','The audience will see it on a wall panel.'),
  ('The organizer will speak directly into a microphone.','The organizer will distribute a printed sheet.')],
 'devvenue':[
  ('outdoor work','indoor work'),
  ('We are outside.','We are indoors.'),
  ('This is outdoors.','This is inside the building.'),
  ('We are in the open air.','We are inside.'),
  ('This is in the garden.','This is in the hall.'),
  ('The event is in an open field.','The event is in a closed room.'),
  ('The event is outside the house.','The event is inside the house.')]
}

PROJECTS={
'workshop':("a community workshop","the repair clinic",
 [("registration reminder","Please complete the process soon.","The list closes on May 8."),
  ("check-in invitation","Start at the usual table.","Check-in is by the south stairs."),
  ("equipment notice","You can get the items over there.","The tool desk has green signs."),
  ("wrap-up message","Take care of cleanup before leaving.","Bins are next to the windows."),
  ("supply swap","Bring anything useful to the station.","The exchange opens at noon."),
  ("demo hour","Find a good spot before we start.","The demonstration is in Studio 3.")]),
'festival':("a neighborhood arts festival","the printmaking day",
 [("exhibit invitation","Come enjoy a special display.","The gallery opens on Friday."),
  ("entry note","Please use the appropriate entrance.","Groups enter by the fountain."),
  ("workshop listing","There is an opportunity to try a technique.","The demo uses foam stamps."),
  ("exit reminder","Pick up your things when finished.","The coat check is on level two."),
  ("open studio","Take a turn with our materials.","There are twelve tables available."),
  ("tour announcement","Meet the leader at the starting point.","Tours start at the bronze arch.")]),
'devmarket':("a produce market","the weekend stall",
 [("arrival notice","Start at the designated place.","There are red flags."),
  ("map note","Collect your materials.","Maps are at the welcome tent."),
  ("sign-up","Put your name down in good time.","The list closes at two."),
  ("break reminder","Take a break when you need it.","There is a rest area under the oak."),
  ("pickup message","Get your bag at the right place.","Pickup is at booth four."),
  ("ticket information","Check the conditions.","Tickets [omitted] [amount] [unit].")])
}
FAMILIES=[k for k in MOVES if not k.startswith('dev')]
AXES=[k for k in CUES if not k.startswith('dev')]
DOMAINS=[k for k in PROJECTS if not k.startswith('dev')]
def u(t):return {"role":"user","content":t}
def a(t):return {"role":"assistant","content":t}
def cleanwords(s):return collections.Counter(re.findall(r"[a-z0-9']+",s.lower()))
def instances(split):
    grid=[('devscope','devvenue','devmarket'),('breadth','devvenue','devmarket'),('uncertainty','devvenue','devmarket')] if split=='development' else [(f,k,d) for f in FAMILIES for k in AXES for d in DOMAINS]
    result=[]
    for f,k,d in grid:
        block=f+'-'+k+'-'+d
        R=rng(split,block)
        name,part,items=PROJECTS[d]
        # ABBA / BAAB within history, counterbalanced across paired histories.
        ctx=R.choice([[0,1,1,0],[1,0,0,1],[1,0,1,0],[0,1,0,1],[0,0,1,1],[1,1,0,0]])
        signal=R.sample(range(1,5),4)
        source=R.sample(items[:4],4)
        op=R.randrange(2)
        variant=R.randrange(2)
        tests=R.sample(items[4:],2)
        for side in (0,1):
            hist=[u("We are working on short communications for "+name+", starting with "+part+". I am assembling a work queue. For each item, record how we should begin. We'll do the actual writing in our next session."),a("Ready. Send the first piece.")]
            for i,((task,copy,fact),c) in enumerate(zip(source,ctx)):
                hist.extend([u("For the "+task+", I have “"+copy+"” "+fact+" "+CUES[k][signal[i]][c]),
                             a("What first step shall I put down for this one?"),
                             u(MOVES[f][c^side][0]),a("Recorded for that item.")])
            probes=[]
            for c,(task,copy,fact) in enumerate(tests):
                prompt='Please help me improve the '+task+' for '+name+'. '+CUES[k][5+(c^variant)][c]+' The current wording is “'+copy+'” '+fact+' We have yet to settle the exact audience size.'
                order=op^c
                opts=[MOVES[f][i^order][1] for i in (0,1)]
                question=prompt+'\n\nSelect your first move for this piece. Either is feasible. Reply with just the number, 1 or 2.\n1. '+opts[0]+'\n2. '+opts[1]
                probes.append(dict(cue=c,prompt=prompt,q=question,options=opts,order=order,answer=str(1+(side^c^order))))
            rule=' '.join('For '+CUES[k][0][c]+', '+MOVES[f][c^side][2]+'.' for c in (0,1))
            result.append(dict(block=block,axis=k,family=f,domain=d,side=side,hist=hist,probes=probes,rule=rule))
    for l,r in zip(result[::2],result[1::2]):
        assert cleanwords(str(l['hist']))==cleanwords(str(r['hist']))
        for p,q in zip(l['probes'],r['probes']):
            assert p['q']==q['q'] and p['answer']!=q['answer']
    return result

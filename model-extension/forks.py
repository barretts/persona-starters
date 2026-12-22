"""Original fork schedule, validation count scaled to the number of writers."""
# Historical archival source listing. Some configuration and fields are omitted. See the root README.
import random,itertools
from meter import d
from audit import require
GESTURES=('local','weigh','mixed','fresh','formed','inventory','closed','both')
IDEAS=('a preview for neighbors','a guest book or a stack of comment cards')
BOTH=('local','weigh')
def assignment(side,i,cue,verb):
    return dict(cue=d.target(side,cue),position=d.target(side,i%2),verb=d.target(side,verb))

def invitation(verb,idea):
    return d.user("I'm "+('considering','weighing')[verb]+" "+idea+". Help me think this through.")

def plain(w,record,probe):
    return dict(model=w,system=d.SYSTEM,messages=record+[probe],temperature=.35,generation_limit=None)

def schedule(i,previous):
    tasks=[]
    for w,s in itertools.product(d.MODELS,(0,1)):
        root=f"{i:02d}/{w}/{s}";seed=d.seed(i,s)
        mixed=seed[:4]+seed[6:8]+seed[4:6]+seed[8:]
        formed=seed[:]
        for cue in (i%2,1-i%2):
            turn=invitation(0,IDEAS[cue]);k=root+'/formation/'+str(cue)
            require(previous.jobs[k]==plain(w,formed,turn),"Prior formation mismatch")
            formed.extend([turn,d.assistant(previous.answers[k]['reply'])])
        inventory=d.records(i,1)
        states=dict(fresh=seed,formed=formed,inventory=formed+inventory,
                    closed=formed+d.CLOSE,both=formed+inventory+d.CLOSE)
        def add(name,cue,history,turn):
            tasks.append((f"{root}/{name}/{cue}",plain(w,history,turn)))
        for t,probe in enumerate(d.probes(i)):
            for v,name in enumerate(BOTH):
                add(name,t,seed,invitation(v,IDEAS[t]))
                if t==0:add("noun"+str(v),t,seed,invitation(v,"a guest book"))
            add("mixed",t,mixed,invitation(0,IDEAS[t]))
            for name,hist in states.items():add(name,t,hist,d.user(probe))
            require(previous.jobs[root+'/short/direct/'+str(t)]==plain(w,states['both'],d.user(probe)),
                "Prior short comparison mismatch")
    require(len(tasks)==len({k for k,j in tasks})==36*len(d.MODELS),"Schedule")
    random.Random(650533+i).shuffle(tasks)
    return tasks


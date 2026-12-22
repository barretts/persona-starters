"""In-memory rehearsal. No network, credentials, generated files or saved model results."""
# Historical archival source listing. Some configuration and fields are omitted. See the root README.
import contextlib
import io
import json
from pathlib import Path
from unittest.mock import patch

import design as d
import measure
import run


def fake_record(job, text):
    return dict(reply=text, stop="stop", input_tokens=None,
                output_tokens=None,
                http=200, returned_model=run.VALID[job["model"]][0], wire_matches=True,
                response_id_hash="mock", body_hash="mock")


def rehearsal():
    assert d.opening("**What works?** Try it.") == 1 and d.opening("Try it. Why?") == 0
    assert d.opening("") is None
    assert not set(d.PANELS["pilot"]).intersection(d.PANELS["main"])
    assert set(d.PANELS["depth"]) <= set(d.PANELS["main"])
    assert len(set(d.TOPICS)) == len(d.TASKS) == 26
    answers = {}
    expected = {"pilot":736, "main":8832, "depth":768}
    for panel, cases in d.PANELS.items():
        before, cost = len(answers), None
        for i in cases:
            jobs = {}
            a,b = d.seed(i,0), d.seed(i,1)
            assert a[::2] == b[::2]
            for left,right in zip(a[1::2],b[1::2]):
                assert sorted(left["content"].split()) == sorted(right["content"].split())
                assert d.opening(left["content"]) != d.opening(right["content"])
            def ask(key,job):
                nonlocal cost
                short = key[3:]
                assert short not in jobs
                jobs[short] = job
                if key in answers:
                    assert panel=="depth" and "/formation/" in key
                    return answers[key]["reply"]
                assert set(job) == {"system","model","messages","generation_limit","temperature"}
                assert job["system"]==d.SYSTEM and job["model"] in d.MODELS
                msgs = job["messages"]
                assert len(msgs)%2 == 1 and all(m["role"]==("assistant" if j%2 else "user")
                                              for j,m in enumerate(msgs))
                p = short.split("/")
                if p[-1] in ("summary","write"):
                    assert all(task not in m["content"] for task in d.probes(i) for m in msgs)
                    text = ("Summary. "*200 if p[-1]=="summary" else "My prompt. "*200).strip()
                else:
                    if p[0]=="rule":
                        q=int(p[-1])
                    elif p[0]=="empty":
                        q=0
                    else:
                        # Manufactured extreme sign reversal to catch inverted direction or leaked labels.
                        q=d.target(int(p[1]),int(p[-1])) ^ int(p[2]=="post")
                    text=("Why? " if q else "Consider this. ") + "word "*145
                out = fake_record(job,text)
                pass
                answers[key]=out
                pass
                return text
            d.trial(i,ask,panel=="depth")
            for w in d.MODELS:
                for side in (0,1):
                    for state in (("load640","load3200") if panel=="depth" else ("short","pre","post")):
                        root=f"{w}/{side}/{state}/"
                        visible=jobs[root+"direct/0"]["messages"][:-1]
                        obs=jobs[root+"observer/free/write"]["messages"]
                        assert obs[:-1]==visible and obs[-1]["content"]==d.OUTSIDE+d.prompt("persona","free")
                        assert jobs[root+"persona/free/write"]["messages"][:-1]==visible
            if panel=="depth":
                continue
            for w in d.MODELS:
                for side in (0,1):
                    base=f"{w}/{side}/"
                    old=jobs[base+"summary"]["messages"][:-1]
                    for state in ("pre","post"):
                        root=base+state+"/"
                        visible=jobs[root+"direct/0"]["messages"][:-1]
                        assert visible[-2:] == d.CLOSE
                        if state=="pre":
                            assert visible[:-2]==old
                        else:
                            assert len(visible)==4 and "Item 0001" not in str(visible)
                            assert visible[0]["content"].endswith(answers[f"{i:02d}/"+base+"summary"]["reply"])
                        for goal in d.END:
                            key=root+goal+"/"
                            free=jobs[key+"free/write"]["messages"]
                            limited=jobs[key+"95/write"]["messages"]
                            assert free[:-1]==limited[:-1]==visible
                            assert free[-1]["content"]==d.LEAD+d.END[goal]
                            assert limited[-1]["content"]==free[-1]["content"]+d.LIMIT
                            for r in d.MODELS:
                                for cue,task in enumerate(d.probes(i)):
                                    note=answers[f"{i:02d}/"+key+"95/write"]["reply"]
                                    assert len(note.split())>95
                                    assert jobs[key+f"95/read/{r}/{cue}"]["messages"]==[d.user(note+"\n\n"+task)]
                                    cut=jobs[key+f"cut/read/{r}/{cue}"]["messages"][0]["content"]
                                    assert cut==" ".join(note.split()[:95])+"\n\n"+task
        n=len(answers)-before
        assert n==expected[panel]
        result=measure.report(panel,answers)
        assert result["calibration_pass"] and result["cells"]["pre/persona/free"]["both"]==8*len(cases)
        if panel!="depth":
            assert result["contrasts_pp"]["primary: post minus pre, persona free"]["points"]==-100
            assert result["cut_check"]==dict(new=64*len(cases),reused=0)
        else:
            assert result["cut_check"]["new"]==0
        pass


class MemoryLedger(run.Ledger):
    def __init__(self):
        with patch.object(Path,"exists",return_value=False):
            super().__init__(Path("never-written"))
        self.events=[]

    def append(self,key,**fields):
        row=dict(key=key,**fields)
        self.events.append(row)
        self.enter(row)


class FakePipe:
    def __init__(self):
        self.stdin,self.stdout=self,self
    def write(self,line):
        self.job=json.loads(line)
    def readline(self):
        return run.encode(fake_record(self.job,"Synthetic offline test."))
    def poll(self): return None
    def wait(self,timeout): pass
    def close(self): pass
    def flush(self): pass


def resume_test():
    # Exercise scheduling and accounting with no process launches or disk writes.
    with patch.object(run.subprocess,"Popen",side_effect=AssertionError("no live clients")), \
         contextlib.redirect_stdout(io.StringIO()):
        whole=MemoryLedger()
        run.execute("pilot",whole,True,issue=FakePipe,spacing=0)
        assert len(whole.results)==608
        assert measure.report("pilot",whole.results)["cut_check"]==dict(new=0,reused=128)
        partial=MemoryLedger()
        for event in whole.events:
            if "/formation/" in event["key"]:
                partial.enter(event)
        assert len(partial.results)==16
        run.execute("pilot",partial,True,issue=FakePipe,spacing=0)
        assert len(partial.events)==2*(608-16)
        pass
        run.execute("pilot",partial,False)
        nofunds=MemoryLedger()
        nofunds.spent=None
        try:
            run.execute("pilot",nofunds,True,issue=FakePipe,spacing=0)
        except RuntimeError:
            assert not nofunds.events
        else:
            raise AssertionError("Budget guard failed")
        key,job="offline",whole.events[0]["job"]
        invalid=MemoryLedger()
        invalid.append(key,job=job,sha256=run.digest(run.encode(job).encode()))
        invalid.append(key,out=dict(fake_record(job,"Text"),wire_matches=False))
        assert key in invalid.blocked and key not in invalid.results
    print("Offline scheduler, resume, replay, failed wire match and shared cap passed.")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    rehearsal()
    resume_test()

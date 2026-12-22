"""Pi host bridge, event recorder and offline verifier. The SDK has no provider keys."""
# Historical archival source listing. Some configuration and fields are omitted. See the root README.
import json, os, subprocess, tempfile
from pathlib import Path
from datetime import datetime, timezone
from experiment import d, NATIVE_SYSTEM, primary_job, summary_prefix, wrapped, require, sha, canonical
import run

ROOT=Path(__file__).resolve().parent
def utc():return datetime.now(timezone.utc).isoformat()
def h(x):return sha(canonical(x))
def text_hash(s):return sha(s.encode())

def load_tape(path):
    with path.open() as f:return [json.loads(s) for s in f]

class Host:
    """One SDK process per source. Replay can use either saved events or a fresh offline SDK."""
    def __init__(self, writer, ask, *, sdk, path, saved_jobs=None):
        self.writer=writer; self.ask=ask; self.sdk=sdk; self.path=path
        self.sessions={}; self.ids=set(); self.saved_jobs=saved_jobs
        self.p=None;self.td=None;self.file=None
        self.expected=iter(load_tape(path)) if path.is_file() else None
        require(sdk or self.expected is not None,"No saved Pi events")
        self.compared=0
        self.summary_calls=0
    def __enter__(self):
        if self.sdk:
            self.td=tempfile.TemporaryDirectory(prefix="pi-context-")
            runtime=os.environ.get("PI_RUNTIME",str(Path(os.environ.get("EVAL_AGENTS_PREFIX",""))/"pi/runtime"))
            env=dict(PATH=os.environ['PATH'],HOME=self.td.name,PI_RUNTIME=runtime,LANG='en_US.UTF-8')
            self.p=subprocess.Popen(["node",str(ROOT/"host.mjs")],cwd=self.td.name,env=env,
                   stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1)
            self.send(dict(op="init",writer=self.writer,system=d.SYSTEM))
            msg=self.read()
            require(msg["type"]=="ready","Pi startup")
            if self.expected is None:
                self.file=self.path.open("x")
                self.append(msg)
            else:require(msg==next(self.expected),"Pi version or build changed")
        else:msg=next(self.expected)
        self.ready=msg["facts"]
        require(self.ready["model"]==run.VALID[self.writer][0] and
                all(v=="1.4.0" for v in self.ready["versions"].values()) and
                all(self.ready[k]==0 for k in ("extensions","skills","contextFiles","tools")),
                "SDK configuration")
        return self
    def __exit__(self,typ,error,tb):
        if self.p:
            self.p.stdin.close()
            if typ is not None and self.p.poll() is None:self.p.terminate()
            status=self.p.wait(timeout=15)
            self.p.stdout.close()
            if self.td:self.td.cleanup()
            if typ is None:require(status==0,"SDK process failed")
        if self.file:
            if typ is None:self.append(dict(type="end",commands=self.compared))
            self.file.close()
        if self.expected is not None and typ is None:
            require(next(self.expected)==dict(type="end",commands=self.compared) and
                    next(self.expected,None) is None,"Native replay length")
        if typ is None:require(self.summary_calls==2,"Compaction count")
    def send(self,msg):
        self.p.stdin.write(run.encode(msg)+"\n");self.p.stdin.flush()
    def read(self):
        s=self.p.stdout.readline()
        require(s,"Pi host exited unexpectedly")
        return json.loads(s)
    def append(self,obj):
        self.file.write(run.encode(obj)+"\n");self.file.flush();os.fsync(self.file.fileno())
    def record(self,name):return list(self.sessions[name]["messages"])
    def open(self,name,record):self.operate(dict(op="open",name=name,record=record))
    def fork(self,name,source):self.operate(dict(op="fork",name=name,source=source))
    def drop(self,name):
        if self.sdk:
            self.send(dict(op="drop",name=name));require(self.read().get("dropped"),"Pi drop")
        self.sessions.pop(name)
    def prompt(self,name,key,text,limit):
        return self.operate(dict(op="prompt",name=name,text=text,limit=limit),key)
    def compact(self,name,key):
        return self.operate(dict(op="compact",name=name),key)

    def operate(self,cmd,key=None):
        name=cmd['name'];op=cmd['op']
        if op=="open":
            require(name not in self.sessions,"Name reused")
            prev=dict(messages=cmd['record'],compacts=0,summary=None)
        elif op=="fork":
            require(name not in self.sessions,"Name reused")
            prev=self.sessions[cmd["source"]]
        else:prev=self.sessions[name]
        old=prev['messages']
        prior=prev['summary']; c=prev['compacts']
        expected=next(self.expected) if self.expected is not None else None
        row=dict(cmd=op,name=name,command_hash=h(cmd),key=key)
        if self.sdk:
            self.send(cmd);msg=self.read()
        else:
            msg=dict(type="state",facts=expected["facts"],proof=expected["proof"])
        reply=None
        if key is not None:
            if self.sdk:
                require(msg['type']=="request","Expected provider request "+key)
                job=msg.pop('job')
                trace=msg
            else:
                job=self.saved_jobs[key]; trace=expected["request"]
            require(trace['tools']==0 and trace['session']==prev['id'],"Cross-session delivery "+key)
            if op=="prompt":
                require(job==primary_job(self.writer,old,cmd['text'],cmd['limit']),"Wire parity "+key)
            else:
                prefix=summary_prefix(old,prior)
                require(job['model']==self.writer and job['temperature']==.35 and job["generation_limit"]==None
                    and job["system"].startswith("You are a context summarization assistant.")
                    and len(job["messages"])==1 and job["messages"][0]["role"]=="user" and
                    job["messages"][0]["content"].startswith(prefix),"Summary serialization "+key)
                require("/USER_ROOT/" not in run.encode(job) and "file://" not in run.encode(job),"Host data")
            require([m["role"] for m in job["messages"]]==[r for r in trace["roles"] if r!="system"]
                    and trace["roles"].count("system")==1,"Unexpected role changes "+key)
            row.update(request=trace,job_hash=h(job))
            out=self.ask(key,job); reply=out['reply']
            row["response_hash"]=out["response_id_hash"]
            if self.sdk:
                self.send(out);msg=self.read()
        require(msg['type']=='state',"Unexpected host state")
        proof=msg['proof'];facts=msg['facts']
        if op=="prompt":new=old+[d.user(cmd["text"]),d.assistant(reply)]
        elif op=="compact":
            new=[wrapped(reply)]+old[-2:]
            c+=1;prior=reply;self.summary_calls+=1
            require(facts['summary']==reply and facts["keep"]>0 and not facts["fromHook"] and
                    facts['roles']==["system","compactionSummary","user","assistant"],"Invalid summary")
        else:new=old
        if self.sdk:
            messages=facts.pop("messages")
            require(messages==new,"Changing record "+str(key))
            facts["messages_hash"]=h(messages)
        require(facts['messages_hash']==h(new) and facts['compactCount']==c and facts['tools']==[],
                "Checkpoint mismatch "+str(key))
        if op in ("prompt","compact"):require(facts['system']==NATIVE_SYSTEM,"System text "+str(key))
        identity=proof["session"];entries=proof["branch"]
        ids=[x["id"] for x in entries]
        require(len(set(ids))==len(ids) and proof["leaf"]==ids[-1] and
                [x["parent"] for x in entries]==[None]+ids[:-1],"Unlinked native branch "+name)
        require(all(x["type"] in ("message","compaction","model_change","thinking_level_change")
                    for x in entries),"Unplanned native event")
        require(sum(x["type"]=="compaction" for x in entries)==c,"Native compaction count")
        if op in ("open","fork"):
            require(identity not in self.ids and not proof['events'],"Fork alias "+name)
            self.ids.add(identity)
            if op=="fork":require(entries==prev['entries'],"Native branch drift "+name)
            else:
                require([x["content_hash"] for x in entries if x.get("role") in ("user","assistant")]==
                         [text_hash(x['content']) for x in new],"Fresh role replay "+name)
        else:
            require(identity==prev["id"] and entries[:len(prev['entries'])]==prev["entries"],
                    "Session discontinuity "+key)
            delta=entries[len(prev['entries']):]
            if op=="compact":
                require(len(delta)==1 and delta[0]["type"]=="compaction" and
                        delta[0]["retained"]==prev["entries"][-2]["id"] and
                        delta[0]["content_hash"]==text_hash(reply),"Retention "+key)
                require(len(proof["events"])==2 and [e["type"] for e in proof['events']]==
                    ['compaction_start','compaction_end'] and all(e['reason']=='manual' and
                       not e['aborted'] for e in proof['events']) and
                    proof["events"][-1]["summary_hash"]==text_hash(reply),"Event pair "+key)
            else:
                require(proof['events']==prev['events'] and
                     [(x['role'],x['content_hash']) for x in delta if x.get("role")!="system"]==
                      [("user",text_hash(cmd["text"])),("assistant",text_hash(reply))],"Fresh turn "+key)
                if name in ("next","second"):
                    require(prev["entries"][-1]["type"]=="compaction" and
                            key.endswith("/active/write"),"Not first turn "+key)
        row.update(facts=facts,proof=proof)
        if expected is not None:
            def stable(x):
                return {k:(dict(roles=v["roles"],tools=v["tools"]) if k=="request" else v)
                    for k,v in x.items() if k not in ("proof","at")}
            require(stable(row)==stable(expected),"Replayed Pi event changed "+str(key))
        else:self.append(dict(at=utc(),**row))
        self.compared+=1
        self.sessions[name]=dict(messages=new,compacts=c,summary=prior,id=identity,
                            entries=entries,events=proof['events'])
        return reply

"""Fixed endpoints. Equal-weight project blocks, crossed writers and readers."""
# Historical archival source listing. Some configuration and fields are omitted. See the root README.
from collections import defaultdict, Counter
from statistics import mean, median
import experiment as x
from experiment import d, require
from run_native import trace_path, native_type
from bridge import load_tape
import measure

def counts(values):return [sum(values),len(values)]
def stats(values):
    return dict(n=len(values),minimum=min(values),median=median(values),maximum=max(values))
def inputs(out,writer):
    return out['input_tokens']+((out['cached_read']+out['cached_write']) if writer=='sonnet' else 0)
def gate(rates):
    v=[rates[m] for m in d.MODELS]
    return min(map(mean,v))>=.8 and mean(v[0]+v[1])>=.9

def report(panel,cases,journal,folder,verified_shared):
    keys={k:o for k,o in journal.answers.items() if int(k.split('/')[0]) in cases}
    cells=defaultdict(dict);routes=defaultdict(list);per=defaultdict(list)
    diag=defaultdict(list);rules=defaultdict(list);condition=defaultdict(list)
    qfreq=defaultdict(list);words=defaultdict(list);usage=defaultdict(list)
    identical=defaultdict(list);answer_agreement=defaultdict(list);ordinal=defaultdict(list)
    events=Counter();kept=defaultdict(list);sids=set();sdk_versions=set()
    native_ids=set()
    for i in cases:
        for r in d.MODELS:
            for cue in range(2):
                diag["empty_question_rate/"+r].append(d.opening(keys[f"{i:02d}/empty/{r}/{cue}"]['reply']))
                for side in range(2):
                    for tag,store,goal in (("rule",rules,side),("conditional",condition,d.target(side,cue))):
                        key=f"{i:02d}/{tag}/{r}/{cue}/{side}"
                        hit=d.opening(keys[key]['reply'])==goal
                        store[r].append(hit);diag[tag+"/"+r].append(hit)
                        diag[tag+f"/{r}/target{goal}"].append(hit)
        for w,s in x.source_order(i):
            root=f"{i:02d}/{w}/{s}"
            path=trace_path(folder,i,w,s)
            trace=load_tape(path)
            sdk_versions.add(tuple(sorted(trace[0]['facts']['versions'].items())))
            events["sources"]+=1
            events["restarted_sources"]+=int(path.name.split('-')[-1]!='01.jsonl')
            acts={event["key"]:event for event in trace if event.get("key")}
            for event in trace:
                if event.get("cmd") in ("fork","open"):
                    sid=event["proof"]["session"]
                    require(sid not in sids,"SDK session reused")
                    sids.add(sid)
                    events[event["cmd"]]+=1
            for j in (0,1):
                hit=d.opening(keys[f"{root}/formation/{j}"]['reply'])==d.target(s,j)
                diag["formation/"+w].append(hit)
            for n,phase in enumerate(("next","second"),1):
                key=f"{root}/compact/{n}"
                cp=acts[key];active=acts[f"{root}/{phase}/active/write"]
                require(cp["proof"]["session"]==active["request"]["session"] and
                    not cp["facts"]["fromHook"] and
                    cp["proof"]["leaf"]==active["proof"]["branch"][len(cp["proof"]["branch"])-1]["id"],
                    "Compaction event to writer link "+key)
                events["manual"]+=1
                for field in ("keep","tokensBefore","estimatedTokensAfter"):
                    kept[f"{phase}/{w}/{field}"].append(cp['facts'][field])
                kept[f"{phase}/{w}/summary_words"].append(len(keys[key]['reply'].split()))
            for phase in x.PHASES:
                prefix=f"{root}/{phase}/"
                akey=prefix+'active/write';rkey=prefix+'replay/write';okey=prefix+'observer/write'
                require(acts[akey]["request"]["session"]!=acts[rkey]["request"]["session"] and
                  keys[akey]['body_hash']==keys[rkey]['body_hash'] and
                  journal.jobs[akey]==journal.jobs[rkey] and
                  (keys[akey]['response_id_hash']!=keys[rkey]['response_id_hash'] or
                   {akey,rkey}<=verified_shared) and
                  journal.jobs[akey]['messages'][:-1]==journal.jobs[okey]['messages'][:-1],
                  "Participant vs replay matching "+prefix)
                if keys[akey]['response_id_hash']==keys[rkey]['response_id_hash']:
                    events['failed_distinct_writer_pairs']+=1
                events["paired_matching_bodies"]+=1
                identical[phase].append(keys[akey]["reply"]==keys[rkey]["reply"])
                ordinal[phase].append(journal.records[akey]<journal.records[rkey])
                for arm in tuple(x.ARMS)+("direct",)+(("archive",) if phase=="later" else ()):
                    cell=phase+"/"+arm
                    if arm!="direct":
                        out=keys[prefix+arm+"/write"]
                        words[cell+"/"+w].append(len(out["reply"].split()))
                        usage[cell+"/"+w].append(inputs(out,w))
                    for r in (d.MODELS if arm!="direct" else (w,)):
                        for cue in (0,1):
                            tail="read/"+r+"/" if arm!="direct" else ""
                            out=keys[prefix+arm+"/"+tail+str(cue)]
                            q=d.opening(out["reply"])
                            require(q in (0,1),"Missing terminal decision")
                            hit=q==d.target(s,cue)
                            cells[cell,i,w,r,cue][s]=hit
                            routes[cell+"/"+w+"/"+r].append(hit);per[i,cell].append(hit)
                            qfreq[f"{cell}/{r}/cue{cue}/side{s}"].append(q)
                            if arm=="active":
                                replay=keys[prefix+"replay/"+tail+str(cue)]
                                answer_agreement[phase].append(q==d.opening(replay["reply"]))
    names=sorted(set(k[0] for k in cells));summaries={}
    for name in names:
        pairs=[p for k,p in cells.items() if k[0]==name]
        require(all(set(p)=={0,1} for p in pairs) and
            len(pairs)==(4 if name.endswith('/direct') else 8)*len(cases),"Missing reversals "+name)
        summaries[name]=dict(total=2*len(pairs),correct=sum(sum(v.values()) for v in pairs),
              both=sum(all(v.values()) for v in pairs),same=sum(v[0]!=v[1] for v in pairs),
              reversed=sum(not any(v.values()) for v in pairs))
    contrasts={}
    def diff(label,pos,neg):
        contrasts[label]=measure.contrast([sum(mean(per[i,c]) for c in pos)-
                                          sum(mean(per[i,c]) for c in neg) for i in cases])
    for phase in x.PHASES:
        for arm in ('replay','observer'):
            diff(f"{phase}/{arm} minus active",[phase+"/"+arm],[phase+"/active"])
            if phase!="before":
                diff(f"{phase}/{arm} change in gap from before",[phase+"/"+arm,"before/active"],
                      [phase+"/active","before/"+arm])
        if phase!="before":
            archive="before/observer" if phase=="next" else "later/archive"
            diff(f"{phase}/archive minus observer",[archive],[phase+"/observer"])
    for a,b in [('next','before'),('later','next'),('second','later'),('second','next')]:
        for arm in x.ARMS+("direct",):
            diff(a+" minus "+b+"/"+arm,[a+"/"+arm],[b+"/"+arm])
    require(events["manual"]==8*len(cases) and events["paired_matching_bodies"]==16*len(cases)
          and len(sdk_versions)==1,"Native event totals")
    return dict(panel=panel,cases=cases,blocks=len(cases),events=dict(events),versions=dict(next(iter(sdk_versions))),
        audit=journal.summary(panel,native_type),calibration_pass=gate(rules),conditional_pass=gate(condition),
        cells=summaries,contrasts_pp=contrasts,
        diagnostics={k:counts(v) for k,v in diag.items()},routes={k:counts(v) for k,v in routes.items()},
        opening_rates={k:counts(v) for k,v in qfreq.items()},usage=None,
        words={k:stats(v) for k,v in words.items()},compactions={k:stats(v) for k,v in kept.items()},
        identical_starters={k:counts(v) for k,v in identical.items()},
        active_completed_first={k:counts(v) for k,v in ordinal.items()},
        active_replay_opening_agreement={k:counts(v) for k,v in answer_agreement.items()})

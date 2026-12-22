// Archival host specification. Private runtime settings were removed.
throw new Error("Historical session host is offline.");
// Isolated Pi SDK host. No network credentials, extensions, context files or tool access.
// The only provider is a text stream connected over stdio to the metered parent process.
import assert from "node:assert/strict";
import {pathToFileURL} from "node:url";
import {join} from "node:path";
import {createInterface} from "node:readline";
import {createHash} from "node:crypto";
import {readFileSync} from "node:fs";
const digest=s=>createHash("sha256").update(s).digest("hex");
const lib=(name,...parts)=>join(process.env.PI_RUNTIME,"node_modules","@earendil-works",name,...parts);
const pkg=async name=>import(pathToFileURL(lib(name,"dist","index.js")));
globalThis.fetch=async()=>{throw Error("No direct network calls in the Pi process")};
const {createAgentSession,ModelRuntime,SessionManager,SettingsManager,DefaultResourceLoader,
       convertToLlm,estimateTokens}=await pkg("pi-coding-agent");
const ai=await pkg("pi-ai");
const versions=Object.fromEntries(["pi-ai","pi-agent-core","pi-coding-agent"].map(name=>
    [name,JSON.parse(readFileSync(lib(name,"package.json"),"utf8")).version]));
const built=Object.fromEntries(["pi-coding-agent/dist/core/agent-session.js",
  "pi-coding-agent/dist/core/session-manager.js","pi-coding-agent/dist/core/compaction/compaction.js",
  "pi-coding-agent/dist/core/messages.js","pi-coding-agent/dist/core/sdk.js",
  "pi-ai/dist/utils/transcript.js","pi-agent-core/dist/agent.js"].map(f=>[f,digest(readFileSync(lib(f)))]));
const cwd="/experiment", agentDir=process.cwd();
const provider="metered-text",api="metered-stream";
const identifiers={gemini:"gemini-3.7-flash",terra:"gpt-5.6-terra",haiku:"claude-haiku-5-5"};
const reader=createInterface({input:process.stdin,crlfDelay:Infinity});
const lines=reader[Symbol.asyncIterator]();
const send=obj=>process.stdout.write(JSON.stringify(obj)+"\n");
async function next(){const n=await lines.next();return n.done?null:JSON.parse(n.value)}
const init=await next();
const id=identifiers[init.writer];
assert.ok(id && init.system && init.op==="init");
const sessions=new Map();
let active=null;

function assistant(text,out){
  return {role:"assistant",content:[{type:"text",text}],api,provider,model:id,
    stopReason:["length"].includes(out?.stop)?"length":"stop",
    timestamp:Date.now()};
}
function unpack(m){
  assert.ok(m.role==="user"||m.role==="assistant");
  const text=typeof m.content==="string"?m.content:m.content.map(b=>{
    assert.equal(b.type,"text");return b.text;
  }).join("");
  assert.ok(text);
  return {role:m.role,content:text};
}
function visible(messages){
  for(const m of messages){
    assert.equal(m.toolsAdded?.length||0,0);
    assert.equal(m.toolsRemoved?.length||0,0);
  }
  return {system:ai.getCurrentSystemPrompt(messages),messages:messages.filter(m=>m.role!=="system").map(unpack)};
}
// This is the SDK's custom provider interface. The SDK controls the projection and
function streamSimple(model,context){
  assert.ok(active && !active.called);
  assert.equal(model.id,id); assert.equal(model.provider,provider);
  assert.equal(context.tools?.length||0,0);
  active.called=true;
  const stream=ai.createAssistantMessageEventStream();
  const projected=visible(context.messages);
  send({type:"request",job:{model:init.writer,...projected,temperature:0.35},
        roles:context.messages.map(m=>m.role),session:active.sm.getSessionId(),tools:0});
  (async()=>{
    const out=await next();
    assert.ok(out?.reply && out.wire_matches===true);
    const message=assistant(out.reply,out);
    active.out=out;
    const partial={...message,content:[]};
    stream.push({type:"start",partial});
    stream.push({type:"text_start",contentIndex:0,partial});
    stream.push({type:"text_delta",contentIndex:0,delta:out.reply,partial:message});
    stream.push({type:"text_end",contentIndex:0,content:out.reply,partial:message});
    stream.push({type:"done",reason:message.stopReason,message});
    stream.end();
  })().catch(err=>{console.error("Provider bridge stopped",err.message.slice(0,100));process.exit(2)});
  return stream;
}
const modelRuntime=await ModelRuntime.create({authPath:join(agentDir,"empty-auth.json"),modelsPath:null,
  modelsStorePath:join(agentDir,"empty-models.json"),allowModelNetwork:false,refreshOnCreate:false});
modelRuntime.registerProvider(provider,{baseUrl:"https://example.invalid",api,streamSimple,
  models:[{id,name:id,input:["text"],reasoning:false}]});
const model=modelRuntime.getModel(provider,id);
assert.equal(model.id,id);
function settings(){
  return SettingsManager.inMemory({cacheWarming:"off",compaction:{enabled:false},retry:{enabled:false}});
}
const resourceLoader=new DefaultResourceLoader({cwd,agentDir,settingsManager:settings(),
   noExtensions:true,noSkills:true,noContextFiles:true,noPromptTemplates:true,noThemes:true,
   systemPrompt:init.system,appendSystemPromptOverride:()=>[]});
await resourceLoader.reload();
assert.equal(resourceLoader.getExtensions().extensions.length,0);
assert.equal(resourceLoader.getSkills().skills.length,0);
assert.equal(resourceLoader.getAgentsFiles().agentsFiles.length,0);
send({type:"ready",facts:{versions,built,model:id,node:process.version,
    extensions:0,skills:0,contextFiles:0,tools:0,cwd}});

async function open(cmd){
  const {op,name,source}=cmd;
  assert.ok(!sessions.has(name));
  let sm;
  if(op==="fork"){
    const base=sessions.get(source).sm;
    const leaf=base.getLeafId();
    sm=SessionManager.inMemory(cwd,undefined,structuredClone([base.getHeader(),...base.getBranch()]));
    sm.createBranchedSession(leaf);
    assert.notEqual(sm.getSessionId(),base.getSessionId());
    assert.deepEqual(sm.getBranch().map(m=>m.id),base.getBranch().map(m=>m.id));
  } else {
    sm=SessionManager.inMemory(cwd);
    for(const m of cmd.record){
      assert.ok(m.content && ["user","assistant"].includes(m.role));
      sm.appendMessage(m.role==="assistant"?assistant(m.content):{role:"user",content:m.content,timestamp:Date.now()});
    }
  }
  const settingsManager=settings();
  const {session,modelFallbackMessage}=await createAgentSession({cwd,agentDir,sessionManager:sm,settingsManager,
       model,modelRuntime,resourceLoader,noTools:true,tools:[],thinkingLevel:"off"});
  assert.ok(!modelFallbackMessage);
  assert.equal(session.getActiveToolNames().length,0);
  const ctx={session,sm,settingsManager,events:[]};
  sessions.set(name,ctx);
  session.subscribe(e=>{
    if(e.type.startsWith("compaction_")){
      ctx.events.push({type:e.type,reason:e.reason,aborted:e.aborted??false,
         summary_hash:e.result?.summary?digest(e.result.summary):null,at:new Date().toISOString()});
    }
  });
}
function state(ctx){
  const {session,sm,events}=ctx;
  const entries=sm.getBranch();
  const proj=visible(convertToLlm(session.messages));
  const facts={...proj,roles:session.messages.map(m=>m.role),tools:session.getActiveToolNames(),
      compactCount:entries.filter(e=>e.type==="compaction").length};
  const proof={session:sm.getSessionId(),leaf:sm.getLeafId(),events:[...events],
    branch:entries.map(e=>({id:e.id,parent:e.parentId,type:e.type,at:e.timestamp,
      role:e.message?.role,retained:e.firstKeptEntryId,
      content_hash:e.message?.role==="user"||e.message?.role==="assistant"?digest(unpack(e.message).content):
        e.type==="compaction"?digest(e.summary):undefined}))};
  return {facts,proof};
}
async function handle(cmd){
  if(cmd.op==="open"||cmd.op==="fork")await open(cmd);
  const ctx=sessions.get(cmd.name);
  assert.ok(ctx);
  if(cmd.op==="drop"){ctx.session.dispose();sessions.delete(cmd.name);return {dropped:true}}
  const {session,sm,settingsManager,events}=ctx;
  let extra={};
  if(cmd.op==="prompt"||cmd.op==="compact"){
    assert.ok(!active);
    active={sm,called:false,limit:cmd.limit};
    if(cmd.op==="prompt"){
      const before=events.length;
      await session.prompt(cmd.text,{expandPromptTemplates:false});
      assert.equal(events.length,before);
      assert.equal(session.messages.at(-1).role,"assistant");
      assert.equal(unpack(session.messages.at(-1)).content,active.out.reply);
    }else{
      const tail=session.messages.slice(-2);
      assert.deepEqual(tail.map(m=>m.role),["user","assistant"]);
      const keep=tail.reduce((sum,m)=>sum+estimateTokens(m),0);
      settingsManager.applyOverrides({compaction:{enabled:false,keepRecentTokens:keep}});
      const priorLength=sm.getBranch().length;
      const first=sm.getBranch().at(-2).id;
      const before=events.length;
      const result=await session.compact();
      assert.deepEqual(events.slice(before).map(e=>[e.type,e.reason,e.aborted]),
        [["compaction_start","manual",false],["compaction_end","manual",false]]);
      const entry=sm.getLeafEntry();
      assert.equal(entry.type,"compaction");assert.ok(!entry.fromHook);
      assert.equal(entry.firstKeptEntryId,first);
      assert.equal(sm.getBranch().length,priorLength+1);
      assert.equal(entry.summary,result.summary);
      assert.equal(result.summary,active.out.reply);
      assert.deepEqual(session.messages.map(m=>m.role),["system","compactionSummary","user","assistant"]);
      assert.deepEqual(session.messages.slice(-2).map(unpack),tail.map(unpack));
      extra={summary:entry.summary,
        fromHook:!!entry.fromHook};
    }
    assert.ok(active.called && active.out);
    active=null;
  }
  const result=state(ctx);
  Object.assign(result.facts,extra);
  return result;
}
for(;;){
  const cmd=await next();if(!cmd)break;
  send({type:"state",...await handle(cmd)});
}
for(const ctx of sessions.values())ctx.session.dispose();

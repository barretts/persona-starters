// Archival source. Live transport and private configuration are unavailable.
const offlineBase="https://example.invalid";
function archivedTransport(){throw new Error("Historical adapter is offline")}
throw new Error("Historical adapter is offline. Use the archive recount instead.");
// Runtime for the isolated, text-only model calls. No agent workspace, tools or persistent chat.
// The gateway and optional public endpoints receive only the caller's explicit parameters.
import fs from "node:fs";
import path from "node:path";
import os from "node:os";
import {pathToFileURL} from "node:url";
import {createHash} from "node:crypto";
import {createInterface} from "node:readline";
import process from "node:process";
const models = {
  sonnet: ["global.anthropic.claude-sonnet-4-6", "claude-sonnet-4-6"],
  haiku: ["us.anthropic.claude-haiku-4-5-20251001-v1:0", "claude-haiku-4-5-20251001"],
  mini: ["gpt-4o-mini", "gpt-4o-mini"]
};
const hash=x=>createHash("sha256").update(x).digest("hex");
const deployment = process.env.PS_TRANSPORT || "depot";
let aeh=null;
const safeModel=s=>String(s||'').replace(/[^\w.:-]/g,'').slice(0,100);
const textblocks=xs=>xs.filter(b=>b.type==="text").map(b=>b.text).join("");
const sanitizeTurns=xs=>xs.map(x=>({role:x.role,content:Array.isArray(x.content)?textblocks(x.content):x.content}));
const eq=(a,b)=>a.length===b.length&&a.every((m,i)=>m.role===b[i].role&&m.content===b[i].content);
function errorClass(code) {
  return ({400:"bad-request",401:"auth",403:"forbidden",404:"missing",408:"timeout",413:"size",422:"invalid",429:"rate"})[code]||("http-"+code);
}
async function call(job) {
  const {model,system,messages,temperature}=job;
  const isClaude=model!=="mini";
  if(!(model in models)||typeof system!=="string"||!system||!Array.isArray(messages)||!messages.length||
    messages.some((m,i)=>m.role!==(i%2?"assistant":"user")||typeof m.content!=="string"||!m.content)||
    messages.at(-1).role!=="user") throw Error("invalid-call");
  const start=Date.now();
  const modelId=models[model][deployment==="public"?1:0];
  const payload={temperature,messages};
  let obj, wire, http, reqid=null, transport;
  if(isClaude && deployment==="depot") {
    if(!aeh) aeh=await import(pathToFileURL(path.join(process.env.AEH_ROOT,'dist','direct.js')));
    const spec={schema_version:"1",provider:"anthropic-bedrock",endpoint:offlineBase,model:modelId,parameters:{system,...payload},timeout_ms:60000};
    if(!aeh.validateDirectRequestV1(spec)) throw Error("invalid-AEH-spec");
    const r=await aeh.runDirectRequestV1(spec,{});
    http=r.status==="completed"?200:r.error?.status;
    if (!aeh.validateDirectResultV1(r)) throw Error("invalid-AEH-result");
    if(r.status!=="completed")return {error:http?errorClass(http):r.status,http,retry_s:Number(r.error?.headers?.["retry-after"])||0};
    obj=r.response; reqid=r.request_id; wire=r.wire_request?.body;transport="AEH-direct-v1";
  } else {
    const headers={"Content-Type":"application/json"};
    let url;
    if (isClaude) {
      url="https://api.anthropic.com/v1/messages";wire={model:modelId,system,...payload};transport="public-messages";
    } else {
      if(deployment==="depot"){
        url=offlineBase.replace(/\/$/,'')+"/chat/completions";
        transport="depot-chat-completions";
      }else{
        url="https://api.openai.com/v1/chat/completions";transport="public-chat-completions";
      }
      wire={model:modelId,temperature,messages:[{role:"system",content:system},...messages]};
    }
    if(new URL(url).protocol!=="https:")throw Error("bad-transport");
    const r=await archivedTransport(url,{method:"POST",body:JSON.stringify(wire),headers,signal:AbortSignal.timeout(60000),redirect:"error"});
    http=r.status;
    if(!r.ok)return {error:errorClass(http),http,retry_s:Number(r.headers.get("retry-after"))||0};
    reqid=r.headers.get("x-request-id");
    obj=await r.json();
  }
  let reply,stop,match;
  if(isClaude){
    reply=textblocks(obj.content);
    stop=obj.stop_reason;
    match=eq(sanitizeTurns(wire.messages),messages)&&(Array.isArray(wire.system)?textblocks(wire.system):wire.system)===system;
  } else {
    reply=obj.choices[0].message.content;stop=obj.choices[0].finish_reason;
    match=wire.messages[0].content===system&&eq(sanitizeTurns(wire.messages.slice(1)),messages);
  }
  match=match && wire.temperature===temperature && !wire.tools;
  const id=String(obj.id||"");
  const rid=String(reqid||"");
  if(typeof reply!=="string") return {error:'bad-content',http};
  return {
    transport,request_model:modelId,returned_model:safeModel(obj.model),http,
    request_id_hash:rid?hash(rid):null,response_id_hash:id?hash(id):null,
    body_hash:hash(JSON.stringify(wire)),wire_matches:!!match,
    stop:safeModel(stop),
    elapsed_ms:Date.now()-start,reply
  };
}
const rl=createInterface({input:process.stdin,crlfDelay:Infinity});
for await(const raw of rl){
 let r;
 try{r=await call(JSON.parse(raw));}catch(e){
   const acceptable=new Set(["invalid-AEH-spec","invalid-AEH-result","invalid-call","provider-unavailable","bad-transport"]);
   r={error:acceptable.has(e?.message)?e.message:safeModel(e?.cause?.code||e?.code||e?.name||"client-error")};
 }
 process.stdout.write(JSON.stringify(r)+"\n");
}

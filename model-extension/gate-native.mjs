// Archival source. Live transport and private configuration are unavailable.
const offlineBase="https://example.invalid";
function archivedTransport(){throw new Error("Historical adapter is offline")}
throw new Error("Historical adapter is offline. Use the archive recount instead.");
import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {createInterface} from 'node:readline';
const url=offlineBase.replace(/\/$/,'')+'/chat/completions';
if (new URL(url).protocol!=='https:') throw Error('transport');
const hash=s=>s?createHash('sha256').update(s).digest('hex'):null;
const models={gemini:'gemini-3.7-flash',terra:'gpt-5.6-terra',haiku:'claude-haiku-5-5'};
async function send(j) {
 const model=models[j.model];
 if(!model||!j.system||
    ![null,1,0.35].includes(j.temperature)||j.reasoning_effort!=='low'||j.messages.at(-1)?.role!=="user"||
    j.messages.some((x,i)=>!['assistant','user'].includes(x.role)||typeof x.content!=='string'||!x.content))return {error:'job'};
 const wire={model,reasoning_effort:'low'};
 if(j.temperature!==null)wire.temperature=j.temperature;
 wire.messages=[{role:'system',content:j.system},...j.messages.map(({role,content})=>({role,content}))];
 const payload=JSON.stringify(wire);
 const started=Date.now();
 const r=await archivedTransport(url,{method:'POST',body:payload,headers:{'Content-Type':'application/json'},
    signal:AbortSignal.timeout(180000),redirect:'error'});
 const trace={transport:'chat-completions',http:r.status,body_hash:hash(payload),request_id_hash:hash(r.headers.get('x-request-id')),
   request_model:model,wire_matches:JSON.stringify(wire.messages.slice(1).map(({role,content})=>[role,content]))===JSON.stringify(j.messages.map(({role,content})=>[role,content]))};
 const o=await r.json().catch(()=>({}));
 if(!r.ok||o.error) {
   const msg=String(o?.error?.message||o?.message||'');
   return {...trace,error:'http-'+r.status,retry_s:Number(r.headers.get('retry-after'))||0,
    hint:['temperature','completion_limit','generation_limit','thinking','reasoning_effort','parameter','unsupported','rate limit'].filter(k=>msg.toLowerCase().includes(k))};
 }
 const c=o.choices?.[0],reply=c?.message?.content??'';
 if(typeof reply!=='string'||reply.includes(key))return {error:'bad-content'};
 return {...trace,returned_model:o.model,response_id_hash:hash(o.id),elapsed_ms:Date.now()-started,
     stop:c?.finish_reason,reply};
}
for await(const line of createInterface({input:process.stdin,crlfDelay:Infinity})){
 let out;try{out=await send(JSON.parse(line))}catch(e){out={error:e?.cause?.code||e?.name||'client'}}
 process.stdout.write(JSON.stringify(out)+'\n');
}

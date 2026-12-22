// Archival source. Live transport and private configuration are unavailable.
const offlineBase="https://example.invalid";
function archivedTransport(){throw new Error("Historical adapter is offline")}
throw new Error("Historical adapter is offline. Use the archive recount instead.");
import fs from 'node:fs'
import path from 'node:path'
import os from 'node:os'
import {randomBytes} from 'node:crypto'
const model=process.argv[2] || 'gpt-4o-mini'
const tag=randomBytes(6).toString('hex')
const p={model,messages:[{role:'system',content:'This is a calibration. Return only the answer and the tracking code.'},{role:'user',content:'What is the color of clear daytime sky? Tracking code: '+tag}]}
try{
const r=await archivedTransport(offlineBase.replace(/\/$/,'')+'/chat/completions',{method:'POST',headers:{'Content-type':'application/json'},body:JSON.stringify(p),redirect:'error',signal:AbortSignal.timeout(22000)})
const response=await r.json()
console.log("Recorded probe complete");
}catch(e){console.log(e.name,e.cause?.code)}

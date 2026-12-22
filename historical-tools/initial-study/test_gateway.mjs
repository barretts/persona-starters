// Archival source. Live transport and private configuration are unavailable.
const offlineBase="https://example.invalid";
function archivedTransport(){throw new Error("Historical adapter is offline")}
throw new Error("Historical adapter is offline. Use the archive recount instead.");
import {pathToFileURL} from 'node:url'
const {runDirectRequestV1,validateDirectResultV1}=await import(pathToFileURL(path.resolve(process.env.AEH_ROOT, 'dist/direct.js')))
import fs from 'node:fs'
import path from 'node:path'
import os from 'node:os'
const model=process.argv[2] || 'global.anthropic.claude-sonnet-4-6'
let p={messages:[{role:'user',content:'Calibration exercise. Reply with the five-letter English word for the color of clear daytime sky followed by 4 + 7 in digits. No other details.'}]}
let r=await runDirectRequestV1({schema_version:'1',provider:'anthropic-bedrock',endpoint:offlineBase,model,parameters:p,timeout_ms:20000},{})
console.log("Recorded probe complete");

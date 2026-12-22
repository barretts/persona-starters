// Archival host specification. Private runtime settings were removed.
throw new Error("Historical session host is offline.");
import {createRequire} from "node:module"
import {pathToFileURL} from "node:url"
import {join} from "node:path"
const req = createRequire(join(process.env.PI_RUNTIME,"package.json"))
const pkg = async name=>import(pathToFileURL(join(process.env.PI_RUNTIME,"node_modules","@earendil-works",name,"dist","index.js")))
const {createAgentSession,ModelRuntime,SessionManager,SettingsManager,DefaultResourceLoader,convertToLlm,estimateTokens}=await pkg("pi-coding-agent")
const ai=await pkg("pi-ai")
const cwd="/experiment",agentDir=process.cwd(),id="gpt-4o-mini"
const settingsManager=SettingsManager.inMemory({cacheWarming:"off",compaction:{enabled:false},retry:{enabled:false}})
const resourceLoader=new DefaultResourceLoader({cwd,agentDir,settingsManager,noExtensions:true,noSkills:true,noContextFiles:true,noPromptTemplates:true,noThemes:true,systemPrompt:"Research exercise.",appendSystemPromptOverride:()=>[]})
await resourceLoader.reload()
const modelRuntime=await ModelRuntime.create({authPath:join(agentDir,"test-auth.json"),modelsPath:null,modelsStorePath:join(agentDir,"test-models.json"),allowModelNetwork:false,refreshOnCreate:false})
function answer(text="Thanks.",d=null){
return {role:"assistant",content:[{type:"text",text}],api:"ctx-test",provider:"ctx",model:id,stopReason:"stop",timestamp:Date.now()}
}
function streamSimple(model,ctx,o){
const s=ai.createAssistantMessageEventStream()
const prompt=ai.getCurrentSystemPrompt(ctx.messages)
console.log("system",prompt.slice(0,100), "messages",ctx.messages.map(m=>m.role).join(" "), "tools",ai.getCurrentSystemMessage(ctx.messages)?.toolsAdded?.length??0)
const msg=answer("Thanks.",true)
s.push({type:"start",partial:{...msg,content:[]}})
s.push({type:"done",reason:"stop",message:msg})
s.end()
return s
}
modelRuntime.registerProvider("ctx",{baseUrl:"https://example.invalid",api:"ctx-test",streamSimple,models:[{id,name:id,input:["text"],reasoning:false}]})
const model=modelRuntime.getModel("ctx",id)
console.log("model",model?.id,resourceLoader.getExtensions().extensions.length,"extensions")
const sm=SessionManager.inMemory(cwd)
for(let i=0;i<4;i++){sm.appendMessage({role:"user",content:"My old project "+i,timestamp:Date.now()});sm.appendMessage(answer("A question? A suggestion."))}
const mk=async manager=>(await createAgentSession({cwd,agentDir,sessionManager:manager,settingsManager,model,modelRuntime,resourceLoader,noTools:true,tools:[],thinkingLevel:"off"})).session
const session=await mk(sm)
const emit=e=>{if(e.type.includes("compaction")||e.message?.errorMessage)console.log("event",e.type,e.reason,e.message?.errorMessage?.slice(0,70))}
session.subscribe(emit)
await session.prompt("Huge inventory. "+"Info. ".repeat(70))
await session.prompt("It is all finished. Thank you.")
const branch=SessionManager.inMemory(cwd,undefined,structuredClone([sm.getHeader(),...sm.getBranch()]))
branch.createBranchedSession(branch.getLeafId())
const pre=await mk(branch)
console.log("sessions",branch.getSessionId()!==sm.getSessionId(),branch.getEntries().length,sm.getEntries().length,session.messages.map(m=>m.role))
await pre.prompt("Pre")
const keepRecentTokens=session.messages.slice(-2).reduce((t,m)=>t+estimateTokens(m),0)
settingsManager.applyOverrides({compaction:{enabled:false,keepRecentTokens}})
const cp=await session.compact()
console.log("summary",cp.summary.slice(0,50),session.messages.map(m=>m.role),sm.getLeafEntry().type)
await session.prompt("Post")
pre.dispose()
session.dispose()

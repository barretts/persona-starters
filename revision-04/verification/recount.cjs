// Independent recount from JSONL, without the Python study functions or analysis tables.
const fs = require('node:fs'),assert=require('node:assert/strict');
const path = require("node:path");
const ledger = process.argv[2] || path.resolve(__dirname,'../../context-plus-one/quote-check/evidence/calls.jsonl');
const dataDir = path.resolve(__dirname,'../analysis');
const digest = require("node:crypto").createHash("sha256").update(fs.readFileSync(ledger)).digest("hex");
assert.equal(digest,"d8a630a1ab10c39141a184b382fab28ddcfe43c975ac63d9d22ce8e6d6d1b3d2");
const read = path=>fs.readFileSync(path,'utf8').trim().split('\n').map(s=>JSON.parse(s));
const calls=read(ledger);
const deliveries=calls.filter(o=>o.out?.reply);
const map=new Map(deliveries.map(x=>[x.key,x.out]));const freq={};
for(const {out}of deliveries)freq[out.response_id_hash]=(freq[out.response_id_hash]||0)+1;
const computed=JSON.parse(fs.readFileSync(path.join(dataDir,'quote-position.json'),'utf8'));
const keys=Array.from(map.keys()).filter(k=>!k.startsWith("00/")&&/^P.$/.test(k.split('/')[2]));
assert.equal(keys.length,368);
const med=xs=>{const x=[...xs].sort((a,b)=>a-b),n=x.length;return (x[(n-1)>>1]+x[n>>1])/2};
const item=k=>{
 const o=map.get(k),t=o.reply.trim(),p=t.indexOf('?');
 const n=s=>s.trim().split(/\s+/u).length;
 return {word:p<0?Infinity:n(t.slice(0,p+1)),len:n(t),
         flag:['length',].includes(o.stop)||freq[o.response_id_hash]>1};
};
const both=keys.map(k=>({block:Number(k.slice(0,2)),reader:k.split('/')[3],prompt:k.split('/')[2][1],p:item(k),o:item(k.replace('/P','/O'))}));
for(const reader of ['sonnet','mini']){
 for(const [group,ref] of Object.entries(computed.models[reader])){
  const subset=both.filter(v=>v.reader===reader&&(group==='pooled'||group==='fixed_'+v.prompt||
    group==='pair_screen'&&!v.p.flag&&!v.o.flag||group==='project_screen'&&![2,12].includes(v.block)));
  assert.equal(subset.length,ref.pairs);
  const groups=Object.groupBy ? Object.values(Object.groupBy(subset,v=>v.block)) : Array.from(new Set(subset.map(v=>v.block))).map(id=>subset.filter(v=>v.block===id));
  const earlier=groups.filter(x=>med(x.map(v=>v.o.word))<med(x.map(v=>v.p.word))).length;
  assert.equal(earlier,ref.project_directions.median_position.lower);
  const lower=groups.filter(x=>x.reduce((s,v)=>s+v.o.len-v.p.len,0)<0).length;
  assert.equal(lower,ref.project_directions.mean_words.lower);
  const gaps=groups.map(x=>x.reduce((s,v)=>s+(v.o.word<=25)-(v.p.word<=25),0));
  assert.equal(gaps.filter(x=>x>0).length,ref.project_directions.by25.higher);
  assert.equal(gaps.filter(x=>x===0).length,ref.project_directions.by25.tied);
  for(const side of ['p','o']){
   const vals=subset.map(z=>z[side]);
   assert.equal(med(vals.map(z=>z.word)),ref[side].median_position);
   assert.equal(med(vals.map(z=>z.len)),ref[side].median_words);
   assert.equal(vals.filter(z=>z.word<=25).length,ref[side].by25);
   if(group==='pooled'){
    const curves=fs.readFileSync(path.join(dataDir,'quote-first-mark.csv'),'utf8').trim().split('\n').slice(1)
      .map(x=>x.split(',')).filter(v=>v[0]===reader&&v[1]===(side==='p'?'in_role':'observer'));
    for(const row of curves)assert.equal(vals.filter(v=>v.word<=Number(row[2])).length,Number(row[3]));
    assert.equal(curves.length,299);
   }
  }
  console.log(reader,group,subset.length,'medians, word 25 and project direction counts agree.');
 }
}
console.log('Independent receipt recount matched all 1,196 cumulative values.');

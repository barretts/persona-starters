// Optional engineering test. Install Playwright in an independent test environment.
const {chromium}=require("playwright");
const fs=require("node:fs");
const path=require("node:path");
const os=require("node:os");
const {pathToFileURL}=require("node:url");
const assert=require("node:assert/strict");
(async()=>{
 const dir=fs.mkdtempSync(path.join(os.tmpdir(),'comparison-check-'));
 const browser=await chromium.launch({headless:true,...(process.env.BROWSER_PATH?{executablePath:process.env.BROWSER_PATH}:{})});
 try{
 for (const w of [390,1280]){
  const page=await browser.newPage({viewport:{width:w,height:900},acceptDownloads:true});
  page.setDefaultTimeout(5000);
  const remote=[],errors=[];
  page.on('request',r=>{if(r.url().startsWith('http'))remote.push(r.url())});
  page.on('pageerror',e=>errors.push(e.message));
  await page.goto(pathToFileURL(path.resolve(__dirname,'Demonstration.html')).href);
  assert.equal(await page.locator('#demo').isVisible(),true);
  await page.screenshot({path:path.join(dir,w+'.png'),fullPage:true});
  for(let i=0;i<12;i++){
    assert.equal(await page.locator('#position').textContent(),(i+1)+' of 12');
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth),true);
    const skip=i===2;
    const pick=page.locator('input[name=pick]').nth(skip?2:i%2);
    await pick.check();
    if(await page.locator('#familiar').isVisible()){
     assert.equal(await page.locator('#next').isDisabled(),true);
     await page.locator('input[name=f]').nth(i%3).check();
    }
    await page.locator('#next').click();
    if(i===0){
      await page.locator('#back').click();assert.equal(await pick.isChecked(),true);await page.locator('#next').click();
    }
  }
  assert.equal(await page.locator('#count').textContent(),'11 answered out of 12.');
  await page.locator('#return').click();
  await page.locator('#next').click();
  const [download]=await Promise.all([page.waitForEvent('download'),page.locator('#save').click()]);
  const out=JSON.parse(fs.readFileSync(await download.path(),'utf8'));
  assert.equal(out.mode,'software-demo');assert.equal(out.answers.length,12);assert.equal(out.answers[2].side,null);
  assert.deepEqual(remote,[]);assert.deepEqual(errors,[]);
  console.log(w,'px: local-only demo navigation, skip, previous, review and export OK');
  await page.close();
 }
 console.log(dir);
 }finally{await browser.close()}
})().catch(e=>{console.error(e.message);process.exit(1)});

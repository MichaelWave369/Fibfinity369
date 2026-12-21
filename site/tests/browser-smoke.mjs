import assert from 'node:assert/strict';
import {createRequire} from 'node:module';
import {readFile} from 'node:fs/promises';
const require=createRequire(import.meta.url);
const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright');
const base=process.env.STUDIO_URL||'http://127.0.0.1:8773/';
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_BINARY,args:['--no-sandbox']});
try{
 for(const width of [390,1280]){
  const ctx=await browser.newContext({viewport:{width,height:875},reducedMotion:'reduce',acceptDownloads:true});
  const page=await ctx.newPage(), failures=[],out=[]; page.setDefaultTimeout(7000);
  page.on('pageerror',e=>failures.push(e.message));
  page.on('console',c=>{if(c.type()==='error'&&!c.text().includes('400'))failures.push(c.text())});
  page.on('request',r=>{if(new URL(r.url()).origin!==new URL(base).origin)out.push(r.url())});
  await page.goto(width===390?new URL('observatory/',base).href:base);
  const run=async()=>{await page.getByRole('button',{name:'Run experiment'}).click(); await page.getByRole('status').filter({hasText:'Local result received'}).waitFor()};
  await page.getByRole('button',{name:'Run experiment'}).focus();await page.keyboard.press('Enter');
  await page.getByText('-8',{exact:true}).first().waitFor();
  const [file]=await Promise.all([page.waitForEvent('download'),page.getByRole('button',{name:'Export snapshot'}).click()]);
  const bytes=await readFile(await file.path());
  const snapshot=JSON.parse(bytes);assert.equal(snapshot.body.output.value,'-8');
  await page.getByRole('button',{name:'Step forward'}).click();await page.getByText('F(-5)',{exact:true}).waitFor();
  await page.locator('input[type=file]').setInputFiles({name:'one.json',mimeType:'application/json',buffer:bytes});
  await page.getByRole('status').filter({hasText:'Snapshot verified'}).waitFor();
  assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
  const station=async(label)=>{await page.getByRole('navigation').getByRole('button',{name:label}).click();await page.getByRole('heading',{name:label,exact:true}).waitFor()};
  const expected=async(text)=>{await page.getByText(text,{exact:false}).last().waitFor()};
  await station('Recurrence Foundry');await run();await expected('Negative step refused');
  await page.getByLabel('Domain',{exact:true}).selectOption('Q');await run();await page.getByText('[["0","1"],["1","2"]]',{exact:true}).waitFor();assert.equal(await page.getByText('Negative step refused',{exact:false}).count(),0);
  await station('Sideways Plane');await run();await page.getByRole('button',{name:'Coordinate 2,2: 1',exact:true}).click();await expected('(2, 2) = 1');
  await page.getByLabel('Family',{exact:true}).selectOption('index-sum');await run();await page.getByRole('button',{name:'Coordinate 2,2: 3',exact:true}).click();await expected('(2, 2) = 3');
  if(process.env.SHOTS)await page.screenshot({path:process.env.SHOTS+'/fib-plane-'+width+'.png',fullPage:true});
  await station('Tensor Chamber');await run();await page.getByRole('img',{name:/Projection/}).waitFor();
  await station('Directional Gear Lab');await run();await expected('Same state: false');
  await station('Coupling Lab');await run();await page.getByText('63',{exact:true}).last().waitFor();
  await station('Pocket Observatory');await run();await expected('"status":"affine"');
  await page.getByLabel('Observer',{exact:true}).selectOption('paired');await run();await expected('"status":"unique"');
  await station('Complex Lens');await run();await expected('Numerical interpolation');
  await station('Proof / Evidence Vault');await run();await expected('Source-bound prior build receipt');
  await page.locator('input[type=file]').setInputFiles({name:'tampered.json',mimeType:'application/json',buffer:Buffer.from('{}')});
  await page.getByRole('alert').filter({hasText:'digest mismatch'}).waitFor();
  assert.deepEqual(out,[]);assert.deepEqual(failures,[]);
  await ctx.close();
 }
 console.log('Nine live stations, desktop + 390px, keyboard, reduced motion, exact exports and replay, invalid file, assets under prefix, no page errors or off-origin requests.');
}finally{await browser.close();}

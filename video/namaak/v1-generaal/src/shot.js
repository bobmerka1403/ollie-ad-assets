const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});
const urls=process.argv.slice(2);
for(const [i,u] of urls.entries()){try{await p.goto(u,{waitUntil:'networkidle',timeout:45000});}catch(e){console.log('err',u,e.message)}
await p.waitForTimeout(2500);await p.screenshot({path:`/home/claude/namaak/v1/site_${i}.png`,fullPage:true});
const t=await p.evaluate(()=>document.body.innerText);require('fs').writeFileSync(`/home/claude/namaak/v1/site_${i}.txt`,t);
const f=await p.evaluate(()=>{const s=new Set();document.querySelectorAll('*').forEach(e=>{const c=getComputedStyle(e);s.add(c.fontFamily)});return [...s]});console.log(u,f.slice(0,8));}
await b.close();})();

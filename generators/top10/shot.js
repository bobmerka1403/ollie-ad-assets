const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
for(let k=1;k<=10;k++){await p.goto('file:///home/claude/top10/out/c'+k+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 const ov=await p.evaluate(()=>{let m=0;document.querySelectorAll('body *').forEach(e=>{const r=e.getBoundingClientRect();if(r.bottom>m)m=r.bottom});return m});
 await p.screenshot({path:'out/c'+k+'.png'});console.log('c'+k,'maxbottom',Math.round(ov));}
const q=await b.newPage({viewport:{width:2000,height:1000},deviceScaleFactor:1});
for(let k=1;k<=10;k++){await q.goto('file:///home/claude/top10/out/m'+k+'.html');await q.evaluate(()=>document.fonts.ready);await q.waitForTimeout(300);await q.screenshot({path:'out/m'+k+'.png',fullPage:true});}
await b.close()})()

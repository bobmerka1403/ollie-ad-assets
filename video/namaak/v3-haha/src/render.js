const {chromium}=require('playwright');(async()=>{const[,,out,a,b]=process.argv;const fs=require('fs');fs.mkdirSync(out,{recursive:true});
const br=await chromium.launch();const p=await br.newPage({viewport:{width:360,height:640},deviceScaleFactor:3});await p.goto('file:///home/claude/namaak/v5/src/ad.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);console.log(await p.evaluate(()=>fit()));
const L=a.includes(',')?a.split(',').map(Number):Array.from({length:+b-+a+1},(_,i)=>+a+i);let last='';
for(const f of L){await p.evaluate(f=>render(f),f);const k=await p.evaluate(()=>document.getElementById('pn').innerHTML);const o=`${out}/${String(f).padStart(4,'0')}.png`;if(k===last.k)fs.copyFileSync(last.o,o);else await p.screenshot({path:o,omitBackground:true});last={k,o}}
await br.close()})()

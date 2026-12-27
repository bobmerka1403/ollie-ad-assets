// node render.js <ad.html> <uitmap> <van> <tot> | node render.js <ad.html> <uitmap> 10,50,90
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
(async()=>{const [,,html,out,a,b]=process.argv;fs.mkdirSync(out,{recursive:true});
const br=await chromium.launch();const p=await br.newPage({viewport:{width:360,height:640},deviceScaleFactor:3});
await p.goto('file://'+path.resolve(html));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
const L=a.includes(',')?a.split(',').map(Number):Array.from({length:+b-+a+1},(_,i)=>+a+i);
for(const f of L){await p.evaluate(f=>render(f),f);await p.screenshot({path:`${out}/${String(f).padStart(4,'0')}.jpg`,type:'jpeg',quality:92})}
await br.close()})();

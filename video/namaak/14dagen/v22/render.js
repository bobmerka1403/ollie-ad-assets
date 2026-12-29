const {chromium}=require('playwright');(async()=>{const[,,v,out,a,b]=process.argv;const fs=require('fs');fs.mkdirSync(out,{recursive:true});
const br=await chromium.launch();const p=await br.newPage({viewport:{width:360,height:640},deviceScaleFactor:3});p.on('pageerror',e=>console.log(e.message));await p.goto('file://'+__dirname+'/ad.html?v='+v);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);await p.evaluate(()=>fit());
const L=a.includes(',')?a.split(',').map(Number):Array.from({length:+b-+a+1},(_,i)=>+a+i);
for(const f of L){await p.evaluate(f=>render(f),f);await p.screenshot({path:`${out}/${String(f).padStart(4,'0')}.png`,omitBackground:true})}
await br.close()})()
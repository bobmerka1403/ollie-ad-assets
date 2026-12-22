const {chromium}=require('playwright');
(async()=>{const br=await chromium.launch();const p=await br.newPage({viewport:{width:360,height:640},deviceScaleFactor:3});
await p.goto('file:///home/claude/namaak/v25/src/ad.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
for(const [f,n] of [[0,"ov1"],[40,"ov2"],[80,"ov3"],[110,"ov4"]]){await p.evaluate(f=>render(f),f);await p.screenshot({path:`/home/claude/namaak/v25/out/${n}.png`,omitBackground:true});}await br.close();})();

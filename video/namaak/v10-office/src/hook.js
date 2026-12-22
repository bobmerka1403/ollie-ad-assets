const {chromium}=require('playwright');
(async()=>{const br=await chromium.launch();const p=await br.newPage({viewport:{width:360,height:640},deviceScaleFactor:3});
await p.goto('file:///home/claude/namaak/v16/src/ad.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
await p.evaluate(()=>render(0));await p.screenshot({path:'/home/claude/namaak/v16/out/hook.png',omitBackground:true});await br.close();})();

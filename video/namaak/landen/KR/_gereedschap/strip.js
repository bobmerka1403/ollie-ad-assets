const {chromium}=require('playwright');const path=require('path');
(async()=>{const [,,html,out]=process.argv;const br=await chromium.launch();const p=await br.newPage({viewport:{width:360,height:1400},deviceScaleFactor:1});
await p.goto('file://'+path.resolve(html));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
await p.evaluate(()=>{render(330);document.documentElement.style.height='1400px';document.body.style.height='1400px';for(const id of ['sL','ld','win'])document.getElementById(id).style.cssText+=';height:1400px;overflow:visible;-webkit-mask-image:none;top:0';document.getElementById('hook').style.display='none';document.getElementById('ch').style.transform='none';for(const id of ['scan','st','bar'])document.getElementById(id).style.display='none';document.querySelectorAll('.hi').forEach(e=>e.classList.remove('hi'))});
await p.screenshot({path:out});await br.close()})();

const {chromium}=require('playwright');
(async()=>{
 const [,,outdir,a,b,step]=process.argv; const fs=require('fs'); fs.mkdirSync(outdir,{recursive:true});
 const br=await chromium.launch(); const p=await br.newPage({viewport:{width:360,height:640},deviceScaleFactor:3});
 await p.goto('file:///home/claude/namaak/v20/src/ad.html'); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(500);
 const list=a.includes(',')?a.split(',').map(Number):(()=>{const r=[];for(let f=+a;f<=+b;f+=+(step||1))r.push(f);return r})();
 for(const f of list){ await p.evaluate(f=>render(f),f); await p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))); await p.waitForTimeout(120); await p.screenshot({path:`${outdir}/${String(f).padStart(4,'0')}.jpg`,type:'jpeg',quality:92}); }
 await br.close();})();

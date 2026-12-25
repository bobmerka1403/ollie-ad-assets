// node render.js <ad.html> <outdir> <from> <to> [step]  |  node render.js <ad.html> <outdir> f1,f2,f3
const {chromium}=require('playwright');
(async()=>{
 const [,,html,outdir,a,b,step]=process.argv; const fs=require('fs'),path=require('path'); fs.mkdirSync(outdir,{recursive:true});
 const br=await chromium.launch(); const p=await br.newPage({viewport:{width:360,height:640},deviceScaleFactor:3});
 await p.goto('file://'+path.resolve(html)); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(500);
 const list=a.includes(',')?a.split(',').map(Number):(()=>{const r=[];for(let f=+a;f<=+b;f+=+(step||1))r.push(f);return r})();
 for(const f of list){ await p.evaluate(f=>render(f),f); await p.screenshot({path:`${outdir}/${String(f).padStart(4,'0')}.jpg`,type:'jpeg',quality:92}); }
 await br.close();})();

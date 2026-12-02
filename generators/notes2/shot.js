const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
for(const s of JSON.parse(fs.readFileSync('slugs.json'))){
 await p.goto('file:///home/claude/notes2/out/'+s+'.html');await p.evaluate(()=>document.fonts.ready);
 let k=1,pp=1,bot;
 for(let i=0;i<40;i++){bot=await p.evaluate(()=>document.getElementById('end').getBoundingClientRect().bottom);
  if(bot<=1262)break; if(pp>0.62){pp-=0.08}else{k-=0.02}
  await p.evaluate(([k,pp])=>{document.documentElement.style.setProperty('--k',k);document.documentElement.style.setProperty('--p',pp)},[k,pp]);}
 await p.screenshot({path:'out/NT_'+s+'.png'});console.log(s,'k',k.toFixed(2),'p',pp.toFixed(2),'bottom',Math.round(bot));}
await b.close()})()

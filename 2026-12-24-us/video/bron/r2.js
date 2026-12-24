const {chromium}=require('playwright');const fs=require('fs'),c=require('crypto');
(async()=>{const [,,html,out,a,b]=process.argv;fs.mkdirSync(out,{recursive:true});
const br=await chromium.launch({executablePath:process.env.CH});const p=await br.newPage({viewport:{width:360,height:640},deviceScaleFactor:3});
await p.goto('file://'+html);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);let re=0;
const sh=async()=>{await p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));return p.screenshot({type:'png'});};
const h=x=>c.createHash('md5').update(x).digest('hex');
for(let f=Math.max(0,+a-6);f<=+b;f++){await p.evaluate(f=>render(f),f);if(f<+a)continue;
 let x=await sh(),y=await sh(),k=0;while(h(x)!==h(y)&&k++<8){re++;x=y;y=await sh();}
 fs.writeFileSync(`${out}/${String(f).padStart(4,'0')}.png`,y);}
console.log(html.split('/').slice(-3)[0],a,b,'herkansingen',re);await br.close();})();

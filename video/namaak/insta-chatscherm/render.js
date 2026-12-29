// node render.js <versie> <uitmap> <van> <tot>  of  <versie> <uitmap> 10,50,90
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const[,,v,out,a,b]=process.argv;fs.mkdirSync(out,{recursive:true});const br=await chromium.launch();const p=await br.newPage({viewport:{width:400,height:300}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',e=>console.log(e.text()));
const http=require('http'),path=require('path');const s=http.createServer((q,r)=>{const f=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{if(e){r.statusCode=404;return r.end()}r.setHeader('content-type',f.endsWith('.html')?'text/html':f.endsWith('.js')?'text/javascript':'application/octet-stream');r.end(d)})}).listen(0);
await p.goto(`http://127.0.0.1:${s.address().port}/ad.html?v=${v}`);await p.evaluate(()=>READY);console.log(JSON.stringify(await p.evaluate(()=>INFO)));
const L=a.includes(',')?a.split(',').map(Number):Array.from({length:+b-+a+1},(_,i)=>+a+i);
for(const f of L){const d=await p.evaluate(f=>{render(f);return cv.toDataURL('image/jpeg',.93)},f);fs.writeFileSync(`${out}/${String(f).padStart(4,'0')}.jpg`,Buffer.from(d.slice(23),'base64'))}
await br.close();s.close()})();

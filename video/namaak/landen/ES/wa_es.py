# WhatsApp-slotscherm (iOS, Spaans toetsenbord met ñ) voor de lange ES-video's; vervangt het iMessage-slot van sjabloon v27/v28.
# Nagebouwd naar Brandons ES-origineel (frames 607-731). Geen link en geen webadres: foto-bericht met titel en "Informe de Ollie".
CSS = r'''
#sI{background:#efeae2}
#wwall{position:absolute;left:0;top:0;width:360px;height:640px;opacity:.11}
.wob{position:absolute;background:#d9fdd3;border-radius:13px;box-shadow:0 1px 1px rgba(0,0,0,.13)}
.wtm{font-size:10px;color:#667781;white-space:nowrap}
.wpill{position:absolute;border-radius:20px;background:rgba(255,255,255,.82);box-shadow:0 1px 5px rgba(0,0,0,.09)}
#wkb{position:absolute;left:0;right:0;top:331px;bottom:0;background:#d1d4db;border-radius:21px 21px 0 0}
.ky{position:absolute;height:40px;border-radius:5.5px;background:#fff;box-shadow:0 1px 0 #898a8d;font-size:22px;line-height:37px;text-align:center;color:#111}.ky.g{background:#abb0bc;font-size:15px;line-height:40px}
.wpop{position:absolute;width:46px;height:58px;border-radius:9px 9px 6px 6px;background:#fff;box-shadow:0 1px 5px rgba(0,0,0,.28);font-size:32px;text-align:center;line-height:48px;z-index:6;color:#111}
'''
TICK2='<svg width="15" height="9" viewBox="0 0 15 9" style="vertical-align:-1px"><path d="M1 5l2.600 2.700L9 1.200M6.300 6.300l1.300 1.400L13 1.200" fill="none" stroke="{c}" stroke-width="1.150" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def html(name, title, sub, sent_text, time='10:14', timel='10:14 p. m.', pos='50% 30%'):
    t2=TICK2.replace('{c}','#3497f9')
    return f'''<div class="sc" id="sI"><div id="wwall"></div>
 <div class="a" id="ith" style="left:0;right:0;top:0">
  <div class="wob" style="left:82px;top:30px;width:264px;height:232px"><div class="a" style="left:3px;top:3px;right:3px;height:148px;border-radius:10px 10px 0 0;overflow:hidden"><img src="couple.jpg" style="position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;object-position:{pos}"></div>
   <div class="a" style="left:3px;right:3px;top:151px;height:62px;background:#c8ebc1;border-radius:0 0 10px 10px"></div>
   <div class="a" style="left:10px;top:157px;font-size:12.400px;font-weight:700;line-height:16.500px;letter-spacing:-.1px;white-space:nowrap;color:#111">{title}</div>
   <div class="a" style="left:10px;top:193px;font-size:10.600px;color:#6b7d74">{sub}</div>
   <div class="a wtm" style="right:9px;top:216px">{timel} {t2}</div></div>
  <div class="wob" id="isn" style="right:16px;top:275px;height:27px;padding:0 9px 0 10px;transform-origin:100% 100%;white-space:nowrap"><span style="font-size:14.500px;line-height:26px;color:#111">{sent_text}</span><span class="wtm" id="wtk" style="margin-left:10px;position:relative;top:3px"></span></div>
 </div>
 <div class="a" style="left:0;right:0;top:0;height:88px;background:linear-gradient(rgba(240,236,229,.9) 0,rgba(240,236,229,.5) 100%);backdrop-filter:blur(9px)"></div><div class="a" style="left:0;right:0;top:88px;height:14px;background:linear-gradient(rgba(240,236,229,.5) 0,rgba(240,236,229,.15) 100%);backdrop-filter:blur(4px)"></div><div class="a" style="left:0;right:0;top:102px;height:10px;background:rgba(240,236,229,.08);backdrop-filter:blur(1.500px)"></div>
 <div class="a" style="left:30px;top:15px;font-size:15.500px;font-weight:600;color:#111">{time}</div>
 <svg class="a" style="left:277px;top:18px" width="66" height="13" viewBox="0 0 66 13"><rect x="0" y="8" width="3" height="4" rx="1" fill="#111"/><rect x="5" y="6" width="3" height="6" rx="1" fill="#111"/><rect x="10" y="3.500" width="3" height="8.500" rx="1" fill="#111"/><rect x="15" y="1" width="3" height="11" rx="1" fill="#b7b7b7"/><path d="M24 4.500a9 9 0 0 1 12 0M26.500 7.300a5.400 5.400 0 0 1 7 0M29 10a1.600 1.600 0 0 1 2 0" fill="none" stroke="#111" stroke-width="1.700" stroke-linecap="round"/><rect x="41" y="1.500" width="21" height="10" rx="3.200" fill="none" stroke="#9a9a9a" stroke-width="1.100"/><rect x="42.800" y="3.300" width="12" height="6.400" rx="1.800" fill="#111"/></svg>
 <div class="wpill" style="left:15px;top:44px;width:42px;height:40px"><svg width="42" height="40"><path d="M17 12.500l-6.500 7.500 6.500 7.500" fill="none" stroke="#111" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><text x="27.500" y="25" font-size="14" fill="#111" text-anchor="middle" font-family="Inter">2</text></svg></div>
 <div class="a" style="left:66px;top:46px;width:36px;height:36px;border-radius:50%;background:url(him.jpg) center/cover"></div>
 <div class="a" style="left:110px;top:48px;font-size:15px;font-weight:600;color:#111;white-space:nowrap">{name}</div><div class="a" style="left:110px;top:66px;font-size:10.500px;color:#8a8f8c">en línea</div>
 <div class="wpill" style="left:251px;top:44px;width:94px;height:40px"><svg width="94" height="40" viewBox="0 0 94 40"><rect x="14" y="13.500" width="16" height="13" rx="3" fill="none" stroke="#111" stroke-width="1.600"/><path d="M30 18l6.500-3.500v11L30 22z" fill="none" stroke="#111" stroke-width="1.600" stroke-linejoin="round"/><path d="M63.500 13.200c.8 4.800 3.700 8.800 8.300 10.700l2.300-2.400c.9-.6 2.100-.1 3.100.9l-.9 3.400c-7.300.3-14.700-7-15.300-14.300l3.400-1c1 1 1.500 2.300.9 3.300z" fill="none" stroke="#111" stroke-width="1.500" stroke-linejoin="round"/></svg></div>
 <div class="wpill" style="left:15px;top:286px;width:36px;height:36px;border-radius:50%"><svg width="36" height="36"><path d="M18 10.500v15M10.500 18h15" stroke="#111" stroke-width="1.700" stroke-linecap="round"/></svg></div>
 <div class="wpill" id="wfld" style="left:60px;top:287px;height:34px;border-radius:17px;background:rgba(255,255,255,.9)"></div>
 <div class="a" id="itx" style="left:71px;top:294px;font-size:14.500px;line-height:20px;white-space:pre;color:#111"></div>
 <svg class="a" id="wstk" style="top:296px" width="17" height="17" viewBox="0 0 17 17"><path d="M5 1.500h7a3.500 3.500 0 0 1 3.500 3.500v4.500L10 15.500H5A3.500 3.500 0 0 1 1.500 12V5A3.500 3.500 0 0 1 5 1.500zM15.300 9.700h-2.300a3 3 0 0 0-3 3v2.600" fill="none" stroke="#111" stroke-width="1.500" stroke-linejoin="round"/></svg>
 <div class="wpill" id="wcam" style="left:264px;top:286px;width:36px;height:36px;border-radius:50%"><svg width="36" height="36" viewBox="0 0 36 36"><path d="M9 13.500h4l1.800-2.700h6.400l1.800 2.700h4v11H9z" fill="none" stroke="#111" stroke-width="1.500" stroke-linejoin="round"/><circle cx="18" cy="18.800" r="3.300" fill="none" stroke="#111" stroke-width="1.500"/></svg></div>
 <div class="a" id="wsnd" style="left:308px;top:285px;width:37px;height:37px;border-radius:50%;background:#1daa61"><svg id="wmic" width="37" height="37" viewBox="0 0 37 37" style="position:absolute;left:0;top:0"><rect x="15.300" y="9.500" width="6.400" height="11.500" rx="3.200" fill="#fff"/><path d="M12.500 18a6 6 0 0 0 12 0M18.500 24v3.500" fill="none" stroke="#fff" stroke-width="1.700" stroke-linecap="round"/></svg><svg id="warw" width="37" height="37" viewBox="0 0 37 37" style="position:absolute;left:0;top:0"><path d="M10.500 18.300L27 10.500l-5.700 16.300-3.300-6.400z" fill="#fff"/><path d="M18 20.400l4.300-4.800" stroke="#1daa61" stroke-width="1.300"/></svg></div>
 <div id="wkb"><div id="ikb" style="position:absolute;inset:0"></div><svg class="a" style="left:25px;top:260px" width="24" height="24" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10" fill="none" stroke="#50535a" stroke-width="1.600"/><circle cx="8.700" cy="10" r="1.200" fill="#50535a"/><circle cx="15.300" cy="10" r="1.200" fill="#50535a"/><path d="M7.800 14.300a5 5 0 0 0 8.400 0" fill="none" stroke="#50535a" stroke-width="1.600" stroke-linecap="round"/></svg><svg class="a" style="left:314px;top:258px" width="20" height="28" viewBox="0 0 14 20"><rect x="4" y="1" width="6" height="11" rx="3" fill="none" stroke="#50535a" stroke-width="1.300"/><path d="M1 9a6 6 0 0 0 12 0M7 15v4M4 19h6" fill="none" stroke="#50535a" stroke-width="1.300" stroke-linecap="round"/></svg></div>
 <div id="wpops"></div>
</div>
'''
WALL = r'''{let r=11;const rnd=()=>{r=(r*1103515245+12345)%2147483648;return r/2147483648};let w='<svg width="360" height="640" xmlns="http://www.w3.org/2000/svg"><g fill="none" stroke="#8a6f4a" stroke-width="1.400" stroke-linecap="round" stroke-linejoin="round">';const S=['M0 6a6 6 0 1 0 12 0a6 6 0 1 0-12 0','M6 0l1.800 4 4.200.500-3 3 .800 4.500L6 10l-3.800 2 .800-4.500-3-3 4.200-.500z','M0 3c2-4 5-4 6 0c1-4 4-4 6 0c0 4-4 7-6 9c-2-2-6-5-6-9','M0 10c3-9 6 4 9-5s5 4 7-3','M1 1h10v8H6l-3 3V9H1z','M0 8l5-8 5 8zM2 8v5h6V8','M2 0v12M0 3l2-3 2 3M8 2a4 4 0 1 0 0 8','M0 2h12M2 2v9h8V2M4 5v4M8 5v4','M6 0v12M0 6h12M2 2l8 8M10 2l-8 8','M0 9a6 6 0 0 1 12 0zM6 3V0'];for(let y=0;y<17;y++)for(let x=0;x<9;x++){const p=S[Math.floor(rnd()*S.length)],rot=Math.round(rnd()*70-35);w+=`<path transform="translate(${x*41+(y%2?20:1)+rnd()*8} ${y*39+4+rnd()*8}) rotate(${rot} 6 6) scale(${1.15+rnd()*.35})" d="${p}"/>`}w+='</g></svg>';document.getElementById('wwall').innerHTML=w}
'''
def js(TY, SUG, t_send=673, t_tick1=682, t_tick2=699, timel='10:14 p. m.', slide=42):
    import json
    return WALL + r'''/* WhatsApp-slot */
const KR=['qwertyuiop','asdfghjklñ','zxcvbnm'];const KPOS={};
function kbd(sg){let h='<div class="a" style="left:0;right:0;top:6px;height:34px;display:flex;font-size:15px;color:#111">'+sg.map((w,i)=>`<div style="flex:1;text-align:center;line-height:34px;${i?'border-left:1px solid #b9bcc4':''}">${w}</div>`).join('')+'</div>';
 KR.forEach((r,ri)=>{const n=[...r].length,w=ri==2?30:30.500,g=ri==2?3.500:4.500,x0=ri==2?64:(360-(n*w+(n-1)*g))/2;[...r].forEach((c,i)=>{const x=x0+i*(w+g),y=47+ri*50.300;KPOS[c]=[x+w/2,y];h+=`<div class="ky" style="left:${x}px;top:${y}px;width:${w}px">${c}</div>`})});
 h+=`<div class="ky g" style="left:6px;top:147.600px;width:41px"><svg width="41" height="40" viewBox="0 0 41 40"><path d="M20.500 11l8 8.500h-4.300v6.500h-7.400v-6.500h-4.300z" fill="none" stroke="#111" stroke-width="1.600" stroke-linejoin="round"/></svg></div><div class="ky g" style="left:313px;top:147.600px;width:41px"><svg width="41" height="40" viewBox="0 0 41 40"><path d="M15.500 12.500h12.500a2.500 2.500 0 0 1 2.500 2.500v10a2.500 2.500 0 0 1-2.500 2.500H15.500L9.500 20zM18.500 17l6 6M24.500 17l-6 6" fill="none" stroke="#111" stroke-width="1.500" stroke-linejoin="round" stroke-linecap="round"/></svg></div><div class="ky g" style="left:6px;top:198px;width:85px">123</div><div class="ky" style="left:97px;top:198px;width:166px;font-size:15px;line-height:40px">espacio</div><div class="ky g" style="left:269px;top:198px;width:85px">intro</div>`;return h}
const TY='''+json.dumps(TY,ensure_ascii=False)+''',SUG='''+json.dumps(SUG,ensure_ascii=False)+''';
const TK2=c=>`<svg width="15" height="9" viewBox="0 0 15 9" style="vertical-align:-1px"><path d="M1 5l2.600 2.700L9 1.200M6.300 6.300l1.300 1.400L13 1.200" fill="none" stroke="${c}" stroke-width="1.150" stroke-linecap="round" stroke-linejoin="round"/></svg>`,TK1='<svg width="11" height="9" viewBox="0 0 11 9" style="vertical-align:-1px"><path d="M1 5l2.600 2.700L9 1.200" fill="none" stroke="#8696a0" stroke-width="1.150" stroke-linecap="round" stroke-linejoin="round"/></svg>',TK0='<svg width="10" height="10" viewBox="0 0 10 10" style="vertical-align:-1.500px"><circle cx="5" cy="5" r="4" fill="none" stroke="#8696a0" stroke-width="1"/><path d="M5 2.800V5l1.500 1" fill="none" stroke="#8696a0" stroke-width="1" stroke-linecap="round"/></svg>';
let KS=null;
function im(f){let s='',ka=-9,kc='';for(const[a,t]of TY)if(f>=a){s=t;ka=a;kc=t.slice(-1)}const sent=f>=T_SEND;if(sent)s='';
 const cur=(f>=609&&!sent)||(sent&&f<T_SEND+52&&((f-T_SEND)%30)<22)?'<span style="display:inline-block;width:1.500px;height:19px;background:#1daa61;vertical-align:-4px;margin-left:.500px"></span>':'';
 $('itx').innerHTML=s.replace(/ /g,'&nbsp;')+cur;$('warw').style.display=s?'block':'none';$('wmic').style.display=s?'none':'block';$('wcam').style.display=s?'none':'block';
 $('wfld').style.width=(s?240:195)+'px';$('wstk').style.left=(s?275:230)+'px';$('wsnd').style.opacity=(s&&f>=T_SEND-3)?.6:1;
 const w=s.split(' ').pop(),sg=SUG[s.endsWith(' ')?' ':w]||SUG[''];const key=sg.join('|');if(key!==KS){$('ikb').innerHTML=kbd(sg);KS=key}
 let p='';if(!sent&&f>=ka&&f<ka+3&&KPOS[kc]){const[x,y]=KPOS[kc];p=`<div class="wpop" style="left:${x-23}px;top:${331+y-52}px">${kc}</div>`}$('wpops').innerHTML=p;
 $('ith').style.transform=`translateY(${sent?-SLIDE*ez((f-T_SEND)/8):0}px)`;
 const b=$('isn');b.style.display=sent?'block':'none';b.style.opacity=kf(f,[[T_SEND,.3],[T_SEND+3,1]]);
 $('wtk').innerHTML=TIMEL+' '+(f>=T_TICK2?TK2('#3497f9'):f>=T_TICK1?TK1:TK0)}
'''.replace('T_SEND',str(t_send)).replace('T_TICK1',str(t_tick1)).replace('T_TICK2',str(t_tick2)).replace('TIMEL',json.dumps(timel)).replace('SLIDE',str(slide))
def install(d, name, title, sub, sent_text, TY, SUG, **kw):
    from es_common import block
    block(d,'#sI{background:#fff}','</style>',CSS)
    block(d,'<div class="sc" id="sI">','<div class="sc" id="sE">',html(name,title,sub,sent_text,pos=kw.pop('pos','50% 30%')))
    block(d,'/* iMessage-slot */','function place(',js(TY,SUG,**kw))

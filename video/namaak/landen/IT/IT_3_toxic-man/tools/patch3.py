# patch3.py <ad.html>: maakt van een verse kopie van v27-im-fine/src/ad.html de Italiaanse video 3 (toxic-man)
import sys
p=sys.argv[1];s=open(p,encoding='utf8').read()
def R(a,b):
    global s
    assert s.count(a)>=1,a[:70]
    s=s.replace(a,b)
def CUT(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
R('<html>','<html lang="it">')
R('font-size:19.3px;letter-spacing:-.55px;line-height:26.3px','font-size:HOOKFSpx;letter-spacing:-.55px;line-height:26.3px')
R('.m{position:absolute;border-radius:9px;background:#221e1a;color:#e9e5de;font-size:12.8px;line-height:15px;white-space:nowrap','.m{position:absolute;border-radius:9px;background:#221e1a;color:#e9e5de;font-size:13.05px;line-height:15.8px;white-space:nowrap')
R('Me exporting 187,412<br>private messages with<br>my boyfriend just to hear<br>an AI say I’m the toxic one.','io che esporto 187.412 messaggi<br>privati con la mia ragazza<br>solo per sentirmi dire da un’AI<br>che il tossico sono io')
R('<div class="band" style="top:226px;height:195px">','<div class="band" style="top:218px;height:203px">')
R('<div class="band" style="top:244px;height:150px">','<div class="band" style="top:244px;height:151px">')
R('Drop your conversation here','Molla qui la chat')
R('or click to upload','o clicca per sceglierla')
R('Strong signal','Segnale forte')
R('Continue →','Continua →')
R('Ben 🐻 chat.txt','Chat WhatsApp con Elisa ❤️.txt')
R("'Uploading…':'Checking messages…'","'Invio in corso…':'Controllo dei messaggi…'")
R('Your report is ready','Il tuo report è pronto')
R('Read the report →','Leggi il report →')
R("toLocaleString('en-US')","toLocaleString('de-DE')")
CUT("const L=[","const MS=[]","""const L=[['E','ce l’hai con me?'],['','no'],['E','sicuro?'],['','sì'],['E','non devi parlare, dimmi solo se sei a<br>casa'],['','guarda sto cinghiale ahah'],['E','un cinghiale, matteo.'],['E','ti ho lasciato le polpette in frigo'],['','ok grazie'],['E','buonanotte ❤️'],['E','buonanotte ❤️'],['E','ce l’hai con me?']];
const HI=['sicuro?','non devi parlare, dimmi solo se sei a<br>casa','buonanotte ❤️'];const XL=19,xl=t=>(t.split('<br>').length-1)*XL;
""")
R("d.innerHTML=(n?'<small>Ben</small>':'')+t;$('ch').appendChild(d);MS.push([d,Y,n?35.5:24.5,HI.includes(t)]);Y+=n?46:35}","d.innerHTML=(n?'<small>Elisa</small>':'')+t;$('ch').appendChild(d);MS.push([d,Y,(n?35.5:24.5)+xl(t),HI.includes(t)]);Y+=(n?46:35)+xl(t)}")
R("const PER=L.reduce((a,[n])=>a+(n?46:35),0);","const PER=L.reduce((a,[n,t])=>a+(n?46:35)+xl(t),0);")
CUT("const ST=[","const SC=[","""const ST=[[313,'Leggo 187.412 messaggi…'],[341,'Imparo a conoscere Elisa…'],[345,'Conto i “ce l’hai con me?”…'],[349,'Sto ancora contando…'],[353,'Imparo a conoscere Matteo…'],[357,'Leggo il papiro delle 2…'],[361,'Leggo la risposta di Matteo…'],[365,'Tutta qui, la risposta…'],[368,'Guardo il cinghiale…'],[372,'Trovo le polpette…'],[376,'Conto i “buonanotte”…'],[380,'Conto quelli di Matteo…'],[384,'Cerco chi è tossico…'],[388,'Guardo chi ignora Elisa…'],[392,'Ricontrollo…'],[396,'Ricontrollo ancora…'],[400,'Mi dispiace, Matteo…']];
""")
R('<em>Page ${n} of 6</em>','<em>Pagina ${n} di 6</em>')
GB='border-radius:12px;background:#e9e4da;font-size:24px;line-height:50px;padding-left:16px;letter-spacing:-.3px;color:#1d1a17;white-space:nowrap;transform-origin:0 50%'
CUT("const PG=[","let CUR=-1;","""const PG=[
[419,HD(1)+`<div class="h" style="top:90px">“ce l’hai con me?”</div><div class="lab" style="left:24px;top:137px">Volte che Elisa l’ha chiesto</div>
<div class="a" id="n61" style="left:22px;top:152px;font-size:66px;line-height:72px;font-weight:900;letter-spacing:-3px;color:#111">0</div><div class="a" id="bb" style="left:24px;top:228px;height:18px;border-radius:3px;background:#111"></div>
<div id="yn"><div class="lab" style="left:24px;top:262px">Volte che l’hai chiesto tu</div><div class="a" id="n2" style="left:22px;top:277px;font-size:66px;line-height:72px;font-weight:900;letter-spacing:-3px;color:#111">4</div><div class="a" style="left:24px;top:352px;width:5px;height:20px;border-radius:2px;background:#f5d90a"></div></div>
<div class="p" style="top:398px">Te l’ha chiesto dal dentista, Matteo. Due<br>volte durante un film che stavate<br>guardando insieme. Hai risposto “no” 388<br>volte e mai “perché me lo chiedi?”.</div>`],
[466,HD(3)+`<div class="h" style="top:90px">Hai smesso di dare la<br>buonanotte. Lei no.</div>
<div class="a" id="g1" style="left:24px;top:169px;width:188px;height:50px;"""+GB+"""">buonanotte ❤️</div><div class="a" id="g2" style="left:24px;top:229px;width:188px;height:50px;"""+GB+"""">buonanotte ❤️</div><div class="a" id="g3" style="left:24px;top:288.5px;width:188px;height:50px;"""+GB+"""">buonanotte ❤️</div>
<div class="a y" id="co" style="left:24px;top:345px;width:247px;height:50px;transform-origin:30% 50%"><div class="h" style="left:9px;top:8px;font-size:34px;line-height:36px;-webkit-text-stroke:.9px #1d1a17">47 notti di fila.</div></div>
<div class="p" style="top:417px">Alla 31ª ha aggiunto un punto di domanda.<br>Eri online.</div>`],
[513,HD(4)+`<div class="h" style="top:90px">Ti ha scritto 212<br>parole alle 2 di notte.</div>
<div class="a" id="b1" style="left:24px;top:169px;width:300px;height:123px;border-radius:8px;background:#e9e4da;font-size:12.4px;line-height:16.1px;padding:5.5px 8px;letter-spacing:-.25px;color:#2a2621;transform-origin:0 0;white-space:nowrap">ehi lo so che è tardi e non voglio litigare, è che mi<br>sembra di essere l’unica ad accorgersi quando<br>qualcosa non va. tipo oggi ti ho chiesto di<br>domenica e mi hai mandato un cinghiale.<br>bellissimo il cinghiale. però volevo parlare di<br>domenica, e non devi risolvere niente, mi basta<br>sapere che ci sei…</div>
<div id="re"><div class="lab" style="right:24px;top:302px;font-size:15px">Tu, alle 11:40</div><div class="a" id="b2" style="left:36px;top:330px;width:300px;height:81px;border-radius:14px;background:#d9fdd3;font-size:23px;line-height:31px;padding:9px 16px;letter-spacing:-.4px;color:#111;white-space:nowrap;transform-origin:100% 0">scusa dormivo, ne<br>parliamo dopo?</div></div>
<div class="p" style="top:431px">Non dormivi. Hai mandato il cinghiale ad<br>altre quattro persone.</div>`],
[560,HD(6)+`<div class="a" style="left:19px;top:92px;width:322px;height:272px;background:#fff;box-shadow:0 3px 12px rgba(0,0,0,.28);transform:rotate(-1.500deg)"><div class="a" style="left:7px;top:7px;right:7px;bottom:7px;overflow:hidden"><img src="couple.jpg" style="position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover"></div>
<svg class="a" style="left:0;top:0" width="322" height="272"><ellipse id="tc" cx="159" cy="70" rx="60" ry="47" stroke="#e2162f" stroke-width="4.200" fill="none" transform="rotate(-98 159 70)"/></svg></div>
<div class="a y" id="y1" style="left:24px;top:388px;height:44px"></div>
<div class="h" style="top:390px;left:29px;font-size:41px;line-height:42px;-webkit-text-stroke:1px #1d1a17">Sei tu, Matteo.</div>
<div class="p" style="top:480px;color:#9b9388">Ho controllato due volte. Lei pensa di<br>essere lei il problema. L’ha pensato 388<br>volte.</div>`]];
""")
CUT(" if(k==0){","/* iMessage-slot */",""" if(k==0){const t=ez((f-419)/17);$('n61').textContent=Math.round(388*t);$('bb').style.width=312*t+'px';$('yn').style.display=f>=434?'block':'none';$('n2').textContent=last(f,[[434,1],[436,2],[439,3],[443,4]])}
 if(k==1){[[1,470],[2,477],[3,485]].forEach(([i,a])=>{const e=$('g'+i);e.style.display=f>=a?'block':'none';e.style.transform=`scale(${kf(f,[[a,.75],[a+2,1.03],[a+4,1]])})`});const n=$('co');n.style.display=f>=492?'block':'none';n.style.transform=`rotate(-2deg) scale(${kf(f,[[492,1.16],[494,1.03],[496,1]])})`}
 if(k==2){$('b1').style.display=f>=515?'block':'none';$('b1').style.transform=`scale(${kf(f,[[515,.7],[518,1.02],[521,1]])})`;$('re').style.display=f>=529?'block':'none';$('b2').style.transform=`scale(${kf(f,[[529,.6],[532,1.02],[534,1]])})`}
 if(k==3){dash($('tc'),(f-565)/6.5);$('y1').style.width=276*cl((f-575)/6,0,1)+'px'}}
""")
# lader: tempo gemeten op het IT-origineel (3,667 px/frame tot 340, daarna 16,667)
R("const o=PER-6+(f<=340?(f-313)*4:27*4-32+(f-340)*17)","const o=PER+LB+(f<=340?(f-313)*3.667:107.5+(f-341)*16.667)")
R("const PER=L.reduce","const LB=-6;const PER=L.reduce")
# scanlijn: per frame gemeten op het IT-origineel
CUT('const SC=[','function ld(f)','''const SC=[[312,393],[313,382],[314,369],[315,354],[316,338],[317,321],[318,304],[319,287],[320,272],[321,258],[322,247],[323,238],[324,232],[325,230],[326,232],[327,238],[328,247],[329,259],[330,273],[331,288],[332,305],[333,322],[334,338],[335,354],[336,369],[337,382],[338,393],[339,402],[340,406],[341,231],[342,244],[343,269],[344,300],[345,333],[346,365],[347,391],[348,405],[349,404],[350,389],[351,363],[352,331],[353,297],[354,267],[355,243],[356,231],[357,234],[358,252],[359,279],[360,312],[361,345],[362,375],[363,397],[364,407],[365,400],[366,381],[367,352],[368,320],[369,286],[370,258],[371,237],[372,230],[373,239],[374,260],[375,290],[376,323],[377,356],[378,383],[379,402],[380,406],[381,395],[382,372],[383,341],[384,308],[385,276],[386,249],[387,233],[388,231],[389,245],[390,270],[391,302],[392,335],[393,367],[394,391],[395,405],[396,404],[397,388],[398,362],[399,330],[400,296],[401,265],[402,242],[403,231]];
''')
R('[220,136700]','[220,136721]')
# WhatsApp-scherm
R("#sI{background:#fff}#ikbw{position:absolute;left:0;right:0;top:340px;bottom:0;background:#d3d5dc;border-radius:22px 22px 0 0}","#sI{background:#efe9df}#ikbw{position:absolute;left:0;right:0;top:329.5px;bottom:0;background:#d3d5db;border-radius:22px 22px 0 0}")
R(".ky{position:absolute;height:40px;border-radius:5.500px;background:#fff;box-shadow:0 1px 0 #898a8d;font-size:22px;line-height:38px;",".ky{position:absolute;height:38.5px;border-radius:6px;background:#fff;box-shadow:0 1px 0 #898a8d;font-size:22px;line-height:36px;")
R(".ipill{position:absolute;border-radius:19px;background:#fff;box-shadow:0 1px 9px rgba(0,0,0,.14)}",".ipill{position:absolute;border-radius:20px;background:rgba(255,255,255,.93);box-shadow:0 1px 5px rgba(0,0,0,.1)}.pop{position:absolute;width:46px;height:50px;border-radius:9px;background:#fff;box-shadow:0 2px 6px rgba(0,0,0,.25);font-size:28px;line-height:44px;text-align:center;color:#111;z-index:9}")
TK=lambda c,two:'<svg width="'+('16' if two else '11')+'" height="10" viewBox="0 0 '+('16' if two else '11')+' 10" style="vertical-align:-1px"><path d="'+('M1 5.5l3 3L9.5 1.200M6.800 7.300l1.200 1.200L14 1.200' if two else 'M1 5.500l3 3L9.500 1.200')+'" fill="none" stroke="'+c+'" stroke-width="1.300" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SB=s[s.index('<svg class="a" style="left:256px;top:23px"'):s.index('<div class="ipill" style="left:14px;top:57px')]
WA='''<div class="sc" id="sI">
 <div class="a" id="wall" style="left:0;top:0;width:360px;height:640px;opacity:.06"></div>
 <div class="a" id="ith" style="left:0;right:0;top:0">
  <div class="a" style="left:83.5px;top:30px;width:261.5px;height:235px;border-radius:13px;background:#d9fdd3;box-shadow:0 1px 1px rgba(0,0,0,.12);overflow:hidden">
   <div class="a" style="left:2.5px;top:2.5px;right:2.5px;height:210.5px;border-radius:11px;background:#c8eac2;overflow:hidden"><img src="couple.jpg" style="position:absolute;left:0;top:0;width:100%;height:147.5px;object-fit:cover;object-position:50% 62%">
    <div class="a" style="left:7.5px;top:153.5px;font-size:12.900px;font-weight:700;line-height:17px;letter-spacing:-.1px;white-space:nowrap;color:#111">Matteo ed Elisa: 187.412 messaggi e<br>una persona tossica</div><div class="a" style="left:7.5px;top:191.5px;font-size:10.300px;line-height:14px;color:#6f7f6f">Il report di Ollie</div></div>
   <div class="a" style="right:10px;top:218px;font-size:10.300px;line-height:13px;color:#6f7f6f;white-space:nowrap">22:14 '''+TK('#3b82c4',True)+'''</div>
  </div>
  <div class="a" id="isn" style="left:158.5px;top:268px;width:186.5px;height:37px;border-radius:13px;background:#d9fdd3;box-shadow:0 1px 1px rgba(0,0,0,.12)"><div class="a" style="left:10.5px;top:6.5px;font-size:15.500px;line-height:20px;color:#111;white-space:nowrap;letter-spacing:-.1px">avevi ragione tu</div><div class="a" id="idl" style="right:10px;top:19.5px;font-size:10.300px;line-height:13px;color:#6f7f6f;white-space:nowrap"></div></div>
 </div>
 <div class="a" style="left:0;right:0;top:0;height:128px;background:linear-gradient(rgba(243,239,233,.97) 0,rgba(243,239,233,.9) 45%,rgba(243,239,233,0) 100%);backdrop-filter:blur(7px);-webkit-mask-image:linear-gradient(#000 60%,transparent)"></div>
 <div class="a" style="left:29.5px;top:13.5px;font-size:15.500px;font-weight:600;color:#111">22:14</div>
 '''+SB.replace('left:256px;top:23px','left:266px;top:17px')+'''<div class="ipill" style="left:15px;top:44px;width:42px;height:39.5px"><svg width="42" height="39.500"><path d="M16 12.500l-6.500 7.200 6.500 7.200" fill="none" stroke="#111" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><text x="29" y="24.800" font-size="14" font-weight="500" fill="#111" text-anchor="middle" font-family="Inter">2</text></svg></div>
 <div class="a" style="left:66px;top:46px;width:36px;height:36px;border-radius:50%;background:url(couple.jpg) -15px -35px/124px auto no-repeat"></div>
 <div class="a" style="left:110px;top:48.5px;font-size:14.800px;line-height:18px;font-weight:600;color:#111;white-space:nowrap">Elisa ❤️</div><div class="a" style="left:110px;top:66px;font-size:10.500px;line-height:12px;color:#8a8a8a">online</div>
 <div class="ipill" style="left:251px;top:44px;width:94px;height:39.500px"><svg viewBox="0 0 93 38" width="94" height="39.500"><rect x="14" y="12.500" width="16" height="13" rx="3" fill="none" stroke="#111" stroke-width="1.700"/><path d="M30 17l6-3.500v11l-6-3.500z" fill="none" stroke="#111" stroke-width="1.700" stroke-linejoin="round"/><path d="M63 12c1 5 4 9 9 11l2.500-2.500c1-.6 2.200 0 3.200 1l-1 3.500c-7 0-14-7-15-14l3.500-1c1 1 1.500 2.300.9 3.300z" fill="none" stroke="#111" stroke-width="1.600"/></svg></div>
 <div class="ipill" style="left:15px;top:285.500px;width:36px;height:36px;border-radius:50%;background:#fff"><svg width="36" height="36"><path d="M18 10.500v15M10.500 18h15" stroke="#111" stroke-width="1.900" stroke-linecap="round"/></svg></div>
 <div class="ipill" id="ifd" style="left:59.500px;top:285.500px;width:196px;height:36px;border-radius:18px;background:#fff"><div class="a" id="itx" style="left:11.500px;top:8px;font-size:15.500px;line-height:20px;white-space:pre;color:#111;letter-spacing:-.1px"></div><svg class="a" style="right:9px;top:9px" width="18" height="18" viewBox="0 0 18 18"><path d="M11 16.500H5.500a4 4 0 0 1-4-4v-7a4 4 0 0 1 4-4h7a4 4 0 0 1 4 4V11zM11 16.500V13a2 2 0 0 1 2-2h3.500" fill="none" stroke="#111" stroke-width="1.600" stroke-linejoin="round"/></svg></div>
 <div class="ipill" id="icm" style="left:265px;top:286px;width:35px;height:35px;border-radius:50%;background:#fff"><svg style="position:absolute;left:6.500px;top:8px" width="22" height="19" viewBox="0 0 24 20"><path d="M3 5h3.500l1.800-2.500h7.400L17.500 5H21a2 2 0 0 1 2 2v9.500a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2z" fill="none" stroke="#111" stroke-width="1.700" stroke-linejoin="round"/><circle cx="12" cy="11.500" r="3.800" fill="none" stroke="#111" stroke-width="1.700"/></svg></div>
 <div class="a" id="isd" style="left:308.500px;top:285.500px;width:36px;height:36px;border-radius:50%;background:#1faa59"><svg id="iar" class="a" style="left:0;top:0" viewBox="0 0 37 37" width="36" height="36"><path d="M10 17.500 27 10.500l-6.500 17-3-7.500z" fill="#fff"/><path d="M17.500 20 27 10.500" stroke="#1faa59" stroke-width="1.300"/></svg><svg id="imc" class="a" style="left:0;top:0" viewBox="0 0 37 37" width="36" height="36"><rect x="15.500" y="10" width="6" height="11" rx="3" fill="#fff"/><path d="M12.500 18a6 6 0 0 0 12 0M18.500 24v3.500" fill="none" stroke="#fff" stroke-width="1.700" stroke-linecap="round"/></svg></div>
 <div id="ikbw"><div class="a" id="isg" style="left:0;right:0;top:0;height:48px;display:flex;font-size:14.500px;color:#111"></div><div id="ikb" style="position:absolute;inset:0"></div><div id="ipp"></div><svg class="a" style="left:25.500px;top:261px" width="24" height="24" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9.500" fill="none" stroke="#50535a" stroke-width="1.600"/><circle cx="8.700" cy="10" r="1.200" fill="#50535a"/><circle cx="15.300" cy="10" r="1.200" fill="#50535a"/><path d="M7.800 14.300a5 5 0 0 0 8.400 0" fill="none" stroke="#50535a" stroke-width="1.600" stroke-linecap="round"/></svg><svg class="a" style="left:314px;top:259px" width="20" height="28" viewBox="0 0 14 20"><rect x="4" y="1" width="6" height="11" rx="3" fill="none" stroke="#50535a" stroke-width="1.300"/><path d="M1 9a6 6 0 0 0 12 0M7 15v4M4 19h6" fill="none" stroke="#50535a" stroke-width="1.300"/></svg></div>
</div>
'''
CUT('<div class="sc" id="sI">','<div class="sc" id="sE">',WA)
JS='''/* WhatsApp-scherm */
const KR=[['qwertyuiop',5.8,30,35.4,48.5],['asdfghjkl',18.7,30,36.6,99.5],['zxcvbnm',65.2,27.7,33.7,149.2]];const KP={};
{let h='';KR.forEach(([r,x0,w,p,y])=>[...r].forEach((c,i)=>{KP[c]=[x0+i*p+w/2,y];h+=`<div class="ky" style="left:${x0+i*p}px;top:${y}px;width:${w}px">${c}</div>`}));
 h+=`<div class="ky g" style="left:5.8px;top:149.2px;width:41px"><svg width="41" height="38"><path d="M20.500 10.500l-8 8.500h4.300v6.500h7.400V19h4.300z" fill="none" stroke="#111" stroke-width="1.600" stroke-linejoin="round"/></svg></div><div class="ky g" style="left:313.2px;top:149.2px;width:41px"><svg width="41" height="38"><path d="M16 11.500h12a2.500 2.500 0 0 1 2.500 2.500v10a2.500 2.500 0 0 1-2.500 2.500H16L9.500 19z" fill="none" stroke="#111" stroke-width="1.600" stroke-linejoin="round"/><path d="M18.500 16l6 6M24.500 16l-6 6" stroke="#111" stroke-width="1.600" stroke-linecap="round"/></svg></div><div class="ky g" style="left:5.8px;top:199.5px;width:85.2px;font-size:15px">123</div><div class="ky" style="left:96.9px;top:199.5px;width:166.2px;font-size:15px">spazio</div><div class="ky g" style="left:269px;top:199.5px;width:85.2px;font-size:15px">invio</div>`;$('ikb').innerHTML=h}
const TY=[[616,'a'],[619,'av'],[621,'ave'],[626,'avev'],[631,'avevi'],[635,'avevi '],[639,'avevi r'],[643,'avevi ra'],[646,'avevi rag'],[650,'avevi ragi'],[654,'avevi ragio'],[657,'avevi ragion'],[660,'avevi ragione'],[664,'avevi ragione '],[669,'avevi ragione t'],[672,'avevi ragione tu']];
const q=w=>'“'+w+'”';
function sug(s){if(!s)return['Io','Non','Ciao'];if(s.endsWith(' '))return['che','non','è'];const w=s.split(' ').pop();
 if(w=='a')return[q(w),'avevi','amore'];if(w=='avevi')return[q(w),'avevi',''];if(w[0]=='a')return[q(w),'avevi','avevo'];
 if(w=='t')return[q(w),'tu','ti'];if(w=='tu')return[q(w),'tu','tutto'];if(w.length<=3)return[q(w),'ragione','ragazza'];return[q(w),'ragione','']}
let SG=null;
function im(f){let s='',pa=0;for(let i=0;i<TY.length;i++)if(f>=TY[i][0]){s=TY[i][1];pa=TY[i][0]}const sent=f>=689;if(sent)s='';
 const car=f>=609&&!(f>=706&&f<721);$('itx').innerHTML=s+(car?'<span style="display:inline-block;width:1.5px;height:19px;background:#1faa59;vertical-align:-4px;margin-left:1px"></span>':'');
 $('ifd').style.width=(s?240:196)+'px';$('icm').style.display=s?'none':'block';$('iar').style.display=s?'block':'none';$('imc').style.display=s?'none':'block';$('isd').style.opacity=f>=685&&f<690?.72:1;
 const g=sug(s).join('|');if(g!==SG){$('isg').innerHTML=sug(s).map((w,i)=>`<div style="flex:1;text-align:center;line-height:48px;position:relative">${w}${i?'<i style="position:absolute;left:0;top:14px;height:21px;border-left:1px solid #c2c5cc"></i>':''}</div>`).join('');SG=g}
 const c=s.slice(-1);let ph='';if(s&&c!=' '&&f<pa+4&&KP[c])ph=`<div class="pop" style="left:${KP[c][0]-23}px;top:${KP[c][1]+4-50}px">${c}</div>`;$('ipp').innerHTML=ph;
 $('ith').style.transform=`translateY(${kf(f,[[688,0],[689,-2],[690,-8],[692,-22],[695,-34],[697,-38],[700,-40]])}px)`;
 $('isn').style.display=f>=690?'block':'none';$('idl').innerHTML='22:14 '+(f>=715?`'''+TK('#3b82c4',True)+'''`:f>=698?`'''+TK('#7d8b7d',False)+'''`:'<svg width="10" height="10" viewBox="0 0 10 10" style="vertical-align:-1px"><circle cx="5" cy="5" r="4" fill="none" stroke="#7d8b7d" stroke-width="1.100"/><path d="M5 2.800V5l1.500 1" fill="none" stroke="#7d8b7d" stroke-width="1.100" stroke-linecap="round"/></svg>')}
'''
CUT('/* iMessage-slot */','function place',JS)
WALL=open(sys.argv[2],encoding='utf8').read();i=WALL.index("{let r=11;const rnd");j=WALL.index("document.getElementById('wall').innerHTML=w}",i)+len("document.getElementById('wall').innerHTML=w}")
R("function place(im,W,x,y)",WALL[i:j]+"\nfunction place(im,W,x,y)")
R('top:204px;font-size:29.5px;line-height:38.5px;letter-spacing:-1px">Every chat<br>hides a story.','top:202px;font-size:33.1px;line-height:39.5px;letter-spacing:-1px">Ogni chat nasconde<br>una storia.')
R('top:299px;font-size:27.5px;line-height:38px;color:#ffe033;letter-spacing:-.9px">Investigate yours.','top:297px;font-size:32.6px;line-height:38px;color:#ffe033;letter-spacing:-.9px">Indaga sulla tua.')
s=s.replace('HOOKFS',sys.argv[3] if len(sys.argv)>3 else '20.15')
open(p,'w',encoding='utf8').write(s)

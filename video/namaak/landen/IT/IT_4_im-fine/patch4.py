# patch4.py <ad.html> : zet de Italiaanse inhoud van Brandons IT_4 (im-fine) in een verse kopie van v27-im-fine/src/ad.html
import sys,re
p=sys.argv[1];s=open(p,encoding='utf8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:60]
    s=s.replace(a,b) if n==0 else s.replace(a,b,n)
R('<html>','<html lang="it">')
# hook (criptati -> privati)
R('Me exporting 187,412<br>private messages with<br>my boyfriend just to hear<br>an AI say I’m the toxic one.','io che esporto 187.412 messaggi<br>privati con il mio ragazzo<br>solo per sentirmi dire da un’AI<br>che la tossica sono io')
R('top:99.8px;text-align:center;color:#fff;font-family:Inter;font-weight:700;font-size:19.3px','top:99.8px;text-align:center;color:#fff;font-family:Inter;font-weight:700;font-size:HOOKFSpx')
R('<div class="band" style="top:226px;height:195px">','<div class="band" style="top:218px;height:203px">')
R('<div class="band" style="top:244px;height:150px">','<div class="band" style="top:244px;height:152px">')
# upload
R('Drop your conversation here','Molla qui la chat')
R('or click to upload','o clicca per sceglierla')
R('Strong signal','Segnale forte')
R('Continue →','Continua →')
R('Ben 🐻 chat.txt','Chat WhatsApp con Lollo 🐻.txt')
R("'Uploading…':'Checking messages…'","'Invio in corso…':'Controllo dei messaggi…'")
R('Your report is ready','Il tuo report è pronto')
R('Read the report →','Leggi il report →')
R("toLocaleString('en-US')","toLocaleString('de-DE')")
# loader
R("""const L=[['B','are we ok?'],['','i’m fine'],['B','ok good!'],['','ok good???'],['B','can i go out with the guys friday'],['','do whatever you want'],['B','thanks babe!!'],['','wow'],['B','what did i do'],['','if you don’t know i’m not telling you'],['B','sorry 😔'],['','who is sarah'],['B','my sister']];""",
"""const L=[['B','tutto ok?'],['','non ho niente'],['B','ah meno male!'],['','meno male???'],['B','venerdì posso uscire coi ragazzi?'],['','fai come vuoi'],['B','grazie amore!!'],['','incredibile'],['B','che ho fatto?'],['','se non lo sai non te lo dico'],['B','scusa 😔'],['','chi è ginevra'],['B','mia sorella']];""")
R("""const HI=['ok good???','if you don’t know i’m not telling you','who is sarah'];""","""const HI=HILIST;""")
R('<small>Ben</small>','<small>Lollo</small>')
R("""const ST=[[313,'Catching up on 187,412 messages…'],[341,'Getting to know Ben…'],[345,'Decoding “i’m fine”…'],[349,'She wasn’t fine…'],[353,'Decoding “do whatever”…'],[357,'Ben, don’t do whatever…'],[361,'Grading the secret tests…'],[365,'Finding Sarah…'],[368,'It’s his sister…'],[372,'Getting to know Lauren…'],[376,'Reading Ben’s apologies…'],[380,'All 91 of them…'],[384,'Finding what he did…'],[388,'He didn’t do it…'],[392,'Finding the toxic one…'],[396,'Double-checking…'],[400,'Sorry, Lauren…']];""",
"""const ST=[[313,'Leggo 187.412 messaggi…'],[341,'Imparo a conoscere Lollo…'],[345,'Traduco “non ho niente”…'],[349,'Aveva qualcosa…'],[353,'Traduco “fai come vuoi”…'],[357,'Lollo, non fare come vuoi…'],[361,'Correggo gli esami segreti…'],[365,'Indago su Ginevra…'],[368,'È sua sorella…'],[372,'Imparo a conoscere Martina…'],[376,'Leggo le scuse di Lollo…'],[380,'Tutte e 91…'],[384,'Cerco cos’ha fatto…'],[388,'Non ha fatto niente…'],[392,'Cerco chi è tossico…'],[396,'Ricontrollo…'],[400,'Mi dispiace, Marti…']];""")
R('<em>Page ${n} of 6</em>','<em>Pagina ${n} di 6</em>')
# page 1
R('“i’m fine”</div>','“non ho niente”</div>')
R('Times you said it','Volte che l’hai scritto');R('Times you were fine','Volte che era vero')
R('One of the two was on anesthesia, Lauren.<br>I’m counting it because you seemed happy.','Una delle due eri sotto anestesia, Marti. La<br>conto lo stesso perché sembravi felice.')
# page 2
R('Tests Ben didn’t<br>know he was taking','Gli esami che Lollo<br>non sapeva di dare')
R('“do whatever you want”','“fai come vuoi”');R('“i’m not hungry”','“non ho fame”');R('“no gifts this year”','“niente regali”')
R('transform-origin:50% 50%">F</div>','transform-origin:50% 50%">4</div>',0)
R('He got you no gift. You had told him, in<br>writing, with a smiley. He has been paying<br>for that smiley since December.','Non ti ha fatto il regalo. Glielo avevi detto<br>tu, per iscritto, con lo smile. Quello smile lo<br>sta pagando da dicembre.')
R('[[1,476],[2,485],[3,493]]','[[1,474],[2,484],[3,493]]')
# page 4
R('<div class="h" style="top:90px">Ben’s latest apology</div>','<div class="h" style="top:90px">Le ultime<br>scuse di Lollo</div>')
R('left:24px;top:137px;width:300px;height:160px;border-radius:16px;background:#e9e4da;font-size:36px;line-height:44px;padding:14px 23px;','left:24px;top:169px;width:300px;height:149px;border-radius:16px;background:#e9e4da;font-size:33.5px;line-height:41px;padding:13px 21px;')
R('sorry for<br>what i did in<br>your dream','scusa per quello<br>che ho fatto<br>nel tuo sogno')
R('left:24px;top:300px;width:314px;height:45px;transform-origin:30% 50%"><div class="h" style="left:7px;top:5px;font-size:31px;line-height:36px;-webkit-text-stroke:.9px #1d1a17">You stayed mad 2 days.','left:24px;top:325px;width:287px;height:47px;transform-origin:30% 50%"><div class="h" style="left:COLpx;top:3px;font-size:COFpx;line-height:40px;-webkit-text-stroke:1px #1d1a17">2 giorni di muso.')
R('<div class="p" style="top:366px">He asked what he did. You said “you know<br>what you did.” He didn’t. It was a dream,<br>and he still brought flowers.','<div class="p" style="top:397px">Ti ha chiesto cos’aveva fatto e tu: “lo sai<br>benissimo”. Non lo sapeva. Era un sogno, e<br>ti ha portato i fiori lo stesso.')
R("n.style.display=f>=528?'block':'none';n.style.transform=`rotate(-1.500deg) scale(${kf(f,[[528,1.16],[531,1.03],[533,1]])})`","n.style.display=f>=529?'block':'none';n.style.transform=`rotate(-1.500deg) scale(${kf(f,[[529,1.3],[531,1.05],[533,1]])})`")
# page 6
R('<ellipse id="tc" cx="91" cy="139" rx="54" ry="70" stroke="#e2162f" stroke-width="4.200" fill="none" transform="rotate(6 91 139)"/>','<ellipse id="tc" cx="CXX" cy="CYY" rx="RXX" ry="RYY" stroke="#e2162f" stroke-width="4.200" fill="none" transform="rotate(6 CXX CYY)"/>')
R('font-size:41px;line-height:42px;-webkit-text-stroke:1px #1d1a17">It’s you, Lauren.','font-size:45px;line-height:42px;-webkit-text-stroke:1px #1d1a17">Sei tu, Marti.')
R('I read all of it as your lawyer. I’d like to<br>change sides.','Ho letto tutto come fossi il tuo avvocato.<br>Vorrei passare dall’altra parte.')
R("dash($('tc'),(f-565)/8);$('y1').style.width=296*cl((f-577)/8,0,1)+'px'","dash($('tc'),(f-565)/7);$('y1').style.width=Y1W*cl((f-575)/5,0,1)+'px'")
# end screen
R('<div class="a" style="left:0;right:0;top:204px;font-size:29.5px;line-height:38.5px;letter-spacing:-1px">Every chat<br>hides a story.</div>','<div class="a" id="e1" style="left:0;right:0;top:202px;font-size:33.1px;line-height:39.5px;letter-spacing:-1px;transform-origin:50% 40px">Ogni chat nasconde<br>una storia.</div>')
R('top:299px;font-size:27.5px;line-height:38px;color:#ffe033;letter-spacing:-.9px">Investigate yours.','top:297px;font-size:32.6px;line-height:38px;color:#ffe033;letter-spacing:-.9px">Indaga sulla tua.')
R("$('e2').style.opacity=kf(f,[[777,0],[781,1]]);$('e3').style.opacity=kf(f,[[808,0],[812,1]])","$('e1').style.transform=`scale(${kf(f,[[732,1.115],[736,1]])})`;$('e2').style.opacity=kf(f,[[778,0],[779,.9],[780,1]]);$('e3').style.opacity=kf(f,[[809,0],[810,.9],[811,1]])")

# lader: scrolsnelheid en scanlijn gemeten op het Italiaanse origineel (frame 312-403)
R("const o=PER-6+(f<=340?(f-313)*4:27*4-32+(f-340)*17)","const o=PER-6+(f<=340?(f-313)*3.61:106+(f-341)*16.58)")
R("const sy=kf(f,SC)-216;","const sy=SCB[cl(f,312,403)-312]-.5;")
R("Math.abs(sy-c)<h/2+7","Math.abs(sy-c)<h/2+11.5")
R("function ld(f){","const SCB=[177,166,153,138,122,105,88,72,56,43,31,22,16,14,16,22,31,43,57,72,89,105,122,138,153,166,177,185,190,15,28,53,84,118,149,174,189,188,173,147,115,81,50,27,15,18,36,63,96,129,159,181,191,184,165,136,103,70,41,21,14,23,44,74,107,140,168,186,190,179,156,125,92,59,33,17,15,29,54,85,119,150,175,189,188,172,146,114,80,49,26,15];\nfunction ld(f){")
# upload: op het Italiaanse origineel is de kop groter en het getal vanaf het begin groot
R("#up h3{position:absolute;left:0;right:0;top:17px;text-align:center;font-size:19.6px","#up h3{position:absolute;left:0;right:0;top:15px;text-align:center;font-size:22.8px")
R("[[197,0],[200,2130],[210,80950],[220,136700],[230,171010],[240,185980],[245,187412]]","[[200,2126],[201,11079],[202,19791],[204,36495],[206,52247],[208,67057],[210,80935],[212,93891],[215,111620],[220,136700],[230,171010],[235,180728],[240,185980],[244,187376],[245,187412]]")
R('<svg width="${big?38:31}" height="${big?38:31}" viewBox="0 0 24 24" style="vertical-align:${big?-5:-4}px">','<svg width="48" height="48" viewBox="0 0 24 24" style="vertical-align:-7px">')
R("$('num').style.fontSize=(big?50:40)+'px';$('num').style.top=(big?38:48)+'px';$('sig').style.display=big?'block':'none';","$('num').style.fontSize=kf(f,[[200,54],[215,64]])+'px';$('num').style.transform=`scale(${kf(f,[[240,1],[244,1.12],[245,1.12],[250,1]])})`;$('num').style.top='36px';$('num').style.letterSpacing='-2.5px';$('sig').style.display=f>=243?'block':'none';$('sig').style.opacity=kf(f,[[243,.3],[246,1]]);")
# sleeppad van het bestand zoals op het Italiaanse origineel
R("const fx=kf(f,[[133,372],[137,300],[141,255],[146,222],[152,196],[160,180],[166,182],[172,190]]),fy=kf(f,[[133,395],[137,380],[141,366],[146,357],[152,342],[160,330],[166,340],[172,362]])-216;","const fx=kf(f,[[133,400],[135,349],[137,323],[139,300],[141,273],[143,251],[146,226],[149,205],[152,196],[156,184],[160,180],[168,180],[170,181],[172,184]]),fy=kf(f,[[133,470],[135,443],[137,420],[139,408],[141,397],[143,391],[146,379],[149,362],[152,356],[156,357],[160,349],[168,352],[170,356],[172,364]])-216;")
R("const fs=kf(f,[[133,1],[160,1],[166,.6],[172,.18]]),fo=kf(f,[[166,1],[173,.25],[175,0]]);const dr=f<175;","const fs=kf(f,[[133,1],[168,1],[170,.7],[172,.3]]),fo=kf(f,[[170,1],[172,.5]]);const dr=f<173;")
R("const over=f>=152;","const over=f>=155;")
R("if(f>=152&&f<164){$('bx1').style.display='block';$('bx1').style.opacity=kf(f,[[152,1],[164,0]])}","if(f>=152&&f<168){$('bx1').style.display='block';$('bx1').style.opacity=kf(f,[[155,1],[168,0]])}")
R("$('bx2').style.display=f>=176&&f<197","$('bx2').style.display=f>=173&&f<NUMF")
R("f<183?'Invio in corso…'","f<185?'Invio in corso…'")
R("$('bx3').style.display=f>=197?","$('bx3').style.display=f>=NUMF?")
R("kf(f,[[175,203],[185,300]","kf(f,[[173,203],[185,300]");R("kf(f,[[175,372],[185,407]","kf(f,[[173,372],[185,407]")
R("-webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 12%,#000 86%,transparent 100%)","-webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 17%,#000 92%,transparent 100%)")
# pagina 1: teltempo en tweede teller (0, 1, 2) zoals op het Italiaanse origineel
R("const t=ez((f-419)/17);$('n61').textContent=Math.round(412*t);$('bb').style.width=312*t+'px';$('yn').style.display=f>=436?'block':'none'","const t=1-Math.pow(1-cl((f-419)/17,0,1),2.7);$('n61').textContent=Math.round(412*t);$('bb').style.width=312*t+'px';$('yn').style.display=f>=434?'block':'none';$('n2').textContent=f<435?0:f<440?1:2;$('yt').style.height=(f<440?10:20)+'px'")
R('<div class="a" style="left:22px;top:277px;font-size:66px;line-height:72px;font-weight:900;letter-spacing:-3px;color:#111">2</div><div class="a" style="left:24px;top:352px;width:5px;height:20px;','<div class="a" id="n2" style="left:22px;top:277px;font-size:66px;line-height:72px;font-weight:900;letter-spacing:-3px;color:#111">2</div><div class="a" id="yt" style="left:24px;top:352px;width:5px;height:20px;')
# ---------- berichtenscherm: WhatsApp in plaats van iMessage ----------
css=""".wk{position:absolute;height:40px;border-radius:5.5px;background:#fff;box-shadow:0 1px 0 #8b8d92;font-size:21.5px;line-height:37px;text-align:center;color:#111}
.wk.g{background:#a9afb9;font-size:15px;line-height:40px}
.wpill{position:absolute;border-radius:21px;background:#f9f4ef;box-shadow:0 1px 5px rgba(0,0,0,.13)}
#wsug{position:absolute;left:0;right:0;top:340px;height:28px;font-size:14.3px;color:#111}
#wsug div{position:absolute;top:0;width:120px;text-align:center;line-height:28px;white-space:nowrap}
#wsug i{position:absolute;top:3px;width:1px;height:22px;background:#bfc2c9}
#wpop{position:absolute;width:38px;height:47px;border-radius:8px;background:#fff;box-shadow:0 1px 6px rgba(0,0,0,.28);font-size:29px;line-height:40px;text-align:center;color:#111;z-index:6}
"""
R('</style>',css+'</style>')
TK2='<svg width="15" height="9" viewBox="0 0 15 9" style="vertical-align:0"><path d="M1 5l2.6 3L9.2 1M6.6 6.6L7.8 8l5.600-7" fill="none" stroke="#3b8fd0" stroke-width="1.150" stroke-linecap="round" stroke-linejoin="round"/></svg>'
TK1='<svg width="11" height="9" viewBox="0 0 11 9" style="vertical-align:0"><path d="M1.500 5l2.600 3L9.700 1" fill="none" stroke="#7c8a80" stroke-width="1.150" stroke-linecap="round" stroke-linejoin="round"/></svg>'
html=f"""<div class="sc" id="sI" style="background:#f1ece7">
 <div class="a" id="wall" style="left:0;top:0;width:360px;height:640px;opacity:.085"></div>
 <div class="a" id="ith" style="left:0;right:0;top:0">
  <div class="a" style="left:82px;top:8px;width:265px;height:257px;border-radius:13px;background:#d8fcd2;box-shadow:0 1px 1px rgba(0,0,0,.1)">
   <div class="a" style="left:3px;top:3px;width:257px;height:232px;border-radius:10px;background:#caeec7;overflow:hidden"><div style="position:absolute;left:0;top:0;width:257px;height:168px;overflow:hidden"><img src="couple.jpg" style="position:absolute;left:-12px;top:0;width:290px"></div>
    <div class="a" style="left:8.500px;top:175px;font-size:12.900px;font-weight:700;line-height:17px;letter-spacing:-.1px;white-space:nowrap;color:#111">Martina e Lollo: 187.412 messaggi e<br>una persona tossica</div>
    <div class="a" style="left:8.500px;top:212px;font-size:10.300px;font-weight:500;line-height:14px;color:#6f9a76">Il report di Ollie</div></div>
   <div class="a" style="right:12px;top:240px;font-size:10.300px;line-height:13px;color:#70857a;white-space:nowrap">22:14 {TK2}</div>
  </div>
  <div class="a" id="isn" style="right:13px;top:270px;height:35px;border-radius:14px;background:#d8fbd4;box-shadow:0 1px 1px rgba(0,0,0,.1);font-size:15.500px;line-height:33px;padding:0 13px 0 11px;white-space:nowrap;color:#111;transform-origin:100% 100%">non ho niente.<span style="font-size:10.300px;color:#70857a;margin-left:12px;position:relative;top:4px">22:14 <span id="tk0"><svg width="10" height="10" viewBox="0 0 10 10" style="vertical-align:-1px"><circle cx="5" cy="5" r="4" fill="none" stroke="#7c8a80" stroke-width="1"/><path d="M5 2.800V5.200h1.800" fill="none" stroke="#7c8a80" stroke-width="1" stroke-linecap="round"/></svg></span><span id="tk1">{TK1}</span><span id="tk2">{TK2}</span></span></div>
 </div>
 <div class="a" style="left:0;right:0;top:0;height:100px;background:rgba(236,231,224,.58);backdrop-filter:blur(7px);-webkit-mask-image:linear-gradient(#000 68%,transparent 100%)"></div>
 <div class="a" style="left:0;top:0;width:82px;height:100px;background:linear-gradient(#f1ece7 70%,rgba(241,236,231,0))"></div>
 <div class="a" style="left:347px;top:0;width:13px;height:100px;background:linear-gradient(#f1ece7 70%,rgba(241,236,231,0))"></div>
 <div class="a" style="left:30px;top:14px;font-size:15.500px;font-weight:700;color:#111;letter-spacing:-.2px">22:14</div>
 <svg class="a" style="left:279px;top:18px" width="64" height="13" viewBox="0 0 64 13"><rect x="0" y="8" width="3" height="4" rx="1" fill="#111"/><rect x="4.500" y="6" width="3" height="6" rx="1" fill="#111"/><rect x="9" y="3.500" width="3" height="8.500" rx="1" fill="#111"/><rect x="13.500" y="1" width="3" height="11" rx="1" fill="#b9b5b0"/><path d="M22 4.500a9 9 0 0 1 12 0M24.500 7.300a5.400 5.400 0 0 1 7 0M27 10a1.600 1.600 0 0 1 2 0" fill="none" stroke="#111" stroke-width="1.900" stroke-linecap="round"/><rect x="40" y="1" width="21" height="11" rx="3.600" fill="#b9b5b0"/><rect x="40" y="1" width="13" height="11" rx="3.600" fill="#111"/><rect x="62" y="4.500" width="1.500" height="4" rx=".7" fill="#b9b5b0"/></svg>
 <div class="wpill" style="left:15px;top:43px;width:42px;height:41px"><svg width="42" height="41"><path d="M17 12.500l-7.500 8 7.500 8" fill="none" stroke="#111" stroke-width="2.100" stroke-linecap="round" stroke-linejoin="round"/><text x="29" y="26" font-size="15" fill="#111" text-anchor="middle" font-family="Inter">2</text></svg></div>
 <div class="a" style="left:66px;top:45px;width:37px;height:37px;border-radius:50%;background:url(him.jpg) center/cover"></div>
 <div class="a" style="left:110px;top:47.500px;font-size:15px;font-weight:600;line-height:19px;white-space:nowrap;color:#111;letter-spacing:-.2px">Lollo 🐻</div>
 <div class="a" style="left:110px;top:65px;font-size:10.500px;line-height:13px;color:#857e79">online</div>
 <div class="wpill" style="left:251px;top:43px;width:94px;height:41px;background:#e0d9d1"><svg width="94" height="41" viewBox="0 0 94 41"><rect x="14" y="14" width="16" height="13" rx="3.500" fill="none" stroke="#111" stroke-width="1.700"/><path d="M30 18.500l6-3.500v11l-6-3.500z" fill="none" stroke="#111" stroke-width="1.700" stroke-linejoin="round"/><path d="M65 13.500c.6 4.700 3.800 9 8.600 10.700l2.300-2.300c.9-.6 2.100 0 3 1l-.9 3.200c-6.700 0-13.300-6.600-14.200-13.300l3.300-.9c1 .9 1.500 2.100.9 3.100z" fill="none" stroke="#111" stroke-width="1.600" stroke-linejoin="round"/></svg></div>
 <div class="wpill" style="left:15px;top:285px;width:37px;height:37px;border-radius:50%"><svg width="37" height="37"><path d="M18.500 10.500v16M10.500 18.500h16" stroke="#111" stroke-width="1.900" stroke-linecap="round"/></svg></div>
 <div class="wpill" id="wfld" style="left:60px;top:286px;width:195px;height:36px;border-radius:18px"></div>
 <div class="a" id="itx" style="left:72px;top:294px;font-size:15.500px;line-height:20px;white-space:pre;color:#111"></div>
 <div class="a" id="wcar" style="top:294.500px;width:1.600px;height:19px;border-radius:1px;background:#1fa37c"></div>
 <svg class="a" id="wstk" style="top:295px" width="19" height="19" viewBox="0 0 19 19"><path d="M6.500 1.500h6a5 5 0 0 1 5 5v3.500l-7.500 7.500H6.500a5 5 0 0 1-5-5v-6a5 5 0 0 1 5-5z M17.300 10.500h-3a4 4 0 0 0-4 4v2.800" fill="none" stroke="#111" stroke-width="1.700" stroke-linejoin="round"/></svg>
 <div class="wpill" id="wcam" style="left:265px;top:285px;width:37px;height:37px;border-radius:50%"><svg width="37" height="37" viewBox="0 0 37 37"><path d="M9 13.500h4.300l1.800-2.700h6.800l1.800 2.700H28a1 1 0 0 1 1 1V25a1 1 0 0 1-1 1H9a1 1 0 0 1-1-1V14.500a1 1 0 0 1 1-1z" fill="none" stroke="#111" stroke-width="1.600" stroke-linejoin="round"/><circle cx="18.500" cy="19.500" r="3.700" fill="none" stroke="#111" stroke-width="1.600"/></svg></div>
 <div class="a" id="wsnd" style="left:308px;top:285px;width:37px;height:37px;border-radius:50%;background:#22a760"><svg id="wmic" viewBox="0 0 37 37" width="37" height="37" style="position:absolute;left:0;top:0"><rect x="15.500" y="9.500" width="6" height="12" rx="3" fill="#dff5e6"/><path d="M12.500 18.500a6 6 0 0 0 12 0M18.500 24.500v3.500" fill="none" stroke="#dff5e6" stroke-width="1.700" stroke-linecap="round"/></svg><svg id="warw" viewBox="0 0 37 37" width="37" height="37" style="position:absolute;left:0;top:0"><path d="M9.500 17.800L27.500 9.800l-7 18-3.200-7.300z M17.300 20.500l4-4.500" fill="#fff" stroke="#fff" stroke-width="1.200" stroke-linejoin="round"/><path d="M17 20.300l5-5.300" stroke="#22a760" stroke-width="1.500" stroke-linecap="round"/></svg></div>
 <div class="a" style="left:0;right:0;top:331px;bottom:0;background:#dcdde0;border-radius:20px 20px 0 0"></div>
 <div id="wsug"></div><div id="wkeys"></div><div id="wpop"></div>
 <svg class="a" style="left:26px;top:590px" width="24" height="24" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10.500" fill="none" stroke="#50535a" stroke-width="1.500"/><circle cx="8.500" cy="9.800" r="1.300" fill="#50535a"/><circle cx="15.500" cy="9.800" r="1.300" fill="#50535a"/><path d="M7.500 14.500a5.500 5.500 0 0 0 9 0" fill="none" stroke="#50535a" stroke-width="1.500" stroke-linecap="round"/></svg>
 <svg class="a" style="left:315px;top:589px" width="18" height="26" viewBox="0 0 14 20"><rect x="4" y="1" width="6" height="11" rx="3" fill="none" stroke="#50535a" stroke-width="1.200"/><path d="M1 9a6 6 0 0 0 12 0M7 15v4M4 19h6" fill="none" stroke="#50535a" stroke-width="1.200"/></svg>
</div>
"""
a=s.index('<div class="sc" id="sI">');b=s.index('<div class="sc" id="sE">');s=s[:a]+html+s[b:]
js=r"""/* WhatsApp-scherm (IT) */
{let r=11;const rnd=()=>{r=(r*1103515245+12345)%2147483648;return r/2147483648};let w='<svg width="360" height="640" xmlns="http://www.w3.org/2000/svg"><g fill="none" stroke="#8a6f4a" stroke-width="1.400" stroke-linecap="round" stroke-linejoin="round">';const S=['M0 6a6 6 0 1 0 12 0a6 6 0 1 0-12 0','M6 0l1.800 4 4.200.500-3 3 .800 4.500L6 10l-3.800 2 .800-4.500-3-3 4.200-.500z','M0 3c2-4 5-4 6 0c1-4 4-4 6 0c0 4-4 7-6 9c-2-2-6-5-6-9','M0 10c3-9 6 4 9-5s5 4 7-3','M1 1h10v8H6l-3 3V9H1z','M0 8l5-8 5 8zM2 8v5h6V8','M2 0v12M0 3l2-3 2 3M8 2a4 4 0 1 0 0 8','M0 2h12M2 2v9h8V2M4 5v4M8 5v4','M6 0v12M0 6h12M2 2l8 8M10 2l-8 8','M0 9a6 6 0 0 1 12 0zM6 3V0'];for(let y=0;y<17;y++)for(let x=0;x<9;x++){const p=S[Math.floor(rnd()*S.length)],rot=Math.round(rnd()*70-35);w+=`<path transform="translate(${x*41+(y%2?20:1)+rnd()*8} ${y*39+4+rnd()*8}) rotate(${rot} 6 6) scale(${1.15+rnd()*.35})" d="${p}"/>`}w+='</g></svg>';$('wall').innerHTML=w}
const KP={};
{let h='';const rows=[['qwertyuiop',5.7,30,35.5,377.7],['asdfghjkl',19,30,36.6,428],['zxcvbnm',65.7,27.5,33.5,478]];
 for(const[r,x0,w,p,y]of rows)[...r].forEach((c,i)=>{KP[c]=[x0+i*p,w,y];h+=`<div class="wk" style="left:${x0+i*p}px;top:${y}px;width:${w}px">${c}</div>`});
 h+=`<div class="wk g" style="left:5.700px;top:478px;width:41px"><svg width="41" height="40" viewBox="0 0 41 40"><path d="M20.500 11.500l8 8.500h-4.300v7h-7.400v-7h-4.300z" fill="none" stroke="#111" stroke-width="1.600" stroke-linejoin="round"/></svg></div><div class="wk g" style="left:313px;top:478px;width:41px"><svg width="41" height="40" viewBox="0 0 41 40"><path d="M16.500 13h11.500a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H16.500l-6-7z M19.500 17l5 6M24.500 17l-5 6" fill="none" stroke="#111" stroke-width="1.500" stroke-linejoin="round" stroke-linecap="round"/></svg></div><div class="wk g" style="left:5.700px;top:529px;width:85.300px">123</div><div class="wk" id="wsp" style="left:97px;top:529px;width:166px;font-size:15px;line-height:40px">spazio</div><div class="wk g" style="left:269px;top:529px;width:85px">invio</div>`;$('wkeys').innerHTML=h}
const TY=[[616,'n','n',['“n”','non','niente']],[619,'no','o',['“no”','non','']],[621,'non','n',['“non”','non','']],[626,'non ',' ',['che','non','è']],[632,'non h','h',['“h”','ho','hai']],[636,'non ho','o',['“ho”','ho','']],[639,'non ho ',' ',['che','non','è']],[644,'non ho n','n',['“n”','niente','non']],[647,'non ho ni','i',['“ni”','niente','niente']],[651,'non ho nie','e',['“nie”','niente','niente']],[655,'non ho nien','n',['“nien”','niente','niente']],[658,'non ho nient','t',['“nient”','niente','niente']],[661,'non ho niente','e',['“niente”','niente','']],[665,'non ho niente.','',['“niente.”','niente','']]];
const PD={n:3,o:2,h:2,i:2,e:2,t:3};
const SENT=685;let SG='';
function im(f){let s='',k='',kf0=0,sg=['Io','Non','Ciao'];for(const[a,t,c,g]of TY)if(f>=a){s=t;k=c;kf0=a;sg=g}const sent=f>=SENT;if(sent){s='';k='';sg=['Io','Non','Ciao']}
 $('itx').textContent=s;const ty=!!s;
 $('wfld').style.width=(ty?240:195)+'px';$('wstk').style.left=(ty?272:227.500)+'px';$('wcam').style.display=ty?'none':'block';
 $('wmic').style.display=ty?'none':'block';$('warw').style.display=ty?'block':'none';$('wsnd').style.opacity=(f>=681&&f<SENT)?.86:1;
 const car=$('wcar');car.style.display=(f>=609&&!(f>=702&&f<717))?'block':'none';car.style.left=(72.500+$('itx').getBoundingClientRect().width+(s.endsWith(' ')?0:.5))+'px';
 const key=sg.join('|');if(key!==SG){SG=key;$('wsug').innerHTML=sg.map((w,i)=>`<div style="left:${i*120}px">${w}</div>`).join('')+'<i style="left:119.500px"></i><i style="left:239.500px"></i>'}
 const pp=$('wpop'),on=k&&k!=' '&&f<kf0+(PD[k]||2);pp.style.display=on?'block':'none';if(on){const[x,w,y]=KP[k];pp.style.left=(x+w/2-19)+'px';pp.style.top=(y-41)+'px';pp.textContent=k}
 $('wsp').style.background=(k==' '&&f<kf0+3)?'#b4b8c1':'#fff';
 $('ith').style.transform=`translateY(${sent?-40*ez((f-SENT)/11):0}px)`;
 const b=$('isn');b.style.display=sent?'block':'none';b.style.opacity=kf(f,[[SENT,.0],[SENT+1,1]]);
 $('tk0').style.display=f<690?'inline':'none';$('tk1').style.display=f>=690&&f<712?'inline':'none';$('tk2').style.display=f>=712?'inline':'none'}
"""
a=s.index('/* iMessage-slot */');b=s.index('function place');s=s[:a]+js+s[b:]
# instelbare waarden
V=dict(NUMF='200',HOOKFS='20.58',HILIST="['non ho niente','meno male???','fai come vuoi','incredibile','se non lo sai non te lo dico','chi è ginevra']",COL='8',COF='41',CXX='107',CYY='124',RXX='44',RYY='56',Y1W='240')
for k,v in V.items(): s=s.replace(k,v)
open(p,'w',encoding='utf8').write(s)

# patch4.py: maakt IL_4_im-fine/src/ad.html uit de Italiaanse versie van video 4 (zelfde opbouw), gespiegeld voor Hebreeuws (rtl)
import os
T=os.path.dirname(os.path.abspath(__file__))
s=open(T+'/../../IT/IT_4_im-fine/src/ad.html',encoding='utf8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:60]
    s=s.replace(a,b) if n==0 else s.replace(a,b,n)
FONTS="""@font-face{font-family:Heebo;font-weight:400;src:url(fonts/heebo-hebrew-400-normal.woff2)}
@font-face{font-family:Heebo;font-weight:500;src:url(fonts/heebo-hebrew-500-normal.woff2)}
@font-face{font-family:Heebo;font-weight:600;src:url(fonts/heebo-hebrew-600-normal.woff2)}
@font-face{font-family:Heebo;font-weight:700;src:url(fonts/heebo-hebrew-700-normal.woff2)}
@font-face{font-family:Heebo;font-weight:800;src:url(fonts/heebo-hebrew-800-normal.woff2)}
@font-face{font-family:Heebo;font-weight:900;src:url(fonts/heebo-hebrew-900-normal.woff2)}
@font-face{font-family:Frank;font-weight:700;src:url(fonts/frank-ruhl-libre-hebrew-700-normal.woff2)}
@font-face{font-family:Frank;font-weight:900;src:url(fonts/frank-ruhl-libre-hebrew-900-normal.woff2)}
"""
R('<html lang="it">','<html lang="he" dir="rtl">')
R('@font-face{font-family:Hook',FONTS+'@font-face{font-family:Hook')
R("font-family:'Inter','Noto Color Emoji',sans-serif","font-family:'Inter','Heebo','Noto Color Emoji',sans-serif")
R("color:#fff;font-family:Inter;font-weight:700;font-size:20.58px;letter-spacing:-.55px;line-height:26.3px","color:#fff;font-family:Inter,Heebo;font-weight:700;font-size:HOOKFSpx;letter-spacing:-.2px;line-height:26.3px")
R("#hook{position:absolute;left:0;right:0;top:99.8px","#hook{position:absolute;left:0;right:0;top:HOOKTOPpx")
R("#end{position:absolute;inset:0;background:#000;color:#fff;text-align:center;font-family:Inter;","#end{position:absolute;inset:0;background:#000;color:#fff;text-align:center;font-family:Inter,Heebo;")
# rtl-spiegeling
R(".hd span{position:absolute;left:31px",".hd span{position:absolute;right:31px")
R(".hd em{position:absolute;right:0;top:6px;font-size:11px",".hd em{position:absolute;left:0;top:5px;font-size:12.4px")
R(".h{position:absolute;left:24px;font-family:Gara;font-weight:500;white-space:nowrap;-webkit-text-stroke:.6px #1d1a17;letter-spacing:-.4px;font-size:35px;line-height:33px}",
  ".h{position:absolute;right:24px;font-family:Gara,Frank;font-weight:900;white-space:nowrap;letter-spacing:-.2px;font-size:36.3px;line-height:33px}")
R(".p{position:absolute;left:24px;font-size:14.9px;line-height:23.4px;letter-spacing:-.05px",".p{position:absolute;right:24px;font-size:15.35px;line-height:23.6px;letter-spacing:0")
R(".lab{position:absolute;font-size:14px;font-weight:600;",".lab{position:absolute;font-size:15.5px;font-weight:500;")
R(".m{position:absolute;border-radius:9px;background:#221e1a;color:#e9e5de;font-size:12.8px",".m{position:absolute;border-radius:9px;background:#221e1a;color:#e9e5de;font-size:13.05px")
R(".m.r{right:37px;border-radius:11px}.m.l{left:30px}",".m.r{left:33px;border-radius:11px}.m.l{right:33px}")
R(".m small{display:block;font-size:8.6px;line-height:11px;font-weight:700;color:#5fc7c9}",".m small{display:block;font-size:8.6px;line-height:11px;font-weight:700;color:#6ea4ee}")
R("#bar i{position:absolute;left:0;","#bar i{position:absolute;right:0;")
# teksten (letterlijk van Brandons Hebreeuwse origineel; מוצפנות -> פרטיות)
R("io che esporto 187.412 messaggi<br>privati con il mio ragazzo<br>solo per sentirmi dire da un’AI<br>che la tossica sono io","אני מייצאת 187,412 הודעות<br>פרטיות עם החבר שלי<br>רק כדי ש-AI יגיד לי<br>שאני הטוקסית")
R("Molla qui la chat","גררו את הצ'אט לכאן")
R("o clicca per sceglierla","או לחצו כדי להעלות")
R("Segnale forte","אות חזק")
R("Continua →","המשך ←")
R("Chat WhatsApp con Lollo 🐻.txt","צ'אט WhatsApp עם רועי.txt")
R("Il tuo report è pronto","הדוח שלכם מוכן")
R("Leggi il report →","לקריאת הדוח ←")
R("Ogni chat nasconde<br>una storia.","בכל צ'אט<br>מסתתר סיפור.")
R("Indaga sulla tua.","תחקרו את שלכם.")
R("'Invio in corso…':'Controllo dei messaggi…'","'מעלים...':'בודקים את ההודעות...'")
R("toLocaleString('de-DE')","toLocaleString('en-US')")
R("<small>Lollo</small>","<small>רועי</small>")
R("Pagina ${n} di 6","עמוד ${n} מתוך 6")
R("${ol(0,0,24)}","${ol(288,0,24)}")
i=s.index("const L=[");j=s.index("const MS=[]")
s=s[:i]+"""const L=[['B','אנחנו בסדר?'],['','אני בסדר'],['B','יופי!'],['','יופי???'],['B',"אפשר לצאת עם החבר'ה בשישי?"],['','תעשה מה שאתה רוצה'],['B','תודה מאמי!!'],['','וואו'],['B','מה עשיתי'],['','אם אתה לא יודע אני לא אגיד לך'],['B','סורי 😭'],['','מי זאת נוי'],['B','אחותי']];
const HI=['אני בסדר','יופי???','תעשה מה שאתה רוצה','וואו','אם אתה לא יודע אני לא אגיד לך','מי זאת נוי'];
"""+s[j:]
i=s.index("const ST=[");j=s.index("const SC=[")
s=s[:i]+"""const ST=[[313,'עובר על 187,412 הודעות...'],[341,'מכיר את רועי...'],[345,'מפענח "אני בסדר"...'],[349,'היא לא הייתה בסדר...'],[353,'מפענח "תעשה מה שאתה רוצה"...'],[357,'רועי, אל תעשה מה שאתה רוצה...'],[361,'בודק את המבחנים הסודיים...'],[365,'מחפש את נוי...'],[368,'זו אחותו...'],[372,'מכיר את יעל...'],[376,'קורא את ההתנצלויות של רועי...'],[380,'את כל ה-91...'],[384,'מחפש מה הוא עשה...'],[388,'הוא לא עשה את זה...'],[392,'מחפש את הטוקסית...'],[396,'בודק שוב...'],[400,'סורי, יעל...']];
"""+s[j:]
# scanlijn: per frame gemeten op het Hebreeuwse origineel (tools/scan.py); 0 = buiten beeld
SCY="[393,382,369,354,338,321,304,288,272,259,247,238,232,230,232,238,247,259,273,288,305,321,338,354,369,382,393,401,0,231,244,269,300,334,365,390,0,404,389,363,331,297,266,243,0,234,252,279,312,345,375,397,0,400,381,352,319,286,257,237,230,239,260,290,323,356,384,402,0,395,372,341,308,275,249,233,0,245,270,301,335,366,391,0,404,388,362,330,296,265,242,231]"
i=s.index("const SC=[");j=s.index("function ld(f)")
s=s[:i]+"const SCY="+SCY+";\n"+s[j:]
R("const sy=SCB[cl(f,312,403)-312]-.5;","const sy=(SCY[f-312]||403)-216;")
R("const o=PER-6+(f<=340?(f-313)*3.61:106+(f-341)*16.58)","const o=PER+LDOFF+(f<=340?(f-313)*3.61:106+(f-341)*16.58)")
# rapportpagina's
i=s.index("const PG=[");j=s.index("let CUR=-1;")
ROW=lambda y,t,k:f'<div class="a" style="left:24px;top:{y}px;width:312px;height:64px;border-radius:10px;background:#fff;border:1px solid #ddd5c8;font-size:19px;font-weight:700;line-height:62px;padding-right:15px;letter-spacing:-.2px;text-align:right">{t}</div><div class="a" id="F{k}" style="left:49px;top:{y+2}px;width:34px;text-align:center;font-size:52px;line-height:60px;font-weight:900;color:#e2162f;transform-origin:50% 50%">0</div>'
PG=r'''const PG=[
[419,HD(1)+`<div class="h" style="top:92px">"אני בסדר"</div><div class="lab" style="right:24px;top:137px">כמה פעמים אמרת את זה</div>
<div class="a" id="n61" style="right:24px;top:156px;font-size:76px;line-height:72px;font-weight:900;letter-spacing:-3px;color:#111;direction:ltr">0</div><div class="a" id="bb" style="right:24px;top:228px;height:19px;border-radius:4px;background:#111"></div>
<div id="yn"><div class="lab" style="right:24px;top:263px">כמה פעמים היית בסדר</div><div class="a" id="n2" style="right:24px;top:281px;font-size:76px;line-height:72px;font-weight:900;letter-spacing:-3px;color:#111">2</div><div class="a" id="yt" style="right:24px;top:354px;width:5px;height:20px;border-radius:2px;background:#f5d90a"></div></div>
<div class="p" style="top:398px">אחת מהשתיים הייתה בהרדמה, יעל. אני סופר<br>אותה כי נראית מאושרת.</div>`],
[466,HD(2)+`<div class="h" style="top:92px">מבחנים שרועי לא<br>ידע שהוא עושה</div>'''+ROW(169,'"תעשה מה שאתה רוצה"',1)+ROW(243,'"אני לא רעבה"',2)+ROW(317,'"לא צריך מתנה"',3)+r'''
<div class="p" style="top:402px">הוא לא קנה לך מתנה. אמרת לו, בכתב, עם<br>סמיילי. הוא משלם על הסמיילי הזה מאז יום<br>ההולדת שלך.</div>`],
[513,HD(4)+`<div class="h" style="top:92px">ההתנצלות<br>האחרונה של רועי</div>
<div class="a" id="b1" style="right:24px;top:169px;width:300px;height:104px;border-radius:16px 16px 5px 16px;background:#e9e4da;font-size:32px;line-height:38.6px;padding:13px 21px;letter-spacing:-.2px;color:#2a2621;transform-origin:100% 0;white-space:nowrap">סליחה על מה<br>שעשיתי לך בחלום</div>
<div class="a y" id="co" style="right:24px;top:284px;width:206px;height:48px;transform-origin:70% 50%"><div class="h" style="right:8px;top:7px;font-size:41px;line-height:36px">כעסת יומיים.</div></div>
<div class="p" style="top:349px">הוא שאל מה הוא עשה. ענית "אתה יודע מה<br>עשית". הוא לא ידע. זה היה חלום, והוא עדיין הביא<br>פרחים.</div>`],
[560,HD(6)+`<div class="a" style="left:21px;top:91px;width:318px;height:272px;background:#fff;box-shadow:0 3px 12px rgba(0,0,0,.28);transform:rotate(1.500deg)"><div class="a" style="left:7px;top:7px;right:7px;bottom:7px;overflow:hidden"><img src="couple.jpg" style="position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;object-position:OBJPOS"></div>
<svg class="a" style="left:0;top:0" width="318" height="272"><ellipse id="tc" cx="CXX" cy="CYY" rx="RXX" ry="RYY" stroke="#e2162f" stroke-width="4.200" fill="none" transform="rotate(6 CXX CYY)"/></svg></div>
<div class="a y" id="y1" style="right:24px;top:386px;height:46px"></div>
<div class="h" style="top:392px;right:29px;font-size:45px;line-height:36px">זאת את, יעל.</div>
<div class="p" style="top:480px;color:#9b9388">קראתי הכל בתור עורך הדין שלך. הייתי רוצה<br>להחליף צד.</div>`]];
'''
s=s[:i]+PG+s[j:]
R("$('y1').style.width=240*","$('y1').style.width=Y1W*")
R("n.style.transform=`rotate(-1.500deg) scale(","n.style.transform=`rotate(-1deg) scale(")
R("$('b1').style.transform=`scale(${kf(f,[[513,.6],[518,1.03],[521,1]])})`;","$('b1').style.display=f>=515?'block':'none';$('b1').style.transform=`scale(${kf(f,[[515,.55],[517,1.02],[519,1]])})`;")

# ---------- berichtenscherm: WhatsApp, gespiegeld zoals op het Hebreeuwse origineel ----------
TK2='<svg width="15" height="9" viewBox="0 0 15 9" style="vertical-align:0"><path d="M1 5l2.6 3L9.2 1M6.6 6.6L7.8 8l5.600-7" fill="none" stroke="#3b8fd0" stroke-width="1.150" stroke-linecap="round" stroke-linejoin="round"/></svg>'
TK1='<svg width="11" height="9" viewBox="0 0 11 9" style="vertical-align:0"><path d="M1.500 5l2.600 3L9.700 1" fill="none" stroke="#7c8a80" stroke-width="1.150" stroke-linecap="round" stroke-linejoin="round"/></svg>'
html=f"""<div class="sc" id="sI" style="background:#f1ece7">
 <div class="a" id="wall" style="left:0;top:0;width:360px;height:640px;opacity:.085"></div>
 <div class="a" id="ith" style="left:0;right:0;top:0">
  <div class="a" style="left:13px;top:8px;width:265px;height:257px;border-radius:13px;background:#d8fcd2;box-shadow:0 1px 1px rgba(0,0,0,.1)">
   <div class="a" style="left:5px;top:3px;width:257px;height:232px;border-radius:10px;background:#caeec7;overflow:hidden"><div style="position:absolute;left:0;top:0;width:257px;height:168px;overflow:hidden"><img src="couple.jpg" style="position:absolute;left:IMXpx;top:IMYpx;width:IMWpx"></div>
    <div class="a" style="right:8.500px;top:175px;font-size:CARDFSpx;font-weight:700;line-height:17px;letter-spacing:-.1px;white-space:nowrap;color:#111">יעל ורועי: 187,412 הודעות ובן אדם<br>טוקסי אחד</div>
    <div class="a" style="right:8.500px;top:212px;font-size:10.300px;font-weight:500;line-height:14px;color:#6f9a76">הדוח של Ollie</div></div>
   <div class="a" style="left:10px;top:240px;font-size:10.300px;line-height:13px;color:#70857a;white-space:nowrap">22:14 {TK2}</div>
  </div>
  <div class="a" id="isn" style="left:14px;top:270px;height:35px;border-radius:14px;background:#d8fbd4;box-shadow:0 1px 1px rgba(0,0,0,.1);font-size:15.500px;line-height:33px;padding:0 11px 0 11px;white-space:nowrap;color:#111;transform-origin:0 100%">אני בסדר.<span style="font-size:10.300px;color:#70857a;margin-right:11px;position:relative;top:3px">22:14 <span id="tk0"><svg width="10" height="10" viewBox="0 0 10 10" style="vertical-align:-1px"><circle cx="5" cy="5" r="4" fill="none" stroke="#7c8a80" stroke-width="1"/><path d="M5 2.800V5.200h1.800" fill="none" stroke="#7c8a80" stroke-width="1" stroke-linecap="round"/></svg></span><span id="tk1">{TK1}</span><span id="tk2">{TK2}</span></span></div>
 </div>
 <div class="a" style="left:0;right:0;top:0;height:100px;background:rgba(236,231,224,.58);backdrop-filter:blur(7px);-webkit-mask-image:linear-gradient(#000 68%,transparent 100%)"></div>
 <div class="a" style="left:0;top:0;width:13px;height:100px;background:linear-gradient(#f1ece7 70%,rgba(241,236,231,0))"></div>
 <div class="a" style="left:278px;top:0;width:82px;height:100px;background:linear-gradient(#f1ece7 70%,rgba(241,236,231,0))"></div>
 <div class="a" style="right:29px;top:14px;font-size:15.500px;font-weight:700;color:#111;letter-spacing:-.2px">22:14</div>
 <svg class="a" style="left:17px;top:18px" width="64" height="13" viewBox="0 0 64 13"><rect x="0" y="1" width="21" height="11" rx="3.600" fill="#b9b5b0"/><rect x="0" y="1" width="13" height="11" rx="3.600" fill="#111"/><rect x="22" y="4.500" width="1.500" height="4" rx=".7" fill="#b9b5b0"/><path d="M28 4.500a9 9 0 0 1 12 0M30.500 7.300a5.400 5.400 0 0 1 7 0M33 10a1.600 1.600 0 0 1 2 0" fill="none" stroke="#111" stroke-width="1.900" stroke-linecap="round"/><rect x="47" y="8" width="3" height="4" rx="1" fill="#111"/><rect x="51.500" y="6" width="3" height="6" rx="1" fill="#111"/><rect x="56" y="3.500" width="3" height="8.500" rx="1" fill="#111"/><rect x="60.500" y="1" width="3" height="11" rx="1" fill="#b9b5b0"/></svg>
 <div class="wpill" style="left:303px;top:43px;width:42px;height:41px"><svg width="42" height="41"><path d="M25 12.500l7.500 8-7.500 8" fill="none" stroke="#111" stroke-width="2.100" stroke-linecap="round" stroke-linejoin="round"/><text x="13.500" y="26" font-size="15" fill="#111" text-anchor="middle" font-family="Inter">2</text></svg></div>
 <div class="a" style="left:257px;top:45px;width:37px;height:37px;border-radius:50%;background:url(him.jpg) center/cover"></div>
 <div class="a" style="right:110px;top:47.500px;font-size:15px;font-weight:600;line-height:19px;white-space:nowrap;color:#111;letter-spacing:-.1px">רועי 🐻</div>
 <div class="a" style="right:110px;top:65px;font-size:10.500px;line-height:13px;color:#857e79">מחובר/ת</div>
 <div class="wpill" style="left:15px;top:43px;width:94px;height:41px;background:#e0d9d1"><svg width="94" height="41" viewBox="0 0 94 41"><g transform="translate(44 0)"><rect x="14" y="14" width="16" height="13" rx="3.500" fill="none" stroke="#111" stroke-width="1.700"/><path d="M30 18.500l6-3.500v11l-6-3.500z" fill="none" stroke="#111" stroke-width="1.700" stroke-linejoin="round"/></g><g transform="translate(-49 0)"><path d="M65 13.500c.6 4.700 3.800 9 8.600 10.700l2.300-2.300c.9-.6 2.100 0 3 1l-.9 3.200c-6.700 0-13.300-6.600-14.200-13.300l3.300-.9c1 .9 1.500 2.100.9 3.100z" fill="none" stroke="#111" stroke-width="1.600" stroke-linejoin="round"/></g></svg></div>
 <div class="wpill" style="left:308px;top:285px;width:37px;height:37px;border-radius:50%"><svg width="37" height="37"><path d="M18.500 10.500v16M10.500 18.500h16" stroke="#111" stroke-width="1.900" stroke-linecap="round"/></svg></div>
 <div class="wpill" id="wfld" style="top:286px;height:36px;border-radius:18px"></div>
 <div class="a" id="itx" style="right:71px;top:294px;font-size:15.500px;line-height:20px;white-space:pre;color:#111"></div>
 <div class="a" id="wcar" style="top:294.500px;width:1.600px;height:19px;border-radius:1px;background:#1fa37c"></div>
 <svg class="a" id="wstk" style="top:295px" width="19" height="19" viewBox="0 0 19 19"><path d="M6.500 1.500h6a5 5 0 0 1 5 5v3.500l-7.500 7.500H6.500a5 5 0 0 1-5-5v-6a5 5 0 0 1 5-5z M17.300 10.500h-3a4 4 0 0 0-4 4v2.800" fill="none" stroke="#111" stroke-width="1.700" stroke-linejoin="round"/></svg>
 <div class="wpill" id="wcam" style="left:58px;top:285px;width:37px;height:37px;border-radius:50%"><svg width="37" height="37" viewBox="0 0 37 37"><path d="M9 13.500h4.300l1.800-2.700h6.800l1.800 2.700H28a1 1 0 0 1 1 1V25a1 1 0 0 1-1 1H9a1 1 0 0 1-1-1V14.500a1 1 0 0 1 1-1z" fill="none" stroke="#111" stroke-width="1.600" stroke-linejoin="round"/><circle cx="18.500" cy="19.500" r="3.700" fill="none" stroke="#111" stroke-width="1.600"/></svg></div>
 <div class="a" id="wsnd" style="left:15px;top:285px;width:37px;height:37px;border-radius:50%;background:#22a760"><svg id="wmic" viewBox="0 0 37 37" width="37" height="37" style="position:absolute;left:0;top:0"><rect x="15.500" y="9.500" width="6" height="12" rx="3" fill="#dff5e6"/><path d="M12.500 18.500a6 6 0 0 0 12 0M18.500 24.500v3.500" fill="none" stroke="#dff5e6" stroke-width="1.700" stroke-linecap="round"/></svg><svg id="warw" viewBox="0 0 37 37" width="37" height="37" style="position:absolute;left:0;top:0;transform:scaleX(-1)"><path d="M9.500 17.800L27.500 9.800l-7 18-3.200-7.300z M17.300 20.500l4-4.500" fill="#fff" stroke="#fff" stroke-width="1.200" stroke-linejoin="round"/><path d="M17 20.300l5-5.300" stroke="#22a760" stroke-width="1.500" stroke-linecap="round"/></svg></div>
 <div class="a" style="left:0;right:0;top:331px;bottom:0;background:#dcdde0;border-radius:20px 20px 0 0"></div>
 <div id="wsug"></div><div id="wkeys"></div><div id="wpop"></div>
 <svg class="a" style="left:26px;top:590px" width="24" height="24" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10.500" fill="none" stroke="#50535a" stroke-width="1.500"/><circle cx="8.500" cy="9.800" r="1.300" fill="#50535a"/><circle cx="15.500" cy="9.800" r="1.300" fill="#50535a"/><path d="M7.500 14.500a5.500 5.500 0 0 0 9 0" fill="none" stroke="#50535a" stroke-width="1.500" stroke-linecap="round"/></svg>
 <svg class="a" style="left:315px;top:589px" width="18" height="26" viewBox="0 0 14 20"><rect x="4" y="1" width="6" height="11" rx="3" fill="none" stroke="#50535a" stroke-width="1.200"/><path d="M1 9a6 6 0 0 0 12 0M7 15v4M4 19h6" fill="none" stroke="#50535a" stroke-width="1.200"/></svg>
</div>
"""
a=s.index('<div class="sc" id="sI"');b=s.index('<div class="sc" id="sE">');s=s[:a]+html+s[b:]
# toetsenbord: rij voor rij van het origineel (van links naar rechts zoals in beeld)
a=s.index('const KP={};');b=s.index('function place')
js=r"""const KP={};
{let h='';const rows=[['קראטוןםפ',37.3,30.5,36.4,377.7],['שדגכעיחלךף',5.7,30,35.4,428],['זסבהנמצתץ',65.7,19.8,26.03,478]];
 for(const[r,x0,w,p,y]of rows)[...r].forEach((c,i)=>{KP[c]=[x0+i*p,w,y];h+=`<div class="wk" style="left:${x0+i*p}px;top:${y}px;width:${w}px">${c}</div>`});
 h+=`<div class="wk g" style="left:5.700px;top:478px;width:41px"><svg width="41" height="40" viewBox="0 0 41 40"><path d="M20.500 11.500l8 8.500h-4.300v7h-7.400v-7h-4.300z" fill="none" stroke="#111" stroke-width="1.600" stroke-linejoin="round"/></svg></div><div class="wk g" style="left:313px;top:478px;width:41px"><svg width="41" height="40" viewBox="0 0 41 40"><path d="M16.500 13h11.500a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H16.500l-6-7z M19.500 17l5 6M24.500 17l-5 6" fill="none" stroke="#111" stroke-width="1.500" stroke-linejoin="round" stroke-linecap="round"/></svg></div><div class="wk g" style="left:5.700px;top:529px;width:85.300px">123</div><div class="wk" id="wsp" style="left:97px;top:529px;width:166px;font-size:15px;line-height:40px">רווח</div><div class="wk g" style="left:269px;top:529px;width:85px">חזרה</div>`;$('wkeys').innerHTML=h}
const q=w=>`“${w}”`;
const SG0=['אני','מה','היי'];
const TY=[[616,'א','א',[q('א'),'אני','אנחנו']],[619,'אנ','נ',[q('אנ'),'אני','אנחנו']],[621,'אני','י',[q('אני'),'אני','']],[626,'אני ',' ',['לא','בסדר','את']],[632,'אני ב','ב',[q('ב'),'בסדר','בסדר']],[636,'אני בס','ס',[q('בס'),'בסדר','בסדר']],[639,'אני בסד','ד',[q('בסד'),'בסדר','בסדר']],[643,'אני בסדר','ר',[q('בסדר'),'בסדר','']],[PERF,'אני בסדר.','',[q('בסדר.'),'בסדר','']]];
const PD={'א':3,'נ':2,'י':3,'ב':2,'ס':2,'ד':3,'ר':2};
const SENT=666;let SG='';
function im(f){let s='',k='',kf0=0,sg=SG0;for(const[a,t,c,g]of TY)if(f>=a){s=t;k=c;kf0=a;sg=g}const sent=f>=SENT;if(sent){s='';k='';sg=SG0}
 $('itx').textContent=s;const ty=!!s;
 $('wfld').style.left=(ty?60:105)+'px';$('wfld').style.width=(ty?240:195)+'px';$('wstk').style.left=(ty?69:113.500)+'px';$('wcam').style.display=ty?'none':'block';
 $('wmic').style.display=ty?'none':'block';$('warw').style.display=ty?'block':'none';$('wsnd').style.opacity=(f>=SENT-2&&f<SENT)?.8:1;
 const car=$('wcar');car.style.display=CARON?'block':'none';car.style.left=(s?$('itx').getBoundingClientRect().left-2:287.500)+'px';
 const key=sg.join('|');if(key!==SG){SG=key;$('wsug').innerHTML=sg.map((w,i)=>`<div style="left:${i*120}px;direction:ltr">${w}</div>`).join('')+'<i style="left:119.500px"></i>'+(sg[2]?'<i style="left:239.500px"></i>':'')}
 const pp=$('wpop'),on=k&&k!=' '&&f<kf0+(PD[k]||2);pp.style.display=on?'block':'none';if(on){const[x,w,y]=KP[k];pp.style.left=(x+w/2-19)+'px';pp.style.top=(y-41)+'px';pp.textContent=k}
 $('wsp').style.background=(k==' '&&f<kf0+3)?'#b4b8c1':'#fff';
 $('ith').style.transform=`translateY(${sent?-40*ez((f-SENT)/SLIDE):0}px)`;
 const b=$('isn');b.style.display=sent?'block':'none';b.style.opacity=kf(f,[[SENT,.0],[SENT+1,1]]);
 $('tk0').style.display=f<672?'inline':'none';$('tk1').style.display=f>=672&&f<693?'inline':'none';$('tk2').style.display=f>=693?'inline':'none'}
"""
s=s[:a]+js+s[b:]
R(".wk{position:absolute;height:40px;border-radius:5.5px;background:#fff;box-shadow:0 1px 0 #8b8d92;font-size:21.5px;line-height:37px;",".wk{position:absolute;height:40px;border-radius:5.5px;background:#fff;box-shadow:0 1px 0 #8b8d92;font-size:21px;line-height:38px;")
R("[220,136700],[230,171010],[235,180728],[240,185980],[244,187376]","[220,136700],[225,156438],[230,171010],[235,180728],[240,185980],[243,187231],[244,187376]")
# eindscherm
R('top:202px;font-size:33.1px;line-height:39.5px','top:201px;font-size:37.2px;line-height:39.6px')
R('top:297px;font-size:32.6px','top:295px;font-size:36.4px')
# maten zoals bij IL_5 uit de vergelijking kwamen
R("#up h3{position:absolute;left:0;right:0;top:15px;text-align:center;font-size:22.8px","#up h3{position:absolute;left:0;right:0;top:13px;text-align:center;font-size:23.5px")
R('id="um" style="top:67px;font-size:15.5px','id="um" style="top:65px;font-size:17px')
R("font-size:25px;font-weight:700;letter-spacing:-.5px\">הדוח","font-size:28.4px;font-weight:700;letter-spacing:-.3px\">הדוח")
R("left:86px;top:164px;width:188px;height:42px;border-radius:21px;background:#ffe033;font-size:15px","left:100px;top:164px;width:160px;height:42px;border-radius:21px;background:#ffe033;font-size:15.5px")
R("#st{left:0;right:0;top:214px;text-align:center;color:#fff;font-size:15.3px","#st{left:0;right:0;top:213px;text-align:center;color:#fff;font-size:16.2px")
V=dict(HOOKFS='20.8',HOOKTOP='100.5',LDOFF='-6',OBJPOS='50% 50%',CXX='191',CYY='108',RXX='38',RYY='52',Y1W='233',IMX='-45',IMY='1',IMW='320',CARDFS='13.7',PERF='646',SLIDE='11',CARON='f>=609&&!(f>=683&&f<698)&&!(f>=714&&f<729)')
for k,v in V.items(): s=s.replace(k,v)
open(T+'/src/ad.html','w',encoding='utf8').write(s)

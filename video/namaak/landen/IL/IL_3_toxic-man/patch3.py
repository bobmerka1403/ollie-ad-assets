# patch3.py: maakt IL_3_toxic-man/src/ad.html uit de Italiaanse versie van video 3 (zelfde opbouw),
# gespiegeld voor Hebreeuws (rtl). Alle Hebreeuwse tekst letterlijk van Brandons IL_3 (alleen מוצפנות -> פרטיות,
# Brandon -> Ollie, link-voorbeeld -> foto-bericht "הדוח של Ollie").
import os
T=os.path.dirname(os.path.abspath(__file__))
s=open(T+'/../../IT/IT_3_toxic-man/src/ad.html',encoding='utf8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:70]
    s=s.replace(a,b) if n==0 else s.replace(a,b,n)
def CUT(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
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
R("color:#fff;font-family:Inter;font-weight:700;font-size:20.62px;letter-spacing:-.55px;line-height:26.3px","color:#fff;font-family:Inter,Heebo;font-weight:700;font-size:HOOKFSpx;letter-spacing:-.2px;line-height:26.3px")
R("#end{position:absolute;inset:0;background:#000;color:#fff;text-align:center;font-family:Inter;","#end{position:absolute;inset:0;background:#000;color:#fff;text-align:center;font-family:Inter,Heebo;")
# rtl-spiegeling van de vaste stijl
R(".hd span{position:absolute;left:31px",".hd span{position:absolute;right:31px")
R(".hd em{position:absolute;right:0;top:6px;font-size:11px",".hd em{position:absolute;left:0;top:5px;font-size:12.4px")
R(".h{position:absolute;left:24px;font-family:Gara;font-weight:500;white-space:nowrap;-webkit-text-stroke:.6px #1d1a17;letter-spacing:-.4px;font-size:35px;line-height:33px}",
  ".h{position:absolute;right:24px;font-family:Gara,Frank;font-weight:900;white-space:nowrap;letter-spacing:-.2px;font-size:37px;line-height:32px}")
R(".p{position:absolute;left:24px;font-size:14.9px;line-height:23.4px;letter-spacing:-.05px",".p{position:absolute;right:24px;font-size:15.4px;line-height:23.4px;letter-spacing:0")
R(".lab{position:absolute;font-size:14px;font-weight:600;",".lab{position:absolute;font-size:15.2px;font-weight:500;")
R(".m.r{right:37px;border-radius:11px}.m.l{left:30px}",".m.r{left:33px;border-radius:11px}.m.l{right:33px}")
R("#bar i{position:absolute;left:0;","#bar i{position:absolute;right:0;")
R(".ky{position:absolute;height:38.5px;border-radius:6px;background:#fff;box-shadow:0 1px 0 #898a8d;font-size:22px;line-height:36px;",".ky{position:absolute;height:38.5px;border-radius:6px;background:#fff;box-shadow:0 1px 0 #898a8d;font-size:23px;line-height:37px;")
# teksten
R("io che esporto 187.412 messaggi<br>privati con la mia ragazza<br>solo per sentirmi dire da un’AI<br>che il tossico sono io","אני מייצא 187,412 הודעות<br>פרטיות עם החברה שלי<br>רק כדי ש-AI יגיד לי<br>שאני הטוקסי")
R("Molla qui la chat","גררו את הצ'אט לכאן")
R("o clicca per sceglierla","או לחצו כדי להעלות")
R("Segnale forte","אות חזק")
R("Continua →","המשך ←")
R("Chat WhatsApp con Elisa ❤️.txt","צ'אט WhatsApp עם שירה.txt")
R("Il tuo report è pronto","הדוח שלכם מוכן")
R("Leggi il report →","לקריאת הדוח ←")
R("Ogni chat nasconde<br>una storia.","בכל צ'אט<br>מסתתר סיפור.")
R("Indaga sulla tua.","תחקרו את שלכם.")
R("'Invio in corso…':'Controllo dei messaggi…'","'מעלים...':'בודקים את ההודעות...'")
R("toLocaleString('de-DE')","toLocaleString('en-US')")
R("<small>Elisa</small>","<small>שירה</small>")
R("Pagina ${n} di 6","עמוד ${n} מתוך 6")
R("${ol(0,0,24)}","${ol(288,0,24)}")
CUT("const L=[","const MS=[]","""const L=[['S','אתה כועס עליי?'],['','לא'],['S','בטוח?'],['','כן'],['S','לא חייב לדבר רק תגיד שהגעת הביתה'],['','תראי את הדביבון הזה חחח'],['S','דביבון, איתי.'],['S','השארתי לך מרק ליד הדלת'],['','סבבה תודה'],['S','לילה טוב ❤️'],['S','לילה טוב ❤️'],['S','אתה כועס עליי?']];
const HI=['בטוח?','לא חייב לדבר רק תגיד שהגעת הביתה','לילה טוב ❤️'];const XL=19,xl=t=>(t.split('<br>').length-1)*XL;
""")
CUT("const ST=[","const SC=[","""const ST=[[313,'עובר על 187,412 הודעות...'],[341,'מכיר את שירה...'],[345,'סופר "אתה כועס עליי?"...'],[349,'עדיין סופר...'],[353,'מכיר את איתי...'],[357,'קורא מגילה מ-2 בלילה...'],[361,'קורא את התשובה של איתי...'],[365,'זו הייתה כל התשובה...'],[368,'מסתכל על הדביבון...'],[372,'מחפש את המרק...'],[376,'סופר את ה"לילה טוב"...'],[380,'סופר את ה"לילה טוב" של איתי...'],[384,'מחפש את הטוקסי...'],[388,'שם לב מי השאיר את שירה על וי...'],[392,'בודק שוב...'],[396,'בודק פעם שלישית...'],[400,'סורי, איתי...']];
""")
# scanlijn: gemeten op het Hebreeuwse origineel van nr 3 (tools/scan.py; gelijk aan IL_5); 0 = buiten beeld
SCY="[393,382,369,354,338,321,304,288,272,259,247,238,232,230,232,238,247,259,273,288,305,321,338,354,369,382,393,401,0,231,244,269,300,334,365,390,0,404,389,363,331,297,266,243,231,234,252,279,312,345,375,397,0,400,381,352,319,286,257,237,230,239,260,290,323,356,384,402,0,395,372,341,308,275,249,233,231,245,270,301,335,366,391,0,404,388,362,330,296,265,242,231]"
CUT("const SC=[","function ld(f)","const SCY="+SCY+";\n")
R("const sy=kf(f,SC)-216;$('scan').style.top=sy+'px';","const sy=(SCY[f-312]||403)-216;$('scan').style.top=sy+'px';")
PG=r'''const PG=[
[419,HD(1)+`<div class="h" style="top:92px">"אתה כועס עליי?"</div><div class="lab" style="right:24px;top:138px">כמה פעמים שירה שאלה</div>
<div class="a" id="n61" style="right:23px;top:154px;font-size:66px;line-height:72px;font-weight:900;letter-spacing:-3px;color:#111;direction:ltr">0</div><div class="a" id="bb" style="right:24px;top:228.5px;height:19px;border-radius:4px;background:#111"></div>
<div id="yn"><div class="lab" style="right:24px;top:263px">כמה פעמים אתה שאלת</div><div class="a" id="n2" style="right:23px;top:280px;font-size:66px;line-height:72px;font-weight:900;letter-spacing:-3px;color:#111;direction:ltr">4</div><div class="a" style="right:24px;top:354px;width:5.5px;height:20px;border-radius:2px;background:#f5d90a"></div></div>
<div class="p" style="top:399px">היא שאלה אצל רופא השיניים, איתי. היא שאלה<br>פעמיים באמצע סרט שראיתם ביחד. ענית "לא"<br>388 פעמים ואף פעם לא שאלת למה היא<br>ממשיכה לשאול.</div>`],
[466,HD(3)+`<div class="h" style="top:93px">הפסקת להגיד<br>לילה טוב. היא לא.</div>
<div class="a gn" id="g1" style="top:169px">לילה טוב ❤️</div><div class="a gn" id="g2" style="top:228.5px">לילה טוב ❤️</div><div class="a gn" id="g3" style="top:288px">לילה טוב ❤️</div>
<div class="a y" id="co" style="right:24px;top:348px;width:241px;height:51px;transform-origin:70% 50%"><div class="h" style="right:9px;top:9px;font-size:35px;line-height:36px">47 לילות ברצף.</div></div>
<div class="p" style="top:414px">בלילה ה-31 היא הוסיפה סימן שאלה. היית מחובר.</div>`],
[513,HD(4)+`<div class="h" style="top:93px">היא שלחה 212<br>מילים ב-2 בלילה.</div>
<div class="a" id="b1" style="right:24px;top:169px;width:300px;height:107px;border-radius:9px 9px 3px 9px;background:#e9e4da;font-size:13.2px;line-height:16.15px;padding:5px 8.5px;letter-spacing:-.1px;color:#2a2621;transform-origin:100% 0;white-space:nowrap">היי אני יודעת שמאוחר ואני לא מנסה להתחיל<br>משהו, פשוט מרגיש לי שאני היחידה ששמה לב<br>כשאנחנו לא בסדר. כאילו היום שאלתי על שישי<br>ושלחת לי דביבון. אני אוהבת את הדביבון. אבל<br>רציתי לדבר על שישי, ואני לא צריכה שתפתור<br>את זה, אני רק צריכה לדעת שאתה איתי בזה...</div>
<div id="re"><div class="lab" style="left:24px;top:287px;font-size:15.6px">אתה, 11:40</div><div class="a" id="b2" style="left:24px;top:315px;width:253px;height:54px;border-radius:14px 14px 14px 4px;background:#d9fdd3;font-size:27px;line-height:36px;padding:9px 18px;letter-spacing:-.2px;color:#111;white-space:nowrap;transform-origin:0 0">סורי נרדמתי. אח"כ?</div></div>
<div class="p" style="top:389.5px">לא נרדמת. שלחת את הדביבון לעוד ארבעה<br>אנשים.</div>`],
[560,HD(6)+`<div class="a" style="left:19px;top:92px;width:322px;height:272px;background:#fff;box-shadow:0 3px 12px rgba(0,0,0,.28);transform:rotate(-1.500deg)"><div class="a" style="left:7px;top:7px;right:7px;bottom:7px;overflow:hidden"><img src="couple.jpg" style="position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;object-position:0% 50%"></div>
<svg class="a" style="left:0;top:0" width="322" height="272"><ellipse id="tc" cx="48" cy="214" rx="37" ry="36" stroke="#e2162f" stroke-width="4.500" fill="none" transform="rotate(-98 48 214)"/></svg></div>
<div class="a y" id="y1" style="right:24px;top:387px;height:45px;border-radius:0"></div>
<div class="h" style="top:390px;right:29px;font-size:45px;line-height:42px">זה אתה, איתי.</div>
<div class="p" style="top:479.5px;color:#9b9388">בדקתי פעמיים, כי היא ביקשה. היא חושבת שזו<br>היא. היא חשבה שזו היא 388 פעמים.</div>`]];
'''
CUT("const PG=[","let CUR=-1;",PG)
R("</style>",".gn{right:24px;width:153px;height:51px;border-radius:13px 13px 4px 13px;background:#e9e4da;font-size:25.5px;line-height:51px;padding-right:16px;letter-spacing:-.2px;color:#1d1a17;white-space:nowrap;transform-origin:100% 50%}\n</style>")
R("n.style.transform=`rotate(-2deg) scale(","n.style.transform=`rotate(-1.6deg) scale(")
R("$('y1').style.width=276*cl((f-575)/6,0,1)+'px'","$('y1').style.width=Y1W*cl((f-574)/6,0,1)+'px'")
R("dash($('tc'),(f-565)/6.5)","dash($('tc'),(f-564)/6.5)")
R("const ez=t=>1-Math.pow(1-cl(t,0,1),2.2);","const ez=t=>1-Math.pow(1-cl(t,0,1),2.4);");R("const t=ez((f-419)/17)","const t=ez((f-419)/15)")
R("let CUR=-1;","let CUR=-1;const Y1W=248;")
R("const LB=-6;","const LB=-7.5;");R("107.5+(f-341)*16.667","107.5+(f-341)*16.58")
R("color:#e9e5de;font-size:13.05px","color:#e9e5de;font-size:13.25px")
# upload: maten zoals IL_5 (uit de vergelijking)
R("#up h3{position:absolute;left:0;right:0;top:17px;text-align:center;font-size:19.6px;font-weight:700","#up h3{position:absolute;left:0;right:0;top:13px;text-align:center;font-size:23.5px;font-weight:700")
R('id="um" style="top:67px;font-size:15.5px','id="um" style="top:65px;font-size:17px')
R("font-weight:800;letter-spacing:-1.5px;white-space:nowrap","font-weight:800;letter-spacing:0;white-space:nowrap")
R("(big?50:40)+'px'","(big?66:52)+'px'");R("(big?38:48)+'px'","(big?30:42)+'px'")
R("${big?38:31}\" height=\"${big?38:31}\"","${big?44:36}\" height=\"${big?44:36}\"")
R("font-size:25px;font-weight:700;letter-spacing:-.5px\">הדוח","font-size:28.4px;font-weight:700;letter-spacing:-.3px\">הדוח")
R("left:86px;top:164px;width:188px;height:42px;border-radius:21px;background:#ffe033;font-size:15px","left:100px;top:164px;width:160px;height:42px;border-radius:21px;background:#ffe033;font-size:15.5px")
R("#st{left:0;right:0;top:214px;text-align:center;color:#fff;font-size:15.3px","#st{left:0;right:0;top:213px;text-align:center;color:#fff;font-size:16.2px")
R('top:202px;font-size:33.1px;line-height:39.5px','top:202.5px;font-size:37.2px;line-height:39.6px')
R('top:297px;font-size:32.6px','top:296.5px;font-size:36.4px')

R("$('e2').style.opacity=kf(f,[[777,0],[781,1]]);$('e3').style.opacity=kf(f,[[808,0],[812,1]])","$('e2').style.opacity=kf(f,[[777,0],[779,1]]);$('e2').style.transform=`scale(${kf(f,[[779,1.09],[783,1]])})`;$('e3').style.opacity=kf(f,[[808,0],[810,1]]);$('e3').style.transform=`scale(${kf(f,[[810,1.1],[814,1]])})`")
R('id="e3" style="inset:0"','id="e3" style="inset:0;transform-origin:50% 61%"')
# ---------- WhatsApp-scherm, gespiegeld (rtl) zoals Brandons Israelische versie ----------
TICK2='<svg width="16" height="10" viewBox="0 0 16 10" style="vertical-align:-1px"><path d="M1 5.5l3 3L9.5 1.200M6.800 7.300l1.200 1.200L14 1.200" fill="none" stroke="#3b82c4" stroke-width="1.300" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SI=r'''<div class="sc" id="sI">
 <div class="a" id="wall" style="left:0;top:0;width:360px;height:640px;opacity:.06"></div>
 <div class="a" id="ith" style="left:0;right:0;top:0">
  <div class="a" style="left:15px;top:30px;width:263px;height:235px;border-radius:13px;background:#d9fdd3;box-shadow:0 1px 1px rgba(0,0,0,.12);overflow:hidden">
   <div class="a" style="left:2.5px;top:2.5px;right:2.5px;height:210.5px;border-radius:11px;background:#c8eac2;overflow:hidden"><img src="couple.jpg" style="position:absolute;left:0;top:0;width:100%;height:147.5px;object-fit:cover;object-position:50% 0%">
    <div class="a" style="right:8px;top:153.5px;font-size:13.300px;font-weight:700;line-height:17px;letter-spacing:0;white-space:nowrap;color:#111">איתי ושירה: 187,412 הודעות ובן אדם<br>טוקסי אחד</div><div class="a" style="right:8px;top:191.5px;font-size:10.300px;line-height:14px;color:#6f7f6f">הדוח של Ollie</div></div>
   <div class="a" style="left:10px;top:218px;font-size:10.300px;line-height:13px;color:#6f7f6f;white-space:nowrap">22:14 TICK2</div>
  </div>
  <div class="a" id="isn" style="left:15px;top:268px;width:143px;height:37px;border-radius:13px;background:#d9fdd3;box-shadow:0 1px 1px rgba(0,0,0,.12)"><div class="a" style="right:10.5px;top:6.5px;font-size:15.500px;line-height:20px;color:#111;white-space:nowrap;letter-spacing:0">את צדקת</div><div class="a" id="idl" style="left:10px;top:19.5px;font-size:10.300px;line-height:13px;color:#6f7f6f;white-space:nowrap"></div></div>
 </div>
 <div class="a" style="left:0;right:0;top:0;height:128px;background:linear-gradient(rgba(243,239,233,.97) 0,rgba(243,239,233,.9) 45%,rgba(243,239,233,0) 100%);backdrop-filter:blur(7px);-webkit-mask-image:linear-gradient(#000 60%,transparent)"></div>
 <div class="a" style="right:29.5px;top:13.5px;font-size:15.500px;font-weight:600;color:#111">22:14</div>
 <svg class="a" style="left:17px;top:17px" width="66" height="13" viewBox="0 0 66 13"><rect x="0.6" y="1.500" width="19" height="10.500" rx="3.300" fill="none" stroke="#111" stroke-width="1.100" opacity=".45"/><rect x="0" y="1" width="13" height="11.5" rx="3.300" fill="#111"/><g transform="translate(3 0)"><path d="M26 4.5a9 9 0 0 1 12 0M28.5 7.3a5.4 5.4 0 0 1 7 0M31 10a1.6 1.6 0 0 1 2 0" fill="none" stroke="#111" stroke-width="1.7" stroke-linecap="round"/></g><g transform="translate(47 0)"><rect x="0" y="8" width="3" height="4" rx="1" fill="#111"/><rect x="4.5" y="6" width="3" height="6" rx="1" fill="#111"/><rect x="9" y="3.5" width="3" height="8.5" rx="1" fill="#111"/><rect x="13.5" y="1" width="3" height="11" rx="1" fill="#111" opacity=".3"/></g></svg>
 <div class="ipill" style="left:303px;top:44px;width:42px;height:39.5px"><svg width="42" height="39.500"><path d="M26 12.500l6.500 7.200-6.500 7.200" fill="none" stroke="#111" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><text x="14" y="24.800" font-size="14" font-weight="500" fill="#111" text-anchor="middle" font-family="Inter">2</text></svg></div>
 <div class="a" style="left:258px;top:46px;width:36px;height:36px;border-radius:50%;background:url(couple.jpg) -78px -27px/150px auto no-repeat"></div>
 <div class="a" style="right:110px;top:47.5px;font-size:15.500px;line-height:18px;font-weight:600;color:#111;white-space:nowrap">שירה ❤️</div><div class="a" style="right:110px;top:66px;font-size:10.500px;line-height:12px;color:#8a8a8a">מחובר/ת</div>
 <div class="ipill" style="left:15px;top:44px;width:94px;height:39.500px"><svg viewBox="0 0 93 38" width="94" height="39.500"><g transform="translate(43 0)"><rect x="14" y="12.500" width="16" height="13" rx="3" fill="none" stroke="#111" stroke-width="1.700"/><path d="M30 17l6-3.500v11l-6-3.500z" fill="none" stroke="#111" stroke-width="1.700" stroke-linejoin="round"/></g><g transform="translate(-47 0)"><path d="M63 12c1 5 4 9 9 11l2.500-2.500c1-.6 2.200 0 3.200 1l-1 3.500c-7 0-14-7-15-14l3.500-1c1 1 1.500 2.300.9 3.300z" fill="none" stroke="#111" stroke-width="1.600"/></g></svg></div>
 <div class="ipill" style="left:309px;top:285.500px;width:36px;height:36px;border-radius:50%;background:#fff"><svg width="36" height="36"><path d="M18 10.500v15M10.500 18h15" stroke="#111" stroke-width="1.900" stroke-linecap="round"/></svg></div>
 <div class="ipill" id="ifd" style="right:59.500px;top:285.500px;width:196px;height:36px;border-radius:18px;background:#fff"><div class="a" id="itx" style="right:11.500px;top:8px;font-size:15.500px;line-height:20px;white-space:pre;color:#111;letter-spacing:0"></div><svg class="a" style="left:9px;top:9px" width="18" height="18" viewBox="0 0 18 18"><path d="M11 16.500H5.500a4 4 0 0 1-4-4v-7a4 4 0 0 1 4-4h7a4 4 0 0 1 4 4V11zM11 16.500V13a2 2 0 0 1 2-2h3.500" fill="none" stroke="#111" stroke-width="1.600" stroke-linejoin="round"/></svg></div>
 <div class="ipill" id="icm" style="left:60px;top:286px;width:35px;height:35px;border-radius:50%;background:#fff"><svg style="position:absolute;left:6.500px;top:8px" width="22" height="19" viewBox="0 0 24 20"><path d="M3 5h3.500l1.800-2.500h7.400L17.500 5H21a2 2 0 0 1 2 2v9.500a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2z" fill="none" stroke="#111" stroke-width="1.700" stroke-linejoin="round"/><circle cx="12" cy="11.500" r="3.800" fill="none" stroke="#111" stroke-width="1.700"/></svg></div>
 <div class="a" id="isd" style="left:15.500px;top:285.500px;width:36px;height:36px;border-radius:50%;background:#1faa59"><svg id="iar" class="a" style="left:0;top:0" viewBox="0 0 37 37" width="36" height="36"><path d="M10 17.500 27 10.500l-6.500 17-3-7.500z" fill="#fff"/><path d="M17.500 20 27 10.500" stroke="#1faa59" stroke-width="1.300"/></svg><svg id="imc" class="a" style="left:0;top:0" viewBox="0 0 37 37" width="36" height="36"><rect x="15.500" y="10" width="6" height="11" rx="3" fill="#fff"/><path d="M12.500 18a6 6 0 0 0 12 0M18.500 24v3.500" fill="none" stroke="#fff" stroke-width="1.700" stroke-linecap="round"/></svg></div>
 <div id="ikbw"><div class="a" id="isg" style="left:0;right:0;top:0;height:48px;display:flex;font-size:15px;color:#111"></div><div id="ikb" style="position:absolute;inset:0"></div><div id="ipp"></div><svg class="a" style="left:25.500px;top:261px" width="24" height="24" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9.500" fill="none" stroke="#50535a" stroke-width="1.600"/><circle cx="8.700" cy="10" r="1.200" fill="#50535a"/><circle cx="15.300" cy="10" r="1.200" fill="#50535a"/><path d="M7.800 14.300a5 5 0 0 0 8.400 0" fill="none" stroke="#50535a" stroke-width="1.600" stroke-linecap="round"/></svg><svg class="a" style="left:314px;top:259px" width="20" height="28" viewBox="0 0 14 20"><rect x="4" y="1" width="6" height="11" rx="3" fill="none" stroke="#50535a" stroke-width="1.300"/><path d="M1 9a6 6 0 0 0 12 0M7 15v4M4 19h6" fill="none" stroke="#50535a" stroke-width="1.300"/></svg></div>
</div>
'''.replace('TICK2',TICK2)
CUT('<div class="sc" id="sI">','<div class="sc" id="sE">',SI)
JS=r'''/* WhatsApp-scherm (Hebreeuws toetsenbord, rij voor rij van het origineel) */
const KR=[['קראטוןםפ',37.3,29.6,36.5,48.5],['שדגכעיחלךף',6,29.6,35.4,99.5],['זסבהנמצתץ',65.7,19.6,26.1,149.2]];const KP={};
{let h='';KR.forEach(([r,x0,w,p,y])=>[...r].forEach((c,i)=>{KP[c]=[x0+i*p+w/2,y];h+=`<div class="ky" style="left:${x0+i*p}px;top:${y}px;width:${w}px">${c}</div>`}));
 h+=`<div class="ky g" style="left:5.8px;top:149.2px;width:41px"><svg width="41" height="38"><path d="M20.500 10.500l-8 8.500h4.300v6.500h7.400V19h4.300z" fill="none" stroke="#111" stroke-width="1.600" stroke-linejoin="round"/></svg></div><div class="ky g" style="left:313.2px;top:149.2px;width:41px"><svg width="41" height="38"><path d="M16 11.500h12a2.500 2.500 0 0 1 2.500 2.500v10a2.500 2.500 0 0 1-2.500 2.500H16L9.500 19z" fill="none" stroke="#111" stroke-width="1.600" stroke-linejoin="round"/><path d="M18.500 16l6 6M24.500 16l-6 6" stroke="#111" stroke-width="1.600" stroke-linecap="round"/></svg></div><div class="ky g" style="left:5.8px;top:199.5px;width:85.2px;font-size:15px">123</div><div class="ky" style="left:96.9px;top:199.5px;width:166.2px;font-size:15.5px">רווח</div><div class="ky g" style="left:269px;top:199.5px;width:85.2px;font-size:15.5px">חזרה</div>`;$('ikb').innerHTML=h}
const TY=[[616,'א'],[619,'את'],[621,'את '],[628,'את צ'],[632,'את צד'],[636,'את צדק'],[639,'את צדקת']];
const q=w=>'”'+w+'“';
const SUG={'':['היי','מה','אני'],'א':['אני','את',q('א')],'את':['אתה','את',q('את')],'את ':['את','בסדר','לא'],'את צ':['צודק','צדקת',q('צ')],'את צד':['','צדקת',q('צד')],'את צדק':['','צדקת',q('צדק')],'את צדקת':['','צדקת',q('צדקת')]};
const sug=s=>SUG[s]||SUG[''];
let SG=null;const SENT=657;
function im(f){let s='',pa=0;for(let i=0;i<TY.length;i++)if(f>=TY[i][0]){s=TY[i][1];pa=TY[i][0]}const sent=f>=SENT;if(sent)s='';
 const car=f>=609&&!(f>=674&&f<689)&&!(f>=705&&f<720);$('itx').innerHTML=s+(car?'<span style="display:inline-block;width:1.5px;height:19px;background:#1faa59;vertical-align:-4px;margin-right:1px"></span>':'');
 $('ifd').style.width=(s?240:196)+'px';$('icm').style.display=s?'none':'block';$('iar').style.display=s?'block':'none';$('imc').style.display=s?'none':'block';$('isd').style.opacity=f>=SENT-3&&f<SENT+1?.72:1;
 const G=sug(s),g=G.join('|');if(g!==SG){$('isg').innerHTML=G.map((w,i)=>`<div style="flex:1;text-align:center;line-height:48px;position:relative">${w}${i&&w&&G[i-1]?'<i style="position:absolute;right:0;top:14px;height:21px;border-left:1px solid #c2c5cc"></i>':''}</div>`).join('');SG=g}
 const c=s.slice(-1);let ph='';if(s&&c!=' '&&f<pa+4&&KP[c])ph=`<div class="pop" style="left:${KP[c][0]-23}px;top:${KP[c][1]+4-50}px">${c}</div>`;$('ipp').innerHTML=ph;
 $('ith').style.transform=`translateY(${kf(f,SCR)}px)`;
 $('isn').style.display=f>=SENT+1?'block':'none';$('idl').innerHTML='22:14 '+(f>=DBL?`TICK2`:f>=SGL?`<svg width="11" height="10" viewBox="0 0 11 10" style="vertical-align:-1px"><path d="M1 5.500l3 3L9.500 1.200" fill="none" stroke="#7d8b7d" stroke-width="1.300" stroke-linecap="round" stroke-linejoin="round"/></svg>`:'<svg width="10" height="10" viewBox="0 0 10 10" style="vertical-align:-1px"><circle cx="5" cy="5" r="4" fill="none" stroke="#7d8b7d" stroke-width="1.100"/><path d="M5 2.800V5l1.500 1" fill="none" stroke="#7d8b7d" stroke-width="1.100" stroke-linecap="round"/></svg>')}
const SGL=663,DBL=684,SCR=[[656,0],[657,-2],[658,-8],[660,-22],[663,-34],[665,-38],[668,-40]];
'''.replace('TICK2',TICK2)
CUT("/* WhatsApp-scherm */","{let r=11;",JS)
import sys
s=s.replace('HOOKFS',sys.argv[1] if len(sys.argv)>1 else '20.6')
open(T+'/src/ad.html','w',encoding='utf8').write(s)
print('ok')

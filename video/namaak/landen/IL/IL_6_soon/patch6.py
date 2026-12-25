# patch6.py: maakt IL_6_soon/src/ad.html uit de Italiaanse versie van video 6 (zelfde opbouw), gespiegeld voor Hebreeuws (rtl)
# Alle Hebreeuwse tekst is letterlijk overgenomen van Brandons origineel IL_6_soon_1003203509103843.mp4.
import re,os
D=os.path.dirname(os.path.abspath(__file__))
s=open(D+'/../../IT/IT_6_soon/src/ad.html',encoding='utf8').read()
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
R("#hook{position:absolute;left:0;right:0;top:99.8px;text-align:center;color:#fff;font-family:Inter;font-weight:700;font-size:20.15px;letter-spacing:-.55px;line-height:26.3px",
  "#hook{position:absolute;left:0;right:0;top:73.5px;text-align:center;color:#fff;font-family:Inter,Heebo;font-weight:700;font-size:20.35px;letter-spacing:-.2px;line-height:26.3px")
R("#end{position:absolute;inset:0;background:#000;color:#fff;text-align:center;font-family:Inter;","#end{position:absolute;inset:0;background:#000;color:#fff;text-align:center;font-family:Inter,Heebo;")
# rtl-spiegeling
R(".hd span{position:absolute;left:31px",".hd span{position:absolute;right:31px")
R(".hd em{position:absolute;right:0;top:6px;font-size:11px",".hd em{position:absolute;left:0;top:5px;font-size:12.4px")
R(".h{position:absolute;left:24px;font-family:Gara;font-weight:500;white-space:nowrap;-webkit-text-stroke:.6px #1d1a17;letter-spacing:-.4px;font-size:35px;line-height:33px}",
  ".h{position:absolute;right:24px;font-family:Gara,Frank;font-weight:900;white-space:nowrap;letter-spacing:-.2px;font-size:36.3px;line-height:33px}")
R(".p{position:absolute;left:24px;font-size:14.9px;line-height:23.4px;letter-spacing:-.05px",".p{position:absolute;right:24px;font-size:15px;line-height:23.6px;letter-spacing:0")
R(".chip{position:absolute;left:24px;height:27px;border-radius:5px;background:#e9e4da;font-size:13.6px;line-height:27px;padding:0 9px",
  ".chip{position:absolute;right:24px;height:32px;border-radius:10px 10px 3px 10px;background:#e9e4da;font-size:14.6px;line-height:32px;padding:0 12px")
R(".yc{position:absolute;height:25px;font-size:18.1px;font-weight:800;line-height:25px;padding:0 5px",".yc{position:absolute;height:36px;font-size:19px;font-weight:800;line-height:36px;padding:0 7px;border-radius:5px")
R(".m.r{right:34px;border-radius:11px}.m.l{left:35px}",".m.r{left:33px;border-radius:11px}.m.l{right:33px}")
R(".m{position:absolute;border-radius:9px;background:#221e1a;color:#e9e5de;font-size:12.8px",".m{position:absolute;border-radius:9px;background:#221e1a;color:#e9e5de;font-size:13.05px")
R("#bar i{position:absolute;left:0;","#bar i{position:absolute;right:0;")
# teksten
R("io che mi gioco la privacy,<br>la dignità e la fiducia del tipo<br>che frequento per farmi tradurre<br>8 mesi di segnali contrastanti","אני מחליפה את הפרטיות שלי,<br>את הכבוד העצמי שלי ואת<br>האמון של הסיטואיישנשיפ שלי<br>בתרגום של 8 חודשים<br>של סימנים סותרים")
R("Molla qui la chat","גררו את הצ'אט לכאן")
R("o clicca per sceglierla","או לחצו כדי להעלות")
R("Segnale forte","אות חזק")
R("Continua →","המשך ←")
R("Chat WhatsApp con Edo 😑.txt","צ'אט WhatsApp עם עידו.txt")
R("Il tuo report è pronto","הדוח שלכם מוכן")
R("Leggi il report →","לקריאת הדוח ←")
R("Ogni chat nasconde<br>una storia.","בכל צ'אט<br>מסתתר סיפור.")
R("Indaga sulla tua.","תחקרו את שלכם.")
R("'Invio in corso…':'Controllo dei messaggi…'","'מעלים...':'בודקים את ההודעות...'")
R("toLocaleString('de-DE')","toLocaleString('en-US')")
R("<small>Edo</small>","<small>עידו</small>")
R("Pagina ${n} di 6","עמוד ${n} מתוך 6")
R("${ol(0,0,24)}","${ol(288,0,24)}")
i=s.index("const L=[");j=s.index("const MS=[]")
s=s[:i]+"""const L=[['E','מתגעגע אלייך'],['','עידו השעה 2:14 בלילה'],['E','אני יודע'],['','אז עושים ליסבון?'],['E','חייבים ליסבון 😍'],['','מתי'],['E','בקרוב!!'],['','נראה לי שאני צריכה קצת מרחב'],['E','רגע אפשר לראות אותך הערב'],['','אוקיי'],['E','בעצם שבוע מטורף, שבוע הבא?'],['','בטח'],['E','את אחרת את יודעת'],['','אחרת איך'],['E','חחח']];
const HI=['חייבים ליסבון 😍','בעצם שבוע מטורף, שבוע הבא?','מתגעגע אלייך','בקרוב!!','רגע אפשר לראות אותך הערב','חחח','את אחרת את יודעת'];
"""+s[j:]
i=s.index("const ST=[");j=s.index("const SC=[")
s=s[:i]+"""const ST=[[313,'עובר על 41,206 הודעות...'],[341,'מכיר את עידו...'],[345,'מסמן את ההודעות של 2 בלילה...'],[349,'מפענח "חייבים"...'],[353,'סופר את ה"אולי"...'],[357,'מכיר את מאיה...'],[361,'קורא בין השורות...'],[365,'מחפש את ליסבון...'],[368,'עדיין מחפש את ליסבון...'],[372,'מזהה דפוס...'],[376,'עוקב אחרי הטוויסטים...'],[380,'שם לב מי השאיר את מי על וי...'],[384,"שופט את האימוג'ים..."],[388,'מתרגם "חחח"...'],[392,'מתרגם "בקרוב"...'],[396,'בודק שוב את ההוכחות...'],[400,'סורי, מאיה...']];
"""+s[j:]
# golfpaden (zelfde als de Italiaanse versie; het svg wordt gespiegeld zodat de golf van rechts naar links loopt)
w1=re.search(r'<path id="w1" d="([^"]*)"',s).group(1);w2=re.search(r'<path id="w2" d="([^"]*)"',s).group(1)
PLANE='<svg style="position:absolute;left:16px;top:12px" width="14" height="14" viewBox="0 0 24 24"><path fill="#fff" d="M21 16v-2l-8-5V3.500a1.500 1.500 0 0 0-3 0V9l-8 5v2l8-2.500V19l-2 1.500V22l3.500-1 3.500 1v-1.500L13 19v-5.500z" transform="rotate(90 12 12)"/></svg>'
i=s.index("const PG=[");j=s.index("let CUR=-1;")
PG=r'''const PG=[
[419,HD(1)+`<div class="h" style="top:92px">עידו, בתרגום</div><div class="lab" style="right:27px;top:142px;font-size:12.5px;font-weight:500">2:14</div>
<div class="a" id="b1" style="right:24px;top:160px;width:271px;height:76px;border-radius:17px 17px 5px 17px;background:#e9e4da;font-size:40px;line-height:46px;padding:13px 21px;letter-spacing:-.3px;color:#2a2621;transform-origin:100% 0;white-space:nowrap">מתגעגע אלייך</div>
<div class="a y" id="co" style="right:24px;top:241px;width:212px;height:76px;transform-origin:70% 50%"><div class="h" style="right:12px;top:14px;font-size:56px;line-height:50px">"אני ער."</div></div>
<div id="c1"><div class="chip" id="k1" style="top:337px">סורי רק עכשיו ראיתי</div><div class="yc y" id="q1" style="right:200px;top:337px">"ראיתי."</div></div>
<div id="c2"><div class="chip" id="k2" style="top:386px">חייבים להיפגש</div><div class="yc y" id="q2" style="right:200px;top:386px">"לא חייבים."</div></div>
<div class="p" style="top:443px">מאיה, קראתי את כל 41,206 ההודעות כדי שלא<br>תקראי אותן שוב הלילה. יש לך מילה אהובה, והיא<br>"אולי". גם לו יש אחת, והיא "בקרוב".</div>`],
[466,HD(3)+`<div class="h" style="top:92px">63 פעמים הוא כתב<br>"חייבים ליסבון".</div>
<div class="a" id="b2" style="left:18px;top:210px;width:322px;height:216px;border-radius:13px;background:#fff;box-shadow:0 6px 18px rgba(0,0,0,.2);overflow:hidden;transform-origin:50% 50%">
<div class="a" style="left:0;right:0;top:0;height:37px;background:#2f6fdc;color:#fff;font-size:13px;font-weight:700;line-height:37px;padding-right:20px;letter-spacing:.1px">כרטיס עלייה למטוס'''+PLANE+r'''</div>
<div class="a" style="right:18px;top:50px;font-size:58px;line-height:60px;font-weight:900;letter-spacing:-1px;color:#111;white-space:nowrap">את</div><div class="a" style="left:146px;top:52px;font-size:40px;line-height:60px;font-weight:700;color:#2f6fdc;direction:ltr">←</div><div class="a" style="left:20px;top:50px;font-size:54px;line-height:60px;font-weight:900;letter-spacing:-1px;color:#111;direction:ltr">LIS</div>
<div class="a" style="left:18px;right:18px;top:160px;border-top:1.5px dashed #d5cfc4"></div>
<div class="a" style="right:22px;top:174px;font-size:9.5px;color:#8c8377">נוסעים</div><div class="a" style="right:121px;top:174px;font-size:9.5px;color:#8c8377">תאריך</div><div class="a" style="right:210px;top:174px;font-size:9.5px;color:#8c8377">מושב</div>
<div class="a" style="right:22px;top:188px;font-size:16px;font-weight:700;white-space:nowrap">מאיה + עידו</div><div class="a" style="right:121px;top:188px;font-size:16px;font-weight:700">בקרוב!!</div><div class="a" style="right:210px;top:188px;font-size:16px;font-weight:700;white-space:nowrap">נראה</div>
<div class="a" id="sm" style="left:150px;top:103px;width:140px;height:52px;border:3.5px solid #e2162f;border-radius:7px;color:#e2162f;font-size:29px;font-weight:800;line-height:44px;text-align:center;letter-spacing:.2px;background:rgba(255,255,255,.6);box-shadow:inset 0 0 0 2px #fff,inset 0 0 0 3.5px #e2162f;white-space:nowrap">לא הוזמן</div></div>
<div class="p" style="top:456px">במרץ בדקת טיסות. באפריל שלחת לו שלושה<br>מלונות. במאי הוא שלח לך שיר על פורטוגל,<br>וספרת את זה כהתקדמות.</div>`],
[513,HD(4)+`<div class="h" style="top:92px">את מתרחקת.<br>הוא מופיע.</div><div class="h" id="g2" style="top:163px;color:#b98a00">את חוזרת. הוא נעלם.</div>
<div class="a" style="left:24px;right:24px;top:259px;height:132px;border-top:1px solid #ece5d9;border-bottom:1px solid #ece5d9"><div class="a" style="left:0;right:0;top:43px;height:44px;border-top:1px solid #ece5d9;border-bottom:1px solid #ece5d9"></div></div><svg class="a" style="left:0;top:250px;transform:scaleX(-1)" width="360" height="150"><path id="w1" d="'''+w1+r'''" stroke="#111" stroke-width="5" fill="none" stroke-linecap="round"/><path id="w2" d="'''+w2+r'''" stroke="#f5d90a" stroke-width="5" fill="none" stroke-linecap="round"/></svg>
<div id="av"><div class="a" id="a1" style="left:303px;top:243px;width:44px;height:44px;border-radius:50%;border:2.5px solid #111;background:url(her.jpg) center/cover"></div><div class="a" id="a2" style="left:303px;top:362px;width:44px;height:44px;border-radius:50%;border:2.5px solid #f5d90a;background:url(him.jpg) center/cover"></div></div>
<div class="p" style="top:443px">ארבע פעמים בשמונה חודשים, תמיד בסדר הזה.<br>את חושבת שזה תזמון. זה לא תזמון, זו שיטה, והוא<br>לא זה שנפגע ממנה.</div>`],
[560,HD(6)+`<div class="a" style="left:21px;top:91px;width:318px;height:272px;background:#fff;box-shadow:0 3px 12px rgba(0,0,0,.28);transform:rotate(1.500deg);overflow:hidden"><div class="a" style="left:7px;top:7px;right:7px;bottom:7px;overflow:hidden"><img src="couple.jpg" style="position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover"></div>
<svg class="a" style="left:0;top:0" width="318" height="272"><ellipse id="tc" cx="289" cy="171" rx="27" ry="37" stroke="#e2162f" stroke-width="4.200" fill="none" transform="rotate(-8 289 171)"/></svg></div>
<div class="a y" id="y1" style="right:24px;top:381px;height:32px"></div><div class="a y" id="y2" style="right:24px;top:415px;height:32px"></div>
<div class="h" style="top:381px;right:27px;font-size:34.3px;line-height:34px">הוא אוהב אותך<br>בדיוק במרחק הזה.</div>
<div class="p" style="top:479px;color:#9b9388">מספיק קרוב כדי להישען עלייך, מספיק רחוק כדי<br>להמשיך לגלול. הוא לא מבולבל לגבייך, מאיה. נוח<br>לו.</div>`]];
'''
s=s[:i]+PG+s[j:]
# golf gespiegeld: profielfoto's rijden van rechts naar links mee
R("$(a).style.left=(x-22)+'px'","$(a).style.left=(360-x-22)+'px'")
R("$('y1').style.width=218*cl((f-576)/7,0,1)+'px';$('y2').style.width=256*cl((f-585)/6,0,1)+'px'","const YK=[[0,0],[1,.15],[2,.5],[3,.73],[4,.88],[5,.96],[6,1]];$('y1').style.width=Y1W*kf(f-Y1F,YK)+'px';$('y2').style.width=Y2W*kf(f-Y2F,YK)+'px'")
R("let CUR=-1;","const Y1W=202,Y2W=241,Y1F=575,Y2F=588;let CUR=-1;")
# --- maten zoals bij IL_5 uit de vergelijking met het origineel ---
R("#up h3{position:absolute;left:0;right:0;top:17px;text-align:center;font-size:19.6px;font-weight:700","#up h3{position:absolute;left:0;right:0;top:13px;text-align:center;font-size:23.5px;font-weight:700")
R('id="um" style="top:67px;font-size:15.5px','id="um" style="top:65px;font-size:17px')
R("(big?55:43)+'px'","(big?66:52)+'px'");R("(big?38:48)+'px'","(big?30:42)+'px'")
R("${big?38:31}\" height=\"${big?38:31}\"","${big?44:36}\" height=\"${big?44:36}\"")
R("font-size:25px;font-weight:700;letter-spacing:-.5px\">הדוח","font-size:28.4px;font-weight:700;letter-spacing:-.3px\">הדוח")
R("left:86px;top:164px;width:188px;height:42px;border-radius:21px;background:#ffe033;font-size:15px","left:100px;top:164px;width:160px;height:42px;border-radius:21px;background:#ffe033;font-size:15.5px")
R("#st{left:0;right:0;top:214px;text-align:center;color:#fff;font-size:15.3px","#st{left:0;right:0;top:213px;text-align:center;color:#fff;font-size:16.2px")
R('top:202px;font-size:33.1px;line-height:39.5px','top:201px;font-size:37.2px;line-height:39.6px')
R('top:297px;font-size:32.6px','top:295px;font-size:36.4px')
R("width:166px;margin-left:22px;background:#2f6fdc","width:144px;margin-left:-8px;background:#2f6fdc")
# lader: afstanden en tempo
R("Y+=(n?46:35)+X}","Y+=(n?LA:LB)+X}");R("const PER=L.reduce((a,[n,t,w])=>a+(n?46:35)+(w?18.5:0),0);","const PER=L.reduce((a,[n,t,w])=>a+(n?LA:LB)+(w?18.5:0),0);")
R("const MS=[];let Y=0;","const LA=46.5,LB=35.5;const MS=[];let Y=0;")
R("const o=PER-6+(f<=340?(f-313)*3.6+.8:88.7+(f-340)*16.71)","const o=PER-8+(f<=340?5+(f-313)*3.76:98+(f-340)*16.8)")
# scanlijn: per frame gemeten op het Hebreeuwse origineel (tools/scan.py); 0 = buiten beeld
SCY="[393,382,369,354,338,321,304,288,272,259,247,238,232,230,232,238,247,259,273,288,305,321,338,354,369,382,393,401,0,231,244,269,300,334,365,390,0,404,389,363,331,297,266,243,231,234,252,279,312,345,375,397,0,400,381,352,319,286,257,237,230,239,260,290,323,356,384,402,0,395,372,341,308,275,249,233,231,245,270,301,335,366,391,0,404,388,362,330,296,265,242,231]"
i=s.index("const SC=[");j=s.index("function ld(f)")
s=s[:i]+"const SCY="+SCY+";\n"+s[j:]
R("const sy=kf(f,SC)-216;$('scan').style.top=sy+'px';","const sy=(SCY[f-312]||403)-216;$('scan').style.top=sy+'px';")
# timing van de animaties, geteld op het Hebreeuwse origineel
R("$('c2').style.opacity=kf(f,[[449,.35],[454,1]])","$('k1').style.opacity=kf(f,[[445,.4],[446,1]]);$('q1').style.opacity=kf(f,[[445,.15],[446,.3],[447,.6],[448,1]]);$('k2').style.opacity=kf(f,[[449,.2],[450,1]]);$('q2').style.opacity=kf(f,[[450,0],[451,.4],[452,1]])")
R("n.style.display=f>=479?'block':'none';n.style.transform=`rotate(-7deg) scale(${kf(f,[[479,1.5],[482,.96],[485,1]])})`","n.style.display=f>=482?'block':'none';n.style.transform=`rotate(-8deg) scale(${kf(f,[[482,1.5],[483,1.12],[484,.97],[486,1]])})`")
R("$('g2').style.display=f>=527?'block':'none';$('g2').style.opacity=kf(f,[[527,.3],[534,1]])","$('g2').style.display=f>=529?'block':'none';$('g2').style.opacity=kf(f,[[528,0],[532,1]])")
# upload: pad van het bestand, tekstwissels en teller per frame gemeten op het Hebreeuwse origineel
R("const fx=kf(f,[[133,372],[137,300],[141,255],[146,222],[152,196],[160,180],[166,182],[172,190]]),fy=kf(f,[[133,395],[137,380],[141,366],[146,357],[152,342],[160,330],[166,340],[172,362]])-216;",
  "const fx=kf(f,[[134,368],[136,334],[137,319],[138,303],[140,282],[141,268],[143,250],[146,225],[149,208],[152,196],[154,190],[157,188],[168,188],[172,192]]),fy=kf(f,[[134,445],[135,440],[136,434],[137,426],[138,419],[140,404],[141,397],[143,386],[146,373],[149,364],[152,358],[154,354],[157,352],[168,352],[172,362]])-216;")
R("const fs=kf(f,[[133,1],[160,1],[166,.6],[172,.18]]),fo=kf(f,[[166,1],[173,.25],[175,0]]);const dr=f<175;","const fs=kf(f,[[133,1],[167,1],[170,.6],[172,.25]]),fo=kf(f,[[169,1],[172,.4],[174,0]]);const dr=f<174;")
R("F.style.display=dr&&f>=133?'block':'none'","F.style.display=dr&&f>=134?'block':'none'")
R("const over=f>=152;","const over=f>=155;")
R("$('bx1').style.display=f<152?'block':'none';$('bx1').style.opacity=1;if(f>=152&&f<164){$('bx1').style.display='block';$('bx1').style.opacity=kf(f,[[152,1],[164,0]])}","$('bx1').style.display=f<166?'block':'none';$('bx1').style.opacity=kf(f,[[155,1],[166,0]])")
R("$('bx2').style.display=f>=176&&f<197?'block':'none';$('um').textContent=f<183?","$('bx2').style.display=f>=174&&f<200?'block':'none';$('um').textContent=f<185?")
R("$('bx3').style.display=f>=197?'block':'none';","$('bx3').style.display=f>=200?'block':'none';")
R("[[197,0],[200,468],[210,17800],[220,30060],[230,37600],[240,40890],[245,41206]]","[[200,468],[201,2436],[202,4351],[203,6214],[210,17795],[220,30061],[230,37600],[236,40043],[238,40540],[240,40892],[241,41015],[242,41106],[243,41166],[244,41198],[245,41206]]")
R('${big?44:36}" height="${big?44:36}"','40" height="40"')
R("$('num').style.fontSize=(big?66:52)+'px';$('num').style.top=(big?30:42)+'px';$('sig').style.display=big?'block':'none';","$('num').style.fontSize='60px';$('num').style.top='37px';$('num').style.transform=`scale(${kf(f,[[241,1],[243,1.18],[246,1.1],[250,1]])})`;$('sig').style.display=f>=243?'block':'none';$('sig').style.opacity=kf(f,[[242,0],[246,1]]);")
R("$('cur').style.display=f>=133?'block':'none'","$('cur').style.display=f>=134?'block':'none'")
R("bx.style.transform=`scale(${kf(f,[[243,1],[245,1.03],[249,1]])})`","bx.style.transform=`scale(${kf(f,[[241,1],[243,1.03],[246,1.02],[250,1]])})`")
# geel oplichten in de lader: Brandon licht een bericht al op als de scanlijn er vlak onder of boven staat
R("Math.abs(sy-c)<h/2+7","Math.abs(sy-c)<h/2+18")
# eindscherm: tweede regel op 654, icoontjes en url op 685 (origineel)
R("$('e2').style.opacity=kf(f,[[653,0],[657,1]]);$('e3').style.opacity=kf(f,[[684,0],[688,1]])","$('e2').style.opacity=kf(f,[[652,0],[654,1]]);$('e3').style.opacity=kf(f,[[683,0],[685,1]])")
open(D+'/src/ad.html','w',encoding='utf8').write(s)

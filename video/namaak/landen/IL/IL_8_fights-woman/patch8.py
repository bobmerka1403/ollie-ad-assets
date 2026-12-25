# patch8.py [7] : maakt IL_8_fights-woman/src/ad.html (of met argument 7: IL_7_fights-man/src/ad.html)
# uit de Italiaanse versie van video 8 (zelfde opbouw), gespiegeld voor Hebreeuws (rtl).
# Video 7 is hetzelfde rapport gezien vanuit de man; alles wat verschilt staat hieronder in V7-takken en in WAV.
import os,sys,json
V7=len(sys.argv)>1 and sys.argv[1]=='7'
D=os.path.dirname(os.path.abspath(__file__))
s=open(D+'/../../IT/IT_8_fights-woman/src/ad.html',encoding='utf8').read()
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
R("color:#fff;font-family:Inter;font-weight:700;font-size:20.15px;letter-spacing:-.55px;line-height:26.3px","color:#fff;font-family:Inter,Heebo;font-weight:700;font-size:20.8px;letter-spacing:-.2px;line-height:26.3px")
R("#hook{position:absolute;left:0;right:0;top:99.8px","#hook{position:absolute;left:0;right:0;top:73.5px")
R("#end{position:absolute;inset:0;background:#000;color:#fff;text-align:center;font-family:Inter;","#end{position:absolute;inset:0;background:#000;color:#fff;text-align:center;font-family:Inter,Heebo;")
# ---------- rtl-spiegeling (zoals IL_5) ----------
R(".hd span{position:absolute;left:31px",".hd span{position:absolute;right:31px")
R(".hd em{position:absolute;right:0;top:6px;font-size:11px",".hd em{position:absolute;left:0;top:5px;font-size:12.4px")
R(".h{position:absolute;left:24px;font-family:Gara;font-weight:500;white-space:nowrap;-webkit-text-stroke:.6px #1d1a17;letter-spacing:-.4px;font-size:35px;line-height:33px}",
  ".h{position:absolute;right:24px;font-family:Gara,Frank;font-weight:900;white-space:nowrap;letter-spacing:-.2px;font-size:35px;line-height:33px}")
R(".p{position:absolute;left:24px;font-size:14.9px;line-height:23.4px;letter-spacing:-.05px",".p{position:absolute;right:24px;font-size:15.3px;line-height:23.6px;letter-spacing:0")
R(".lab{position:absolute;font-size:14px;font-weight:600;",".lab{position:absolute;font-size:14.6px;font-weight:500;")
R(".chip{position:absolute;left:24px;height:27px",".chip{position:absolute;right:24px;height:29.5px")
R("font-size:13.6px;line-height:27px;padding:0 9px","font-size:15.3px;line-height:29.5px;padding:0 9px")
R(".yc{position:absolute;height:25px;font-size:17.5px;font-weight:800;line-height:25px",".yc{position:absolute;height:28px;font-size:19.7px;font-weight:800;line-height:28px")
R(".m.r{right:37px;border-radius:11px}.m.l{left:30px}",".m.r{left:33px;border-radius:11px}.m.l{right:33px}")
R(".m small{display:block;font-size:8.6px;line-height:11px;font-weight:700;color:#5fc7c9}",".m small{display:block;font-size:8.6px;line-height:11px;font-weight:700;color:%s}"%('#ee6fae' if V7 else '#6ea4ee'))
R("#bar i{position:absolute;left:0;","#bar i{position:absolute;right:0;")
R("${ol(0,0,24)}","${ol(288,0,24)}")
# ---------- teksten (letterlijk van het Hebreeuwse origineel) ----------
R("io che mi gioco la privacy,<br>la dignità e la fiducia del<br>mio ragazzo per un report<br>di 6 pagine su di noi",
  ("אני מחליף את הפרטיות שלי,<br>את הכבוד העצמי שלי ואת<br>האמון של החברה שלי<br>בניתוח של 6 עמודים<br>על הזוגיות שלנו" if V7 else
   "אני מחליפה את הפרטיות שלי,<br>את הכבוד העצמי שלי ואת<br>האמון של החבר שלי<br>בניתוח של 6 עמודים<br>על הזוגיות שלנו"))
R("Molla qui la chat","גררו את הצ'אט לכאן")
R("o clicca per sceglierla","או לחצו כדי להעלות")
R("Segnale forte","אות חזק")
R("Continua →","המשך ←")
R("Chat WhatsApp con Tommi.txt","צ'אט WhatsApp עם %s.txt"%('שני' if V7 else 'גיא'))
R("Il tuo report è pronto","הדוח שלכם מוכן")
R("Leggi il report →","לקריאת הדוח ←")
R("Ogni chat nasconde<br>una storia.","בכל צ'אט<br>מסתתר סיפור.")
R("Indaga sulla tua.","תחקרו את שלכם.")
R("'Invio in corso…':'Controllo dei messaggi…'","'מעלים...':'בודקים את ההודעות...'")
R("toLocaleString('de-DE')","toLocaleString('en-US')",0)
R("<small>Tommi</small>","<small>%s</small>"%('שני' if V7 else 'גיא'))
R("Pagina ${n} di 6","עמוד ${n} מתוך 6")
# lader: zelfde gesprek in beide video's; bij 8 staat גיא (de ander, met naam) rechts, bij 7 שני
CH=['אמרת 5 דקות','עברו 4','אני מרגישהההה שעברו 5','אוקיי','סבבה.','זאת נקודה?','אתה יודע מה זה','שטפתי כלים','שטפת צלחת. אחת.','חושב עלייך בשמלה ההיא 🔥','...','הוצאת עוף מהמקפיא?']
L=[[('' if (i%2==0)!=V7 else 'B'),t] for i,t in enumerate(CH)]
CUT("const L=[","const MS=[]","const L="+json.dumps(L,ensure_ascii=False)+";\nconst HI=__HI__;\n")
CUT("const ST=[","const SC=[","""const ST=[[313,'עובר על 118,340 הודעות...'],[341,'מכיר את שני...'],[345,'מכיר את גיא...'],[349,'פותח תיק 1 מתוך 1,581...'],[353,'תיק 2, הכלים...'],[357,'תיק 3, שוב הכלים...'],[361,'חוקר את המדיח...'],[365,'קורא את הסקסטינג...'],[368,'למה יש פה עוף?...'],[372,'קורא על העוף...'],[376,'מחפש מנצח...'],[380,'אף אחד לא ניצח...'],[384,'מזמן את העדה הראשונה...'],[388,'בודק "סבבה"...'],[392,'בודק "סבבה."...'],[396,'מגיע להכרעת דין...'],[400,'נא לקום...']];
""")
# scanlijn: per frame gemeten op het Hebreeuwse origineel (tools/scan.py; gelijk aan IL_5 en gelijk voor 7 en 8); 0 = buiten beeld
SCY="[393,382,369,354,338,321,304,288,272,259,247,238,232,230,232,238,247,259,273,288,305,321,338,354,369,382,393,401,0,231,244,269,300,334,365,390,0,404,389,363,331,297,266,243,231,234,252,279,312,345,375,397,0,400,381,352,319,286,257,237,230,239,260,290,323,356,384,402,0,395,372,341,308,275,249,233,231,245,270,301,335,366,391,0,404,388,362,330,296,265,242,231]"
CUT("const SC=[","function ld(f)","const SCY="+SCY+";\n")
R("const sy=kf(f,SC)-216;$('scan').style.top=sy+'px';","const sy=(SCY[f-312]||403)-216;$('scan').style.top=sy+'px';")
# ---------- rapportpagina's ----------
P4_8=r'''<div class="lab" style="right:24px;top:93px;font-size:14.9px">גיא, שבת, 23:02</div>
<div class="a" id="g1" style="right:24px;top:122px;height:39.5px;border-radius:12px 12px 4px 12px;background:#e9e4da;font-size:18.9px;line-height:39.5px;padding:0 13px;color:#2a2621;white-space:nowrap;transform-origin:100% 50%">חושב עלייך בשמלה ההיא 🔥</div>
<div class="a" id="g2" style="right:24px;top:170.5px;height:39px;border-radius:12px 12px 4px 12px;background:#e9e4da;font-size:19.2px;line-height:39px;padding:0 13px;color:#2a2621;white-space:nowrap;transform-origin:100% 50%">הוצאת עוף מהמקפיא?</div>
<div id="bl"><div class="lab" style="left:24px;top:218px;font-size:14.9px">שני</div>
<div class="a" id="b1" style="left:24px;top:248px;width:300px;height:120px;border-radius:14px 14px 14px 4px;background:#d9fdd3;font-size:26.2px;line-height:33px;padding:11px 17px;letter-spacing:-.2px;color:#111;transform-origin:0 0;white-space:nowrap">אתה לא. יכול. לשלוח<br>לי 🔥 ואז לשאול אם<br>הוצאתי עוף מהמקפיא</div></div>'''
P4_7=r'''<div class="lab" style="left:24px;top:93px;font-size:14.9px">גיא, שבת, 23:02</div>
<div class="a" id="g1" style="left:24px;top:122px;height:39.5px;border-radius:12px 12px 12px 4px;background:#d9fdd3;font-size:18.9px;line-height:39.5px;padding:0 13px;color:#111;white-space:nowrap;transform-origin:0 50%">חושב עלייך בשמלה ההיא 🔥</div>
<div class="a" id="g2" style="left:24px;top:170.5px;height:39px;border-radius:12px 12px 12px 4px;background:#d9fdd3;font-size:19.2px;line-height:39px;padding:0 13px;color:#111;white-space:nowrap;transform-origin:0 50%">הוצאת עוף מהמקפיא?</div>
<div id="bl"><div class="lab" style="right:24px;top:218px;font-size:14.9px">שני</div>
<div class="a" id="b1" style="right:24px;top:248px;width:300px;height:120px;border-radius:14px 14px 4px 14px;background:#e9e4da;font-size:26.2px;line-height:33px;padding:11px 17px;letter-spacing:-.2px;color:#2a2621;transform-origin:100% 0;white-space:nowrap">אתה לא. יכול. לשלוח<br>לי 🔥 ואז לשאול אם<br>הוצאתי עוף מהמקפיא</div></div>'''
CUT('const PG=[','let CUR=-1;',r'''const PG=[
[419,HD(1)+`<div class="h" style="top:92px"><span style="font-size:29px">⚖️</span> גיא נגד שני</div><div class="lab" style="right:24px;top:138px">מריבות בתיק</div>
<div class="a" id="n61" style="right:26px;top:158px;font-size:73px;line-height:72px;font-weight:900;letter-spacing:-3px;color:#111;direction:ltr">0</div><div class="a" id="bb" style="right:24px;top:229px;height:19px;border-radius:4px;background:#111"></div>
<div id="yn"><div class="lab" style="right:24px;top:263px">מריבות שמישהו ניצח</div><div class="a" style="right:26px;top:283px;font-size:73px;line-height:72px;font-weight:900;letter-spacing:-3px;color:#111">0</div><div class="a" style="right:24px;top:354px;width:5px;height:20px;border-radius:2px;background:#f5d90a"></div></div>
<div class="p" style="top:398.5px">זו הזוגיות עם הכי הרבה תיקים שקראתי בחיים.<br>ריב אחד על מזלג נמשך תשעה ימים ונגמר בתיקו.</div>`],
[466,HD(2)+`<div class="h" style="top:92px">שני, על שני</div>
<div class="a" id="b1" style="right:24px;top:136px;width:282px;height:65px;border-radius:16px 16px 4px 16px;background:#e9e4da;font-size:31px;line-height:65px;padding:0 21px;letter-spacing:-.2px;color:#2a2621;transform-origin:100% 0;white-space:nowrap">אני הכי זורמת שיש</div>
<div class="a y" id="co" style="right:24px;top:211px;width:228px;height:58px;transform-origin:70% 50%"><div class="h" style="right:9px;top:12px;font-size:48px;line-height:38px">214 תלונות.</div></div>
<div id="r1"><div class="chip" style="top:274px">אתה נושם חזק</div><div class="yc y" style="right:147px;top:275px">הוגש ב-3 בלילה</div></div>
<div id="r2"><div class="chip" style="top:313.5px">כתבת "סבבה."</div><div class="yc y" style="right:148px;top:314.5px">בערעור</div></div>
<div class="p" style="top:364px">היא אמרה את זה 31 פעמים, בדרך כלל רגע לפני<br>שהגישה משהו.</div>`],
[513,HD(4)+`'''+(P4_7 if V7 else P4_8)+r'''
<div class="a" id="gu" style="left:79px;top:384px;width:122px;height:50px;border:3.500px solid #d8232f;border-radius:7px;background:#fff;color:#d8232f;font-size:29px;font-weight:900;line-height:42px;text-align:center;letter-spacing:.2px;transform-origin:50% 50%;box-shadow:0 2px 6px rgba(0,0,0,.18)">אשמים</div>
<div class="p" style="top:440.5px">העוף לא יצא מהמקפיא. השמלה נשארה בארון.<br>לא היו ניצולים.</div>`],
[560,HD(6)+`<div class="a" style="left:21px;top:91px;width:318px;height:272px;background:#fff;box-shadow:0 3px 12px rgba(0,0,0,.28);transform:rotate(1.500deg)"><div class="a" style="left:7px;top:7px;right:7px;bottom:7px;overflow:hidden"><img src="couple.jpg" style="position:absolute;left:0;top:0;width:110%;height:110%;object-fit:cover;object-position:0% 0%"></div>
<svg class="a" style="left:0;top:0" width="318" height="272"><ellipse id="tc" cx="62" cy="108" rx="56" ry="74" stroke="#e2162f" stroke-width="4.200" fill="none" transform="rotate(-8 62 108)"/></svg></div>
<div class="a y" id="y1" style="right:24px;top:381px;height:33px;border-radius:0"></div><div class="a y" id="y2" style="right:24px;top:414.5px;height:33.5px;border-radius:0"></div>
<div class="h" style="top:381px;right:27px;font-size:34.3px;line-height:34px">אף אחד אחר<br>לא היה לוקח אתכם.</div>
<div class="p" style="top:480px;color:#9b9388">מוצג א', מסומן בעיגול. הוא גאה בזה. היא כבר<br>מתכננת ערעור.</div>`]];
''')
R("$('y1').style.width=180*cl((f-577)/7,0,1)+'px';$('y2').style.width=219*cl((f-585)/7,0,1)+'px'",
  "const YK=[[0,0],[1,.15],[2,.5],[3,.73],[4,.88],[5,.96],[6,1]];$('y1').style.width=169*kf(f-__Y1__,YK)+'px';$('y2').style.width=258*kf(f-__Y2__,YK)+'px'")
R("n.style.transform=`rotate(-1.800deg)","n.style.transform=`rotate(-2deg)")
# ---------- upload, lader, eindscherm: maten zoals IL_5, nagemeten op origineel 8 ----------
R("#up h3{position:absolute;left:0;right:0;top:17px;text-align:center;font-size:19.6px;font-weight:700","#up h3{position:absolute;left:0;right:0;top:13px;text-align:center;font-size:23.5px;font-weight:700")
R('id="um" style="top:67px;font-size:15.5px','id="um" style="top:65px;font-size:17px')
R("$('num').style.fontSize=(big?50:40)+'px';$('num').style.top=(big?38:48)+'px'","const nb=f>=__NB__;$('num').style.fontSize=(nb?__FB__:__FS__)+'px';$('num').style.top=(big?__TB__:__TS__)+'px'")
R("${big?38:31}\" height=\"${big?38:31}\"","${big?40:36}\" height=\"${big?40:36}\"")
R("font-size:25px;font-weight:700;letter-spacing:-.5px\">הדוח","font-size:28.4px;font-weight:700;letter-spacing:-.3px\">הדוח")
R("left:86px;top:164px;width:188px;height:42px;border-radius:21px;background:#ffe033;font-size:15px","left:100px;top:164px;width:160px;height:42px;border-radius:21px;background:#ffe033;font-size:15.5px")
R("#st{left:0;right:0;top:214px;text-align:center;color:#fff;font-size:15.3px","#st{left:0;right:0;top:213px;text-align:center;color:#fff;font-size:16.2px")
R('top:202px;font-size:33.1px;line-height:39.5px','top:201px;font-size:37.2px;line-height:39.6px')
R('top:297px;font-size:32.6px','top:295px;font-size:36.4px')
R("const o=PER-6+(f<=340?(f-313)*4:27*4-32+(f-340)*17)","const o=PER-6+__OFF__+(f<=340?(f-313)*3.63:106.5+(f-341)*16.58)")
R("[[197,0],[200,1343],[210,51100],[220,86300],[230,107950],[240,117430],[245,118340]]","[[197,0],[200,1343],[210,51106],[215,70482],[220,86331],[230,107983],[235,114120],[236,114999],[238,116428],[240,117437],[242,118053],[243,118226],[244,118317],[245,118340]]")
R("bx.style.transform=`scale(${kf(f,[[243,1],[245,1.03],[249,1]])})`","bx.style.transform=`scale(${kf(f,[[242,1],[244,1.045],[246,1.045],[249,1.01],[251,1]])})`")
R("$('sig').style.display=big?'block':'none'","$('sig').style.display=f>=243?'block':'none';$('sig').style.opacity=kf(f,[[243,.35],[246,1]])")
R('id="num" style="position:absolute;left:0;right:0;font-weight:800;letter-spacing:-1.5px;white-space:nowrap"','id="num" style="position:absolute;left:0;right:0;font-weight:800;letter-spacing:-1.5px;white-space:nowrap;font-variant-numeric:tabular-nums"')
R("Math.abs(sy-c)<h/2+7","Math.abs(sy-c)<h/2+11")
R("$('yn').style.display=f>=433?'block':'none'","$('yn').style.display=f>=434?'block':'none'")
R("$('r1').style.opacity=kf(f,[[488,0],[493,1]]);$('r2').style.opacity=kf(f,[[496,0],[501,1]])","$('r1').style.opacity=kf(f,[[489,0],[491,1]]);$('r2').style.opacity=kf(f,[[494,0],[496,1]])")
R("scale(${kf(f,[[544,1.8],[547,.95],[549,1]])})","scale(${kf(f,[[544,1.35],[545,.97],[547,1]])})")
# ---------- berichtenscherm: WhatsApp, gespiegeld (rtl), Hebreeuws toetsenbord ----------
SG={'':['אני','מה','היי'],'א':['"א"','אל','אני'],'אל':['"אל"','אל',''],'אל ':['לא','בסדר','את']}
if V7:
    for t in ['ת','תכ','תכע']: SG['אל '+t]=['"%s"'%t,'תכעסי','תכעס']
    SG['אל תכעס']=['"תכעס"','תכעסי',''];SG['אל תכעסי']=['"תכעסי"','תכעסי','']
else:
    for t in ['ת','תכ','תכע','תכעס']: SG['אל '+t]=['"%s"'%t,'תכעס','תכעסי']
TY=[[616,'א','א',619],[619,'אל','ל',621],[621,'אל ',' ',624],[628,'אל ת','ת',630],[632,'אל תכ','כ',635],[636,'אל תכע','ע',638],[639,'אל תכעס','ס',642]]
SCR=[[0,0],[1,2],[2,10],[3,18],[4,24],[5,30],[6,33],[7,36],[8,38],[9,39],[10,40],[13,41]]
if V7:
    TY.append([643,'אל תכעסי','י',646]);t0=659
    WAV=dict(name='שני 💗',av=dict(size='__AVS__',pos='__AV7__'),msg='אל תכעסי',bw=141,press=655,sent=660,tick1=666,tick2=687,curoff=[[677,692],[708,723]])
else:
    t0=656
    WAV=dict(name='גיא 💗',av=dict(size='__AVS__',pos='__AV8__'),msg='אל תכעס',bw=139,press=654,sent=657,tick1=663,tick2=684,curoff=[[674,689],[705,720]])
WAV.update(title='גיא ושני: הזוגיות עם הכי הרבה תיקים<br>בהיסטוריה',sub='הדוח של Ollie',phpos='__PH__',cur=609,ty=TY,sg=SG,scroll=[[t0+a,b] for a,b in SCR],keys=dict(space='רווח',ret='חזרה'))
CUT('<!-- WA-BEGIN html','<div class="sc" id="sE">',open(D+'/wa.html',encoding='utf8').read())
CUT('/* WA-BEGIN js','function place(',open(D+'/wa.js',encoding='utf8').read().replace('__WA__',json.dumps(WAV,ensure_ascii=False)))
R('/* WA-END css */','.wk,.wpop,.wsg{font-family:Heebo,Inter}.wk{font-size:21.5px;line-height:38px}.wsg{font-size:15.6px}\n/* WA-END css */')
# ---------- afstelling (na vergelijking met het origineel) ----------
A=dict(HI=json.dumps(['עברו 4','סבבה.','חושב עלייך בשמלה ההיא 🔥','הוצאת עוף מהמקפיא?','אתה יודע מה זה'],ensure_ascii=False),
 Y1='576',Y2='588',NB='197',FB='58',FS='58',TB='40',TS='40',OFF='3',AVS='200px auto',AV8='-64px -31px',AV7='-121px -39px',PH='50% 20%')
for k,v in A.items(): s=s.replace('__%s__'%k,v)
assert '__' not in s.replace('__proto__',''),s[s.index('__'):s.index('__')+30]
out=D+('/../IL_7_fights-man' if V7 else '')+'/src/ad.html'
open(out,'w',encoding='utf8').write(s)

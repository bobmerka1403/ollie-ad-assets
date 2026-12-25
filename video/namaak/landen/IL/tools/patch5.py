# patch5.py: maakt IL_5_fridge-space/src/ad.html uit de Italiaanse versie van video 5 (zelfde opbouw), gespiegeld voor Hebreeuws (rtl)
import re,os
T=os.path.dirname(os.path.abspath(__file__))
s=open(T+'/../../IT/IT_5_fridge-space/src/ad.html',encoding='utf8').read()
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
R("color:#fff;font-family:Inter;font-weight:700;font-size:20.15px;letter-spacing:-.55px;line-height:26.3px","color:#fff;font-family:Inter,Heebo;font-weight:700;font-size:21.4px;letter-spacing:-.2px;line-height:26.3px")
R("#hook{position:absolute;left:0;right:0;top:99.8px","#hook{position:absolute;left:0;right:0;top:73.5px")
R("#end{position:absolute;inset:0;background:#000;color:#fff;text-align:center;font-family:Inter;","#end{position:absolute;inset:0;background:#000;color:#fff;text-align:center;font-family:Inter,Heebo;")
# rtl-spiegeling
R(".hd span{position:absolute;left:31px",".hd span{position:absolute;right:31px")
R(".hd em{position:absolute;right:0",".hd em{position:absolute;left:0")
R(".h{position:absolute;left:24px;font-family:Gara;font-weight:500;white-space:nowrap;-webkit-text-stroke:.6px #1d1a17;letter-spacing:-.4px;font-size:35px;line-height:33px}",
  ".h{position:absolute;right:24px;font-family:Gara,Frank;font-weight:900;white-space:nowrap;letter-spacing:-.2px;font-size:31px;line-height:33px}")
R(".p{position:absolute;left:24px;font-size:14.9px;line-height:23.4px;letter-spacing:-.05px",".p{position:absolute;right:24px;font-size:15px;line-height:23.6px;letter-spacing:0")
R(".chip{position:absolute;left:24px;height:27px",".chip{position:absolute;right:24px;height:29px")
R("font-size:13.6px;line-height:27px;padding:0 9px","font-size:14.2px;line-height:29px;padding:0 9px")
R(".m.r{right:37px;border-radius:11px}.m.l{left:30px}",".m.r{left:33px;border-radius:11px}.m.l{right:33px}")
R(".m small{display:block;font-size:8.6px;line-height:11px;font-weight:700;color:#5fc7c9}",".m small{display:block;font-size:8.6px;line-height:11px;font-weight:700;color:#ee6fae}")
R("#bar i{position:absolute;left:0;","#bar i{position:absolute;right:0;")
# teksten
R("io che mi gioco la privacy,<br>la dignità e la fiducia della tipa<br>che frequento per farmi tradurre<br>8 mesi di segnali contrastanti","אני מחליף את הפרטיות שלי,<br>את הכבוד העצמי שלי ואת<br>האמון של הסיטואיישנשיפ שלי<br>בתרגום של 8 חודשים<br>של סימנים סותרים")
R("Molla qui la chat","גררו את הצ'אט לכאן")
R("o clicca per sceglierla","או לחצו כדי להעלות")
R("Segnale forte","אות חזק")
R("Continua →","המשך ←")
R("Chat WhatsApp con Bea 🚩.txt","צ'אט WhatsApp עם טל.txt")
R("Il tuo report è pronto","הדוח שלכם מוכן")
R("Leggi il report →","לקריאת הדוח ←")
R("Ogni chat nasconde<br>una storia.","בכל צ'אט<br>מסתתר סיפור.")
R("Indaga sulla tua.","תחקרו את שלכם.")
R("'Invio in corso…':'Controllo dei messaggi…'","'מעלים...':'בודקים את ההודעות...'")
R("toLocaleString('de-DE')","toLocaleString('en-US')")
R("<small>Bea</small>","<small>טל</small>")
R("Pagina ${n} di 6","עמוד ${n} מתוך 6")
R("${ol(0,0,24)}","${ol(288,0,24)}")
i=s.index("const L=[");j=s.index("const MS=[]")
s=s[:i]+"""const L=[['T','השותפה שלי לא בבית כל הסופ"ש 👀'],['','סבבה, יותר מקום במקרר 😂'],['T','כן...'],['T','חלמתי עליך'],['','הייתי שוב כלב?'],['T','לא נועם'],['T','קר לי'],['','תדליקי מזגן על חימום'],['T','היית יכול להיות חבר מושלם'],['','חחח תודה, של מי?'],['T','לילה טוב נועם.']];
const HI=['חלמתי עליך','היית יכול להיות חבר מושלם','לילה טוב נועם.','השותפה שלי לא בבית כל הסופ"ש 👀','קר לי'];
"""+s[j:]
i=s.index("const ST=[");j=s.index("const SC=[")
s=s[:i]+"""const ST=[[313,'עובר על 41,206 הודעות...'],[341,'מכיר את טל...'],[345,'מסמן את ההודעות של 23:00...'],[349,'מפענח את ה-👀...'],[353,'זה אומר "בוא"...'],[357,'קורא את התשובה של נועם...'],[361,'מקום במקרר?...'],[365,'מכיר את נועם...'],[368,'אוי לא, נועם...'],[372,'מפענח "קר לי"...'],[376,'הוא שלח מזגן...'],[380,'סופר את הסימנים...'],[384,'סופר את אלה שהוא קלט...'],[388,'עדיין אפס...'],[392,'בודק אם נועם בסדר...'],[396,'בודק שוב, זה רע...'],[400,'סורי, נועם...']];
"""+s[j:]
i=s.index("const PG=[");j=s.index("let CUR=-1;")
PG=r'''const PG=[
[419,HD(1)+`<div class="h" style="top:92px">טל, בתרגום</div><div class="lab" style="right:24px;top:137px">23:48</div>
<div class="a" id="b1" style="right:24px;top:165px;width:300px;height:92px;border-radius:13px 13px 4px 13px;background:#e9e4da;font-size:28px;line-height:35px;padding:10px 19px;letter-spacing:-.2px;color:#2a2621;transform-origin:100% 0;white-space:nowrap">השותפה שלי לא<br>בבית כל הסופ"ש 👀</div>
<div class="a y" id="co" style="right:24px;top:268px;width:232px;height:57px;transform-origin:70% 50%"><div class="h" style="right:9px;top:11px;font-size:38px;line-height:38px">"בוא, נועם."</div></div>
<div id="c1"><div class="chip" style="top:333px">קר לי</div><div class="yc y" style="right:85px;top:335px">"תחבק אותי."</div></div>
<div id="c2"><div class="chip" style="top:372px">חלמתי עליך</div><div class="yc y" style="right:126px;top:374px">"תשאל אותי."</div></div>
<div class="p" style="top:421px">נועם, אף אחד מעולם לא שלח 👀 על סידורי<br>מגורים. היא לא סיפרה לך על השותפה.</div>`],
[466,HD(2)+`<div class="h" style="top:92px">התשובה שלך, נועם</div>
<div class="a" id="b2" style="left:24px;top:137px;width:300px;height:116px;border-radius:15px 15px 15px 4px;background:#d9fdd3;font-size:33px;line-height:43px;padding:14px 24px;letter-spacing:-.3px;color:#111;transform-origin:0 0;white-space:nowrap">סבבה, יותר<br>מקום במקרר 😂</div>
<div class="a" id="sm" style="left:130px;top:294px;width:122px;height:56px;border:3.5px solid #e2162f;border-radius:7px;color:#e2162f;font-size:29px;font-weight:800;line-height:47px;text-align:center;letter-spacing:.2px;background:rgba(255,255,255,.55);box-shadow:inset 0 0 0 2px #f7f2ea,inset 0 0 0 3.5px #e2162f">פספוס</div>
<div class="lab" id="ty1" style="right:24px;top:360px">טל מקלידה...</div><div class="lab" id="ty2" style="right:24px;top:390px">טל הפסיקה להקליד.</div>
<div class="p" style="top:429px">היא הקלידה ארבע דקות ושלחה "כן...". קראתי<br>גירושים עם יותר תקווה.</div>`],
[513,HD(4)+`<div class="h" style="top:92px">8 חודשים של סימנים</div><div class="lab" style="right:24px;top:138px">טל שלחה</div>
<div class="a" id="n61" style="right:24px;top:156px;font-size:66px;line-height:72px;font-weight:900;letter-spacing:-3px;color:#111;direction:ltr">0</div><div class="a" id="bb" style="right:24px;top:228px;height:19px;border-radius:4px;background:#111"></div>
<div id="yn"><div class="lab" style="right:24px;top:263px">אתה קלטת</div><div class="a" style="right:24px;top:281px;font-size:66px;line-height:72px;font-weight:900;letter-spacing:-3px;color:#111">0</div><div class="a" style="right:24px;top:354px;width:5px;height:20px;border-radius:2px;background:#f5d90a"></div></div>
<div class="p" style="top:398px">היא אמרה שהיית יכול להיות חבר מושלם. שאלת<br>"של מי?". הייתי צריך לעשות פה הפסקה.</div>`],
[560,HD(6)+`<div class="a" style="left:21px;top:91px;width:318px;height:272px;background:#fff;box-shadow:0 3px 12px rgba(0,0,0,.28);transform:rotate(1.500deg)"><div class="a" style="left:7px;top:7px;right:7px;bottom:7px;overflow:hidden"><img src="couple.jpg" style="position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover"></div>
<svg class="a" style="left:0;top:0" width="318" height="272"><ellipse id="tc" cx="192" cy="238" rx="60" ry="27" stroke="#e2162f" stroke-width="4.200" fill="none" transform="rotate(-4 192 238)"/></svg></div>
<div class="a y" id="y1" style="right:24px;top:381px;height:32px"></div><div class="a y" id="y2" style="right:24px;top:415px;height:32px"></div>
<div class="h" style="top:381px;right:27px;font-size:31px;line-height:34px">היא לא מבלבלת.<br>אתה פשוט איטי.</div>
<div class="p" style="top:480px;color:#9b9388">היא שמה את התמונה הזאת כרקע. אתה הגבת<br>עם 👍.</div>`]];
'''
s=s[:i]+PG+s[j:]
R("$('y1').style.width=243*","$('y1').style.width=218*")
R("$('y2').style.width=270*","$('y2').style.width=213*")
R("const PER=467.5;","const PER=L.reduce((a,[n])=>a+(n?46.5:35.5),0);")
R(".lab{position:absolute;font-size:14px;font-weight:600;",".lab{position:absolute;font-size:14.6px;font-weight:500;")

# --- afstelling na vergelijking met het origineel ---
R("font-size:21.4px;letter-spacing:-.2px;line-height:26.3px","font-size:20px;letter-spacing:-.2px;line-height:26.3px")
R("#up h3{position:absolute;left:0;right:0;top:17px;text-align:center;font-size:19.6px;font-weight:700","#up h3{position:absolute;left:0;right:0;top:13px;text-align:center;font-size:23.5px;font-weight:700")
R('id="um" style="top:67px;font-size:15.5px','id="um" style="top:65px;font-size:17px')
R("(big?55:43)+'px'","(big?66:52)+'px'");R("(big?38:48)+'px'","(big?30:42)+'px'")
R("${big?38:31}\" height=\"${big?38:31}\"","${big?44:36}\" height=\"${big?44:36}\"")
R("font-size:25px;font-weight:700;letter-spacing:-.5px\">הדוח","font-size:28.4px;font-weight:700;letter-spacing:-.3px\">הדוח")
R("left:86px;top:164px;width:188px;height:42px;border-radius:21px;background:#ffe033;font-size:15px","left:100px;top:164px;width:160px;height:42px;border-radius:21px;background:#ffe033;font-size:15.5px")
R("#st{left:0;right:0;top:214px;text-align:center;color:#fff;font-size:15.3px","#st{left:0;right:0;top:213px;text-align:center;color:#fff;font-size:16.2px")
R(".hd em{position:absolute;left:0;top:6px;font-size:11px",".hd em{position:absolute;left:0;top:5px;font-size:12.4px")
R("letter-spacing:-.2px;font-size:31px;line-height:33px}","letter-spacing:-.2px;font-size:36.3px;line-height:33px}")
R('font-size:38px;line-height:38px">"בוא','font-size:48px;line-height:38px">"בוא')
R(".yc{position:absolute;height:25px;font-size:17.5px;font-weight:800;line-height:25px",".yc{position:absolute;height:28px;font-size:19.7px;font-weight:800;line-height:28px")
R("font-size:33px;line-height:43px;padding:14px 24px;letter-spacing:-.3px","font-size:35.3px;line-height:43px;padding:14px 24px;letter-spacing:-.3px")
R("font-size:66px;line-height:72px;font-weight:900;letter-spacing:-3px;color:#111;direction:ltr","font-size:76px;line-height:72px;font-weight:900;letter-spacing:-3px;color:#111;direction:ltr")
R('<div class="a" style="right:24px;top:281px;font-size:66px','<div class="a" style="right:24px;top:281px;font-size:76px')
R('right:27px;font-size:31px;line-height:34px">היא לא','right:27px;font-size:34.3px;line-height:34px">היא לא')
R('top:202px;font-size:33.1px;line-height:39.5px','top:201px;font-size:37.2px;line-height:39.6px')
R('top:297px;font-size:32.6px','top:295px;font-size:36.4px')
# scanlijn: per frame gemeten op het Hebreeuwse origineel (tools/scan.py); 0 = buiten beeld
SCY="[393,382,369,354,338,321,304,288,272,259,247,238,232,230,232,238,247,259,273,288,305,321,338,354,369,382,393,401,0,231,244,269,300,334,365,390,0,404,389,363,331,297,266,243,231,234,252,279,312,345,375,397,0,400,381,352,319,286,257,237,230,239,260,290,323,356,384,402,0,395,372,341,308,275,249,233,231,245,270,301,335,366,391,0,404,388,362,330,296,265,242,231]"
i=s.index("const SC=[");j=s.index("function ld(f)")
s=s[:i]+"const SCY="+SCY+";\n"+s[j:]
R("const sy=kf(f,SC)-216;$('scan').style.top=sy+'px';","const sy=(SCY[f-312]||403)-216;$('scan').style.top=sy+'px';")
R("$('y1').style.width=218*cl((f-576)/7,0,1)+'px';$('y2').style.width=213*cl((f-585)/6,0,1)+'px'","const YK=[[0,0],[1,.15],[2,.5],[3,.73],[4,.88],[5,.96],[6,1]];$('y1').style.width=218*kf(f-575,YK)+'px';$('y2').style.width=213*kf(f-588,YK)+'px'")
open(T+'/../IL_5_fridge-space/src/ad.html','w',encoding='utf8').write(s)

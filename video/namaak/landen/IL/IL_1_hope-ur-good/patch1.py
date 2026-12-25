# patch1.py [uitvoermap]: maakt src/ad.html van IL_1_hope-ur-good (of van de opgegeven videomap, bv. IL_2_over-him) uit de
# Italiaanse versie van video 1 (zelfde opbouw), gespiegeld voor Hebreeuws (rtl). Alle Hebreeuwse tekst letterlijk van Brandons
# Israëlische origineel. Origineel 2 is in Israël op de officier na beeld voor beeld gelijk aan origineel 1 (gecontroleerd 25-12).
import re,os,sys
T=os.path.dirname(os.path.abspath(__file__))
OUT=sys.argv[1] if len(sys.argv)>1 else T
s=open(T+'/../../IT/IT_1_hope-ur-good/src/ad.html',encoding='utf8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:70]
    s=s.replace(a,b) if n==0 else s.replace(a,b,n)
FONTS="".join("@font-face{font-family:Heebo;font-weight:%d;src:url(fonts/heebo-hebrew-%d-normal.woff2)}\n"%(w,w) for w in (400,500,600,700,800,900))+"".join("@font-face{font-family:Frank;font-weight:%d;src:url(fonts/frank-ruhl-libre-hebrew-%d-normal.woff2)}\n"%(w,w) for w in (700,900))
R('<html lang="it">','<html lang="he" dir="rtl">')
R('@font-face{font-family:Hook',FONTS+'@font-face{font-family:Hook')
R("font-family:'Inter','Noto Color Emoji',sans-serif","font-family:'Inter','Heebo','Noto Color Emoji',sans-serif")
R("#hook{position:absolute;left:0;right:0;top:73.6px;text-align:center;color:#fff;font-family:Inter;font-weight:700;font-size:20.15px;letter-spacing:-.55px;line-height:26.3px","#hook{position:absolute;left:0;right:0;top:73.5px;text-align:center;color:#fff;font-family:Inter,Heebo;font-weight:700;font-size:20px;letter-spacing:-.2px;line-height:26.3px")
R("#end{position:absolute;inset:0;background:#000;color:#fff;text-align:center;font-family:Inter;","#end{position:absolute;inset:0;background:#000;color:#fff;text-align:center;font-family:Inter,Heebo;")
# rtl-spiegeling (zoals IL_5)
R(".hd span{position:absolute;left:31px",".hd span{position:absolute;right:31px")
R(".hd em{position:absolute;right:0;top:6px;font-size:11px",".hd em{position:absolute;left:0;top:5px;font-size:12.4px")
R(".h{position:absolute;left:24px;font-family:Gara;font-weight:500;white-space:nowrap;-webkit-text-stroke:.6px #1d1a17;letter-spacing:-.4px;font-size:35px;line-height:33px}",
  ".h{position:absolute;right:24px;font-family:Gara,Frank;font-weight:900;white-space:nowrap;letter-spacing:-.2px;font-size:36.3px;line-height:33px}")
R(".p{position:absolute;left:24px;font-size:14.9px;line-height:23.4px;letter-spacing:-.05px",".p{position:absolute;right:24px;font-size:15px;line-height:23.6px;letter-spacing:0")
R(".lab{position:absolute;font-size:14px;font-weight:600;",".lab{position:absolute;font-size:14.6px;font-weight:500;")
R(".chip{position:absolute;left:24px;height:27px",".chip{position:absolute;right:24px;height:29px")
R("font-size:13.6px;line-height:27px;padding:0 9px","font-size:14.2px;line-height:29px;padding:0 9px")
R(".yc{position:absolute;height:25px;font-size:17.5px;font-weight:800;line-height:25px",".yc{position:absolute;height:28px;font-size:19.7px;font-weight:800;line-height:28px")
R("#win{left:0;top:0;width:360px;height:194px;overflow:hidden;-webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 11%,#000 93%,transparent 100%)}","#win{left:0;top:0;width:360px;height:186px;overflow:hidden;-webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 12%,#000 86%,transparent 100%)}")
R(".m{position:absolute;border-radius:9px;background:#221e1a;color:#e9e5de;font-size:12.8px",".m{position:absolute;border-radius:9px;background:#221e1a;color:#e9e5de;font-size:13.05px")
R(".m.r{right:37px;border-radius:11px}.m.l{left:30px}",".m.r{left:33px;border-radius:11px}.m.l{right:33px}")
R(".m small{display:block;font-size:8.6px;line-height:11px;font-weight:700;color:#5fc7c9}",".m small{display:block;font-size:8.6px;line-height:11px;font-weight:700;color:#6ea4ee}")
R("#bar i{position:absolute;left:0;","#bar i{position:absolute;right:0;")
R("#st{left:0;right:0;top:214px;text-align:center;color:#fff;font-size:15.3px","#st{left:0;right:0;top:213px;text-align:center;color:#fff;font-size:16.2px")
R("#up h3{position:absolute;left:0;right:0;top:15px;text-align:center;font-size:22.6px","#up h3{position:absolute;left:0;right:0;top:13px;text-align:center;font-size:23.5px")
R("#file .lb{position:absolute;left:-12px;top:80px;width:184px;","#file .lb{position:absolute;left:-4px;top:80px;width:168px;")
# teksten (letterlijk van het Israëlische origineel)
R("io che mi gioco la privacy,<br>la dignità e 2 anni passati<br>a far finta di aver superato<br>il mio ex per un report di<br>6 pagine sul perché è finita","אני מחליפה את הפרטיות שלי,<br>את הכבוד העצמי שלי ושנתיים<br>של העמדת פנים שעברתי אותו<br>בניתוח של 6 עמודים<br>למה זה נגמר")
R("Molla qui la chat","גררו את הצ'אט לכאן")
R("o clicca per sceglierla","או לחצו כדי להעלות")
R("Segnale forte","אות חזק")
R("Continua →","המשך ←")
R("Chat WhatsApp con Simone 🚫.txt","צ'אט WhatsApp עם עומר.txt")
R("font-size:28.2px;font-weight:700;letter-spacing:-.5px\">Il tuo report è pronto","font-size:28.4px;font-weight:700;letter-spacing:-.3px\">הדוח שלכם מוכן")
R("left:94.5px;top:164px;width:171px;height:40px;border-radius:20px;background:#ffe033;font-size:15.8px;font-weight:700;line-height:40px;text-align:center;color:#1d1a17\">Leggi il report →","left:100px;top:164px;width:160px;height:42px;border-radius:21px;background:#ffe033;font-size:15.5px;font-weight:700;line-height:42px;text-align:center;color:#1d1a17\">לקריאת הדוח ←")
R('top:202px;font-size:33.1px;line-height:39.5px;letter-spacing:-1px">Ogni chat nasconde<br>una storia.','top:201px;font-size:37.2px;line-height:39.6px;letter-spacing:-1px">בכל צ\'אט<br>מסתתר סיפור.')
R('top:297px;font-size:32.6px;line-height:38px;color:#ffe033;letter-spacing:-.9px">Indaga sulla tua.','top:295px;font-size:36.4px;line-height:38px;color:#ffe033;letter-spacing:-.9px">תחקרו את שלכם.')
R('id="um" style="top:67px;font-size:15.5px','id="um" style="top:65px;font-size:17px')
R("'Invio in corso…':'Controllo dei messaggi…'","'מעלים...':'בודקים את ההודעות...'")
R("toLocaleString('de-DE')","toLocaleString('en-US')")
R("<small>Simone</small>","<small>עומר</small>")
R("Pagina ${n} di 6","עמוד ${n} מתוך 6")
R("${ol(0,0,24)}","${ol(288,0,24)}")
i=s.index("const L=[");j=s.index("const MS=[]")
s=s[:i]+"""const L=[['O','זה הזכיר לי אותך'],['','נפרדנו עומר'],['O','חחח נכון'],['','למה זה נגמר'],['O','אני פשוט צריך לעבוד על עצמי'],['','אוקיי'],['O','מגיע לך יותר'],['','יותר ממה'],['O','חחח'],['','אגב אני בסדר'],['O','מזל טוב 🎂'],['','היומולדת שלי היה ביום שלישי'],['O','חחח סורי'],['','עברתי את זה']];
const HI=['זה הזכיר לי אותך','אני פשוט צריך לעבוד על עצמי','מגיע לך יותר','חחח','מזל טוב 🎂','חחח סורי'];
"""+s[j:]
i=s.index("const ST=[");j=s.index("const SC=[")
s=s[:i]+"""const ST=[[313,'עובר על 96,214 הודעות...'],[341,'מכיר את עומר...'],[345,'מחפש את היום שזה נגמר...'],[349,'קורא שוב את מרץ...'],[353,'זה לא היה מרץ...'],[357,'בודק את נובמבר...'],[361,'זה היה נובמבר...'],[365,'מתרגם "חחח"...'],[368,'סופר את כל ה"חחח"...'],[372,'מכיר את נועה...'],[376,'מחפש סגירת מעגל...'],[380,'עדיין מחפש סגירת מעגל...'],[384,'קורא טיוטות מ-3 בלילה...'],[388,'פותח את ה"מזל טוב"...'],[392,'סופר מי השאיר את מי על וי...'],[396,'בודק שוב את ההוכחות...'],[400,'סורי, נועה...']];
"""+s[j:]
# scanlijn per frame gemeten op het Israëlische origineel (tools/scan.py), gelijk aan IL_5
i=s.index("const SCY=[");j=s.index("const ST=[")
s=s[:i]+"const SCY=[393,382,369,354,338,321,304,288,272,259,247,238,232,230,232,238,247,259,273,288,305,321,338,354,369,382,393,401,0,231,244,269,300,334,365,390,0,404,389,363,331,297,266,243,231,234,252,279,312,345,375,397,0,400,381,352,319,286,257,237,230,239,260,290,323,356,384,402,0,395,372,341,308,275,249,233,231,245,270,301,335,366,391,0,404,388,362,330,296,265,242,231];\n"+s[j:]
R("const o=PER-13+(f<=340?(f-313)*4:27*4-10+(f-340)*16.8);","const o=PER+OFF+(f<=340?(f-313)*4:27*4-10+(f-340)*16.8);")
R("const PER=L.reduce","const OFF=-8;\nconst PER=L.reduce")
i=s.index("const BV=[");j=s.index("let CUR=-1;")
PG=r'''const BV=[62,58,49,12,7,4,2,1],BM=["אוג'","ספט'","אוק'","נוב'","דצמ'","ינו'","פבר'",'מרץ'],BX=i=>24+(7-i)*39.7,BB=332;
const PG=[
[419,HD(1)+`<div class="h" style="top:92px">היום שבו זה נגמר</div><div class="lab" style="right:24px;top:137px">מה שאת חושבת</div><div class="lab" style="right:186px;top:137px">מה שקרה</div>
<div class="cal" style="left:186px"><u>מרץ</u><s>14</s></div><div class="cal" style="left:24px"><u>נובמבר</u><s>2</s></div>
<svg class="a" style="left:186px;top:163px" width="150" height="186"><path id="x1" d="M9 30L143 158" stroke="#e2162f" stroke-width="5.500" stroke-linecap="round" fill="none"/><path id="x2" d="M141 28L9 158" stroke="#e2162f" stroke-width="5.500" stroke-linecap="round" fill="none"/></svg>
<svg class="a" style="left:24px;top:163px" width="150" height="186"><ellipse id="cc" cx="76" cy="111" rx="70" ry="54" stroke="#f5d90a" stroke-width="4.500" fill="none" transform="rotate(-6 76 111)"/></svg>
<div class="p" style="top:369px">נועה, את חושבת שזה נגמר במרץ, באוטו שלו. זה<br>נגמר בנובמבר, בלילה שהוא התחיל לענות על<br>המגילות שלך ב"חחח". הוא פשוט שכח לספר לך.</div>`],
[466,HD(2)+`<div class="h" style="top:92px">הוא עזב לאט. ובנימוס.</div><div class="lab" style="right:24px;top:137px">מילים בהודעה של עומר</div>`+BV.map((v,i)=>`<div class="bar" id="b${i}" style="left:${BX(i)}px;bottom:${640-BB}px;${i==7?'background:#f5d90a;':''}"></div><div class="bv" style="left:${BX(i)}px;top:${BB-v*2.145-21}px">${v}</div><div class="bm" style="left:${BX(i)}px;top:${BB+5}px">${BM[i]}</div>`).join('')+`<div class="chip" id="hh" style="right:auto;left:21px;top:263px;height:39px;line-height:39px;font-size:19px;border-radius:8px;padding:0 12px">חחח</div>
<div class="p" style="top:372px">אף אחד לא טורק דלת מילה אחת בכל פעם. הוא<br>כן. עד פברואר כבר היית במערכת יחסים עם<br>אגודל.</div>`],
[513,HD(4)+`<div class="h" style="top:92px">עומר, בתרגום</div><div class="a" id="b4" style="right:24px;top:137px;width:299px;height:91px;border-radius:13px 13px 4px 13px;background:#e9e4da;font-size:28px;line-height:35px;padding:10px 19px;letter-spacing:-.2px;color:#2a2621;transform-origin:100% 0;white-space:nowrap">אני פשוט צריך<br>לעבוד על עצמי</div>
<div class="a y" id="nw" style="right:24px;top:237px;width:216px;height:61px;transform-origin:70% 50%"><div class="h" style="right:9px;top:13px;font-size:48px;line-height:38px">"לא איתך."</div></div>
<div id="t1"><div class="chip" style="top:305px">מגיע לך יותר</div><div class="yc y" style="right:130px;top:306px">"מצאתי יותר."</div></div>
<div id="t2"><div class="chip" style="top:344px">מקווה שאת בטוב</div><div class="yc y" style="right:160px;top:345px">"משעמם לי."</div></div>
<div class="p" style="top:392px">מאז הפרידה הוא שלח לך "זה הזכיר לי אותך"<br>תשע פעמים. הוא לא עובד על עצמו, נועה.</div>`],
[560,HD(6)+`<div class="a" style="left:21px;top:91px;width:318px;height:272px;background:#fff;box-shadow:0 3px 12px rgba(0,0,0,.28);transform:rotate(-1.600deg)"><div class="a" style="left:7px;top:7px;right:7px;bottom:7px;overflow:hidden"><img src="couple.jpg" style="position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;object-position:0% 50%"></div>
<svg class="a" style="left:0;top:0" width="318" height="272"><ellipse id="tc" cx="222" cy="195" rx="40" ry="52" stroke="#e2162f" stroke-width="4.200" fill="none" transform="rotate(-6 222 195)"/></svg></div>
<div class="a y" id="y1" style="right:24px;top:381px;height:32px"></div><div class="a y" id="y2" style="right:24px;top:415px;height:32px"></div>
<div class="h" style="top:381px;right:27px;font-size:34.3px;line-height:34px">ימים שאת אחריו:<br>0.</div>
<div class="p" style="top:480px;color:#9b9388">כתבת "עברתי את זה" 41 פעמים. ואז העלית אותו<br>אליי ב-1 בלילה, ליתר ביטחון.</div>`]];
'''
s=s[:i]+PG+s[j:]
R("$('y1').style.width=235*","$('y1').style.width=226*")
R("$('y2').style.width=160*","$('y2').style.width=33*")

# --- afstelling na vergelijking met het Israëlische origineel ---
# lader: welk bericht per frame geel is, gemeten op het origineel (meet_lader.py <orig> tabel): y van het midden in het venster
R("const OFF=-8;","const OFF=-11;\nconst HIF={332:116,333:112,334:108,337:179,338:175,339:171,340:168,343:45,344:110,345:93,346:157,350:172,351:155,352:139,354:24,358:38,360:87,361:152,362:135,375:81,377:130,379:177,380:161,382:128,383:110,384:94,385:78,386:60,387:44,388:27,390:74,391:59,392:124,394:172,399:88,400:72,401:55,402:38,403:21};")
R("d.classList.toggle('hi',k&&c>-30&&c<220&&Math.abs(sy-c)<h/2+12.7)","d.classList.toggle('hi',!!k&&HIF[f]!=null&&Math.abs(HIF[f]-c)<15)")
R("white-space:nowrap;padding:4.5px 9px 5px}","white-space:nowrap;padding:5.7px 9px 6.3px;margin-top:-1.2px}")
R("font-size:19px;border-radius:8px;padding:0 12px\">חחח</div>","font-size:19px;border-radius:8px;padding:0 12px\">חח</div>")
R(".lab{position:absolute;font-size:14.6px",".lab{position:absolute;font-size:15.5px")
R(".cal u{position:absolute;left:0;right:0;top:0;height:43px;background:#e2162f;color:#fff;font-size:25px",".cal u{position:absolute;left:0;right:0;top:0;height:43px;background:#e2162f;color:#fff;font-size:28px")
R("font-size:14.2px;line-height:29px;padding:0 9px","font-size:15px;line-height:29px;padding:0 9px")
R("#file .lb{position:absolute;left:-4px;top:80px;width:168px;background:#2f6fdc;color:#fff;font-size:10.5px","#file .lb{position:absolute;left:6px;top:80px;width:148px;background:#2f6fdc;color:#fff;font-size:9.4px")
R("height:186px;overflow:hidden;-webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 12%,#000 86%,transparent 100%)","height:192px;overflow:hidden;-webkit-mask-image:linear-gradient(to bottom,transparent 0,transparent 4%,#000 13%,#000 93%,transparent 100%)")
# scanlijn staat op de frames waar hij onder het venster hangt (340, 348, 364, 380, 395) op y 190, iets doffer
R("const s0=SCY[f-312]||0,sy=s0?s0-216:({340:190,349:190,380:190}[f]||-999);$('scan').style.top=sy+'px';$('scan').style.display=s0?'block':'none';","const s0=SCY[f-312]||0,sy=s0?s0-216:190;$('scan').style.top=sy+'px';$('scan').style.opacity=s0?1:.75;")
# hook, eindscherm, pagina's: maten nagemeten op het origineel
R("font-size:20px;letter-spacing:-.2px;line-height:26.3px","font-size:21px;letter-spacing:-.2px;line-height:26.25px")
R("#hook{position:absolute;left:0;right:0;top:73.5px","#hook{position:absolute;left:0;right:0;top:72.6px")
R('top:201px;font-size:37.2px;line-height:39.6px','top:203px;font-size:36.6px;line-height:39.6px')
R('top:295px;font-size:36.4px','top:298.5px;font-size:36.4px')
R('top:413px;font-weight:400;font-size:13.4px','top:415px;font-weight:400;font-size:13.4px')
R("letter-spacing:-.2px;font-size:36.3px;line-height:33px}","letter-spacing:-.2px;font-size:35.7px;line-height:33px}")
R(".p{position:absolute;right:24px;font-size:15px;line-height:23.6px;letter-spacing:0",".p{position:absolute;right:24px;font-size:15.2px;line-height:23.8px;letter-spacing:0;word-spacing:.3px")
R(".hd em{position:absolute;left:0;top:5px;font-size:12.4px",".hd em{position:absolute;left:0;top:5px;font-size:12.2px")
R('left:21px;top:263px;height:39px;line-height:39px;font-size:19px;border-radius:8px;padding:0 12px','left:21px;top:262px;height:41px;line-height:41px;font-size:20px;border-radius:8px;padding:0 13px')
R('<ellipse id="cc" cx="76" cy="111" rx="70" ry="54" stroke="#f5d90a" stroke-width="4.500" fill="none" transform="rotate(-6 76 111)"/>','<ellipse id="cc" cx="76" cy="111" rx="54" ry="70" stroke="#f5d90a" stroke-width="4.500" fill="none" transform="rotate(-96 76 111)"/>')
R('width:299px;height:91px;border-radius:13px 13px 4px 13px;background:#e9e4da;font-size:28px;line-height:35px;padding:10px 19px','width:300px;height:91px;border-radius:13px 13px 4px 13px;background:#e9e4da;font-size:27.5px;line-height:35px;padding:10px 18px')
R(".yc{position:absolute;height:28px;font-size:19.7px",".yc{position:absolute;height:28px;font-size:19px")
R('style="right:130px;top:306px"','style="right:129px;top:306px"')
R('style="right:160px;top:345px"','style="right:159px;top:345px"')
R('<div class="p" style="top:392px">מאז','<div class="p" style="top:393px">מאז')
R('id="y1" style="right:24px;top:381px;height:32px"','id="y1" style="right:24px;top:380.5px;height:33.5px;border-radius:1px"')
R('id="y2" style="right:24px;top:415px;height:32px"','id="y2" style="right:24px;top:415px;height:33px;border-radius:1px"')
R('left:21px;top:91px;width:318px;height:272px;background:#fff;box-shadow:0 3px 12px rgba(0,0,0,.28);transform:rotate(-1.600deg)','left:19px;top:87px;width:322px;height:277px;background:#fff;box-shadow:0 3px 12px rgba(0,0,0,.28);transform:rotate(-1.600deg)')
R('<svg class="a" style="left:0;top:0" width="318" height="272"><ellipse id="tc" cx="222" cy="195" rx="40" ry="52" stroke="#e2162f" stroke-width="4.200" fill="none" transform="rotate(-6 222 195)"/>','<svg class="a" style="left:0;top:0" width="322" height="277"><ellipse id="tc" cx="225" cy="198" rx="40" ry="54" stroke="#e2162f" stroke-width="4.200" fill="none" transform="rotate(-6 225 198)"/>')
R("left:6px;top:80px;width:148px;background:#2f6fdc;color:#fff;font-size:9.4px","left:0;top:80px;width:160px;background:#2f6fdc;color:#fff;font-size:10.3px")
# upload: baan van het bestand, moment van loslaten en van "מעלים..." zoals op het Israëlische origineel
R("const fx=kf(f,[[133,372],[137,300],[141,255],[146,222],[152,196],[160,180],[166,182],[172,190]]),fy=kf(f,[[133,395],[137,380],[141,366],[146,357],[152,342],[160,330],[166,340],[172,362]])-216;","const fx=kf(f,[[133,372],[135,345],[137,328],[139,287],[141,274],[143,248],[145,233],[147,220],[152,192],[156,180],[168,177],[172,170]]),fy=kf(f,[[133,432],[135,424],[137,420],[139,414],[141,392],[143,385],[145,375],[147,366],[152,355],[156,349],[168,349],[170,353],[172,366]])-216;")
R("const fs=kf(f,[[133,1],[160,1],[166,.6],[172,.18]]),fo=kf(f,[[166,1],[173,.25],[175,0]]);const dr=f<175;","const fs=kf(f,[[133,1],[168,1],[170,.62],[172,.22]]),fo=kf(f,[[170,1],[172,.5]]);const dr=f<173;")
R("const over=f>=152;","const over=f>=OVER;")
R("$('bx1').style.display=f<152?'block':'none';$('bx1').style.opacity=1;if(f>=152&&f<164){$('bx1').style.display='block';$('bx1').style.opacity=kf(f,[[152,1],[164,0]])}","$('bx1').style.display=f<OVER?'block':'none';$('bx1').style.opacity=1;if(f>=OVER&&f<166){$('bx1').style.display='block';$('bx1').style.opacity=kf(f,[[OVER,1],[166,0]])}")
R("$('bx2').style.display=f>=176&&f<200?'block':'none';","$('bx2').style.display=f>=173&&f<200?'block':'none';")
R("kf(f,[[175,203],[185,300]","kf(f,[[172,183],[185,300]");R("kf(f,[[175,372],[185,407]","kf(f,[[172,374],[185,407]")
R("function up(f){","const OVER=155;\nfunction up(f){")
R("$('um').textContent=f<183?","$('um').textContent=f<185?")
# officier-banden gemeten op het origineel: A y 218..421, B y 244..395
R('<div class="band" style="top:218px;height:189px">','<div class="band" style="top:218px;height:204px">')
os.makedirs(OUT+'/src',exist_ok=True)
open(OUT+'/src/ad.html','w',encoding='utf8').write(s)

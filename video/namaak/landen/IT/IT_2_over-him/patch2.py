# patch2.py <ad.html> : maakt van een verse kopie van v25-fridge-space/src/ad.html de Italiaanse video 2 (over-him). Inhoud gelijk aan patch1.py van IT_1: origineel 2 is op de officier na beeld voor beeld gelijk aan origineel 1 (gecontroleerd 25-12).
import sys,re
p=sys.argv[1];s=open(p,encoding='utf8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:60]
    s=s.replace(a,b) if n==0 else s.replace(a,b,n)
R('<html>','<html lang="it">')
# hook: 5 regels
R('Me trading my privacy,<br>my dignity, and my situationship’s<br>trust for a translation of<br>8 months of mixed signals.','io che mi gioco la privacy,<br>la dignità e 2 anni passati<br>a far finta di aver superato<br>il mio ex per un report di<br>6 pagine sul perché è finita')
s=re.sub(r'#hook\{position:absolute;left:0;right:0;top:[\d.]+px;(.*?)font-size:[\d.]+px;letter-spacing:[-\d.]+px;line-height:[\d.]+px',r'#hook{position:absolute;left:0;right:0;top:HOOKTOPpx;\1font-size:HOOKFSpx;letter-spacing:HOOKLSpx;line-height:26.3px',s,count=1)
R('HOOKTOP','73.6');R('HOOKFS','20.15');R('HOOKLS','-.55')
# banden
R('<div class="band" style="top:218px;height:203px">','<div class="band" style="top:218px;height:189px">')
R('<div class="band" style="top:245px;height:150px">','<div class="band" style="top:244px;height:152px">')
R('Drop your conversation here','Molla qui la chat')
R('or click to upload','o clicca per sceglierla')
R('Strong signal','Segnale forte')
R('Continue →','Continua →')
R('Tess 🚩 chat.txt','Chat WhatsApp con Simone 🚫.txt')
R("'Uploading…':'Checking messages…'","'Invio in corso…':'Controllo dei messaggi…'")
R('Your report is ready','Il tuo report è pronto')
R('Read the report →','Leggi il report →')
R("toLocaleString('en-US')","toLocaleString('de-DE')")
s=re.sub(r"fmt\(kf\(f,\[\[197,0\].*?\]\]\)\)","fmt(kf(f,[[199,0],[200,1092],[202,10160],[205,22840],[210,41551],[215,57304],[220,70190],[225,80313],[230,87794],[235,92783],[240,95480],[243,96121],[244,96196],[245,96214]]))",s,count=1)
# lader
s=re.sub(r"const L=\[.*?\]\];","const L=[['S','mi sei venuta in mente'],['','ci siamo lasciati simone'],['S','ahah vero'],['','ma perché è finita'],['S','devo pensare a me stesso'],['','ok'],['S','ti meriti di meglio'],['','meglio di cosa'],['S','ahah'],['','comunque sto bene eh'],['S','buon compleanno 🎂'],['','era martedì'],['S','ahah scusa'],['','l’ho superata']];",s,count=1)
s=re.sub(r"const HI=\[.*?\];","const HI=['mi sei venuta in mente','devo pensare a me stesso','ti meriti di meglio','ahah','buon compleanno 🎂','ahah scusa'];",s,count=1)
R('<small>Tess</small>','<small>Simone</small>')
s=re.sub(r"const ST=\[.*?\]\];","const ST=[[313,'Leggo 96.214 messaggi…'],[341,'Imparo a conoscere Simone…'],[345,'Cerco il giorno in cui è finita…'],[349,'Rileggo marzo…'],[353,'Non era marzo…'],[357,'Controllo novembre…'],[361,'Era novembre…'],[365,'Traduco “ahah”…'],[368,'Conto gli “ahah”…'],[372,'Imparo a conoscere Giulia…'],[376,'Cerco un perché…'],[380,'Cerco ancora un perché…'],[384,'Leggo il papiro delle 3…'],[388,'Apro gli auguri di compleanno…'],[392,'Guardo chi visualizza e basta…'],[396,'Ricontrollo le prove…'],[400,'Mi dispiace, Giulia…']];",s,count=1)
# lader: afstanden en loop zoals gemeten op het IT-origineel (zelfde als IT_5), scanlijn per frame, markering iets ruimer
R("Y+=n?46:35}","Y+=n?46.5:35.5}")
R("const PER=L.reduce((a,[n])=>a+(n?46:35),0);","const PER=L.reduce((a,[n])=>a+(n?46.5:35.5),0);\n"+open(p.rsplit('/',1)[0]+'/../scan.js',encoding='utf8').read())
R("const o=PER-6+(f<=340?(f-313)*4:27*4-32+(f-340)*17);","const o=PER-13+(f<=340?(f-313)*4:27*4-10+(f-340)*16.8);")
R("const sy=kf(f,SC)-216;$('scan').style.top=sy+'px';","const s0=SCY[f-312]||0,sy=s0?s0-216:({340:190,349:190,380:190}[f]||-999);$('scan').style.top=sy+'px';$('scan').style.display=s0?'block':'none';")
R("Math.abs(sy-c)<h/2+7","Math.abs(sy-c)<h/2+12.7")
R('#win{left:0;top:0;width:360px;height:186px;overflow:hidden;-webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 12%,#000 86%,transparent 100%)}','#win{left:0;top:0;width:360px;height:194px;overflow:hidden;-webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 11%,#000 93%,transparent 100%)}')
# upload: groottes zoals op het IT-origineel
R("#up h3{position:absolute;left:0;right:0;top:17px;text-align:center;font-size:19.6px","#up h3{position:absolute;left:0;right:0;top:15px;text-align:center;font-size:22.6px")
R("#file .lb{position:absolute;left:0;top:80px;width:160px;","#file .lb{position:absolute;left:-12px;top:80px;width:184px;")
R("(big?55:43)+'px'","(big?62:BIGS)+'px'");R("(big?38:48)+'px'","(big?32:BIGT)+'px'")
R('width="${big?38:31}" height="${big?38:31}"','width="${big?43:31}" height="${big?43:31}"')
R("font-size:25px;font-weight:700;letter-spacing:-.5px\">Il tuo report","font-size:28.2px;font-weight:700;letter-spacing:-.5px\">Il tuo report")
R('BIGS','60');R('BIGT','34')
R('width="${big?43:31}" height="${big?43:31}"','width="${big?43:42}" height="${big?43:42}"')
R("f>=176&&f<197?'block'","f>=176&&f<200?'block'");R("$('bx3').style.display=f>=197?","$('bx3').style.display=f>=200?")
R("$('sig').style.display=big?'block':'none';","$('sig').style.display=f>=243?'block':'none';$('sig').style.opacity=kf(f,[[243,.3],[247,1]]);")
R('left:86px;top:164px;width:188px;height:42px;border-radius:21px;background:#ffe033;font-size:15px;font-weight:700;line-height:42px','left:94.5px;top:164px;width:171px;height:40px;border-radius:20px;background:#ffe033;font-size:15.8px;font-weight:700;line-height:40px')
R('<em>Page ${n} of 6</em>','<em>Pagina ${n} di 6</em>')
# pagina's + animaties
PG=open(p.rsplit('/',1)[0]+'/../pages.js',encoding='utf8').read()
a=s.index('const PG=[');b=s.index('function place(')
s=s[:a]+PG+s[b:]
# eindscherm
R("kf(f,[[653,0],[657,1]])","kf(f,[[653,0],[654,1]])");R("kf(f,[[684,0],[688,1]])","kf(f,[[684,0],[685,1]])")
R('Every chat<br>hides a story.','Ogni chat nasconde<br>una storia.');R('Investigate yours.','Indaga sulla tua.')
s=re.sub(r'top:\d+px;font-size:[\d.]+px;line-height:[\d.]+px;letter-spacing:[-\d.]+px">Ogni chat','top:202px;font-size:33.1px;line-height:39.5px;letter-spacing:-1px">Ogni chat',s,count=1)
s=re.sub(r'id="e2" style="left:0;right:0;top:\d+px;font-size:[\d.]+px;line-height:[\d.]+px;color:#ffe033;letter-spacing:[-\d.]+px"','id="e2" style="left:0;right:0;top:297px;font-size:32.6px;line-height:38px;color:#ffe033;letter-spacing:-.9px"',s,count=1)
open(p,'w',encoding='utf8').write(s)

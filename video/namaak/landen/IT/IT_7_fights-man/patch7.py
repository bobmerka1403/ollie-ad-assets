# patch7.py <ad.html> : maakt van een verse kopie van v28-fights-woman/src/ad.html de Italiaanse video 7 (fights-man, gespiegeld t.o.v. video 8).
# Gebruik: cp ../../../v28-fights-woman/src/ad.html src/ad.html && python3 patch7.py src/ad.html
import sys
p=sys.argv[1];s=open(p,encoding='utf8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:70]
    s=s.replace(a,b) if n==0 else s.replace(a,b,n)
def CUT(a,b,new):
    """vervang alles van a t/m het begin van b door new"""
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
R('<html>','<html lang="it">')
R('font-size:19.3px;letter-spacing:-.55px;line-height:26.3px','font-size:HOOKFSpx;letter-spacing:-.55px;line-height:26.3px')
R('Me trading my privacy,<br>my dignity, and my boyfriend’s<br>trust for a 6-page breakdown<br>of our relationship','io che mi gioco la privacy,<br>la dignità e la fiducia della<br>mia ragazza per un report<br>di 6 pagine su di noi')
R('.m{position:absolute;border-radius:9px;background:#221e1a;color:#e9e5de;font-size:12.8px','.m{position:absolute;border-radius:9px;background:#221e1a;color:#e9e5de;font-size:13.05px')
R('Drop your conversation here','Molla qui la chat')
R('or click to upload','o clicca per sceglierla')
R('Strong signal','Segnale forte')
R('Continue →','Continua →')
R('Eli chat.txt','Chat WhatsApp con Camilla.txt')
R("'Uploading…':'Checking messages…'","'Invio in corso…':'Controllo dei messaggi…'")
R('Your report is ready','Il tuo report è pronto')
R('Read the report →','Leggi il report →')
R("toLocaleString('en-US')","toLocaleString('de-DE')",0)
R("""const L=[['','you said 5 minutes'],['B','it’s been 4'],['','i can FEEL it’s been 5'],['B','ok'],['','k.'],['B','is that a period'],['','you know what it is'],['B','i did the dishes'],['','you did A dish'],['B','thinking about u in that dress 🔥'],['','…'],['B','did u defrost the chicken']];""",
"""const L=[['B','avevi detto 5 minuti'],['','ne sono passati 4'],['B','io SENTO che sono 5'],['','ok'],['B','ok.'],['','quello è un punto?'],['B','lo sai cos’è'],['','ho fatto i piatti'],['B','hai fatto UN piatto'],['','ti penso con quel vestito 🔥'],['B','…'],['','hai scongelato il pollo?']];""")
R("""const HI=['k.','thinking about u in that dress 🔥','did u defrost the chicken'];""","""const HI=['ne sono passati 4','ok.','lo sai cos’è','ti penso con quel vestito 🔥','hai scongelato il pollo?'];""")
R('<small>Eli</small>','<small>Camilla</small>')
R('font-weight:700;color:#6ea4ee}','font-weight:700;color:#ee6fae}')
R("""const ST=[[313,'Catching up on 118,340 messages…'],[341,'Getting to know Sloane…'],[345,'Getting to know Eli…'],[349,'Opening case 1 of 1,581…'],[353,'Case 2, the dishes…'],[357,'Case 3, also the dishes…'],[361,'Interviewing the dishwasher…'],[365,'Reading the sexting…'],[368,'Why is there a chicken?…'],[372,'Reading about the chicken…'],[376,'Looking for a winner…'],[380,'Nobody won…'],[384,'Calling the first witness…'],[388,'Reviewing “k”…'],[392,'Reviewing “k.”…'],[396,'Reaching a verdict…'],[400,'All rise…']];""",
"""const ST=[[313,'Leggo 118.340 messaggi…'],[341,'Imparo a conoscere Camilla…'],[345,'Imparo a conoscere Tommi…'],[349,'Apro la causa 1 di 1.581…'],[353,'Causa 2, i piatti…'],[357,'Causa 3, sempre i piatti…'],[361,'Interrogo la lavastoviglie…'],[365,'Leggo la parte piccante…'],[368,'Perché c’è un pollo?…'],[372,'Approfondisco il pollo…'],[376,'Cerco un vincitore…'],[380,'Non ha vinto nessuno…'],[384,'Chiamo il primo testimone…'],[388,'Esamino “ok”…'],[392,'Esamino “ok.”…'],[396,'Arrivo al verdetto…'],[400,'Tutti in piedi…']];""")
# lader: bij origineel 7 loopt de chat iets anders dan bij 8 (gemeten per frame: 3,63 px/frame t/m 340, daarna 16,58 px/frame, zonder terugsprong)
R("const o=PER-6+(f<=340?(f-313)*4:27*4-32+(f-340)*17)","const o=PER-6+(f<=340?(f-313)*3.63:106.5+(f-341)*16.58)")
# scanlijn: per frame gemeten op origineel 7 (midden van de lijn, in beeld-y), i.p.v. de rechte stukken uit het sjabloon
CUT('const SC=[','function ld(f)',"""const SC=[[312,393.0],[313,382.5],[314,369.0],[315,354.0],[316,338.5],[317,321.0],[318,304.5],[319,287.5],[320,272.5],[321,258.5],[322,247.0],[323,238.0],[324,232.5],[325,230.5],[326,232.5],[327,238.0],[328,247.0],[329,259.0],[330,272.5],[331,288.0],[332,304.5],[333,321.5],[334,338.5],[335,354.5],[336,369.5],[337,382.5],[338,393.5],[339,401.5],[340,405.5],[341,231.0],[342,244.5],[343,268.5],[344,300.0],[345,333.5],[346,365.5],[347,390.5],[348,405.0],[349,404.5],[350,389.0],[351,363.0],[352,331.0],[353,297.5],[354,266.5],[355,242.5],[356,230.5],[357,234.5],[358,251.5],[359,279.0],[360,311.5],[361,344.5],[362,374.5],[363,396.5],[364,406.5],[365,400.5],[366,381.0],[367,352.5],[368,319.5],[369,286.0],[370,257.5],[371,237.0],[372,230.0],[373,239.0],[374,260.5],[375,290.0],[376,323.5],[377,356.0],[378,383.5],[379,402.5],[380,406.5],[381,395.0],[382,371.5],[383,341.5],[384,307.5],[385,275.5],[386,248.5],[387,233.0],[388,231.5],[389,245.0],[390,270.0],[391,301.5],[392,335.0],[393,366.5],[394,391.5],[395,405.5],[396,404.0],[397,388.0],[398,361.5],[399,329.5],[400,296.0],[401,265.5],[402,242.0],[403,230.5]];
""")
# oplichten: bij origineel 7 licht een bel al op als de lijn er ±11 px vanaf is (sjabloon: 7)
R("Math.abs(sy-c)<h/2+7","Math.abs(sy-c)<h/2+11")
# teller: tussenstanden afgelezen op origineel 7 (frame 210, 220, 230, 236, 240, 243)
R("[[197,0],[200,1343],[210,51100],[220,86300],[230,107950],[240,117430],[245,118340]]","[[197,0],[200,1343],[210,51106],[220,86331],[230,107983],[236,114999],[240,117437],[243,118226],[245,118340]]")
R('<em>Page ${n} of 6</em>','<em>Pagina ${n} di 6</em>')
# ---------- rapportpagina's (Italiaanse opbouw: koppen van twee regels) ----------
CUT('const PG=[','let CUR=-1;',r"""const PG=[
[419,HD(1)+`<div class="h" style="top:90px">⚖️ Tommi<br>contro Camilla</div><div class="lab" style="left:24px;top:170px">Litigi a verbale</div>
<div class="a" id="n61" style="left:22px;top:185px;font-size:66px;line-height:72px;font-weight:900;letter-spacing:-3px;color:#111">0</div><div class="a" id="bb" style="left:24px;top:260px;height:19px;border-radius:3px;background:#111"></div>
<div id="yn"><div class="lab" style="left:24px;top:295px">Litigi vinti da qualcuno</div><div class="a" style="left:22px;top:310px;font-size:66px;line-height:72px;font-weight:900;letter-spacing:-3px;color:#111">0</div><div class="a" style="left:24px;top:384px;width:5px;height:20px;border-radius:2px;background:#f5d90a"></div></div>
<div class="p" style="top:429px">Mai letta una coppia con più cause in corso.<br>Quella per una forchetta è durata nove<br>giorni ed è finita in parità.</div>`],
[466,HD(2)+`<div class="h" style="top:90px">Camilla secondo<br>Camilla</div>
<div class="a" id="b1" style="left:24px;top:169px;width:300px;height:104px;border-radius:16px;background:#e9e4da;font-size:31px;line-height:39px;padding:12px 21px;letter-spacing:-.5px;color:#2a2621;transform-origin:0 0;white-space:nowrap">io sono<br>tranquillissima</div>
<div class="a y" id="co" style="left:24px;top:281px;width:274px;height:56px;transform-origin:30% 50%"><div class="h" style="left:10px;top:8px;font-size:53px;line-height:40px;-webkit-text-stroke:1.3px #1d1a17">214 reclami.</div></div>
<div id="r1"><div class="a" style="left:24px;top:355px;width:93px;height:28px;border-radius:7px;background:#e9e4da;font-size:14.500px;line-height:28px;text-align:center;color:#2a2621;white-space:nowrap">respiri forte</div><div class="a y" style="left:127px;top:355px;width:130px;height:28px;font-size:16.500px;font-weight:800;line-height:28px;text-align:center;letter-spacing:-.3px;white-space:nowrap;transform:rotate(-1deg)">Ore 3 di notte</div></div><div id="r2"><div class="a" style="left:24px;top:395px;width:117px;height:28px;border-radius:7px;background:#e9e4da;font-size:14.500px;line-height:28px;text-align:center;color:#2a2621;white-space:nowrap">hai scritto “ok.”</div><div class="a y" style="left:150px;top:395px;width:97px;height:28px;font-size:16.500px;font-weight:800;line-height:28px;text-align:center;letter-spacing:-.3px;white-space:nowrap;transform:rotate(-1deg)">In appello</div></div>
<div class="p" style="top:444px">L’ha detto 31 volte, di solito subito prima di<br>un reclamo.</div>`],
[513,HD(4)+`<div class="lab" style="right:24px;top:94px;font-size:14.500px">Tommi, sabato, 23:02</div>
<div class="a" id="g1" style="right:24px;top:121px;height:38px;border-radius:12px;background:#d9fdd3;font-size:17.5px;line-height:38px;padding:0 12px;color:#111;white-space:nowrap;transform-origin:100% 50%">ti penso con quel vestito 🔥</div>
<div class="a" id="g2" style="right:24px;top:169px;height:38px;border-radius:12px;background:#d9fdd3;font-size:17.8px;line-height:38px;padding:0 12px;color:#111;white-space:nowrap;transform-origin:100% 50%">hai scongelato il pollo?</div>
<div id="bl"><div class="lab" style="left:24px;top:219px;font-size:14.500px">Camilla</div>
<div class="a" id="b1" style="left:24px;top:246px;width:300px;height:109px;border-radius:12px;background:#e9e4da;font-size:23.5px;line-height:30px;padding:9px 16px;letter-spacing:-.4px;color:#2a2621;transform-origin:0 0;white-space:nowrap">NON puoi mandarmi 🔥<br>e poi chiedermi se<br>ho scongelato il pollo</div></div>
<div class="a" id="gu" style="left:134px;top:376px;width:204px;height:48px;border:3.500px solid #d8232f;border-radius:6px;background:#fff;color:#d8232f;font-size:27px;font-weight:900;line-height:41px;text-align:center;letter-spacing:.5px;transform-origin:50% 50%;box-shadow:0 2px 6px rgba(0,0,0,.18)">COLPEVOLE</div>
<div class="p" style="top:450px">Il pollo non è stato scongelato. Il vestito è<br>rimasto nell’armadio. Nessun superstite.</div>`],
[560,HD(6)+`<div class="a" style="left:21px;top:91px;width:318px;height:272px;background:#fff;box-shadow:0 3px 12px rgba(0,0,0,.28);transform:rotate(1.500deg)"><div class="a" style="left:7px;top:7px;right:7px;bottom:7px;overflow:hidden"><img src="couple.jpg" style="position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover"></div>
<svg class="a" style="left:0;top:0" width="318" height="272"><ellipse id="tc" cx="67" cy="53" rx="49" ry="43" stroke="#e2162f" stroke-width="4.200" fill="none" transform="rotate(10 67 53)"/></svg></div>
<div class="a y" id="y1" style="left:24px;top:381px;height:34px"></div><div class="a y" id="y2" style="left:24px;top:414px;height:34px"></div>
<div class="h" style="top:382px;left:28px;font-size:35px;line-height:33.5px;-webkit-text-stroke:1px #1d1a17">Nessun altro<br>vi prenderebbe.</div>
<div class="p" style="top:480px;color:#9b9388">Reperto A, cerchiato. Lui ne va fiero. Lei sta<br>preparando l’appello.</div>`]];
""")
R("$('y1').style.width=276*","$('y1').style.width=180*");R("$('y2').style.width=270*","$('y2').style.width=219*")
R("const t=ez((f-419)/17)","const t=1-Math.pow(1-cl((f-419)/17,0,1),2.8)")
# ---------- berichtenscherm: WhatsApp i.p.v. iMessage ----------
CUT('#sI{background:#fff}','</style>',open(__file__.replace('patch7.py','wa.css'),encoding='utf8').read())
CUT('<div class="sc" id="sI">','<div class="sc" id="sE">',open(__file__.replace('patch7.py','wa.html'),encoding='utf8').read())
CUT('/* iMessage-slot */','function place(',open(__file__.replace('patch7.py','wa.js'),encoding='utf8').read())
# ---------- eindscherm ----------
R('top:204px;font-size:29.5px;line-height:38.5px;letter-spacing:-1px">Every chat<br>hides a story.','top:202px;font-size:33.1px;line-height:39.5px;letter-spacing:-1px">Ogni chat nasconde<br>una storia.')
R('top:299px;font-size:27.5px;line-height:38px;color:#ffe033;letter-spacing:-.9px">Investigate yours.','top:297px;font-size:32.6px;line-height:38px;color:#ffe033;letter-spacing:-.9px">Indaga sulla tua.')
s=s.replace('HOOKFS',sys.argv[2] if len(sys.argv)>2 else '20.15')
open(p,'w',encoding='utf8').write(s)

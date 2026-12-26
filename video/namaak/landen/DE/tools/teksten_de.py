# Letterlijke teksten van Brandon DE (HD-originelen 26-12-2026), met alleen de vaste Ollie-aanpassingen.
L_=N+'/landen/'
def d1(nr,naam):
    x='<div class="a" style="left:{}px;top:{}px;'
    BV=[62,58,49,12,7,4,2,1];BM=['Aug','Sep','Okt','Nov','Dez','Jan','Feb','Mär']
    bars=''.join(f'<div class="bar" id="b{i}" style="left:{24+i*39.7:.1f}px;{"background:#f5d90a;" if i==7 else ""}"></div><div class="bv" style="left:{24+i*39.7:.1f}px;top:{397-v*2.145-21:.1f}px">{v}</div><div class="bm" style="left:{24+i*39.7:.1f}px">{BM[i]}</div>' for i,v in enumerate(BV))
    pg=[HD(1)+H('Der Tag, an dem<br>Schluss war')+LAB(170,'Was du denkst')+LAB(170,'Was wirklich war','left:186px')+
     '<div class="cal" style="left:24px"><u>MÄR</u><s>14</s></div><div class="cal" style="left:186px"><u>NOV</u><s>2</s></div><svg class="a" style="left:24px;top:196px" width="150" height="186"><path id="x1" d="M14 33L139 153" stroke="#e2162f" stroke-width="7.5" stroke-linecap="round" fill="none"/><path id="x2" d="M139 29L12 154" stroke="#e2162f" stroke-width="7.5" stroke-linecap="round" fill="none"/></svg><svg class="a" style="left:186px;top:196px" width="150" height="186"><ellipse id="cc" cx="75" cy="112" rx="54" ry="70" stroke="#f5d90a" stroke-width="6" fill="none" transform="rotate(-96 75 112)"/></svg>'+
     P(402,'Lea, du denkst, es war im März in seinem<br>Auto. Es war im November, als auf deine<br>Romane nur noch „haha“ kam. Er hat nur<br>vergessen, es dir zu sagen.'),
     HD(2)+H('Er ist langsam<br>gegangen.<br>Und höflich.')+LAB(203,'Wörter pro Nachricht von Nico')+bars+'<div class="chip" id="hh" style="left:271px;top:327px;height:40px;line-height:40px;font-size:20px;border-radius:9px;padding:0 12px">haha</div>'+
     P(437,'Niemand knallt eine Tür Wort für Wort zu.<br>Er schon. Ab Februar warst du mit einem<br>Daumen zusammen.'),
     HD(4)+H('Nico, übersetzt')+BUB('b4',137,96,300,28.2,36,'muss erst mal<br>an mir arbeiten')+NOTE('nw',238,60,259,'„Ohne dich.“')+CHIP('t1',308,'du verdienst was besseres','„Ich auch.“')+CHIP('t2',348,'hoff dir gehts gut','„Langeweile.“')+
     P(398,'Seit der Trennung hat er dir neunmal<br>„musste grad an dich denken“ geschickt.<br>Der arbeitet nicht an sich, Lea.'),
     HD(6)+FOTO((225,198,40,54,-6),pos='0% 50%')+SLOT('Über ihn hinweg seit:','0 Tagen.')+
     P(480,'„Bin drüber weg“ hast du 41-mal<br>geschrieben. Und ihn dann nachts um eins<br>bei mir hochgeladen.')]
    rp='''if(k==0){dash($('x1'),(f-428)/6);dash($('x2'),(f-433)/6);dash($('cc'),(f-446)/6)}
 if(k==1){[62,58,49,12,7,4,2,1].forEach((v,i)=>{$('b'+i).style.height=v*2.145*cl((f-467-i*2.900)/4,0,1)+'px'});pop($('hh'),f,493,.7)}
 if(k==2){pop($('b4'),f,515);slam($('nw'),f,526,-2);aan($('t1'),f,537);aan($('t2'),f,542)}
 if(k==3){dash($('tc'),(f-564)/8);slot(f)}'''
    build(nr,naam,'Nico','#8fd3ec',96214,'Ich, wie ich meine Privatsphäre,<br>meine Würde und 2 Jahre<br>„ich bin über ihn hinweg“ gegen<br>6 Seiten Analyse eintausche,<br>warum es vorbei ist',
     [['N','musste grad an dich denken'],['','wir sind nicht mehr zusammen nico'],['N','haha stimmt'],['','warum eigentlich'],['N','muss erst mal an mir arbeiten'],['','ok'],['N','du verdienst was besseres'],['','was denn'],['N','haha'],['','mir gehts übrigens super'],['N','alles gute zum geburtstag 🎂'],['','der war dienstag'],['N','haha ups'],['','bin drüber weg']],
     ['musste grad an dich denken','muss erst mal an mir arbeiten','haha ups','du verdienst was besseres','haha','alles gute zum geburtstag 🎂'],
     ['Lese 96.214 Nachrichten','Lerne Nico kennen','Suche den Tag, an dem Schluss war','Lese den März noch mal','Es war nicht der März','Prüfe den November','Es war der November','Übersetze „haha“','Zähle die „haha“','Lerne Lea kennen','Suche den Schlussstrich','Suche immer noch','Lese den Roman von 3 Uhr nachts','Öffne den Geburtstagsgruß','Zähle, wer wen auf gelesen lässt','Prüfe die Beweise noch mal','Tut mir leid, Lea'],
     pg,rp,{L_+'IL/IL_1_hope-ur-good/src/couple.jpg':'couple.jpg'},extra='.cal{top:196px}.cal s{font-size:92px;top:46px}.bar{bottom:243px}.bm{top:402px}\n')
def d3():
    g=lambda i,t:BUB(i,t,51,None,23.3,51,'gute nacht ❤️',px=16)
    pg=[HD(1)+H('„bist du sauer<br>auf mich?“')+GROOT(170,'So oft hat Marie gefragt','So oft hast du gefragt',4)+P(429,'Sie hat beim Zahnarzt gefragt, Jonas. Und<br>zweimal während eines Films, den ihr<br>zusammen geschaut habt. Du hast 388 Mal<br>„nein“ gesagt und nie gefragt, warum.'),
     HD(3)+H('Sie sagt noch gute<br>Nacht. Du nicht mehr.')+g('g1',169)+g('g2',229)+g('g3',288)+NOTE('co',342,46,294,'47 Nächte am Stück.')+P(409,'In Nacht 31 kam ein Fragezeichen dazu. In<br>Nacht 32 ein „sorry fürs fragezeichen“.'),
     HD(4)+H('Um 2 Uhr nachts<br>schickt sie<br>212 Wörter.')+BUB('b1',202,140,300,12.6,16.2,'hey, ich weiß es ist spät und ich will nicht streiten,<br>ich hab nur das gefühl ich bin die einzige die<br>merkt wenn was nicht stimmt. heute hab ich<br>wegen sonntag gefragt und du hast mir einen<br>waschbären geschickt. ich liebe den<br>waschbären. aber ich wollte über sonntag reden,<br>und du musst gar nichts lösen, ich muss nur<br>wissen ob du da bist…',px=8,ls=-.2)+'<div id="re">'+LAB(352,'Du, 11:40 Uhr','right:24px')+BUB('b2',379,45,None,20.9,45,'sorry eingepennt. später?',True,px=15)+'</div>'+P(444,'Du hast nicht gepennt. Du hast den<br>Waschbären an vier andere geschickt.'),
     HD(6)+FOTO((151,108,49,64,4))+SLOT('Du bist’s, Jonas.')+P(480,'Ich hab zweimal nachgesehen, weil sie<br>drum gebeten hat. Sie denkt, sie ist es. Das<br>dachte sie 388-mal.')]
    rp='''if(k==0){const t=ez((f-419)/17);$('n61').textContent=Math.round(388*t);$('bb').style.width=312*t+'px';$('yn').style.display=f>=434?'block':'none';$('n2').textContent=last(f,[[434,1],[436,2],[439,3],[443,4]])}
 if(k==1){pop($('g1'),f,470,.75);pop($('g2'),f,477,.75);pop($('g3'),f,485,.75);slam($('co'),f,492,-2)}
 if(k==2){pop($('b1'),f,515,.7);$('re').style.display=f>=529?'block':'none';$('re').style.opacity=kf(f,[[529,.6],[532,1]]);pop($('b2'),f,529,.75)}
 if(k==3){dash($('tc'),(f-565)/8);slot(f)}'''
    build(3,'toxic-man','Marie','#5fd3ad',187412,'Ich, wie ich 187.412<br>private Nachrichten mit<br>meiner Freundin exportiere,<br>nur um von einer KI zu hören,<br>dass ich der Toxische bin',
     [['M','bist du sauer auf mich?'],['','nein'],['M','sicher?'],['','ja'],['M','musst nicht reden, schreib nur wenn<br>du zuhause bist'],['','guck mal dieser waschbär 😂'],['M','ein waschbär, jonas.'],['M','hab dir lasagne vor die tür gestellt'],['','k danke'],['M','gute nacht ❤️'],['M','gute nacht ❤️'],['M','bist du sauer auf mich?']],
     ['bist du sauer auf mich?','sicher?','musst nicht reden, schreib nur wenn<br>du zuhause bist','gute nacht ❤️','ein waschbär, jonas.'],
     ['Lese 187.412 Nachrichten','Lerne Marie kennen','Zähle „bist du sauer auf mich?“','Zähle immer noch','Lerne Jonas kennen','Lese den Roman von 2 Uhr nachts','Lese Jonas’ Antwort','Das war die ganze Antwort','Betrachte den Waschbären','Finde die Lasagne','Zähle Maries „gute nacht“','Zähle Jonas’ „gute nacht“','Suche die toxische Person','Wer lässt hier wen auf gelesen?','Prüfe noch mal','Prüfe ein drittes Mal','Tut mir leid, Jonas'],
     pg,rp,{DE+'/tools/waschbaer.jpg':'couple.jpg',DE+'/tools/marie.jpg':'av.jpg'},
     dict(los=3,msg='du hattest recht',t=[616,619,621,628,632,636,639,643,646,650,654,658,661,665,669,672],sg=[('du','das'),('du','durch'),0,('hattest','hab'),('hattest','hab'),('hattest','hatte'),('hattest','hatte'),('hattest',''),('hattest',''),('hattest',''),0,('recht','richtig'),('recht','rein'),('recht',''),('recht',''),('recht','')],sent=689,uit=[706,721],name='Marie ❤️',av='av.jpg',title='Jonas &amp; Marie: 187.412 Nachrichten<br>und eine toxische Person',phpos='50% 0%'))
def d4(land='DE'):
    c={'DE':'6','AT':'5','CH':'1'}[land]  # slechtste schoolcijfer per land
    ek=lambda i,t,a,c,x='line-height:62px;top:0':f'<div class="ek" style="top:{t}px"><b style="{x}">{a}</b><i id="F{i}">{c}</i></div>'
    pg=[HD(1)+H('„alles gut“')+GROOT(137,'So oft hast du’s gesagt','So oft war alles gut',2)+P(397,'Bei einem der zwei warst du in Narkose,<br>Laura. Ich zähl’s mit, du wirktest glücklich.'),
     HD(2)+H('Tests, von denen<br>Basti nichts wusste')+ek(1,169,'„mach was du willst“',c)+ek(2,243,'„hab keinen hunger“',c)+ek(3,317,'„wir schenken uns<br>nichts“',c+'-','line-height:25px;top:6px')+P(402,'Er hat dir nichts geschenkt. Du hattest es<br>ihm geschrieben, mit Smiley. Für diesen<br>Smiley zahlt er seit Weihnachten.'),
     HD(4)+H('Bastis letzte<br>Entschuldigung')+BUB('b1',169,176,300,29.3,37.8,'sorry für das<br>was ich in<br>deinem traum<br>gemacht hab',px=20,ls=-.5)+NOTE('co',350,44,305,'Du warst 2 Tage sauer.')+P(412,'Er hat gefragt, was er gemacht hat. Du:<br>„das weißt du genau“. Er wusste es nicht.<br>Es war ein Traum. Blumen gab’s trotzdem.'),
     HD(6)+FOTO((191,108,38,52,6))+SLOT('Du bist’s, Laura.')+P(480,'Ich hab alles als dein Anwalt gelesen. Ich<br>würde gern die Seiten wechseln.')]
    rp='''if(k==0){const t=ez((f-419)/17);$('n61').textContent=Math.round(412*t);$('bb').style.width=312*t+'px';$('yn').style.display=f>=434?'block':'none';$('n2').textContent=f<435?0:f<440?1:2}
 if(k==1){slam($('F1'),f,474,-3,1.6);slam($('F2'),f,484,-3,1.6);slam($('F3'),f,493,-3,1.6)}
 if(k==2){pop($('b1'),f,513);slam($('co'),f,529,-2)}
 if(k==3){dash($('tc'),(f-565)/8);slot(f)}'''
    build(4,'im-fine','Basti','#78a9f0',187412,'Ich, wie ich 187.412<br>private Nachrichten mit<br>meinem Freund exportiere,<br>nur um von einer KI zu hören,<br>dass ich die Toxische bin',
     [['B','alles ok bei uns?'],['','alles gut'],['B','ah super!'],['','ah super???'],['B','kann ich freitag mit den jungs weg?'],['','mach was du willst'],['B','danke schatz!!'],['','wow'],['B','hab ich was gemacht?'],['','wenn du das nicht weißt sag ichs dir<br>nicht'],['B','sorry 😭'],['','wer ist sarah'],['B','meine schwester']],
     ['alles gut','ah super???','wow','mach was du willst','wer ist sarah','wenn du das nicht weißt sag ichs dir<br>nicht'],
     ['Lese 187.412 Nachrichten','Lerne Basti kennen','Übersetze „alles gut“','Es war nicht alles gut','Übersetze „mach was du willst“','Basti, mach nicht, was du willst','Korrigiere die geheimen Tests','Suche Sarah','Sarah ist seine Schwester','Lerne Laura kennen','Lese Bastis Entschuldigungen','Alle 91','Suche, was er getan hat','Er hat nichts getan','Suche die toxische Person','Prüfe noch mal','Tut mir leid, Laura'],
     pg,rp,{L_+'IL/IL_4_im-fine/src/couple.jpg':'couple.jpg',L_+'IL/IL_4_im-fine/src/him.jpg':'av.jpg'},
     dict(los=2,msg='alles gut.',t=[616,619,621,626,631,635,639,643,646,650],sg=[('alles','aber'),('alles','alle'),('alles','alle'),('alles','allein'),('alles',''),0,('gut','gut'),('gut','gut'),('gut','gute'),('gut','')],sent=670,uit=[687,702,719],name='Basti 🐻',av='av.jpg',title='Laura &amp; Basti: 187.412 Nachrichten<br>und eine toxische Person',phpos='50% 35%'),land=land)
def d5():
    pg=[HD(1)+H('Mia, übersetzt')+LAB(138,'23:48 Uhr')+BUB('b1',165,120,300,27.6,33.2,'meine mitbewohnerin<br>ist das ganze<br>wochenende weg 👀')+NOTE('co',290,56,303,'„Komm vorbei.“')+CHIP('c1',358,'mir ist so kalt','„Halt mich.“')+CHIP('c2',397,'hab von dir geträumt','„Frag mich.“')+P(448,'Lukas, noch nie hat jemand 👀 wegen eines<br>Grundrisses geschickt. Um die<br>Mitbewohnerin ging es nicht.'),
     HD(2)+H('Deine Antwort, Lukas')+BUB('b2',137,160,300,34.3,44,'nice, mehr<br>platz im<br>kühlschrank 😂',True,px=23,ls=-.6)+STEMPEL('sm','left:84px;top:295px;width:166px;height:54px;font-size:30px;line-height:47px;background:rgba(255,255,255,.55)','VERPEILT')+'<div class="lab" id="ty1" style="left:24px;top:405px">Mia schreibt…</div><div class="lab" id="ty2" style="left:24px;top:434px">Mia schreibt nicht mehr.</div>'+P(472,'Sie hat vier Minuten getippt und „…joa“<br>geschickt. Ich hab Scheidungen mit mehr<br>Hoffnung gelesen.'),
     HD(4)+H('8 Monate Signale')+GROOT(137,'Von Mia gesendet','Von dir bemerkt',0)+P(397,'Sie schrieb, du wärst ein toller Freund. Du<br>hast gefragt: „für wen?“. Ich musste hier<br>kurz Pause machen.'),
     HD(6)+FOTO((217,204,50,54,8))+SLOT('Die Signale sind klar.','Du bist nur langsam.')+P(480,'Das Foto ist ihr Hintergrundbild. Du hast mit<br>👍 reagiert.')]
    rp='''if(k==0){pop($('b1'),f,419);slam($('co'),f,432,-1.5);aan($('c1'),f,443);aan($('c2'),f,448)}
 if(k==1){pop($('b2'),f,466);slam($('sm'),f,477,-9);aan($('ty1'),f,490);aan($('ty2'),f,499)}
 if(k==2){const t=ez((f-513)/17);$('n61').textContent=Math.round(61*t);$('bb').style.width=312*t+'px';$('yn').style.display=f>=528?'block':'none'}
 if(k==3){dash($('tc'),(f-565)/8);slot(f)}'''
    build(5,'fridge-space','Mia','#e87ab2',41206,'Ich, wie ich meine Privatsphäre,<br>meine Würde und das Vertrauen<br>meiner Situationship gegen<br>die Übersetzung von 8 Monaten<br>gemischter Signale eintausche',
     [['M','meine mitbewohnerin ist das ganze<br>wochenende weg 👀'],['','nice, mehr platz im kühlschrank 😂'],['M','…joa'],['M','hab von dir geträumt'],['','war ich wieder ein hund'],['M','nein lukas'],['M','mir ist so kalt'],['','dreh mal die heizung auf'],['M','du wärst echt ein toller freund'],['','haha danke, für wen?'],['M','gute nacht lukas.']],
     ['hab von dir geträumt','du wärst echt ein toller freund','gute nacht lukas.','meine mitbewohnerin ist das ganze<br>wochenende weg 👀','mir ist so kalt'],
     ['Lese 41.206 Nachrichten','Lerne Mia kennen','Markiere die 23-Uhr-Nachrichten','Übersetze 👀','Es heißt „komm vorbei“','Lese Lukas’ Antwort','Platz im Kühlschrank?','Lerne Lukas kennen','Oh nein, Lukas','Übersetze „mir ist so kalt“','Er schickt die Heizung','Zähle die Signale','Zähle, wie viele er gesehen hat','Immer noch null','Prüfe, ob es Lukas gut geht','Prüfe noch mal, es ist ernst','Tut mir leid, Lukas'],
     pg,rp,{N+'/v25-fridge-space/src/couple.jpg':'couple.jpg'})
def d6():
    s6=rd(IT+'/IT_6_soon/src/ad.html')
    kaart=blok(s6,'<div class="a" id="b2"','<div class="p" style="top:458px">')
    for a,b in [('CARTA D’IMBARCO','BORDKARTE'),('white-space:nowrap">TU<','white-space:nowrap">DU<'),('PASSEGGERI','PASSAGIERE'),('>DATA<','>DATUM<'),('>POSTO<','>SITZ<'),('Alice + Edo','Aylin + Ben'),('presto!!','bald!!'),('>vediamo<','>mal schauen<'),('width:194px','width:184px'),('MAI PRESO','NIE GEBUCHT'),('font-size:27px','font-size:23.5px')]:
        assert kaart.count(a)==1,a;kaart=kaart.replace(a,b)
    golf=blok(s6,'<div class="a" style="left:24px;right:24px;top:259px;height:132px','<div class="p" style="top:444px">')
    pg=[HD(1)+H('Ben, übersetzt')+'<div class="lab" style="left:27px;top:142px;font-size:11.5px">2:14 Uhr</div>'+BUB('b1',161,74,None,37.8,74,'vermiss dich',px=21,ls=-.8)+NOTE('co',241,69,287,'„Bin wach.“')+CHIP('c1',337,'grad erst gesehen','„Gestern.“',32,200,10)+CHIP('c2',385,'lass mal treffen','„Lass mal.“',32,200,10)+P(443,'Aylin, ich hab alle 41.206 Nachrichten<br>gelesen, damit du sie heute Nacht nicht<br>noch mal liest. Dein Lieblingswort ist<br>„vielleicht“. Seins ist „bald“.'),
     HD(3)+H('Er schrieb 63-mal<br>„lass mal lissabon“.')+kaart+P(457,'Im März hast du Flüge gesucht. Im April<br>hast du drei Hotels geschickt. Im Mai kam<br>von ihm ein Lied über Portugal, und du hast<br>es als Fortschritt gezählt.'),
     HD(4)+H('Du nimmst Abstand.<br>Er ist da.')+'<div id="g2">'+H('Du kommst zurück.<br>Er ist weg.',160,'color:#b98a00;-webkit-text-stroke:.6px #b98a00')+'</div>'+golf+P(444,'Viermal in acht Monaten, immer in dieser<br>Reihenfolge. Du denkst, es ist Timing. Es ist<br>ein System, und wehtun tut es nicht ihm.'),
     HD(6)+FOTO((80,226,35,42,-12))+SLOT('Er mag dich genau','auf diese Entfernung.')+P(480,'Nah genug zum Anlehnen, weit genug zum<br>Weiterscrollen. Er ist nicht verwirrt, Aylin. Er<br>hat’s bequem.')]
    rp='''if(k==0){pop($('b1'),f,419);slam($('co'),f,431,-1.8);aan($('c1'),f,445);aan($('c2'),f,450)}
 if(k==1){pop($('b2'),f,466,.7,'rotate(-2.5deg)');slam($('sm'),f,482,-7)}
 '''+blok(s6,"if(k==2){const t=cl((f-514)","if(k==3)").replace("f>=527","f>=529").replace("[[527,.3],[534,1]]","[[529,.2],[533,1]]")+'''if(k==3){dash($('tc'),(f-565)/8);slot(f)}'''
    E6=L_+'ES-Spanje/ES_6_soon/src/'
    build(6,'soon','Ben','#a394ea',41206,'Ich, wie ich meine Privatsphäre,<br>meine Würde und das Vertrauen<br>meiner Situationship gegen<br>die Übersetzung von 8 Monaten<br>gemischter Signale eintausche',
     [['B','vermiss dich'],['','es ist 2:14 uhr ben'],['B','ich weiß'],['','machen wir jetzt lissabon?'],['B','lass mal lissabon machen 😍'],['','wann'],['B','bald!!'],['','glaub ich brauch bisschen abstand'],['B','warte, kann ich dich heute sehen'],['','ok'],['B','doch mega stressig, nächste woche?'],['','klar'],['B','du bist irgendwie anders'],['','anders wie'],['B','haha']],
     ['vermiss dich','bald!!','warte, kann ich dich heute sehen','doch mega stressig, nächste woche?','haha','du bist irgendwie anders','lass mal lissabon machen 😍'],
     ['Lese 41.206 Nachrichten','Lerne Ben kennen','Markiere die 2-Uhr-Nachrichten','Übersetze „lass mal“','Zähle die Vielleichts','Lerne Aylin kennen','Lese zwischen den Zeilen','Suche Lissabon','Suche immer noch Lissabon','Erkenne das Muster','Verfolge die Plot-Twists','Wer lässt hier wen auf gelesen?','Bewerte die Emojis','Übersetze „haha“','Übersetze „bald“','Prüfe die Beweise noch mal','Tut mir leid, Aylin'],
     pg,rp,{E6+'couple.jpg':'couple.jpg',E6+'her.jpg':'her.jpg',E6+'him.jpg':'him.jpg'})
def d7(nr=7):
    vr=nr==8  # 8 = zelfde rapport, gespiegeld
    a,b=('left:24px','right:24px') if vr else ('right:24px','left:24px')
    pg=[HD(1)+H('<span style="font-size:.78em">⚖️</span> Paul gegen Franzi')+GROOT(137,'Aktenkundige Streits','Streits mit Gewinner',0)+P(397,'Die am härtesten verhandelte Beziehung,<br>die ich je gelesen habe. Ein Streit um eine<br>Gabel lief neun Tage und endete<br>unentschieden.'),
     HD(2)+H('Franzi über Franzi')+BUB('b1',137,104,300,30.8,39.5,'ich bin voll<br>unkompliziert',px=20,ls=-.5)+NOTE('co',244,53,305,'214 Beschwerden.')+CHIP('r1',306,'du atmest zu laut','Eilantrag, 3 Uhr')+CHIP('r2',345,'du hast „ok.“ geschrieben','In Revision')+P(396,'Das hat sie 31-mal gesagt, meistens kurz<br>vor der nächsten Klage.'),
     HD(4)+LAB(95,'Paul, Samstag, 23:02 Uhr',a)+BUB('g1',121,37,None,16.8,37,'denk an dich in dem kleid 🔥',not vr,px=12,ls=-.2)+BUB('g2',168,36,None,16.7,36,'hast du das hähnchen aufgetaut?',not vr,px=11,ls=-.2)+'<div id="bl">'+LAB(213,'Franzi',b)+BUB('b1',240,154,300,26.3,33.2,'du kannst NICHT<br>erst 🔥 schreiben<br>und dann nach dem<br>hähnchen fragen',vr,px=17,ls=-.4)+'</div>'+STEMPEL('gu','left:144px;top:385px;width:180px;height:53px;font-size:28px;line-height:46px;background:#fff','SCHULDIG')+P(466,'Das Hähnchen war nicht aufgetaut. Das<br>Kleid blieb im Schrank. Es gab keine<br>Überlebenden.'),
     HD(6)+FOTO((58,61,38,52,10))+SLOT('Euch zwei nimmt','sonst keiner.')+P(480,'Beweisstück A, rot markiert. Er ist stolz<br>drauf. Sie plant schon die Revision.')]
    rp='''if(k==0){const t=ez((f-419)/17);$('n61').textContent=fmt(1581*t);$('bb').style.width=312*t+'px';$('yn').style.display=f>=434?'block':'none'}
 if(k==1){pop($('b1'),f,466);slam($('co'),f,479,-2);aan($('r1'),f,489);aan($('r2'),f,495)}
 if(k==2){pop($('g1'),f,516,.7);pop($('g2'),f,524,.7);$('bl').style.display=f>=531?'block':'none';pop($('b1'),f,531);slam($('gu'),f,543,-8,1.6)}
 if(k==3){dash($('tc'),(f-564)/11);slot(f)}'''
    C=[['F','du hast 5 minuten gesagt'],['','es waren 4'],['F','GEFÜHLT waren es 5'],['','ok'],['F','ok.'],['','ist das ein punkt?'],['F','du weißt was das ist'],['','hab abgewaschen'],['F','EINEN teller'],['','denk an dich in dem kleid 🔥'],['F','…'],['','hast du das hähnchen aufgetaut?']]
    if vr:C=[['' if n else 'P',t] for n,t in C]
    v=N+('/v28-fights-woman/src/' if vr else '/v29-fights-man/src/')
    build(nr,'fights-woman' if vr else 'fights-man','Paul' if vr else 'Franzi','#78a9f0' if vr else '#e87ab2',118340,'Ich, wie ich meine Privatsphäre,<br>meine Würde und das Vertrauen<br>'+('meines Freundes' if vr else 'meiner Freundin')+' gegen eine<br>6-seitige Analyse unserer<br>Beziehung eintausche',
     C,['es waren 4','ok.','denk an dich in dem kleid 🔥','hast du das hähnchen aufgetaut?']+['du weißt was das ist'],
     ['Lese 118.340 Nachrichten','Lerne Franzi kennen','Lerne Paul kennen','Öffne Fall 1 von 1.581','Fall 2, der Abwasch','Fall 3, wieder der Abwasch','Vernehme die Spülmaschine','Lese das Sexting','Warum ist da ein Hähnchen?','Lese die Hähnchen-Stelle','Suche einen Gewinner','Niemand hat gewonnen','Rufe die erste Zeugin auf','Prüfe „ok“','Prüfe „ok.“','Fälle ein Urteil','Bitte erheben Sie sich'],
     pg,rp,{v+'couple.jpg':'couple.jpg',v+('him.jpg' if vr else 'her.jpg'):'av.jpg'},
     dict(los=2,msg='sei nicht sauer',t=[616,619,621,626,632,636,639,643,646,650,655,658,661,666,669],sg=[('sei','sein'),('sei','sein'),('sei','sein'),0,('nicht','nichts'),('nicht','nichts'),('nicht','nichts'),('nicht','nichts'),('nicht','nichts'),0,('sauer','sei'),('sauer','sauber'),('sauer','sauber'),('sauer',''),('sauer','')],sent=686,uit=[703,718],name=('Paul' if vr else 'Franzi')+' ❤️',av='av.jpg',title='Paul &amp; Franzi: die am härtesten<br>verhandelte Beziehung der…',phpos='50% 0%'))
D={'1':lambda:d1(1,'hope-ur-good'),'2':lambda:d1(2,'over-him'),'3':d3,'4':d4,'4AT':lambda:d4('AT'),'4CH':lambda:d4('CH'),'5':d5,'6':d6,'7':d7,'8':lambda:d7(8)}
for k in (sys.argv[1:] or '35124678'):D[k]()

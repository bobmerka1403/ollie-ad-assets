# Maakt de vijf NL-versies uit de Italiaanse bronnen (WhatsApp-land). Elke vervanging moet precies raak zijn.
import re,os,shutil,sys,json
N='/home/claude/ollie-ad-assets/video/namaak';IT=N+'/landen/IT';NL=N+'/landen/NL'
FIT='''function fit(){document.querySelectorAll('#rp .yc').forEach(e=>{const c=e.previousElementSibling;e.style.left=(c.offsetLeft+c.offsetWidth+9)+'px'});['r1','r2'].forEach(i=>{const r=$(i);if(r){const[a,b]=r.children;b.style.left=(a.offsetLeft+a.offsetWidth+10)+'px'}});for(const i of['co','nw']){const c=$(i);if(c&&c.firstElementChild){const h=c.firstElementChild;c.style.width=(h.offsetLeft*2+h.offsetWidth)+'px'}}W1=$('h1')?$('h1').offsetWidth+9:0;W2=$('h2')?$('h2').offsetWidth+9:0}let W1=0,W2=0;
'''
def arr(L):return json.dumps(L,ensure_ascii=False)
F=[313,341,345,349,353,357,361,365,368,372,376,380,384,388,392,396,400]
def build(src,dst,photo,chat,hi,small,st,label,hook,rep,fn=None):
    d=f'{NL}/{dst}';shutil.rmtree(d,ignore_errors=True);os.makedirs(d+'/out');shutil.copytree(f'{IT}/{src}/src',d+'/src')
    for f in os.listdir(d+'/src'):
        if f.endswith('.jpg'):os.remove(f'{d}/src/{f}')
    for a,b in photo.items():shutil.copy(a,f'{d}/src/{b}')
    s=open(d+'/src/ad.html').read()
    def R(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(dst,a,s.count(a));s=s.replace(a,b)
    def line(p,new):
        nonlocal s
        s,k=re.subn(r'(?m)^'+re.escape(p)+r'.*$',lambda m:new,s);assert k==1,(dst,p,k)
    s=re.sub(r'(id="hook">).*?(</div>)',lambda m:m[1]+hook+m[2],s,count=1,flags=re.S)
    s=re.sub(r'(#file \.lb\{)([^}]*)\}',lambda m:m[1]+re.sub(r'(?<![-\w])width:[^;]*;','',m[2])+';width:max-content;padding:0 7px}',s,count=1)
    if hook.count('<br>')==4 and '2_over' not in dst:R('</style>','#hook{margin-top:-26.3px}</style>')
    R('Molla qui la chat','Sleep je chat hierheen');R('o clicca per sceglierla','of klik om te uploaden');R('Segnale forte','Sterk signaal');R('Continua →','Verder →')
    s=re.sub(r'(class="lb">).*?(</div>)',lambda m:m[1]+label+m[2],s,count=1)
    R('Il tuo report è pronto','Je rapport is klaar');R('Leggi il report →','Lees het rapport →')
    R('Ogni chat nasconde<br>una storia.','In elke chat zit<br>een verhaal.');R('Indaga sulla tua.','Ontdek dat van jou.')
    R('Invio in corso…','Uploaden…');R('Controllo dei messaggi…','Berichten checken…');R('Pagina ${n} di 6','Pagina ${n} van 6')
    x=";const XL=19,xl=t=>(t.split('<br>').length-1)*XL;" if 'const XL=19' in s else ';'
    line('const L=','const L='+arr(chat)+';');line('const HI=','const HI='+arr(hi)+x)
    line('const ST=','const ST='+arr([[f,t+'…'] for f,t in zip(F,st)])+';');assert len(st)==17
    s,k=re.subn(r'<small>\w+</small>',f'<small>{small}</small>',s);assert k==1
    R("$('rp').innerHTML=PG[k][1];CUR=k}","$('rp').innerHTML=PG[k][1];CUR=k;fit()}");R('let CUR=-1;',FIT+'let CUR=-1;')
    s=re.sub(r"(\$\('y1'\)\.style\.width=)[\d.]+\*",r'\1W1*',s);s=re.sub(r"(\$\('y2'\)\.style\.width=)[\d.]+\*",r'\1W2*',s)
    for a,b in rep:R(a,b)
    if fn:s=fn(s)
    open(d+'/src/ad.html','w').write(s)
H=lambda a,b=None:f'<span id="h1">{a}</span>'+(f'<br><span id="h2">{b}</span>' if b else '')
SIT='Ik die m’n privacy,<br>m’n waardigheid en het vertrouwen<br>van m’n scharrel inlever om<br>8 maanden mixed signals<br>te laten vertalen'
ell=lambda cx,cy,rx,ry,r,c='#e2162f':f'<ellipse id="tc" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" stroke="{c}" stroke-width="4.200" fill="none" transform="rotate({r} {cx} {cy})"/>'
def tc(new):
    def f(s):
        s,k=re.subn(r'<ellipse id="tc".*?/>',lambda m:new,s);assert k==1;return s
    return f
# ---------- 5
def f5():
 a='ik heb over je gedroomd';b='jij zou echt een leuk vriendje zijn';c='mijn huisgenoot is het hele weekend weg 👀'
 build('IT_5_fridge-space','NL_5_fridge-space',{N+'/v25-fridge-space/src/couple.jpg':'couple.jpg'},
 [['T',c],['','lekker, meer plek in de koelkast 😂'],['T','…ja'],['T',a],['','was ik weer een hond'],['T','nee daan'],['T','koud hier'],['','check de thermostaat ff'],['T',b],['','haha thanks, voor wie?'],['T','slaap lekker daan.']],
 [a,b,'slaap lekker daan.',c,'koud hier'],'Noor',
 ['41.206 berichten lezen','Noor leren kennen','De appjes van na 23:00 markeren','👀 ontcijferen','Het betekent: kom langs','Daans antwoord lezen','Plek in de koelkast?','Daan leren kennen','O nee, Daan','“koud hier” ontcijferen','Hij begon over de thermostaat','Signalen tellen','Tellen welke hij doorhad','Nog steeds nul','Checken of het goed gaat met Daan','Nog een keer checken, het is erg','Sorry, Daan'],
 'WhatsApp-chat met Noor 🚩.txt',SIT,
 [('Bea, tradotta','Noor, vertaald'),('la coinquilina è via<br>tutto il weekend 👀','mijn huisgenoot is het<br>hele weekend weg 👀'),('width:299px;height:92px;border-radius:13px;background:#e9e4da;font-size:28px','height:92px;border-radius:13px;background:#e9e4da;font-size:26.5px'),
 ('“Vieni qui, Nico.”','“Kom langs, Daan.”'),('top:321px">che freddo qui','top:321px">koud hier'),('“Abbracciami.”','“Hou me vast.”'),('ti ho sognato</div>','ik heb over je gedroomd</div>'),('“Chiedimi.”','“Vraag door.”'),
 ('Nico, nessuno ha mai mandato 👀 per<br>parlare di metri quadri. Non ti stava<br>raccontando della coinquilina.','Daan, niemand stuurt 👀 over vierkante<br>meters. Dit ging niet over haar<br>huisgenoot.'),
 ('La tua risposta, Nico','Jouw antwoord, Daan'),('grande,<br>più spazio<br>in frigo 😂','lekker, meer<br>plek in de<br>koelkast 😂'),('color:#e2162f;font-size:29px','color:#e2162f;font-size:27px'),('left:108px;top:282px;width:204px','left:52px;top:282px;width:264px'),('NON COLTO','SIGNAAL GEMIST'),
 ('Bea sta scrivendo…','Noor is aan het typen…'),('Bea ha smesso di scrivere.','Noor is gestopt met typen.'),
 ('Ha scritto per quattro minuti e ha mandato<br>“…già”. Ho letto divorzi con più speranza.','Ze typte vier minuten en stuurde toen<br>“…ja”. Ik heb scheidingen gelezen waar<br>meer hoop in zat.'),
 ('8 mesi di segnali</div>','8 maanden signalen</div>'),('Bea ne ha mandati','Noor stuurde er'),('Tu ne hai visti','Jij zag er'),
 ('Ti ha detto che saresti un fidanzato<br>perfetto. Hai chiesto “per chi?”. Qui ho<br>dovuto fare una pausa.','Ze zei dat je een leuk vriendje zou zijn.<br>Jij vroeg “voor wie?”. Toen moest ik even<br>pauze nemen.'),
 ('Lei è stata chiara.<br>Sei tu che sei lento.',H('Zij is niet onduidelijk.','Jij bent gewoon traag.')),
 ('Lei l’ha messa come sfondo. Tu le hai<br>risposto con un 👍.','Zij zette deze foto als achtergrond. Jij<br>reageerde met een duimpje.')],tc(ell(217,204,50,54,8)))
# ---------- 6
def f6():
 V=N+'/v26-soon/src/';a='ja we moeten echt een keer naar lissabon 😍';b='toch drukke week, volgende week?'
 build('IT_6_soon','NL_6_soon',{V+'couple.jpg':'couple.jpg',V+'her.jpg':'her.jpg',V+'him.jpg':'him.jpg'},
 [['E','mis je'],['','het is 02:14 sem'],['E','weet ik'],['','gaan we nou nog naar lissabon?'],['E',a],['','wanneer'],['E','snel!!'],['','ik denk dat ik even wat ruimte nodig heb'],['E','wacht kan ik je vanavond zien'],['','oke'],['E',b],['','is goed'],['E','jij bent anders weet je dat'],['','hoezo anders'],['E','haha']],
 [a,b,'mis je','snel!!','wacht kan ik je vanavond zien','haha','jij bent anders weet je dat'],'Sem',
 ['41.206 berichten lezen','Sem leren kennen','De appjes van 02:00 markeren','“we moeten echt een keer” ontcijferen','Elke “misschien” tellen','Lotte leren kennen','Tussen de regels lezen','Lissabon zoeken','Nog steeds Lissabon zoeken','Een patroon gevonden','De plottwists volgen','Kijken wie wie op gelezen laat','De emoji’s beoordelen','“haha” vertalen','“snel” vertalen','Het bewijs nog een keer checken','Sorry, Lotte'],
 'WhatsApp-chat met Sem 😑.txt',SIT,
 [('Edo, tradotto','Sem, vertaald'),('font-size:11.500px">2:14</div>','font-size:11.500px">02:14</div>'),('width:220px;height:73px','height:73px'),('white-space:nowrap">mi manchi</div>','white-space:nowrap">mis je</div>'),
 ('“Insonnia.”','“Ik ben wakker.”'),('left:12px;top:11px;font-size:52px','left:12px;top:13px;font-size:42px'),('scusa, visto ora','sorry zie dit nu pas'),('“Visto ieri.”','“Ik zag het wel.”'),('vediamoci presto','snel weer afspreken!'),('“Anche no.”','“Liever niet.”'),
 ('Alice, ho letto 41.206 messaggi così<br>stanotte non devi rileggerli tu. La tua parola<br>preferita è “forse”. La sua è “presto”.','Lotte, ik heb alle 41.206 berichten gelezen,<br>zodat jij dat vannacht niet nog een keer<br>hoeft te doen. Jouw lievelingswoord is<br>“misschien”. Dat van hem is “snel”.'),
 ('Ha detto “andiamo<br>a Lisbona” 63 volte.','Hij zei 63 keer “we<br>moeten naar Lissabon”.'),('CARTA D’IMBARCO','BOARDINGPASS'),('color:#111;white-space:nowrap">TU</div>','color:#111;white-space:nowrap">JIJ</div>'),
 ('PASSEGGERI','PASSAGIERS'),('>DATA<','>DATUM<'),('>POSTO<','>STOEL<'),('Alice + Edo','Lotte + Sem'),('font-weight:700">presto!!','font-weight:700">snel!!'),('>vediamo<','>zien we wel<'),('left:34px;top:105px;width:194px','left:34px;top:105px;width:250px'),('MAI PRESO','NOOIT GEBOEKT'),
 ('A marzo hai guardato i voli. Ad aprile gli hai<br>mandato tre hotel. A maggio ti ha mandato<br>una canzone sul Portogallo e l’hai contata<br>come un passo avanti.','In maart zocht jij vluchten op. In april<br>stuurde je hem drie hotels. In mei stuurde<br>hij een liedje over Portugal en dat telde jij<br>als vooruitgang.'),
 ('Tu te ne vai. Lui torna.','Jij neemt afstand.<br>Hij is er weer.'),('Tu torni. Lui se ne va.','Jij komt terug.<br>Hij is weg.'),
 ('Quattro volte in otto mesi, sempre in<br>quest’ordine. Per te è questione di<br>tempismo. Invece è un sistema, e a farsi<br>male non è lui.','Vier keer in acht maanden, altijd in die<br>volgorde. Jij denkt dat het aan de timing<br>ligt. Het is een patroon, en hij is niet<br>degene die er last van heeft.'),
 ('Gli piaci proprio<br>a questa distanza.',H('Hij vindt je leuk, op','precies deze afstand.')),
 ('Abbastanza vicino per appoggiarti,<br>abbastanza lontano per scrollare. Non è<br>confuso, Alice. È comodo.','Dichtbij genoeg om tegenaan te leunen, ver<br>genoeg om door te scrollen. Hij twijfelt niet<br>over je, Lotte. Hij zit gewoon lekker zo.')],tc(ell(262,240,44,27,-12)))
# ---------- 2
def f2():
 build('IT_2_over-him','NL_2_over-him',{N+'/v32-over-him/src/couple.jpg':'couple.jpg'},
 [['S','moest ineens aan je denken'],['','het is uit thijs'],['S','haha klopt'],['','waarom ging het eigenlijk uit'],['S','ik moet gewoon even aan mezelf werken'],['','oke'],['S','je verdient beter'],['','beter dan wat'],['S','haha'],['','het gaat trouwens prima met me'],['S','gefeliciteerd 🎂'],['','ik was dinsdag jarig'],['S','haha oeps'],['','ik ben over je heen']],
 ['moest ineens aan je denken','ik moet gewoon even aan mezelf werken','je verdient beter','haha','gefeliciteerd 🎂','haha oeps'],'Thijs',
 ['96.214 berichten lezen','Thijs leren kennen','De dag zoeken dat het uitging','Maart teruglezen','Het was niet maart','November checken','Het was november','“haha” vertalen','Elke “haha” tellen','Sanne leren kennen','Zoeken naar closure','Nog steeds geen closure','De appjes van 03:00 lezen','De felicitatie openen','Kijken wie wie op gelezen liet','Het bewijs nog een keer checken','Sorry, Sanne'],
 'WhatsApp-chat met Thijs 💔.txt','Ik die m’n privacy,<br>m’n waardigheid en 2 jaar doen<br>alsof ik over hem heen ben<br>inlever voor 6 pagina’s over<br>waarom het uitging',
 [('Il giorno in cui è finita</div>','De dag dat het uitging</div>'),('Secondo te','Wat jij denkt'),('In realtà','Wat er gebeurde'),('<u>MAR</u>','<u>MRT</u>'),
 ('Per te è finita a marzo, Giulia, nella sua<br>macchina. È finita a novembre, la sera del<br>primo “ahah” in risposta a un tuo papiro. Si<br>è solo dimenticato di dirtelo.','Sanne, jij denkt dat het in maart uitging, in<br>zijn auto. Het ging uit in november, op de<br>avond dat hij op je lappen tekst begon te<br>reageren met “haha”. Hij vergat het alleen<br>te zeggen.'),
 ("['ago','set','ott','nov','dic','gen','feb','mar']","['aug','sep','okt','nov','dec','jan','feb','mrt']"),('Se n’è andato piano.<br>E con educazione.','Hij ging langzaam weg.<br>En heel netjes.'),('Parole per messaggio di Simone','Woorden per appje van Thijs'),('padding:0 12px">ahah','padding:0 12px">haha'),
 ('Nessuno sbatte la porta una parola alla<br>volta. Lui sì. A febbraio eri fidanzata con il<br>suo pollice.','Niemand slaat een deur dicht met één<br>woord per keer. Hij wel. In februari had je<br>een relatie met zijn duim.'),
 ('Simone, tradotto','Thijs, vertaald'),('devo pensare<br>a me stesso','ik moet gewoon even<br>aan mezelf werken'),('width:299px;height:95px','height:95px'),('“Non con te.”','“Niet met jou.”'),('ti meriti di meglio</div>','je verdient beter</div>'),('“Io l’ho trovato.”','“Ik heb iets beters.”'),('spero tutto bene','hoop dat het goed gaat'),('“Mi annoio.”','“Ik verveel me.”'),
 ('Da quando vi siete lasciati ti ha scritto “mi<br>sei venuta in mente” nove volte. Non sta<br>pensando a sé stesso, Giulia.','Sinds het uit is stuurde hij negen keer<br>“moest ineens aan je denken”. Hij werkt niet<br>aan zichzelf, Sanne.'),
 ('Giorni in cui l’hai<br>superato: 0.',H('Dagen dat je over','hem heen was: 0.')),
 ('Hai scritto “l’ho superata” 41 volte. Poi,<br>all’una di notte, mi hai caricato tutta la chat<br>per sicurezza.','Je typte 41 keer “ik ben over je heen”. Daarna<br>uploadde je hem om 1 uur ’s nachts, voor de<br>zekerheid.')],tc(ell(213,102,58,80,-6,'none')))
# ---------- 3
def typ(t,t0=616,t1=672):
 n=len(t);return [[round(t0+(t1-t0)*i/(n-1)),t[:i+1]] for i in range(n)]
def f3():
 a='je hoeft niet te praten, app alleen ff<br>of je thuis bent'
 g='letter-spacing:-.3px;color:#1d1a17;white-space:nowrap;transform-origin:0 50%">buonanotte ❤️'
 def fn(s):
  assert s.count(g)==3;s=s.replace(g,g.replace('buonanotte','slaap lekker'))
  s,k=re.subn(r'(?m)^const TY=.*$',lambda m:'const TY='+arr(typ('je had gelijk'))+';',s);assert k==1
  s,k=re.subn(r'(?s)function sug\(s\)\{.*?\n(?=let SG)',lambda m:"function sug(s){if(!s)return['Ik','Hoi','Ja'];if(s=='je ')return['bent','had','hebt'];if(s.endsWith(' '))return['gelijk','het','een'];const w=s.split(' ').pop();if(s.length<=2)return[q(w),'je','ja'];if(s.length<=6)return[q(w),'had','heb'];return[q(w),'gelijk','geluk']}\n",s);assert k==1
  return tc(TC3)(s)
 build('IT_3_toxic-man','NL_3_toxic-man',{NL+'/tools/reiger.jpg':'couple.jpg'},
 [['E','ben je boos op me?'],['','nee'],['E','zeker?'],['','ja'],['E',a],['','moet je deze reiger zien haha'],['E','een reiger, jesse.'],['E','er staat soep voor je deur'],['','oke thanks'],['E','slaap lekker ❤️'],['E','slaap lekker ❤️'],['E','ben je boos op me?']],
 ['zeker?',a,'slaap lekker ❤️'],'Emma',
 ['187.412 berichten lezen','Emma leren kennen','“ben je boos op me?” tellen','Nog steeds aan het tellen','Jesse leren kennen','Haar lap tekst van 02:00 lezen','Jesses antwoord lezen','Dat was het hele antwoord','De reiger bekijken','De soep zoeken','Elke “slaap lekker” tellen','Die van Jesse tellen','Zoeken wie er toxic is','Kijken wie Emma op gelezen laat','Nog een keer checken','En nog een keer','Sorry, Jesse'],
 'WhatsApp-chat met Emma ❤️.txt','Ik die 187.412 privéberichten<br>met m’n vriendin exporteer om<br>van een AI te horen dat ik<br>degene ben die toxic is',
 [('“ce l’hai con me?”</div>','“ben je boos op me?”</div>'),('Volte che Elisa l’ha chiesto','Zo vaak vroeg Emma het'),('Volte che l’hai chiesto tu','Zo vaak vroeg jij het'),
 ('Te l’ha chiesto dal dentista, Matteo. Due<br>volte durante un film che stavate<br>guardando insieme. Hai risposto “no” 388<br>volte e mai “perché me lo chiedi?”.','Ze vroeg het bij de tandarts, Jesse. En twee<br>keer tijdens een film die jullie samen keken.<br>Jij zei 388 keer “nee” en vroeg nooit waarom<br>ze het bleef vragen.'),
 ('Hai smesso di dare la<br>buonanotte. Lei no.','Jij zei geen slaap lekker<br>meer. Zij wel.'),('47 notti di fila.','47 avonden op rij.'),('Alla 31ª ha aggiunto un punto di domanda.<br>Eri online.','Op avond 31 zette ze er een vraagteken<br>achter. Je was online.'),
 ('Ti ha scritto 212<br>parole alle 2 di notte.','<span style="font-size:32px">Ze stuurde 212 woorden<br>om 2 uur ’s nachts.</span>'),
 ('ehi lo so che è tardi e non voglio litigare, è che mi<br>sembra di essere l’unica ad accorgersi quando<br>qualcosa non va. tipo oggi ti ho chiesto di<br>domenica e mi hai mandato un cinghiale.<br>bellissimo il cinghiale. però volevo parlare di<br>domenica, e non devi risolvere niente, mi basta<br>sapere che ci sei…','hee ik weet dat het laat is en ik wil geen ruzie, maar<br>ik heb het gevoel dat ik de enige ben die merkt<br>wanneer het niet goed zit. zoals vandaag, ik vroeg<br>iets over zondag en jij stuurde een reiger. echt een<br>leuke reiger. maar ik wilde het over zondag hebben,<br>en je hoeft het niet op te lossen, ik wil gewoon<br>weten dat we dit samen doen…'),
 ('font-size:12.4px;line-height:16.1px;padding:5.5px 8px','font-size:12px;line-height:16.1px;padding:5.5px 8px'),
 ('Tu, alle 11:40','Jij, 11:40'),('scusa dormivo, ne<br>parliamo dopo?','sorry was in slaap<br>gevallen. straks?'),('Non dormivi. Hai mandato il cinghiale ad<br>altre quattro persone.','Je sliep niet. Je stuurde de reiger naar nog<br>vier mensen.'),
 ('font-size:41px;line-height:42px;-webkit-text-stroke:1px #1d1a17">Sei tu, Matteo.','font-size:33.5px;line-height:40px;-webkit-text-stroke:.9px #1d1a17">'+H('Het ligt aan jou, Jesse.')),
 ('Ho controllato due volte. Lei pensa di<br>essere lei il problema. L’ha pensato 388<br>volte.','Ik heb het twee keer gecheckt. Zij denkt dat<br>het aan haar ligt. Dat heeft ze al 388 keer<br>gedacht.'),
 ('Matteo ed Elisa: 187.412 messaggi e<br>una persona tossica','Jesse &amp; Emma: 187.412 berichten<br>en één toxic persoon'),('Il report di Ollie','Ollies rapport'),('avevi ragione tu</div>','je had gelijk</div>'),('left:158.5px;top:268px;width:186.5px','left:181px;top:268px;width:164px'),
 ('color:#111;white-space:nowrap">Elisa ❤️','color:#111;white-space:nowrap">Emma ❤️'),('>spazio<','>spatie<'),('>invio<','>return<'),('url(couple.jpg) -15px -35px/124px auto','url(couple.jpg) '+AV3),('object-position:50% 62%','object-position:50% 12%')],fn)
AV3='-15px -41px/160px auto';TC3=ell(96,69,43,56,3)
# ---------- 7
def f7():
 V=N+'/v29-fights-man/src/'
 def fn(s):
  m='niet boos worden';T=typ(m,616,675);ty=[[f,t,t[-1],f+3] for f,t in T]
  s,k=re.subn(r'(?m)^ ty:\[\[.*$',lambda _:' ty:'+arr(ty)+',',s);assert k==1
  sg={'':['Ik','Hoi','Ja']}
  for _,t in T:
   w=t.split(' ')[-1];q='“'+w+'”'
   if t.startswith('niet boos '):sg[t]=['worden','op','he'] if w=='' else [q,'worden','word']
   elif t.startswith('niet '):sg[t]=['boos','zo','meer'] if w=='' else [q,'boos','boot' if len(w)>2 else 'bij']
   else:sg[t]=[q,'niet','nee' if len(w)<3 else 'niets']
  s,k=re.subn(r'(?ms)^ sg:\{.*?\]\},\n',lambda _:' sg:'+json.dumps(sg,ensure_ascii=False)+',\n',s);assert k==1
  s,k=re.subn(r"\$\('wav'\)\.style\.backgroundSize=.*?;\$\('wav'\)\.style\.backgroundPosition=WA\.av\.pos;","$('wav').style.background='url(her.jpg) center/cover';",s);assert k==1
  return tc(ell(58,61,38,52,10))(s)
 build('IT_7_fights-man','NL_7_fights-man',{V+'couple.jpg':'couple.jpg',V+'her.jpg':'her.jpg'},
 [['B','je zei 5 minuten'],['','het zijn er 4'],['B','ik VOEL dat het er 5 zijn'],['','oke'],['B','oke.'],['','is dat een punt'],['B','je weet wat het is'],['','ik heb de afwas gedaan'],['B','je hebt ÉÉN bord gedaan'],['','denk aan jou in dat jurkje 🔥'],['B','…'],['','heb je de kip al ontdooid']],
 ['het zijn er 4','oke.','je weet wat het is','denk aan jou in dat jurkje 🔥','heb je de kip al ontdooid'],'Roos',
 ['118.340 berichten lezen','Roos leren kennen','Max leren kennen','Zaak 1 van 1.581 openen','Zaak 2, de afwas','Zaak 3, ook de afwas','De vaatwasser verhoren','De spannende appjes lezen','Waarom is er een kip?','Verder lezen over de kip','Een winnaar zoeken','Niemand won','De eerste getuige oproepen','“oke” bestuderen','“oke.” bestuderen','Tot een vonnis komen','Iedereen opstaan'],
 'WhatsApp-chat met Roos.txt','Ik die m’n privacy,<br>m’n waardigheid en het vertrouwen<br>van m’n vriendin inlever voor<br>6 pagina’s over onze relatie',
 [('⚖️ Tommi<br>contro Camilla','⚖️ Max<br>tegen Roos'),('Litigi a verbale','Ruzies in het dossier'),('Litigi vinti da qualcuno','Ruzies die iemand won'),
 ('Mai letta una coppia con più cause in corso.<br>Quella per una forchetta è durata nove<br>giorni ed è finita in parità.','Ik heb nog nooit een relatie met zoveel<br>rechtszaken gelezen. Eén ruzie over een<br>vork duurde negen dagen en eindigde in<br>gelijkspel.'),
 ('Camilla secondo<br>Camilla','Roos, volgens<br>Roos'),('io sono<br>tranquillissima','ik ben echt zó<br>makkelijk'),('214 reclami.','214 klachten.'),('left:10px;top:8px;font-size:53px','left:10px;top:8px;font-size:50px'),
 ('width:93px;height:28px;border-radius:7px;','height:28px;padding:0 9px;border-radius:7px;'),('respiri forte','je ademt zo hard'),('width:130px;height:28px;','height:28px;padding:0 7px;'),('Ore 3 di notte','Ingediend om 03:00'),
 ('width:117px;height:28px;border-radius:7px;','height:28px;padding:0 9px;border-radius:7px;'),('hai scritto “ok.”','je zei “oke”'),('width:97px;height:28px;','height:28px;padding:0 7px;'),('In appello','In hoger beroep'),
 ('L’ha detto 31 volte, di solito subito prima di<br>un reclamo.','Ze zei het 31 keer, meestal vlak voordat ze<br>een klacht indiende.'),
 ('Tommi, sabato, 23:02','Max, zaterdag 23:02'),('transform-origin:100% 50%">ti penso con quel vestito 🔥','transform-origin:100% 50%">denk aan jou in dat jurkje 🔥'),('transform-origin:100% 50%">hai scongelato il pollo?','transform-origin:100% 50%">heb je de kip al ontdooid'),('font-size:14.500px">Camilla</div>','font-size:14.500px">Roos</div>'),
 ('NON puoi mandarmi 🔥<br>e poi chiedermi se<br>ho scongelato il pollo','je kan me NIET eerst 🔥<br>sturen en dan vragen of<br>ik de kip heb ontdooid'),('COLPEVOLE','SCHULDIG'),
 ('Il pollo non è stato scongelato. Il vestito è<br>rimasto nell’armadio. Nessun superstite.','De kip is niet ontdooid. Het jurkje bleef in<br>de kast. Er waren geen overlevenden.'),
 ('Nessun altro<br>vi prenderebbe.',H('Niemand anders zou het','met jullie uithouden.')),('font-size:35px;line-height:33.5px','font-size:33px;line-height:33.5px'),
 ('Reperto A, cerchiato. Lui ne va fiero. Lei sta<br>preparando l’appello.','Bewijsstuk A, omcirkeld. Hij is er trots op.<br>Zij werkt aan het hoger beroep.'),
 ("name:'Camilla ❤️'","name:'Roos ❤️'"),('Tommi e Camilla: la coppia più<br>processata della storia','Max &amp; Roos: de relatie met de<br>meeste rechtszaken ooit'),('Il report di Ollie','Ollies rapport'),('height:60px;background:linear-gradient(rgba(240,235,230,.92),rgba(240,235,230,0))','height:104px;background:linear-gradient(rgba(240,235,230,.95) 0,rgba(240,235,230,.86) 72%,rgba(240,235,230,0))'),("msg:'non ti arrabbiare', bw:196","msg:'niet boos worden', bw:206"),("space:'spazio',ret:'invio'","space:'spatie',ret:'return'")],fn)
for f in(f5,f6,f2,f3,f7):
    if len(sys.argv)<2 or f.__name__[1] in sys.argv[1:]:f();print(f.__name__,'ok')

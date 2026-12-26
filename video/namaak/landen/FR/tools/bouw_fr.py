# Maakt de acht FR-versies uit de Italiaanse bronnen. Schil = IT_7 (upload, lader, WhatsApp-scherm), rapportpagina's = IT_<nr>. Elke vervanging moet precies raak zijn.
# gebruik: python3 bouw_fr.py [nr ...]
import re,os,shutil,sys,json,glob
N='/home/claude/ollie-ad-assets/video/namaak';LD=N+'/landen';FR=LD+'/FR'
NN='\u202f';NB='\xa0'
def nb(s):
    s=re.sub(r'(?<=\d) (?=\d{3}(?!\d))',NN,s);s=re.sub(r'« ','«'+NB,s);s=re.sub(r' (?=[»?!:])',NB,s);s=re.sub(r'(?<=\d) h\b',NB+'h',s);s=re.sub(r'(?<=\xa0h) (?=\d)',NB,s);return s
def arr(L):return json.dumps(L,ensure_ascii=False)
F=[313,341,345,349,353,357,361,365,368,372,376,380,384,388,392,396,400]
FIT='''function fit(){document.querySelectorAll('#rp [data-w]').forEach(e=>{const w=+e.dataset.w,z=parseFloat(getComputedStyle(e).fontSize);if(e.offsetWidth>w)e.style.fontSize=(z*w/e.offsetWidth)+'px'});document.querySelectorAll('#rp .yc').forEach(e=>{const c=e.previousElementSibling;e.style.left=(c.offsetLeft+c.offsetWidth+9)+'px'});['r1','r2'].forEach(i=>{const r=$(i);if(r){const[a,b]=r.children;b.style.left=(a.offsetLeft+a.offsetWidth+9)+'px'}});for(const i of['co','nw']){const c=$(i);if(c&&c.firstElementChild){const h=c.firstElementChild;c.style.width=(h.offsetLeft*2+h.offsetWidth)+'px'}}W1=$('h1')?$('h1').offsetWidth+9:0;W2=$('h2')?$('h2').offsetWidth+9:0}let W1=0,W2=0;
'''
H=lambda a,b=None:f'<span id="h1">{a}</span>'+(f'<br><span id="h2">{b}</span>' if b else '')
def ell(cx,cy,rx,ry,r):return f'<ellipse id="tc" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" stroke="#e2162f" stroke-width="4.200" fill="none" transform="rotate({r} {cx} {cy})"/>'
S7=open(glob.glob(LD+'/IT/IT_7_*/src/ad.html')[0]).read()
def build(nr,verhaal,total,hook,label,small,color,chat,hi,st,rep,tc,photo,wa=None,h5=False):
    it=glob.glob(f'{LD}/IT/IT_{nr}_*/src')[0];d=f'{FR}/FR_{nr}_{verhaal}';shutil.rmtree(d+'/src',ignore_errors=True);os.makedirs(d+'/out',exist_ok=True);os.makedirs(d+'/src')
    shutil.copytree(it+'/fonts',d+'/src/fonts')
    for a,b in photo.items():shutil.copy(a,f'{d}/src/{b}')
    s=S7
    def R(a,b,n=1):
        nonlocal s
        b=nb(b);assert s.count(a)==n,(nr,a[:80],s.count(a));s=s.replace(a,b)
    def X(p,b,fl=re.S):
        nonlocal s
        s,k=re.subn(p,lambda m:b,s,flags=fl);assert k==1,(nr,p,k)
    # rapportpagina's van IT_<nr>
    src=open(it+'/ad.html').read()
    def blk(t):
        i=t.index('const PG=[');j=min(x for x in(t.find('/* What',i),t.find('/* WA-BEGIN js',i),t.find('function place(',i)) if x>0);return i,j
    i,j=blk(src);pg=src[i:j]
    m=re.search(r'(?m)^const BV=.*$',src)
    if m:pg=m[0]+'\n'+pg
    i,j=blk(s);s=s[:i]+pg+s[j:]
    # vaste teksten
    X(r'<html lang="it">','<html lang="fr">')
    X(r'(?<=id="hook">).*?(?=</div>)',nb(hook));R('Molla qui la chat','Dépose ta conversation ici');R('o clicca per sceglierla','ou clique pour la choisir');R('Segnale forte','Signal fort');R('Continua →','Continuer →')
    X(r'(?<=class="lb">).*?(?=</div>)',label);R('Il tuo report è pronto','Ton rapport est prêt');R('Leggi il report →','Lire le rapport →')
    R('Ogni chat nasconde<br>una storia.','Chaque conversation<br>cache une histoire.');R('Indaga sulla tua.','À toi d’enquêter.')
    R('Invio in corso…','Envoi…');R('Controllo dei messaggi…','Vérification des messages…');R('Pagina ${n} di 6','Page ${n} sur 6')
    s=s.replace("toLocaleString('de-DE')","toLocaleString('de-DE').replace('.','\\u202f')")
    kfs=[[197,0],[200,.01137],[204,.1947],[210,.4319],[220,.7295],[230,.9125],[236,.9718],[240,.9924],[243,.999],[245,1]]
    X(r'\[\[197,0\].*?\[245,118340\]\]',arr([[a,round(b*total)] for a,b in kfs]))
    # lader
    X(r'(?m)^const L=.*$','const L='+arr([[a,nb(t)] for a,t in chat])+';const LP=46.65,RP=35.05,XL=15.4,xl=t=>(t.split("<br>").length-1)*XL;',re.M)
    X(r'(?m)^const HI=.*$','const HI='+arr([nb(t) for t in hi])+';',re.M);assert all(any(t==y for _,y in chat) for t in hi),hi
    X(r'(?m)^const PER=.*$','const PER=L.reduce((a,[n,t])=>a+(n?LP:RP)+xl(t),0);',re.M)
    X(r'(?m)^const ST=.*$','const ST='+arr([[f,nb(t)+'…'] for f,t in zip(F,st)])+';',re.M);assert len(st)==17
    R('<small>Camilla</small>',f'<small>{small}</small>')
    R("MS.push([d,Y,n?35.5:24.5,HI.includes(t)]);Y+=n?46:35}","MS.push([d,Y,(n?39:27)+xl(t),HI.includes(t)]);Y+=(n?LP:RP)+xl(t)}")
    R('color:#ee6fae}','color:'+color+'}');R('.m.r{right:37px;border-radius:11px}.m.l{left:30px}','.m.r{right:33.3px;border-radius:9px}.m.l{left:33.3px}')
    R('font-size:13.05px;line-height:15px;white-space:nowrap;padding:4.5px 9px 5px}','font-size:13.05px;line-height:15.4px;white-space:nowrap;padding:6px 10.5px 6px;letter-spacing:-.02px}')
    R('PER-6+(f<=340?(f-313)*3.63:106.5+(f-341)*16.58)','PER-4.25+(f<=340?(f-313)*3.655:107.25+(f-341)*16.727)')
    R('height:186px;overflow:hidden;-webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 12%,#000 86%,transparent 100%)','height:189px;overflow:hidden;-webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 16%,#000 93%,transparent 100%)')
    # upload en hook
    R('font-size:20.15px;letter-spacing:-.55px;line-height:26.3px',f'font-size:20.5px;letter-spacing:-.5px;line-height:26.3px')
    if h5:R('</style>','#hook{margin-top:-26.3px}</style>')
    R('top:17px;text-align:center;font-size:19.6px;font-weight:700;letter-spacing:-.45px','top:15px;text-align:center;font-size:22.4px;font-weight:700;letter-spacing:-.45px')
    X(r'(?m)^#file \.lb\{.*$','#file .lb{position:absolute;left:28.5px;top:85px;padding:0 5px;background:#2f6fdc;color:#fff;font-size:10.5px;line-height:17px;font-weight:600;border-radius:3px;white-space:nowrap;transform-origin:0 50%}',re.M)
    R('[[133,372],[137,300],[141,255],[146,222],[152,196],[160,180],[166,182],[172,190]]','[[133,388],[137,306],[141,262],[146,225],[152,196],[160,180],[168,179],[172,184]]')
    R('[[133,395],[137,380],[141,366],[146,357],[152,342],[160,330],[166,340],[172,362]]','[[133,450],[136,428],[140,395],[144,377],[148,362],[152,352],[160,343],[168,342],[172,350]]')
    R('[[133,1],[160,1],[166,.6],[172,.18]]','[[133,1],[168,1],[172,.38],[174,.18]]');R('[[166,1],[173,.25],[175,0]]','[[168,1],[172,.35],[174,0]]')
    R('const over=f>=152','const over=f>=154');R("f<152?'block':'none';$('bx1').style.opacity=1;if(f>=152&&f<164)","f<154?'block':'none';$('bx1').style.opacity=1;if(f>=154&&f<167)");R('[[152,1],[164,0]]','[[154,1],[167,0]]')
    R("f>=176&&f<197?","f>=176&&f<199?");R("f>=197?'block'","f>=199?'block'")
    R("F.style.opacity=fo;","F.style.opacity=fo;F.lastElementChild.style.transform=`rotate(${kf(f,[[140,1],[152,-3.8]])}deg)`;")
    R("(big?50:40)+'px'","'61px'");R("(big?38:48)+'px'","'35px'");s=s.replace('${big?38:31}','42')
    R('font-size:25px;font-weight:700;letter-spacing:-.5px">Ton rapport','font-size:28px;font-weight:700;letter-spacing:-.6px">Ton rapport');R('left:86px;top:164px;width:188px','left:92.5px;top:164px;width:175px')
    if nr>6:R("const fmt2=n=>Math.round(n).toLocaleString('de-DE').replace('.','\\u202f')","const fmt2=n=>Math.round(n).toLocaleString('de-DE').replace('.','\\u00a0')")
    R('</style></head><body>','</style></head><body><div style="position:absolute;opacity:0;font:500 20px Gara">« é »</div>')
    R('font-size:15.3px;line-height:22px','font-size:15.8px;line-height:22px');R('.lab{position:absolute;font-size:14px','.lab{position:absolute;font-size:14.9px');R('right:0;top:6px;font-size:11px','right:0;top:5px;font-size:11.8px');R('letter-spacing:-.4px;font-size:35px;line-height:33px','letter-spacing:-.4px;font-size:36.5px;line-height:33px')
    # rapport
    R("$('rp').innerHTML=PG[k][1];CUR=k}","$('rp').innerHTML=PG[k][1];CUR=k;fit()}");R('let CUR=-1;',FIT+'let CUR=-1;')
    s=re.sub(r"(\$\('y1'\)\.style\.width=)[\d.]+\*",r'\1W1*',s);s=re.sub(r"(\$\('y2'\)\.style\.width=)[\d.]+\*",r'\1W2*',s)
    for r in rep:R(*r)
    X(r'<ellipse id="tc".*?/>',tc)
    if wa:
        X(r'const WA=\{.*?\n\};',WAJS(wa))
        R("['qwertyuiop',6,35.3,30.2,48],['asdfghjkl',19,36.56,29.5,98],['zxcvbnm',65.7,33.55,27,148]","['azertyuiop',6,35.3,30.2,48],['qsdfghjklm',6,35.3,30.2,98],['wxcvbn’',65.4,33.55,27,148]")
        R('function wkbd(sg,key){let h=','function wkbd(sg,key,up){let h=');R("${w}px\">${c}</div>`;if(dn)","${w}px\">${up?c.toUpperCase():c}</div>`;if(dn)")
        R('<div class="wk g" style="left:6px;top:148px;width:41px">','<div class="wk${up?\'\':\' g\'}" style="left:6px;top:148px;width:41px">')
        R("wkbd(WA.sg[s]||['','',''],key)","wkbd(WA.sg[s]||['','',''],key,!s)")
        R("!(f>=WA.curoff[0]&&f<WA.curoff[1])","!WA.curoff.some(([a,b])=>f>=a&&f<b)");R('color:#6f6f73">online</div>','color:#6f6f73">en ligne</div>')
        R("$('wav').style.backgroundSize=WA.av.size;$('wav').style.backgroundPosition=WA.av.pos;","$('wav').style.background=WA.av;")
        # 'win' bestond dubbel (lader en invoerveld), daardoor groeide het invoerveld niet mee tijdens het typen
        R('class="wgl" id="win"','class="wgl" id="wiw"');R("$('win').style.width","$('wiw').style.width")
        R("$('wgo').style.opacity=f>=WA.press&&f<WA.sent?kf(f,[[WA.press,.85],[WA.sent-1,.6]]):1;","$('wgo').style.filter=f>=WA.press&&f<WA.sent+6?`brightness(${kf(f,[[WA.press,.9],[WA.press+2,.84],[WA.sent+2,.84],[WA.sent+6,1]])})`:'none';")
        R("[[WA.sent,0],[WA.sent+1,.25],[WA.sent+3,1]]","[[WA.sent,0],[WA.sent+1,.5],[WA.sent+2,1]]")
        R('height:60px;background:linear-gradient(rgba(240,235,230,.92),rgba(240,235,230,0))','height:104px;background:linear-gradient(rgba(240,235,230,.92) 0,rgba(240,235,230,.8) 70%,rgba(240,235,230,0))')
    else:
        s=re.sub(r'<!-- WA-BEGIN html.*?<!-- WA-END html -->','<div class="sc" id="sI"></div>',s,flags=re.S);s=re.sub(r'/\* WA-BEGIN css.*?WA-END css \*/','',s,flags=re.S);s=re.sub(r'/\* WA-BEGIN js.*?WA-END js \*/','',s,flags=re.S)
        R("else if(f<732){show('sI');im(f)}\n","");R('[[777,0],[781,1]]','[[653,0],[655,1]]');R('[[808,0],[812,1]]','[[684,0],[686,1]]')
    open(d+'/src/ad.html','w').write(s);print(nr,'ok')
def WAJS(w):
    S=w['sent'];sc=[[S-1,0],[S,3],[S+1,10],[S+2,18],[S+3,25],[S+4,31],[S+5,35],[S+6,38],[S+7,40],[S+8,41]]
    return 'const WA='+arr(dict(name=w['name'],av=w['av'],title=nb(w['title']),sub='Le rapport d’Ollie',phpos=w['ph'],msg=w['msg'],bw=w['bw'],cur=609,ty=w['ty'],sg=w['sg'],press=S-5,sent=S,scroll=sc,tick1=S+6,tick2=S+27,curoff=[[S+17,S+32],[S+47,S+62]],keys=dict(space='espace',ret='retour')))+';'
q=lambda t:'“'+t+'”'
G0=['Je','Tu','Oui'];SP=['pas','que','bien']
SIT='Moi qui sacrifie ma vie privée,<br>ma dignité et '
# ---------- 3
def f3():
 bn='bonne nuit ❤️'
 build(3,'toxic-man',187412,'Moi qui donne 187 412 messages<br>privés avec ma meuf à une IA<br>juste pour l’entendre dire<br>que je suis toxique','Discussion WhatsApp avec Emma ❤️.txt','Emma','#57d3a8',
 [['E','tu m’en veux ?'],['','non'],['E','sûr ?'],['','oui'],['E','t’es pas obligé de parler, dis moi juste<br>si t’es rentré'],['','regarde ce raton laveur mdr'],['E','un raton laveur, théo.'],['E','je t’ai laissé des lasagnes devant ta<br>porte'],['','ok merci'],['E',bn],['E',bn],['E','tu m’en veux ?']],
 ['tu m’en veux ?','sûr ?','t’es pas obligé de parler, dis moi juste<br>si t’es rentré','un raton laveur, théo.',bn],
 ['Je lis 187 412 messages','Je découvre Emma','Je compte les « tu m’en veux ? »','Je compte toujours','Je découvre Théo','Je lis le pavé de 2 h du mat','Je lis la réponse de Théo','C’était toute la réponse','Je regarde le raton laveur','Je trouve les lasagnes','Je compte les « bonne nuit »','Je compte ceux de Théo','Je cherche qui est toxique','Je vois qui a mis un vu à Emma','Je revérifie','Je re-revérifie','Désolé, Théo'],
 [('“ce l’hai con me?”</div>','« tu m’en veux ? »</div>'),('Volte che Elisa l’ha chiesto','Nombre de fois où Emma l’a demandé'),('Volte che l’hai chiesto tu','Nombre de fois où tu l’as demandé'),
 ('Te l’ha chiesto dal dentista, Matteo. Due<br>volte durante un film che stavate<br>guardando insieme. Hai risposto “no” 388<br>volte e mai “perché me lo chiedi?”.','Elle l’a demandé chez le dentiste, Théo.<br>Deux fois pendant un film que vous<br>regardiez ensemble. Tu as répondu « non »<br>388 fois, sans jamais demander pourquoi.'),
 ('Hai smesso di dare la<br>buonanotte. Lei no.','Tu as arrêté de dire<br>bonne nuit. Pas elle.'),('buonanotte ❤️',bn,3),('width:188px;height:50px','height:50px;padding-right:16px',3),
 ('font-size:34px;line-height:36px;-webkit-text-stroke:.9px #1d1a17">47 notti di fila.','font-size:44px;line-height:38px;-webkit-text-stroke:1.1px #1d1a17" data-w="284">47 soirs d’affilée.'),('top:345px;width:247px;height:50px','top:346px;width:247px;height:54px'),
 ('top:417px">Alla 31ª ha aggiunto un punto di domanda.<br>Eri online.','top:418px">Le 31<sup style="font-size:.66em;line-height:0">e</sup> soir, elle a ajouté un point<br>d’interrogation. Tu étais en ligne.'),
 ('Ti ha scritto 212<br>parole alle 2 di notte.','Elle t’a écrit 212 mots<br>à 2 h du matin.'),
 ('ehi lo so che è tardi e non voglio litigare, è che mi<br>sembra di essere l’unica ad accorgersi quando<br>qualcosa non va. tipo oggi ti ho chiesto di<br>domenica e mi hai mandato un cinghiale.<br>bellissimo il cinghiale. però volevo parlare di<br>domenica, e non devi risolvere niente, mi basta<br>sapere che ci sei…','coucou je sais qu’il est tard et je veux pas lancer<br>une dispute, c’est juste que j’ai l’impression d’être<br>la seule à voir quand ça va pas. genre aujourd’hui<br>je t’ai parlé de dimanche et tu m’as envoyé un<br>raton laveur. je l’adore le raton laveur. mais je<br>voulais parler de dimanche, et t’as rien à réparer,<br>j’ai juste besoin de savoir que t’es avec moi…'),
 ('Tu, alle 11:40','Toi, 11 h 40'),('height:81px;border-radius:14px;background:#d9fdd3;font-size:23px;line-height:31px','height:87px;border-radius:14px;background:#d9fdd3;font-size:25px;line-height:33px'),('scusa dormivo, ne<br>parliamo dopo?','dsl je dormais.<br>plus tard ?'),('top:431px">Non dormivi. Hai mandato il cinghiale ad<br>altre quattro persone.','top:437px">Tu ne dormais pas. Tu as envoyé le raton<br>laveur à quatre autres personnes.'),
 ('font-size:41px;line-height:42px;-webkit-text-stroke:1px #1d1a17">Sei tu, Matteo.','font-size:45px;line-height:40px;-webkit-text-stroke:1px #1d1a17">'+H('C’est toi, Théo.')),
 ('Ho controllato due volte. Lei pensa di<br>essere lei il problema. L’ha pensato 388<br>volte.','Le toxique, oui. J’ai vérifié deux fois. Elle<br>croit que c’est elle. Elle l’a cru 388 fois.')],
 ell(127,88,51,76,-4),{N+'/v30-toxic-man/src/couple.jpg':'couple.jpg'},
 dict(name='Emma ❤️',av='url(couple.jpg) -57px -25px/114px auto',title='Théo et Emma : 187 412 messages et<br>une personne toxique',ph='50% 62%',msg='T’avais raison',bw=176,sent=682,
 ty=[[616,'T','t',619],[619,'T’','’',621],[621,'T’a','a',624],[626,'T’av','v',629],[631,'T’ava','a',633],[635,'T’avai','i',637],[638,'T’avais','s',641],[642,'T’avais ',' ',645],[645,'T’avais r','r',648],[649,'T’avais ra','a',652],[654,'T’avais rai','i',656],[657,'T’avais rais','s',660],[660,'T’avais raiso','o',662],[664,'T’avais raison','n',667]],
 sg={'':G0,'T':[q('T'),'T’avais','tu'],'T’':[q('T’'),'T’avais','t’es'],'T’a':[q('T’a'),'T’avais','t’as'],'T’av':[q('T’av'),'T’avais','t’avoue'],'T’ava':[q('T’ava'),'T’avais',''],'T’avai':[q('T’avai'),'T’avais',''],'T’avais':[q('T’avais'),'T’avais',''],'T’avais ':SP,'T’avais r':[q('r'),'raison','rapport'],'T’avais ra':[q('ra'),'raison','rapport'],**{'T’avais '+w:[q(w),'raison',''] for w in('rai','rais','raiso','raison')}}))
# ---------- 4
def f4():
 build(4,'im-fine',187412,'Moi qui donne 187 412 messages<br>privés avec mon mec à une IA<br>juste pour l’entendre dire<br>que je suis toxique','Discussion WhatsApp avec Ben 🐻.txt','Ben','#6ea4ee',
 [['B','ça va nous deux ?'],['','tout va bien'],['B','ah cool !'],['','ah cool ???'],['B','je peux sortir avec les gars vendredi ?'],['','fais ce que tu veux'],['B','merci bébé !!'],['','incroyable'],['B','j’ai fait quoi ?'],['','si tu sais pas je vais pas te le dire'],['B','pardon 😭'],['','c’est qui sarah'],['B','ma sœur']],
 ['tout va bien','ah cool ???','fais ce que tu veux','incroyable','si tu sais pas je vais pas te le dire','c’est qui sarah'],
 ['Je lis 187 412 messages','Je découvre Ben','Je décode « tout va bien »','Tout n’allait pas bien','Je décode « fais ce que tu veux »','Ben, ne fais pas ce que tu veux','Je corrige les tests secrets','J’enquête sur Sarah','C’est sa sœur','Je découvre Laura','Je lis les excuses de Ben','Toutes les 91','Je cherche ce qu’il a fait','Il n’a rien fait','Je cherche qui est toxique','Je revérifie','Désolé, Laura'],
 [('“non ho niente”</div>','« tout va bien »</div>'),('Volte che l’hai scritto','Nombre de fois où tu l’as dit'),('Volte che era vero','Nombre de fois où c’était vrai'),
 ('Una delle due eri sotto anestesia, Marti. La<br>conto lo stesso perché sembravi felice.','Une des deux, tu étais sous anesthésie,<br>Laura. Je la compte quand même, tu avais<br>l’air heureuse.'),
 ('Gli esami che Lollo<br>non sapeva di dare','Les tests que Ben<br>passait sans le savoir'),('“fai come vuoi”','« fais ce que tu veux »'),('“non ho fame”','« j’ai pas faim »'),('“niente regali”','« pas de cadeau »'),('50% 50%">4</div>','50% 50%">0</div>',3),
 ('Non ti ha fatto il regalo. Glielo avevi detto<br>tu, per iscritto, con lo smile. Quello smile lo<br>sta pagando da dicembre.','Il ne t’a pas fait de cadeau. Tu le lui avais<br>demandé, par écrit, avec un smiley. Ce<br>smiley, il le paie depuis Noël.'),
 ('Le ultime<br>scuse di Lollo','Les dernières<br>excuses de Ben'),('scusa per quello<br>che ho fatto<br>nel tuo sogno','pardon pour<br>ce que j’ai fait<br>dans ton rêve'),
 ('font-size:41px;line-height:40px;-webkit-text-stroke:1px #1d1a17">2 giorni di muso.','font-size:41px;line-height:40px;-webkit-text-stroke:1px #1d1a17" data-w="270">Tu as boudé 2 jours.'),
 ('Ti ha chiesto cos’aveva fatto e tu: “lo sai<br>benissimo”. Non lo sapeva. Era un sogno, e<br>ti ha portato i fiori lo stesso.','Il a demandé ce qu’il avait fait. Tu as<br>répondu « tu sais très bien ». Il ne savait<br>pas. C’était un rêve, et il a quand même<br>apporté des fleurs.'),('class="p" style="top:397px"','class="p" style="top:390px"'),
 ('>Sei tu, Marti.','>'+H('C’est toi, Laura.')),('Ho letto tutto come fossi il tuo avvocato.<br>Vorrei passare dall’altra parte.','La toxique, oui. J’ai tout lu comme si j’étais<br>ton avocat. J’aimerais changer de camp.')],
 ell(100,132,50,70,2),{N+'/v27-im-fine/src/couple.jpg':'couple.jpg'},
 dict(name='Ben 🐻',av='url(couple.jpg) -44px -3px/92px auto',title='Laura et Ben : 187 412 messages et<br>une personne toxique',ph='50% 60%',msg='Tout va bien.',bw=170,sent=682,
 ty=[[616,'T','t',619],[619,'To','o',621],[621,'Tou','u',624],[626,'Tout','t',629],[631,'Tout ',' ',634],[636,'Tout v','v',639],[639,'Tout va','a',642],[643,'Tout va ',' ',646],[646,'Tout va b','b',649],[650,'Tout va bi','i',653],[655,'Tout va bie','e',657],[658,'Tout va bien','n',660],[661,'Tout va bien.','',662]],
 sg={'':G0,'T':[q('T'),'Tout','tu'],'To':[q('To'),'Tout',''],'Tou':[q('Tou'),'Tout','tous'],'Tout':[q('Tout'),'Tout','toute'],'Tout ':SP,'Tout v':[q('v'),'va','vas'],'Tout va':[q('va'),'va','vas'],'Tout va ':SP,**{'Tout va '+w:[q(w),'bien','bien'] for w in('b','bi','bie')},'Tout va bien':[q('bien'),'bien',''],'Tout va bien.':[q('bien.'),'bien','']}))
# ---------- 5
CR=SIT+'la confiance<br>de mon crush<br>pour une traduction de 8 mois<br>de signaux contradictoires'
def f5():
 c='ma coloc est pas là du week-end 👀'
 build(5,'fridge-space',41206,CR,'Discussion WhatsApp avec Zoé 🎸.txt','Zoé','#ee6fc0',
 [['T',c],['','cool, plus de place dans le frigo 😂'],['T','…ouais'],['T','j’ai rêvé de toi'],['','j’étais encore un chien ?'],['T','non nathan'],['T','ça caille ici'],['','mets un pull'],['T','tu serais le mec parfait'],['','haha merci, pour qui ?'],['T','bonne nuit nathan.']],
 [c,'j’ai rêvé de toi','ça caille ici','tu serais le mec parfait','bonne nuit nathan.'],
 ['Je lis 41 206 messages','Je découvre Zoé','Je surligne les messages de 23 h','Je décode le 👀','Ça veut dire « viens »','Je lis la réponse de Nathan','De la place dans le frigo ?','Je découvre Nathan','Oh non, Nathan','Je décode « ça caille ici »','Il a répondu « mets un pull »','Je compte les signaux','Je compte ceux qu’il a vus','Toujours zéro','Je vérifie que Nathan va bien','Je revérifie, c’est grave','Désolé, Nathan'],
 [('Bea, tradotta','Zoé, traduite'),('>23:48<','>23 h 48<'),('font-size:28px;line-height:35px','font-size:26.6px;line-height:35px'),('la coinquilina è via<br>tutto il weekend 👀','ma coloc est pas<br>là du week-end 👀'),
 ('font-size:35px;line-height:38px;-webkit-text-stroke:.9px #1d1a17">“Vieni qui, Nico.”','font-size:42px;line-height:38px;-webkit-text-stroke:1px #1d1a17" data-w="272">« Viens, Nathan. »'),
 ('top:321px">che freddo qui','top:321px">ça caille ici'),('“Abbracciami.”','« Réchauffe-moi. »'),('ti ho sognato</div>','j’ai rêvé de toi</div>'),('“Chiedimi.”','« Tu me plais. »'),
 ('Nico, nessuno ha mai mandato 👀 per<br>parlare di metri quadri. Non ti stava<br>raccontando della coinquilina.','Nathan, personne n’a jamais envoyé 👀 pour<br>parler de mètres carrés. Elle ne te parlait<br>pas de sa coloc.'),
 ('La tua risposta, Nico','Ta réponse, Nathan'),('height:166px;border-radius:15px;background:#d9fdd3;font-size:33px;line-height:45px;padding:14px 24px','height:158px;border-radius:15px;background:#d9fdd3;font-size:33px;line-height:43px;padding:14px 22px'),('grande,<br>più spazio<br>in frigo 😂','cool, plus de<br>place dans<br>le frigo 😂'),
 ('left:108px;top:282px;width:204px;height:56px','left:127px;top:309px;width:106px;height:55px'),('NON COLTO','RATÉ'),('top:407px">Bea sta scrivendo…','top:398px">Zoé écrit…'),('top:435px">Bea ha smesso di scrivere.','top:427px">Zoé n’écrit plus.'),
 ('top:475px">Ha scritto per quattro minuti e ha mandato<br>“…già”. Ho letto divorzi con più speranza.','top:466px">Elle a écrit pendant quatre minutes, pour<br>envoyer « …ouais ». J’ai lu des divorces plus<br>optimistes.'),
 ('8 mesi di segnali</div>','8 mois de signaux</div>'),('Bea ne ha mandati','Zoé en a envoyé'),('Tu ne hai visti','Tu en as vu'),
 ('Ti ha detto che saresti un fidanzato<br>perfetto. Hai chiesto “per chi?”. Qui ho<br>dovuto fare una pausa.','Elle t’a dit que tu serais le mec parfait. Tu<br>as demandé « pour qui ? ». Là, j’ai dû faire<br>une pause.'),
 ('Lei è stata chiara.<br>Sei tu che sei lento.',H('Elle est très claire.','T’es juste lent.')),('Lei l’ha messa come sfondo. Tu le hai<br>risposto con un 👍.','Elle a mis cette photo en fond d’écran. Tu<br>as réagi avec un pouce.')],
 ell(229,193,47,60,8),{LD+'/ES/ES_5_fridge-space/src/couple.jpg':'couple.jpg'},h5=True)
# ---------- 1 en 2
def ex(nr,verhaal):
 p='ça m’a fait penser à toi'
 build(nr,verhaal,96214,SIT+'2 ans à faire<br>semblant de l’avoir oublié<br>pour un rapport de 6 pages<br>sur notre rupture','Discussion WhatsApp avec Thomas 🚫.txt','Thomas','#7cc4ea',
 [['S',p],['','on est plus ensemble thomas'],['S','haha c’est vrai'],['','pourquoi ça s’est fini'],['S','j’ai besoin de me retrouver'],['','ok'],['S','tu mérites mieux'],['','mieux que quoi'],['S','haha'],['','je vais bien au fait'],['S','joyeux anniv 🎂'],['','mon anniv c’était mardi'],['S','haha mince'],['','je t’ai oublié tu sais']],
 [p,'j’ai besoin de me retrouver','tu mérites mieux','haha','joyeux anniv 🎂','haha mince'],
 ['Je lis 96 214 messages','Je découvre Thomas','Je cherche le jour de la rupture','Je relis mars','C’était pas mars','Je vérifie novembre','C’était novembre','Je traduis « haha »','Je compte les « haha »','Je découvre Manon','J’essaie de tourner la page','J’essaie encore','Je lis les brouillons de 3 h du mat','J’ouvre le « joyeux anniv »','Je compte qui met des vus','Je revérifie les preuves','Désolé, Manon'],
 [('Il giorno in cui è finita</div>','Le jour de la rupture</div>'),('Secondo te','Selon toi'),('In realtà','En vrai'),('<u>MAR</u>','<u>MARS</u>'),
 ('Per te è finita a marzo, Giulia, nella sua<br>macchina. È finita a novembre, la sera del<br>primo “ahah” in risposta a un tuo papiro. Si<br>è solo dimenticato di dirtelo.','Pour toi, c’était en mars, dans sa voiture.<br>C’était en novembre, Manon, le soir où il a<br>commencé à répondre « haha » à tes pavés.<br>Il a juste oublié de te prévenir.'),
 ("['ago','set','ott','nov','dic','gen','feb','mar']","['août','sept','oct','nov','déc','janv','févr','mars']"),('Se n’è andato piano.<br>E con educazione.','Il est parti lentement.<br>Et poliment.'),('Parole per messaggio di Simone','Mots par message de Thomas'),('padding:0 12px">ahah','padding:0 12px">haha'),
 ('Nessuno sbatte la porta una parola alla<br>volta. Lui sì. A febbraio eri fidanzata con il<br>suo pollice.','Personne ne claque une porte un mot à la<br>fois. Lui, si. En février, tu étais en couple<br>avec un pouce.'),
 ('Simone, tradotto','Thomas, traduit'),('devo pensare<br>a me stesso','j’ai besoin de<br>me retrouver'),('font-size:50px;line-height:48px;-webkit-text-stroke:1.1px #1d1a17">“Non con te.”','font-size:54px;line-height:46px;-webkit-text-stroke:1.2px #1d1a17" data-w="268">« Sans toi. »'),
 ('ti meriti di meglio</div>','tu mérites mieux</div>'),('“Io l’ho trovato.”','« J’ai mieux. »'),('spero tutto bene','j’espère que ça va'),('“Mi annoio.”','« Je m’ennuie. »'),
 ('Da quando vi siete lasciati ti ha scritto “mi<br>sei venuta in mente” nove volte. Non sta<br>pensando a sé stesso, Giulia.','Il t’a écrit « ça m’a fait penser à toi » neuf<br>fois depuis la rupture. Pour quelqu’un qui<br>se cherche, il te trouve souvent, Manon.'),
 ('Giorni in cui l’hai<br>superato: 0.',H('Jours où tu l’as','vraiment oublié : 0.')),('Hai scritto “l’ho superata” 41 volte. Poi,<br>all’una di notte, mi hai caricato tutta la chat<br>per sicurezza.','Tu lui as écrit « je t’ai oublié » 41 fois. Puis<br>tu m’as envoyé toute la conversation à 1 h<br>du matin, pour être sûre.')],
 ell(97,75,47,68,4),{N+'/v32-over-him/src/couple.jpg':'couple.jpg'},h5=True)
def f1():ex(1,'hope-ur-good')
def f2():ex(2,'over-him')
# ---------- 6
def f6():
 B=LD+'/BR/BR_6_soon/src/'
 a='mais grave, faut qu’on aille à lisbonne<br>😍'
 build(6,'soon',41206,CR,'Discussion WhatsApp avec Lucas 🙃.txt','Lucas','#a08df0',
 [['E','tu me manques'],['','il est 2h14 lucas'],['E','je sais'],['','du coup on se fait lisbonne ?'],['E',a],['','quand'],['E','bientôt !!'],['','je crois que j’ai besoin d’espace'],['E','attends on se voit ce soir ?'],['','ok'],['E','en fait grosse semaine, semaine pro ?'],['','ça marche'],['E','t’es différente tu sais'],['','différente comment'],['E','haha']],
 ['tu me manques',a,'bientôt !!','attends on se voit ce soir ?','en fait grosse semaine, semaine pro ?','t’es différente tu sais','haha'],
 ['Je lis 41 206 messages','Je découvre Lucas','Je surligne les messages de 2 h','Je décode « faut qu’on »','Je compte les « peut-être »','Je découvre Chloé','Je lis entre les lignes','Je cherche Lisbonne','Je cherche encore Lisbonne','Je repère un schéma','Je suis les rebondissements','Je compte qui met des vus','Je juge les emojis','Je traduis « haha »','Je traduis « bientôt »','Je revérifie les preuves','Désolé, Chloé'],
 [('Edo, tradotto','Lucas, traduit'),('left:27px;top:142px;font-size:11.500px">2:14</div>','left:24px;top:137px">2 h 14</div>'),('top:162px;width:220px;height:73px;border-radius:16px;background:#e9e4da;font-size:38px;line-height:46px;padding:11px 22px','top:165px;height:73px;border-radius:16px;background:#e9e4da;font-size:34px;line-height:46px;padding:12px 23px'),('white-space:nowrap">mi manchi</div>','white-space:nowrap">tu me manques</div>'),
 ('top:237px;width:276px;height:74px','top:242px;width:276px;height:60px'),('left:12px;top:11px;font-size:52px;line-height:50px;-webkit-text-stroke:1.2px #1d1a17">“Insonnia.”','left:10px;top:8px;font-size:52px;line-height:42px;-webkit-text-stroke:1.1px #1d1a17" data-w="284">« Je dors pas. »'),
 ('top:341px;border-radius:9px;padding:0 12px">scusa, visto ora','top:311px;border-radius:7px">dsl je viens de voir'),('left:200px;top:342px">“Visto ieri.”','left:200px;top:312px">« J’avais vu. »'),('top:389px;border-radius:9px;padding:0 12px">vediamoci presto','top:350px;border-radius:7px">faut qu’on se capte'),('left:200px;top:390px">“Anche no.”','left:200px;top:351px">« Faut pas. »'),
 ('top:445px">Alice, ho letto 41.206 messaggi così<br>stanotte non devi rileggerli tu. La tua parola<br>preferita è “forse”. La sua è “presto”.','top:401px">Chloé, j’ai lu les 41 206 messages pour que<br>tu n’aies pas à les relire cette nuit. Ton mot<br>préféré, c’est « peut-être ». Le sien, c’est<br>« bientôt ».'),
 ('Ha detto “andiamo<br>a Lisbona” 63 volte.','Il a dit « faut<br>qu’on aille à<br>Lisbonne » 63 fois.'),('CARTA D’IMBARCO','CARTE D’EMBARQUEMENT'),('white-space:nowrap">TU</div>','white-space:nowrap">TOI</div>'),('left:128px;top:52px;font-size:40px','left:142px;top:52px;font-size:40px'),
 ('PASSEGGERI','PASSAGERS'),('>DATA<','>DATE<'),('>POSTO<','>SIÈGE<'),('Alice + Edo','Toi + lui'),('font-weight:700">presto!!','font-weight:700;white-space:nowrap">bientôt !!'),('>vediamo<','>on verra<'),
 ('left:34px;top:105px;width:194px','left:28px;top:107px;width:122px'),('font-size:27px;font-weight:800;line-height:43px','font-size:23px;font-weight:800;line-height:39px'),('height:50px;border:3.5px','height:46px;border:3.5px'),('MAI PRESO','JAMAIS'),
 ('A marzo hai guardato i voli. Ad aprile gli hai<br>mandato tre hotel. A maggio ti ha mandato<br>una canzone sul Portogallo e l’hai contata<br>come un passo avanti.','En mars, tu as regardé les vols. En avril, tu<br>lui as envoyé trois hôtels. En mai, il t’a<br>envoyé une chanson sur le Portugal et tu as<br>compté ça comme un progrès.'),
 ('Tu te ne vai. Lui torna.','Tu t’éloignes.<br>Il revient.'),('Tu torni. Lui se ne va.','Tu reviens.<br>Il s’éloigne.'),
 ('Quattro volte in otto mesi, sempre in<br>quest’ordine. Per te è questione di<br>tempismo. Invece è un sistema, e a farsi<br>male non è lui.','Quatre fois en huit mois, toujours dans cet<br>ordre. Tu crois que c’est un problème de<br>timing. C’est un système, et ce n’est pas lui<br>qui en souffre.'),
 ('Gli piaci proprio<br>a questa distanza.',H('Tu lui plais pile','à cette distance.')),('Abbastanza vicino per appoggiarti,<br>abbastanza lontano per scrollare. Non è<br>confuso, Alice. È comodo.','Assez près pour que tu t’appuies, assez<br>loin pour qu’il continue de scroller. Rien de<br>contradictoire, Chloé. Ça l’arrange.')],
 ell(272,226,37,30,-10),{B+'couple.jpg':'couple.jpg',B+'her.jpg':'her.jpg',B+'him.jpg':'him.jpg'},h5=True)
# ---------- 7 en 8
def fights(nr,verhaal,wie,label,small,color,mirror):
 L=[['B','t’avais dit 5 minutes'],['','ça fait 4'],['B','je SENS que ça fait 5'],['','ok'],['B','ok.'],['','c’est un point ça ?'],['B','tu sais très bien ce que c’est'],['','j’ai fait la vaisselle'],['B','t’as lavé UNE assiette'],['','je pense à toi dans cette robe 🔥'],['B','…'],['','t’as décongelé le poulet ?']]
 if mirror:L=[['' if a else 'B',t] for a,t in L]
 C='Camilla';b1='font-size:23.5px;line-height:30px;padding:9px 16px'
 rep=[('<div class="h" style="top:90px">⚖️ Tommi<br>contro Camilla</div><div class="lab" style="left:24px;top:170px">Litigi a verbale','<div class="h" style="top:90px">⚖️ Max contre Léa</div><div class="lab" style="left:24px;top:137px">Disputes au dossier'),
 ('left:22px;top:185px','word-spacing:9px;left:22px;top:152px'),('left:24px;top:260px;height:19px','left:24px;top:228px;height:19px'),('left:24px;top:295px">Litigi vinti da qualcuno','left:24px;top:262px">Disputes que quelqu’un a gagnées'),('left:22px;top:310px','left:22px;top:277px'),('left:24px;top:384px','left:24px;top:352px'),
 ('top:429px">Mai letta una coppia con più cause in corso.<br>Quella per una forchetta è durata nove<br>giorni ed è finita in parità.','top:398px">C’est le couple le plus procédurier que j’aie<br>jamais lu. Une dispute pour une fourchette<br>a duré neuf jours. Match nul.'),
 ('Camilla secondo<br>Camilla','Léa, selon Léa'),('left:24px;top:169px;width:300px;height:104px','left:24px;top:137px;width:300px;height:104px'),('io sono<br>tranquillissima','franchement je<br>suis pas chiante'),
 ('left:24px;top:281px;width:274px;height:56px','left:24px;top:246px;width:274px;height:58px'),('font-size:53px;line-height:40px;-webkit-text-stroke:1.3px #1d1a17">214 reclami.','font-size:53px;line-height:40px;-webkit-text-stroke:1.3px #1d1a17" data-w="254">214 plaintes.'),
 ('left:24px;top:355px;width:93px;height:28px;border-radius:7px;','left:24px;top:318px;height:28px;padding:0 9px;border-radius:7px;'),('respiri forte','tu respires fort'),('left:127px;top:355px;width:130px;height:28px;','left:127px;top:318px;height:28px;padding:0 7px;'),('Ore 3 di notte','Déposée à 3 h'),
 ('left:24px;top:395px;width:117px;height:28px;border-radius:7px;','left:24px;top:357px;height:28px;padding:0 9px;border-radius:7px;'),('hai scritto “ok.”','t’as dit « ok. »'),('left:150px;top:395px;width:97px;height:28px;','left:150px;top:357px;height:28px;padding:0 7px;'),('In appello','En appel'),
 ('top:444px">L’ha detto 31 volte, di solito subito prima di<br>un reclamo.','top:408px">Elle l’a dit 31 fois, en général juste avant de<br>porter plainte.'),
 ('Tommi, sabato, 23:02','Max, samedi, 23 h 02'),('font-size:17.5px;line-height:38px','font-size:16.4px;line-height:38px'),('ti penso con quel vestito 🔥</div>','je pense à toi dans cette robe 🔥</div>'),('hai scongelato il pollo?</div>','t’as décongelé le poulet ?</div>'),('top:169px;height:38px;border-radius:12px','top:167px;height:38px;border-radius:12px'),
 ('top:219px;font-size:14.500px">Camilla</div>','top:215px;font-size:14.500px">Léa</div>'),('top:246px;width:300px;height:109px','top:243px;width:300px;height:132px'),(b1,'font-size:27.8px;line-height:36.5px;padding:11px 18px'),
 ('NON puoi mandarmi 🔥<br>e poi chiedermi se<br>ho scongelato il pollo','tu peux PAS me<br>chauffer et après<br>me parler du poulet'),
 ('left:134px;top:376px;width:204px;height:48px','left:147px;top:391px;width:184px;height:52px'),('font-size:27px;font-weight:900;line-height:41px','font-size:28px;font-weight:900;line-height:45px'),('COLPEVOLE','COUPABLE'),
 ('top:450px">Il pollo non è stato scongelato. Il vestito è<br>rimasto nell’armadio. Nessun superstite.','top:469px">Le poulet n’était pas décongelé. La robe est<br>restée dans le placard. Aucun survivant.'),
 ('Nessun altro<br>vi prenderebbe.',H('Personne d’autre','ne voudrait de vous.')),('Reperto A, cerchiato. Lui ne va fiero. Lei sta<br>preparando l’appello.','La pièce à conviction, entourée en rouge. Il<br>en est fier. Elle prépare son appel.')]
 E=LD+'/ES/ES_7_fights-man/src/'
 sg={'':G0,'T':[q('T'),'Te','tu'],'Te':[q('Te'),'Te',''],'Te ':SP,'Te f':[q('f'),'fâche','fais'],**{'Te '+w:[q(w),'fâche','fâché'] for w in('fâ','fâc','fâch')},'Te fâche':[q('fâche'),'fâche',''],'Te fâche ':SP,**{'Te fâche '+w:[q(w),'pas','passe'] for w in('p','pa','pas')}}
 build(nr,verhaal,118340,SIT+f'la confiance<br>de {wie} pour un rapport<br>de 6 pages sur notre couple',label,small,color,L,['ça fait 4','ok.','tu sais très bien ce que c’est','je pense à toi dans cette robe 🔥','t’as décongelé le poulet ?'],
 ['Je lis 118 340 messages','Je découvre Léa','Je découvre Max','J’ouvre l’affaire 1 sur 1 581','Affaire 2, la vaisselle','Affaire 3, encore la vaisselle','J’interroge le lave-vaisselle','Je lis les sextos','Pourquoi il y a un poulet ?','J’enquête sur le poulet','Je cherche un gagnant','Personne n’a gagné','J’appelle le premier témoin','J’examine « ok »','J’examine « ok. »','Je rends mon verdict','Veuillez vous lever'],
 rep,ell(61,89,48,84,2),{E+'couple.jpg':'couple.jpg'},
 dict(name=('Max' if mirror else 'Léa')+' ❤️',av='url(couple.jpg) '+('-55px -13px/150px auto' if mirror else '-87px -34px/150px auto'),title='Max et Léa : le couple le plus<br>procédurier de l’histoire',ph='50% 30%',msg='Te fâche pas',bw=167,sent=675,
 ty=[[616,'T','t',619],[619,'Te','e',621],[621,'Te ',' ',624],[628,'Te f','f',631],[632,'Te fâ','',633],[636,'Te fâc','c',639],[639,'Te fâch','h',642],[643,'Te fâche','e',646],[646,'Te fâche ',' ',649],[651,'Te fâche p','p',653],[655,'Te fâche pa','a',658],[658,'Te fâche pas','s',661]],sg=sg))
def f7():fights(7,'fights-man','ma meuf','Discussion WhatsApp avec Léa.txt','Léa','#ee6fae',False)
def f8():fights(8,'fights-woman','mon mec','Discussion WhatsApp avec Max.txt','Max','#6ea4ee',True)
for f in(f3,f5,f1,f2,f4,f6,f7,f8):
    if len(sys.argv)<2 or f.__name__[1] in sys.argv[1:]:f()

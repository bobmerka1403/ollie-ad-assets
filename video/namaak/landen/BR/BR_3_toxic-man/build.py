import sys; sys.path.insert(0,'..')
from br_common import *
s=load()
L=[['B','avisa quando chegar ❤️'],['','blz'],['B','chegou?'],['B','amor?'],['','olha essa capivara kkkkk'],['B','pedro vc chegou??'],['','cheguei ontem ué'],['B','deixei marmita na sua geladeira'],['','opa valeu'],['B','boa noite ❤️'],['B','boa noite ❤️'],['B','boa noite?'],['B','desculpa a interrogação']]
HI=['chegou?','deixei marmita na sua geladeira','boa noite ❤️','avisa quando chegar ❤️','pedro vc chegou??','boa noite?']
ST=[[313,'Lendo 187.412 mensagens…'],[341,'Conhecendo a Júlia…'],[345,'Contando os “avisa quando chegar”…'],[349,'Ainda contando…'],[353,'Conhecendo o Pedro…'],[357,'Vendo se o Pedro chegou…'],[361,'Ele chegou…'],[365,'Ele não avisou…'],[368,'Abrindo o textão das 2h…'],[372,'Lendo a resposta do Pedro…'],[376,'A resposta era só isso…'],[380,'Olhando a capivara…'],[384,'Linda, a capivara…'],[388,'Voltando pro assunto…'],[392,'Procurando o tóxico…'],[396,'Conferindo de novo…'],[400,'Foi mal, Pedro…']]
s=common(s,['Eu exportando 187.412','mensagens privadas','com a minha namorada','só pra ouvir de uma IA','que o tóxico sou eu'],74.5,(218,189),(245,150),'Conversa do WhatsApp com Júlia.txt','Júlia',L,HI,ST)
s=rep(s,'</style>','.m small{color:#3fcfae}.m.hi small{color:#1d1a17}\n</style>')
# in deze lader lichten alleen linker berichten op
s=rep(s,'HI.includes(t)]','n&&HI.includes(t)]')
s=rep(s,"$('num').style.fontSize=(big?50:40)+'px'","$('num').style.fontSize=(big?62:40)+'px'")
bub=lambda y,i:f'<div class="a" id="g{i}" style="left:24px;top:{y}px;width:163px;height:50px;border-radius:13px;background:#e9e4da;font-size:24px;line-height:50px;padding-left:16px;letter-spacing:-.4px;color:#2a2621;transform-origin:0 50%;white-space:nowrap">boa noite ❤️</div>'
PG=r"""const PG=[
[419,HD(1)+`<div class="h" style="top:90px">“avisa quando<br>chegar”</div><div class="a" style="left:0;top:32px;width:360px;height:400px"><div class="lab" style="left:24px;top:137px">Vezes que a Júlia pediu</div>
<div class="a" id="n61" style="left:22px;top:152px;font-size:66px;line-height:72px;font-weight:900;letter-spacing:-3px;color:#111">0</div><div class="a" id="bb" style="left:24px;top:228px;height:18px;border-radius:3px;background:#111"></div>
<div id="yn"><div class="lab" style="left:24px;top:262px">Vezes que você avisou</div><div class="a" id="n2" style="left:22px;top:277px;font-size:66px;line-height:72px;font-weight:900;letter-spacing:-3px;color:#111">3</div><div class="a" style="left:24px;top:352px;width:5px;height:20px;border-radius:2px;background:#f5d90a"></div></div></div>
<div class="p" style="top:430px">Você chegou bem 388 vezes, Pedro. Em<br>384, ela só ficou sabendo no dia seguinte.</div>`],
[466,HD(3)+`<div class="h" style="top:90px">Ela nunca parou<br>de dar boa noite.<br>Você parou.</div>"""+bub(202,1)+bub(261,2)+bub(320,3)+r"""
<div class="a y" id="co" style="left:24px;top:374px;width:300px;height:50px;transform-origin:30% 50%"><div class="h" style="left:9px;top:6px;font-size:35px;line-height:38px;-webkit-text-stroke:.9px #1d1a17">47 noites no vácuo.</div></div>
<div class="p" style="top:446px">Na noite 31 ela botou uma interrogação. Na<br>32 ela pediu desculpa pela interrogação.</div>`],
[513,HD(4)+`<div class="h" style="top:90px">Ela mandou um<br>textão às 2 da manhã.</div>
<div class="a" style="left:24px;top:169px;width:300px;height:123px;border-radius:8px;background:#e9e4da;font-size:11.900px;line-height:16.100px;padding:6px 8px;letter-spacing:-.2px;color:#2a2621;white-space:nowrap">oi, sei que tá tarde e não quero brigar, é que<br>parece que só eu percebo quando a gente não tá<br>bem. tipo hoje, eu perguntei de domingo e vc me<br>mandou uma capivara. eu amei a capivara. mas<br>eu queria falar de domingo, e vc não precisa<br>resolver nada, só preciso saber que vc tá comigo<br>nessa…</div>
<div class="lab" style="right:24px;top:302px">Você, 11h40</div>
<div class="a" style="right:24px;top:330px;height:54px;border-radius:12px;background:#d6f7c9;font-size:25px;line-height:54px;padding:0 17px;letter-spacing:-.4px;color:#1d1a17;white-space:nowrap">dormi kkkk oq foi</div>
<div class="p" style="top:404px">Você não tinha dormido. Às 2h06 você<br>mandou outra capivara.</div>`],
[560,HD(6)+`<div class="a" style="left:21px;top:91px;width:318px;height:272px;background:#fff;box-shadow:0 3px 12px rgba(0,0,0,.28);transform:rotate(1.500deg)"><div class="a" style="left:7px;top:7px;right:7px;bottom:7px;overflow:hidden"><img src="couple.jpg" style="position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover"></div>
<svg class="a" style="left:0;top:0" width="318" height="272"><ellipse id="tc" cx="157" cy="106" rx="53" ry="66" stroke="#e2162f" stroke-width="4.200" fill="none" transform="rotate(6 157 106)"/></svg></div>
<div class="a y" id="y1" style="left:24px;top:388px;height:44px"></div>
<div class="h" style="top:390px;left:29px;font-size:41px;line-height:42px;-webkit-text-stroke:1px #1d1a17"><span id="h1">É você, Pedro.</span></div>
<div class="p" style="top:479px;color:#9b9388">Conferi duas vezes. Ela passou três anos<br>achando que era ela, e mesmo assim<br>pedindo pra você avisar quando chegasse.</div>`]];"""
s=set_pages(s,PG)
a=s.index(' if(k==0){');b=s.index('/* iMessage-slot */')
s=s[:a]+r""" if(k==0){const t=ez((f-419)/17);$('n61').textContent=Math.round(388*t);$('bb').style.width=312*t+'px';$('yn').style.display=f>=434?'block':'none';$('n2').textContent=f>=450?4:3}
 if(k==1){[[1,470],[2,477],[3,485]].forEach(([i,a])=>{const e=$('g'+i);e.style.display=f>=a?'block':'none';e.style.transform=`scale(${kf(f,[[a,.6],[a+3,1.03],[a+5,1]])})`});const n=$('co');n.style.display=f>=492?'block':'none';n.style.transform=`rotate(-1.500deg) scale(${kf(f,[[492,1.16],[495,1.03],[497,1]])})`}
 if(k==3){dash($('tc'),(f-565)/8);$('y1').style.width=($('h1').offsetWidth+11)*cl((f-576)/6,0,1)+'px'}}
"""+s[b:]
TY=[[616,'c',['“c”','cheguei','com'],'',0],[619,'ch',['“ch”','cheguei','chegar'],'',0],[621,'che',['“che”','cheguei','chegar'],'e',4],[626,'cheg',['“cheg”','cheguei','chegar'],'',0],[631,'chegu',['“chegu”','cheguei',''],'u',3],[635,'chegue',['“chegue”','cheguei',''],'e',3],[638,'cheguei',['“cheguei”','cheguei',''],'i',4],[642,'cheguei ',['que','não','tá'],'',0],[645,'cheguei b',['“b”','bem','boa'],'',0],[649,'cheguei be',['“be”','bem','beijo'],'e',4],[654,'cheguei bem',['“bem”','bem',''],'',0],[657,'cheguei bem ',['que','não','tá'],'',0],[661,'cheguei bem t',['“t”','tá','tudo'],'t',3],[665,'cheguei bem tá',['“tá”','tá',''],'',0]]
s=whatsapp(s,'Júlia ❤️',['Pedro e Júlia: 187.412 mensagens e','uma pessoa tóxica'],'Relatório do Ollie','cheguei bem tá',TY,send=683,tick=710,avatar='her.jpg')
save(s)

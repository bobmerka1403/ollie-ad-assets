import sys; sys.path.insert(0,'..')
from br_common import *
s=load()
L=[['B','lembrei de vc'],['','a gente terminou caio'],['B','kkkk verdade'],['','por que a gente terminou'],['B','preciso focar em mim'],['','ok'],['B','vc merece mais'],['','mais oq'],['B','kkkk'],['','tô bem viu'],['B','oi sumida'],['B','feliz aniversário 🎂'],['','meu aniversário foi terça'],['B','kkkk foi mal'],['','já superei']]
HI=['vc merece mais','kkkk foi mal','lembrei de vc','preciso focar em mim','oi sumida']
ST=[[313,'Lendo 96.214 mensagens…'],[341,'Conhecendo o Caio…'],[345,'Procurando o dia do fim…'],[349,'Foi no Carnaval?…'],[353,'Não foi no Carnaval…'],[357,'Chegando em novembro…'],[361,'Foi em novembro…'],[365,'Traduzindo “kkkk”…'],[368,'Contando os k…'],[372,'Conhecendo a Bia…'],[376,'Procurando a superação…'],[380,'Ainda procurando a superação…'],[384,'Lendo o textão das 3h…'],[388,'Abrindo o “oi sumida”…'],[392,'Vendo quem deixou no vácuo…'],[396,'Conferindo tudo de novo…'],[400,'Foi mal, Bia…']]
s=common(s,['Eu trocando minha privacidade,','minha dignidade e 2 anos','fingindo que superei ele','por uma análise de 6 páginas','explicando por que acabou'],74,(218,188),(245,150),'Conversa do WhatsApp com Caio.txt','Caio',L,HI,ST)
# twee berichten van Caio na elkaar staan dichter op elkaar (lus = 629 px, gemeten)
s=rep(s,'Y+=n?47.5:35.5}','Y+=t=="oi sumida"?41:(n?47.5:35.5)}')
s=resub(s,r'const PER=[^;]*;','const PER=629;')
s=rep(s,'[[197,0],[200,468],[210,17800],[220,30060],[230,37600],[240,40890],[245,41206]]','[[197,0],[200,1092],[210,41551],[220,70190],[230,87794],[240,95480],[245,96214]]')
PG=r"""const BV=[62,58,49,12,7,4,2,1],BM=['ago','set','out','nov','dez','jan','fev','mar'];
const PG=[
[419,HD(1)+`<div class="h" style="top:90px">O dia em que acabou</div><div class="lab" style="left:24px;top:137px">Na sua cabeça</div><div class="lab" style="left:186px;top:137px">Na conversa</div>
<div class="cal" style="left:24px"><u>FEV</u><s>28</s></div><div class="cal" style="left:186px"><u>NOV</u><s>2</s></div>
<svg class="a" style="left:24px;top:163px" width="150" height="186"><path id="x1" d="M9 30L143 158" stroke="#e2162f" stroke-width="5.500" stroke-linecap="round" fill="none"/><path id="x2" d="M141 28L9 158" stroke="#e2162f" stroke-width="5.500" stroke-linecap="round" fill="none"/></svg>
<svg class="a" style="left:186px;top:163px" width="150" height="186"><ellipse id="cc" cx="75" cy="113" rx="68" ry="54" stroke="#f5d90a" stroke-width="4.500" fill="none" transform="rotate(-8 75 113)"/></svg>
<div class="p" style="top:369px">Bia, você jura que acabou na sexta de<br>Carnaval. Acabou no Dia de Finados,<br>quando ele começou a responder textão<br>com “kkkk”. Só esqueceu de te avisar.</div>`],
[466,HD(2)+`<div class="h" style="top:90px">Ele parcelou<br>o término em<br>8x sem juros.</div><div class="a" style="left:0;top:33px;width:360px;height:420px"><div class="lab" style="left:24px;top:170px">Palavras por mensagem do Caio</div>`+BV.map((v,i)=>`<div class="bar" id="b${i}" style="left:${24+i*39.7}px;bottom:56px;${i==7?'background:#f5d90a;':''}"></div><div class="bv" style="left:${24+i*39.7}px;top:${364-v*2.145-21}px">${v}</div><div class="bm" style="left:${24+i*39.7}px">${BM[i]}</div>`).join('')+`<div class="chip" id="hh" style="left:274px;top:293px;height:31px;line-height:31px;font-size:15px;border-radius:8px;padding:0 11px">kkkk</div></div>
<div class="p" style="top:436px">Ele foi cortando palavra até sobrar o “kkkk”.<br>Em fevereiro você já tava namorando um<br>teclado.</div>`],
[513,HD(4)+`<div class="h" style="top:90px">Caio, traduzido</div><div class="a" style="left:24px;top:137px;width:299px;height:95px;border-radius:13px;background:#e9e4da;font-size:28px;line-height:36px;padding:12px 18px;letter-spacing:-.4px;color:#2a2621">preciso focar<br>em mim</div>
<div class="a y" id="nw" style="left:24px;top:236px;width:306px;height:52px;transform-origin:30% 50%"><div class="h" style="left:9px;top:8px;font-size:38px;line-height:38px;-webkit-text-stroke:1px #1d1a17">“Longe de você.”</div></div>
<div id="t1"><div class="chip" style="top:303px">vc merece mais</div><div class="yc y" style="left:155px;top:304px">“Eu já achei.”</div></div>
<div id="t2"><div class="chip" style="top:342px">oi sumida</div><div class="yc y" style="left:115px;top:343px">“Levei um fora.”</div></div>
<div class="p" style="top:391px">Ele te mandou “lembrei de vc” nove vezes<br>desde o término. Quem tá focando em si<br>mesmo não lembra tanto assim, Bia.</div>`],
[560,HD(6)+`<div class="a" style="left:21px;top:91px;width:318px;height:272px;background:#fff;box-shadow:0 3px 12px rgba(0,0,0,.28);transform:rotate(-1.800deg)"><div class="a" style="left:7px;top:7px;right:7px;bottom:7px;overflow:hidden"><img src="couple.jpg" style="position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover"></div>
<svg class="a" style="left:0;top:0" width="318" height="272"><ellipse id="tc" cx="214" cy="37" rx="62" ry="33" stroke="#e2162f" stroke-width="4.200" fill="none" transform="rotate(4 214 37)"/></svg></div>
<div class="a y" id="y1" style="left:24px;top:382px;height:31px"></div><div class="a y" id="y2" style="left:24px;top:416px;height:31px"></div>
<div class="h" style="top:381px;left:28px;font-size:32px;line-height:34px"><span id="h1">Estamos há 0 dias</span><br><span id="h2">sem pensar no Caio.</span></div>
<div class="p" style="top:479px;color:#9b9388">Você digitou “já superei” 41 vezes. Aí me<br>mandou a conversa à 1 da manhã, só pra<br>conferir.</div>`]];"""
s=set_pages(s,PG)
a=s.index(' if(k==0){');b=s.index('function place(')
s=s[:a]+r""" if(k==0){dash($('x1'),(f-427)/8);dash($('x2'),(f-436)/7);dash($('cc'),(f-445)/9)}
 if(k==1){BV.forEach((v,i)=>{$('b'+i).style.height=v*2.145*cl((f-468-i*2.900)/3,0,1)+'px'});const h=$('hh');h.style.display=f>=493?'block':'none';h.style.transform=`scale(${kf(f,[[493,.7],[496,1.05],[498,1]])})`}
 if(k==2){const n=$('nw');n.style.display=f>=526?'block':'none';n.style.transform=`rotate(-1deg) scale(${kf(f,[[526,1.16],[529,1.03],[531,1]])})`;$('t1').style.display=f>=538?'block':'none';$('t2').style.display=f>=542?'block':'none';$('t2').style.opacity=kf(f,[[542,.3],[547,1]])}
 if(k==3){dash($('tc'),(f-565)/7);$('y1').style.width=($('h1').offsetWidth+9)*cl((f-577)/7,0,1)+'px';$('y2').style.width=($('h2').offsetWidth+9)*cl((f-585)/6,0,1)+'px'}}
"""+s[b:]
s=rep(s,'kf(f,[[653,0],[657,1]])','kf(f,[[653,0],[654,1]])');s=rep(s,'kf(f,[[684,0],[688,1]])','kf(f,[[684,0],[685,1]])')
save(s)

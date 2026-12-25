import sys; sys.path.insert(0,'..')
from br_common import *
s=load()
L=[['B','tá tudo bem?'],['','tô ótima'],['B','ah que bom!'],['','ah que bom???'],['B','posso ir no fut sexta?'],['','vai lá, se diverte'],['B','valeu amor!!'],['','nossa.'],['B','que foi?'],['','nada não'],['B','eu fiz alguma coisa?'],['','vc sabe oq vc fez'],['B','desculpa 😭'],['','quem é sofia'],['B','minha irmã']]
HI=['ah que bom???','nossa.','nada não','tô ótima','vc sabe oq vc fez']
ST=[[313,'Lendo 187.412 mensagens…'],[341,'Conhecendo o Gu…'],[345,'Traduzindo “tô ótima”…'],[349,'Ela não tava ótima…'],[353,'Traduzindo “vai lá”…'],[357,'Gu, não vai lá…'],[361,'Corrigindo as provas secretas…'],[365,'Zero, zero, zero…'],[368,'Investigando a Sofia…'],[372,'É a irmã dele…'],[376,'Lendo as desculpas do Gu…'],[380,'São 91…'],[384,'Procurando o que ele fez…'],[388,'Foi num sonho dela…'],[392,'Procurando quem é tóxico…'],[396,'Conferindo de novo…'],[400,'Foi mal, Lari…']]
s=common(s,['Eu exportando 187.412','mensagens privadas','com o meu namorado','só pra ouvir de uma IA','que a tóxica sou eu'],74.5,(218,184),(245,150),'Conversa do WhatsApp com Gu.txt','Gu',L,HI,ST)
card=lambda y,t,i:f'<div class="a" style="left:24px;top:{y}px;width:312px;height:64px;border-radius:10px;background:#fff;border:1px solid #ddd5c8;font-size:18.500px;font-weight:700;line-height:62px;padding-left:15px;letter-spacing:-.3px">{t}</div><div class="a" id="F{i}" style="left:274px;top:{y+2}px;font-size:50px;line-height:60px;font-weight:900;color:#e2162f;transform-origin:50% 50%">0</div>'
PG=r"""const PG=[
[419,HD(1)+`<div class="h" style="top:90px">“tô ótima”</div><div class="lab" style="left:24px;top:137px">Vezes que você disse</div>
<div class="a" id="n61" style="left:22px;top:152px;font-size:66px;line-height:72px;font-weight:900;letter-spacing:-3px;color:#111">0</div><div class="a" id="bb" style="left:24px;top:228px;height:18px;border-radius:3px;background:#111"></div>
<div id="yn"><div class="lab" style="left:24px;top:262px">Vezes que você tava mesmo</div><div class="a" style="left:22px;top:277px;font-size:66px;line-height:72px;font-weight:900;letter-spacing:-3px;color:#111">2</div><div class="a" style="left:24px;top:352px;width:5px;height:20px;border-radius:2px;background:#f5d90a"></div></div>
<div class="p" style="top:398px">Numa das duas você tava voltando da<br>endoscopia, Lari. Contei porque você<br>parecia feliz.</div>`],
[466,HD(2)+`<div class="h" style="top:90px">As provas que<br>o Gu não sabia<br>que tava fazendo</div>"""+card(202,'“vai lá, se diverte”',1)+card(276,'“tô sem fome”',2)+card(350,'“não quero presente”',3)+r"""
<div class="p" style="top:434px">Ele não comprou presente. Você pediu isso<br>por escrito, com carinha feliz. Ele paga por<br>essa carinha desde o Dia dos Namorados.</div>`],
[513,HD(4)+`<div class="h" style="top:90px">O último pedido<br>de desculpa do Gu</div>
<div class="a" id="b1" style="left:24px;top:169px;width:299px;height:148px;border-radius:16px;background:#e9e4da;font-size:31.500px;line-height:41px;padding:12px 22px;letter-spacing:-.5px;color:#2a2621;transform-origin:0 0;white-space:nowrap">desculpa pelo<br>que eu fiz no<br>seu sonho</div>
<div class="a y" id="co" style="left:24px;top:323px;width:279px;height:57px;transform-origin:30% 50%"><div class="h" style="left:10px;top:9px;font-size:42px;line-height:42px;-webkit-text-stroke:1.1px #1d1a17">2 dias de gelo.</div></div>
<div class="p" style="top:402px">Ele perguntou o que fez. Você respondeu<br>“vc sabe oq vc fez”. Ele não sabia. Era um<br>sonho, e ele levou flores mesmo assim.</div>`],
[560,HD(6)+`<div class="a" style="left:21px;top:91px;width:318px;height:272px;background:#fff;box-shadow:0 3px 12px rgba(0,0,0,.28);transform:rotate(1.500deg)"><div class="a" style="left:7px;top:7px;right:7px;bottom:7px;overflow:hidden"><img src="couple.jpg" style="position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover"></div>
<svg class="a" style="left:0;top:0" width="318" height="272"><ellipse id="tc" cx="88" cy="117" rx="46" ry="56" stroke="#e2162f" stroke-width="4.200" fill="none" transform="rotate(6 88 117)"/></svg></div>
<div class="a y" id="y1" style="left:24px;top:388px;height:44px"></div>
<div class="h" style="top:390px;left:29px;font-size:41px;line-height:42px;-webkit-text-stroke:1px #1d1a17"><span id="h1">É você, Lari.</span></div>
<div class="p" style="top:479px;color:#9b9388">Li tudo como seu advogado. Queria pedir<br>pra trocar de lado.</div>`]];"""
s=set_pages(s,PG)
s=rep(s,"$('y1').style.width=296*cl((f-577)/8,0,1)+'px'","$('y1').style.width=($('h1').offsetWidth+11)*cl((f-577)/8,0,1)+'px'")
TY=[[616,'t',['“t”','','tá'],'t',3],[619,'tô',['“tô”','tô',''],'',0],[621,'tô ',['que','não','tá'],'',0],[628,'tô ó',['“ó”','ótima','ótimo'],'',0],[632,'tô ót',['“ót”','ótima','ótimo'],'t',3],[636,'tô óti',['“óti”','ótima','ótimo'],'i',2],[639,'tô ótim',['“ótim”','ótima','ótimo'],'m',3],[643,'tô ótima',['“ótima”','ótima','ótimas'],'a',2],[646,'tô ótima.',['“ótima.”','ótima',''],'',0]]
s=whatsapp(s,'Gu 🐻',['Lari e Gu: 187.412 mensagens e uma','pessoa tóxica'],'Relatório do Ollie','tô ótima.',TY)
s=rep(s,"$('num').style.fontSize=(big?50:40)+'px'","$('num').style.fontSize=(big?62:40)+'px'")
save(s)

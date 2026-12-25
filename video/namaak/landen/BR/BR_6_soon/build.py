import sys; sys.path.insert(0,'..')
from br_common import *
s=load()
L=[['B','saudade'],['','são 2h14 luan'],['B','eu sei'],['','e aquele bar?'],['B','vamos marcar!! 😍'],['','quando'],['B','um dia aí'],['','acho q vou me afastar um pouco'],['B','opa, posso te ver hj?'],['','pode'],['B','putz semana corrida, semana q vem?'],['','tá'],['B','vc é diferente sabia'],['','diferente como'],['B','kkk']]
HI=['um dia aí','saudade','vamos marcar!! 😍','putz semana corrida, semana q vem?','kkk','vc é diferente sabia']
ST=[[313,'Lendo 41.206 mensagens…'],[341,'Conhecendo o Luan…'],[345,'Marcando as mensagens das 2h…'],[349,'Traduzindo “saudade”…'],[353,'Contando os “vamos marcar”…'],[357,'Conhecendo a Duda…'],[361,'Lendo as entrelinhas…'],[365,'Procurando o dia marcado…'],[368,'Ainda procurando o dia…'],[372,'Achando um padrão…'],[376,'Isso virou novela…'],[380,'Vendo quem deixa no vácuo…'],[384,'Analisando as figurinhas…'],[388,'Traduzindo “kkk”…'],[392,'Traduzindo “semana q vem”…'],[396,'Conferindo tudo de novo…'],[400,'Foi mal, Duda…']]
s=common(s,['Eu trocando minha privacidade,','minha dignidade e a confiança','do meu ficante','pela tradução de 8 meses','de sinais confusos'],73.2,(218,187),(245,150),'Conversa do WhatsApp com Luan.txt','Luan',L,HI,ST)
import math
def path(sign):
    return 'M'+' L'.join('%.1f %.1f'%(24+308*i/154,75-sign*62*math.cos(4*math.pi*i/154)) for i in range(155))
WAVE='<svg class="a" style="left:0;top:250px" width="360" height="150"><path id="w1" d="%s" stroke="#111" stroke-width="5" fill="none" stroke-linecap="round"/><path id="w2" d="%s" stroke="#f5d90a" stroke-width="5" fill="none" stroke-linecap="round"/></svg>'%(path(1),path(-1))
PG=r"""const PG=[
[419,HD(1)+`<div class="h" style="top:90px">Luan, traduzido</div><div class="lab" style="left:27px;top:142px;font-size:11.500px">2h14</div>
<div class="a" id="b1" style="left:24px;top:162px;width:192px;height:72px;border-radius:16px;background:#e9e4da;font-size:38px;line-height:46px;padding:11px 22px;letter-spacing:-.6px;color:#2a2621;transform-origin:0 0;white-space:nowrap">saudade</div>
<div class="a y" id="co" style="left:24px;top:237px;width:248px;height:70px;transform-origin:30% 50%"><div class="h" style="left:12px;top:11px;font-size:52px;line-height:50px;-webkit-text-stroke:1.2px #1d1a17">“Insônia.”</div></div>
<div id="c1"><div class="chip" style="top:339px">kkkk</div><div class="yc y" style="left:200px;top:340px">“Nem li.”</div></div>
<div id="c2"><div class="chip" style="top:387px">vamos marcar</div><div class="yc y" style="left:200px;top:388px">“Não vamos.”</div></div>
<div class="p" style="top:444px">Duda, li as 41.206 mensagens pra você não<br>precisar reler hoje. Sua palavra favorita é<br>“talvez”. A dele é “marcar”.</div>`],
[466,HD(3)+`<div class="h" style="top:90px">Ele falou “vamos<br>marcar” 63 vezes.</div>
<div class="a" id="b2" style="left:16px;top:207px;width:320px;height:222px;border-radius:13px;background:#fff;box-shadow:0 6px 18px rgba(0,0,0,.2);overflow:hidden;transform-origin:50% 50%">
<div class="a" style="left:0;right:0;top:0;height:37px;background:#2f6fdc;color:#fff;font-size:12.500px;font-weight:700;line-height:37px;padding-left:16px;letter-spacing:.3px">CARTÃO DE EMBARQUE<span style="position:absolute;right:15px;top:0;font-size:15px">✈&#xFE0E;</span></div>
<div class="a" style="left:20px;top:50px;font-size:50px;line-height:60px;font-weight:900;letter-spacing:-1.5px;color:#111;white-space:nowrap">SOFÁ <span style="color:#2f6fdc;font-weight:700;font-size:36px;vertical-align:5px;padding:0 2px">→</span> BAR</div>
<div class="a" style="left:18px;right:18px;top:157px;border-top:1.5px dashed #d5cfc4"></div>
<div class="a" style="left:22px;top:166px;font-size:8.500px;color:#8c8377;letter-spacing:.4px">PASSAGEIROS</div><div class="a" style="left:130px;top:166px;font-size:8.500px;color:#8c8377;letter-spacing:.4px">DATA</div><div class="a" style="left:221px;top:166px;font-size:8.500px;color:#8c8377;letter-spacing:.4px">ASSENTO</div>
<div class="a" style="left:22px;top:179px;font-size:15px;font-weight:700;white-space:nowrap">Duda + Luan</div><div class="a" style="left:130px;top:179px;font-size:15px;font-weight:700;white-space:nowrap">um dia aí</div><div class="a" style="left:221px;top:179px;font-size:15px;font-weight:700;white-space:nowrap">a gente vê</div>
<div class="a" id="sm" style="left:34px;top:118px;width:226px;height:45px;border:3.5px solid #e2162f;border-radius:7px;color:#e2162f;font-size:24px;font-weight:800;line-height:38px;text-align:center;letter-spacing:.2px;background:rgba(255,255,255,.6);box-shadow:inset 0 0 0 2px #fff,inset 0 0 0 3.5px #e2162f;white-space:nowrap">NUNCA MARCOU</div></div>
<div class="p" style="top:456px">Em março você lavou o cabelo. Em abril<br>mandou três bares. Em maio ele mandou<br>um reels e você contou como encontro.</div>`],
[513,HD(4)+`<div class="h" style="top:90px">Você some.<br>Ele aparece.</div><div class="h" id="g2" style="top:161px;color:#b98a00;-webkit-text-stroke:.6px #b98a00">Você volta. Ele some.</div>
"""+WAVE+r"""
<div id="av"><div class="a" id="av1" style="left:303px;top:243px;width:44px;height:44px;border-radius:50%;border:2.5px solid #111;background:url(her.jpg) center/cover"></div><div class="a" id="av2" style="left:303px;top:362px;width:44px;height:44px;border-radius:50%;border:2.5px solid #f5d90a;background:url(him.jpg) center/cover"></div></div>
<div class="p" style="top:444px">Quatro vezes em oito meses, sempre nessa<br>ordem. Você acha que é desencontro. É um<br>sistema, e não é ele que sai machucado.</div>`],
[560,HD(6)+`<div class="a" style="left:21px;top:91px;width:318px;height:272px;background:#fff;box-shadow:0 3px 12px rgba(0,0,0,.28);transform:rotate(1.500deg)"><div class="a" style="left:7px;top:7px;right:7px;bottom:7px;overflow:hidden"><img src="couple.jpg" style="position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover"></div>
<svg class="a" style="left:0;top:0" width="318" height="272"><ellipse id="tc" cx="280" cy="238" rx="38" ry="30" stroke="#e2162f" stroke-width="4.200" fill="none" transform="rotate(-12 280 238)"/></svg></div>
<div class="a y" id="y1" style="left:24px;top:382px;height:31px"></div><div class="a y" id="y2" style="left:24px;top:416px;height:31px"></div>
<div class="h" style="top:381px;left:28px;font-size:32px;line-height:34px"><span id="h1">Ele gosta de você</span><br><span id="h2">até a página 2.</span></div>
<div class="p" style="top:479px;color:#9b9388">Perto pra você deitar no ombro dele. Longe<br>pra ele não largar o celular. Ele não tá<br>confuso, Duda. Tá confortável.</div>`]];"""
s=set_pages(s,PG)
s=resub(s,r"\$\('y1'\)\.style\.width=\d+\*cl\(\(f-576\)/7,0,1\)\+'px';\$\('y2'\)\.style\.width=\d+\*cl\(\(f-585\)/6,0,1\)\+'px'","$('y1').style.width=($('h1').offsetWidth+9)*cl((f-576)/7,0,1)+'px';$('y2').style.width=($('h2').offsetWidth+9)*cl((f-585)/6,0,1)+'px'")
s=rep(s,'kf(f,[[653,0],[657,1]])','kf(f,[[653,0],[654,1]])');s=rep(s,'kf(f,[[684,0],[688,1]])','kf(f,[[684,0],[685,1]])')
s=resub(s,r"if\(k==2\)\{.*?\}\n","if(k==2){const t=cl((f-513)/41,0,1);dash($('w1'),t);dash($('w2'),t);$('g2').style.opacity=kf(f,[[528,0],[532,1]]);const ax=24+308*t,c=62*Math.cos(4*Math.PI*t);$('av1').style.left=(ax-22)+'px';$('av1').style.top=(250+75-c-22)+'px';$('av2').style.left=(ax-22)+'px';$('av2').style.top=(250+75+c-22)+'px'}\n")
save(s)

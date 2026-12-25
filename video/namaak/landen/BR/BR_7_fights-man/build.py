# python3 build.py [man]   (zonder argument: nr 8, verteller vrouw; met 'man': nr 7, chat gespiegeld)
import sys; sys.path.insert(0,'..')
from br_common import *
MAN=len(sys.argv)>1 and sys.argv[1]=='man'
s=load()
A,B=('','B') if not MAN else ('B','')   # A = Carol, B = Felipe
L=[[A,'vc falou 5 minutos'],[B,'faz 4'],[A,'eu SINTO que faz 5'],[B,'ok'],[A,'ok.'],[B,'isso é um ponto final?'],[A,'vc sabe o que é'],[B,'lavei a louça'],[A,'vc lavou UM prato'],[B,'pensando em vc naquele vestido 🔥'],[A,'…'],[B,'tirou o frango do congelador?']]
HI=['pensando em vc naquele vestido 🔥','faz 4','ok.','tirou o frango do congelador?'] if not MAN else ['vc sabe o que é','pensando em vc naquele vestido 🔥','faz 4','ok.','tirou o frango do congelador?']
ST=[[313,'Lendo 118.340 mensagens…'],[341,'Conhecendo a Carol…'],[345,'Conhecendo o Felipe…'],[349,'Abrindo o caso 1 de 1.581…'],[353,'Caso 2, a louça…'],[357,'Caso 3, a louça de novo…'],[361,'Caso 4, uma tampa de pote…'],[365,'Lendo a parte do 🔥…'],[368,'Por que tem um frango?…'],[372,'Entendendo o frango…'],[376,'Procurando um vencedor…'],[380,'Ninguém ganhou…'],[384,'Chamando a testemunha…'],[388,'A testemunha é a sogra…'],[392,'Comparando “ok” com “ok.”…'],[396,'Chegando no veredito…'],[400,'Todos de pé…']]
other='Carol' if MAN else 'Felipe'
s=common(s,['Eu trocando minha privacidade,','minha dignidade e a confiança','da minha namorada' if MAN else 'do meu namorado','por uma análise de 6 páginas','do nosso relacionamento'],73.2,(218,188) if MAN else (218,184),(245,150),'Conversa do WhatsApp com %s.txt'%other,other,L,HI,ST)
s=resub(s,r'\.m small\{([^}]*)color:#[0-9a-f]+\}',r'.m small{display:block;font-size:8.6px;line-height:11px;font-weight:700;color:%s}'%('#ee6fae' if MAN else '#6ea4ee'))
import re
m=re.search(r"\$\('num'\)\.style\.fontSize=\(big\?(\d+):",s); s=s.replace(m.group(0),"$('num').style.fontSize=(big?62:")
gs='right:24px' if MAN else 'left:24px'; gbg='#d6f7c9;color:#1d1a17' if MAN else '#e9e4da;color:#2a2621'; go='100% 50%' if MAN else '0 50%'
bs=('left:24px','#e9e4da;color:#2a2621','0 0') if MAN else ('left:36px','#d6f7c9;color:#1d1a17','100% 0')
PG=r"""const PG=[
[419,HD(1)+`<div class="h" style="top:90px">⚖️ Felipe x Carol</div><div class="lab" style="left:24px;top:137px">Brigas registradas</div>
<div class="a" id="n61" style="left:22px;top:152px;font-size:66px;line-height:72px;font-weight:900;letter-spacing:-3px;color:#111">0</div><div class="a" id="bb" style="left:24px;top:228px;height:18px;border-radius:3px;background:#111"></div>
<div id="yn"><div class="lab" style="left:24px;top:262px">Brigas que alguém ganhou</div><div class="a" style="left:22px;top:277px;font-size:66px;line-height:72px;font-weight:900;letter-spacing:-3px;color:#111">0</div><div class="a" style="left:24px;top:352px;width:5px;height:20px;border-radius:2px;background:#f5d90a"></div></div>
<div class="p" style="top:398px">É o namoro com mais processos que eu já<br>li. Uma briga por causa de uma tampa de<br>pote durou nove dias e deu empate.</div>`],
[466,HD(2)+`<div class="h" style="top:90px">Carol, segundo<br>a Carol</div>
<div class="a" id="b1" style="left:24px;top:169px;width:300px;height:103px;border-radius:16px;background:#e9e4da;font-size:31px;line-height:39px;padding:12px 21px;letter-spacing:-.5px;color:#2a2621;transform-origin:0 0;white-space:nowrap">eu sou super<br>de boa</div>
<div class="a y" id="co" style="left:24px;top:280px;width:312px;height:52px;transform-origin:30% 50%"><div class="h" style="left:9px;top:8px;font-size:37px;line-height:38px;-webkit-text-stroke:1px #1d1a17">214 reclamações.</div></div>
<div id="r1" class="a" style="left:24px;top:346px;display:flex;gap:8px"><div style="height:28px;border-radius:7px;background:#e9e4da;font-size:14.500px;line-height:28px;padding:0 10px;color:#2a2621;white-space:nowrap">vc respira alto</div><div class="y" style="height:28px;font-size:16.500px;font-weight:800;line-height:28px;padding:0 6px;letter-spacing:-.3px;white-space:nowrap;transform:rotate(-1deg)">Aberta às 3h</div></div>
<div id="r2" class="a" style="left:24px;top:385px;display:flex;gap:8px"><div style="height:28px;border-radius:7px;background:#e9e4da;font-size:14.500px;line-height:28px;padding:0 10px;color:#2a2621;white-space:nowrap">vc mandou “ok.”</div><div class="y" style="height:28px;font-size:16.500px;font-weight:800;line-height:28px;padding:0 6px;letter-spacing:-.3px;white-space:nowrap;transform:rotate(-1deg)">Em recurso</div></div>
<div class="p" style="top:437px">Ela já disse isso 31 vezes, quase sempre<br>antes de abrir outro processo.</div>`],
[513,HD(4)+`<div class="lab" style="__GS__;top:94px;font-size:14.500px">Felipe, sábado, 23h02</div>
<div class="a" id="g1" style="__GS__;top:122px;width:300px;height:62px;border-radius:12px;background:__GBG__;font-size:19px;line-height:23.500px;padding:8px 12px;white-space:nowrap;transform-origin:__GO__">pensando em vc<br>naquele vestido 🔥</div>
<div class="a" id="g2" style="__GS__;top:193px;height:38px;border-radius:12px;background:__GBG__;font-size:19px;line-height:38px;padding:0 12px;white-space:nowrap;transform-origin:__GO__">tirou o frango do congelador?</div>
<div id="bl"><div class="lab" style="__LS__:24px;top:243px;font-size:14.500px">Carol</div>
<div class="a" id="b1" style="__BS__;top:270px;width:300px;height:131px;border-radius:17px;background:__BBG__;font-size:28px;line-height:36.500px;padding:10px 19px;letter-spacing:-.5px;transform-origin:__BO__;white-space:nowrap">vc NÃO pode<br>me mandar 🔥 e<br>perguntar do frango</div></div>
<div class="a" id="gu" style="left:202px;top:402px;width:138px;height:44px;border:3.500px solid #d8232f;border-radius:6px;background:#fff;color:#d8232f;font-size:25px;font-weight:900;line-height:44px;text-align:center;letter-spacing:.3px;transform-origin:50% 50%;box-shadow:0 2px 6px rgba(0,0,0,.18)">CULPADO</div>
<div class="p" style="top:484px;color:#9b9388">O frango não descongelou. O vestido ficou<br>no cabide. Não houve sobreviventes.</div>`],
[560,HD(6)+`<div class="a" style="left:21px;top:91px;width:318px;height:272px;background:#fff;box-shadow:0 3px 12px rgba(0,0,0,.28);transform:rotate(1.500deg)"><div class="a" style="left:7px;top:7px;right:7px;bottom:7px;overflow:hidden"><img src="couple.jpg" style="position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover"></div>
<svg class="a" style="left:0;top:0" width="318" height="272"><ellipse id="tc" cx="__CX__" cy="__CY__" rx="__RX__" ry="__RY__" stroke="#e2162f" stroke-width="4.200" fill="none" transform="rotate(10 __CX__ __CY__)"/></svg></div>
<div class="a y" id="y1" style="left:24px;top:383px;height:36px"></div><div class="a y" id="y2" style="left:24px;top:420px;height:36px"></div>
<div class="h" style="top:384px;left:28px;font-size:35px;line-height:37px;-webkit-text-stroke:1px #1d1a17"><span id="h1">Vocês dois</span><br><span id="h2">se merecem.</span></div>
<div class="p" style="top:483px;color:#9b9388">A prova do crime, circulada. Ele tá<br>orgulhoso. Ela já tá escrevendo o recurso.</div>`]];"""
CIRC=open('circle.txt').read().split()
for k,v in dict(__GS__=gs,__GBG__=gbg,__GO__=go,__LS__='left' if MAN else 'right',__BS__=bs[0],__BBG__=bs[1],__BO__=bs[2],__CX__=CIRC[0],__CY__=CIRC[1],__RX__=CIRC[2],__RY__=CIRC[3]).items(): PG=PG.replace(k,v)
s=set_pages(s,PG)
s=resub(s,r"\$\('y1'\)\.style\.width=\d+\*cl\(\(f-577\)/7,0,1\)\+'px';\$\('y2'\)\.style\.width=\d+\*cl\(\(f-585\)/7,0,1\)\+'px'","$('y1').style.width=($('h1').offsetWidth+9)*cl((f-577)/7,0,1)+'px';$('y2').style.width=($('h2').offsetWidth+9)*cl((f-589)/6,0,1)+'px'")
w='a' if MAN else 'o'
TY=[[616,'n',['“n”','não','nada'],'',0],[619,'nã',['“nã”','não',''],'',0],[621,'não',['“não”','não',''],'o',4],[626,'não ',['que','não','tá'],'',0],[632,'não f',['“f”','fica','ficar'],'',0],[636,'não fi',['“fi”','fica','ficar'],'i',2],[639,'não fic',['“fic”','fica','ficar'],'c',3],[643,'não fica',['“fica”','fica','ficar'],'',0],[646,'não fica ',['que','não','tá'],'',0],[651,'não fica b',['“b”','brav'+w,'bem'],'',0],[655,'não fica br',['“br”','brav'+w,'brav'+('o' if MAN else 'a')],'r',2],[658,'não fica bra',['“bra”','brav'+w,'brav'+('o' if MAN else 'a')],'',0],[661,'não fica brav',['“brav”','brav'+w,'brav'+('o' if MAN else 'a')],'',0],[665,'não fica brav'+w,['“brav%s”'%w,'brav'+w,''],w,3]]
s=whatsapp(s,('Carol' if MAN else 'Felipe')+' ❤️',['Felipe e Carol: o namoro mais','processado da história do Brasil'],'Relatório do Ollie','não fica brav'+w,TY,send=683,tick=710,avatar='her.jpg' if MAN else 'him.jpg',photo_pos=open('wapos.txt').read().strip())
save(s)

# FR en PT 27-12-2026: Brandons beste 4 per taal nagemaakt voor Ollie (claude/brandon-beste4-pt-fr-2026-12-27.md)
# Zelfde vorm, verhaal en volgorde; eigen woorden, namen en getallen. Deellink vervangen door schermafbeelding van het rapport.
import os, re, asyncio, html, base64
from PIL import Image
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(H)); D='2026-12-27'
DEST=f'{R}/2026-12-27-ptfr-beste4'; os.makedirs(DEST,exist_ok=True)
def E(s):
    s=re.sub(r'(?<=\d) (?=\d{3}\b)','\u00a0',s); s=s.replace('« ','«\u00a0').replace(' »','\u00a0»'); s=re.sub(r' (?=[?!:;€])','\u00a0',s)
    return html.escape(s.replace('Pose-la','Pose\u2011la').replace('inquante-quatre','inquante\u2011quatre'),quote=False)
b64=lambda p: base64.b64encode(open(p,'rb').read()).decode()
img=lambda n: 'data:image/jpeg;base64,'+b64(f'{H}/img/{n}.jpg')
def mk(t): return re.sub(r'\[\[(.+?)\]\]',r'<mark>\1</mark>',E(t)).replace('\n','</p><p>')
SS=b64(f'{R}/generators/en_beste4_2026-12-27/ss700.woff2')
BASE="*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;font-family:Inter,'Noto Color Emoji',sans-serif}"
FIX='html,body{height:1350px;overflow:hidden}'
tile=re.search(r"tile='''(.*?)'''",open(f'{R}/generators/de_golf4_2026-12-27/gen.py').read(),re.S).group(1).replace('#1C2A32','#E6DFD4')
bg='data:image/svg+xml;base64,'+base64.b64encode(tile.encode()).decode()
OL='<span class="ol"><i></i><i></i><b></b><b></b></span>'
OLC='''.ol{position:relative;display:inline-block;width:46px;height:46px;border-radius:50%;background:#fff;flex:none}
.ol i{position:absolute;top:30%;width:13%;height:30%;border-radius:50%;background:#17181C}.ol i:first-child{left:31%}.ol i:nth-child(2){right:31%}
.ol b{position:absolute;top:60%;width:17%;height:11%;border-radius:50%;background:#FFB3C7}.ol b:nth-child(3){left:12%}.ol b:nth-child(4){right:12%}'''
TK='<svg width="44" height="26" viewBox="0 0 34 20" fill="none" stroke="#2F8FE8" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M2 11l6 6L21 3M14 16l1.500 1.500L29 3"/></svg>'
ARR='<div class="ar"><svg width="46" height="46" viewBox="0 0 24 24"><path d="M13.500 5.500l7 6.500-7 6.500v-4C8.500 14.500 5.500 15.700 3.500 19c.5-5.200 3.600-9 10-9.600z" fill="#fff"/></svg></div>'
WA=BASE+OLC+f'''body{{background:#F5F0E9 url({bg})}}
.top{{height:160px;display:flex;align-items:center;padding:0 40px;background:linear-gradient(#F5F0E9 72%,rgba(245,240,233,.75))}}
.pill{{background:#FCFAF7;box-shadow:0 2px 14px rgba(0,0,0,.09);display:flex;align-items:center;justify-content:center}}
.top .bk{{width:124px;height:124px;border-radius:50%}}.top img{{width:112px;height:112px;border-radius:50%;object-fit:cover;margin:0 24px 0 24px}}
.nm{{font-size:44px;font-weight:600;color:#0b0b0b;line-height:1.15}}.nm small{{display:block;font-size:33px;font-weight:400;color:#6b6b6b;margin-top:2px}}
.top .cl{{margin-left:auto;height:124px;border-radius:62px;padding:0 40px;gap:62px}}
.th{{padding:0 46px;display:flex;flex-direction:column}}
.day{{align-self:center;background:#fff;color:#0b0b0b;font-size:36px;font-weight:600;padding:9px 40px;border-radius:30px;margin:50px 0 40px}}
.b{{position:relative;max-width:792px;border-radius:46px;padding:26px 34px 24px;font-size:47px;line-height:61px;color:#0b0b0b;box-shadow:0 1px 2px rgba(0,0,0,.05);margin-top:26px}}
.b.g{{margin-top:18px}}.b .tm{{float:right;font-size:33px;line-height:40px;color:#6d6d6d;margin:21px 0 -6px 34px;display:flex;align-items:center;gap:8px;white-space:nowrap}}
.them{{align-self:flex-start;background:#fff}}.me{{align-self:flex-end;background:#D8FBD0}}
.them:not(.g):before,.me:not(.g):before{{content:"";position:absolute;bottom:0;width:36px;height:34px}}
.them:not(.g):before{{left:-13px;background:radial-gradient(circle at 0 0,transparent 33px,#fff 34px)}}.me:not(.g):before{{right:-13px;background:radial-gradient(circle at 100% 0,transparent 33px,#D8FBD0 34px)}}
.fw{{display:flex;align-items:center;gap:26px;margin-top:22px}}.fw.t{{align-self:flex-start}}.fw.m{{align-self:flex-end;flex-direction:row-reverse}}
.bk2{{width:790px;background:#0B0B0D;color:#fff;border-radius:46px;padding:40px 44px 26px;font-size:47px;line-height:60px}}.bk2 p+p{{margin-top:26px}}
.bk2 mark{{background:#F6D548;color:#111;-webkit-box-decoration-break:clone;box-decoration-break:clone;padding:3px 2px}}
.bk2 .tm{{display:flex;justify-content:flex-end;align-items:center;gap:8px;font-size:33px;line-height:40px;color:#ededed;margin-top:4px}}
.ar{{width:92px;height:92px;border-radius:50%;background:rgba(120,120,120,.42);display:grid;place-items:center;flex:none}}
.sh{{width:790px;border-radius:46px;padding:10px;margin-top:22px;box-shadow:0 1px 2px rgba(0,0,0,.05)}}.sh .in{{background:#0B0B0D;border-radius:38px;padding:90px 70px 96px;color:#fff}}
.sh .hd{{display:flex;align-items:center;gap:16px;font-size:32px;color:#d2d2d6;margin-bottom:28px}}.sh .t{{font-size:47px;line-height:55px;font-weight:700;letter-spacing:-.02em}}
.sh .tm{{display:flex;justify-content:flex-end;align-items:center;gap:8px;font-size:33px;color:#6d6d6d;padding:12px 24px 6px}}'''
def item(r,prev,nxt,rep):
    k=r[0]
    if k=='day': return f'<div class="day">{E(r[1])}</div>'
    w='me' if r[1]=='me' else 'them'; t=E(r[3])+(TK if w=='me' else '')
    g=' g' if nxt and nxt[0]=='m' and nxt[1]==r[1] else ''
    if k=='m': return f'<div class="b {w}{g}"><span class="tm" style="float:none;visibility:hidden;display:inline-flex;height:1px;overflow:hidden;position:absolute">{t}</span>{E(r[2])}<span class="tm">{t}</span><div style="clear:both"></div></div>'
    if k=='fw': return f'<div class="fw {"m" if w=="me" else "t"}"><div class="bk2"><p>{mk(r[2])}</p><div class="tm">{t}</div></div>{ARR}</div>'
    return f'<div class="sh {w}"><div class="in"><div class="hd">{OL}{rep}</div><div class="t">{E(r[2])}</div></div><div class="tm">{t}</div></div>'
def wa(name,av,online,rep,rows,off=None):
    s=''.join(item(r,rows[i-1] if i else None,rows[i+1] if i+1<len(rows) else None,rep) for i,r in enumerate(rows))
    top=f'''<div class="top"><div class="pill bk"><svg width="34" height="54" viewBox="0 0 14 22" fill="none" stroke="#111" stroke-width="2.400" stroke-linecap="round" stroke-linejoin="round"><path d="M11.500 2 2.500 11l9 9"/></svg></div><img src="{img(av)}"><div class="nm">{name}<small>{online}</small></div>
<div class="pill cl"><svg width="76" height="56" viewBox="0 0 28 20" fill="none" stroke="#111" stroke-width="2" stroke-linejoin="round"><rect x="1.500" y="2" width="17" height="16" rx="4"/><path d="M18.500 9l7-4.500v11l-7-4.500"/></svg><svg width="58" height="58" viewBox="0 0 24 24" fill="none" stroke="#111" stroke-width="2" stroke-linejoin="round"><path d="M7 2.800 9.400 2.300l2 5-2.200 1.900c1 2.200 2.700 3.900 4.900 4.900l1.900-2.300 5 2-.5 2.500c-.4 1.900-1.900 3-3.700 2.800C10 18.300 5 13.300 4.200 6.500 4 4.700 5.100 3.200 7 2.800z" transform="translate(-.5,2)"/></svg></div></div>'''
    st='' if off is None else FIX+f'#w{{transform:translateY(-{off}px)}}'
    return f'<!doctype html><meta charset="utf-8"><style>{WA}{st}</style><div id="w">{top}<div class="th" id="th">{s}</div></div>'
async def shot(p,h,name):
    await p.set_content(h); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(150)
    f=f'{DEST}/{name}.jpg'; await p.screenshot(path='/tmp/_s.png'); Image.open('/tmp/_s.png').convert('RGB').save(f,quality=93); return f
async def chat(p,slug,name,av,online,rep,rows,marge=60):
    await p.set_content(wa(name,av,online,rep,rows)); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(200)
    geo=await p.evaluate("[...document.querySelectorAll('#th>*')].map(e=>{const r=e.getBoundingClientRect();return [r.top+scrollY,r.bottom+scrollY]})")
    end=geo[-1][1]+46; offs=[0]
    while offs[-1]+1350<end-4:
        bot=offs[-1]+1350; i=max(j for j,g in enumerate(geo) if g[0]<bot-marge)
        n=geo[i][0]+8
        if n<=offs[-1]+200: n=geo[i][1]-120
        offs.append(min(n,end-1350)); assert len(offs)<=10
    print(slug,len(offs)); out=[]
    for n,o in enumerate(offs,1): out.append(await shot(p,wa(name,av,online,rep,rows,round(o)),f'{slug}_k{n:02d}_{D}'))
    return out
m=lambda w,t,h:('m',w,t,h); fw=lambda w,t,h:('fw',w,t,h); sh=lambda w,t,h:('shot',w,t,h)
ME,TH='me','them'
PT1=[('day','Hoje'),m(ME,'Hoje fazemos 14 anos de casados. E tu mandaste-me a mensalidade do colégio.','18:07'),m(TH,'Vence hoje','18:09'),m(ME,'Eu sei que vence hoje, Paulo.','18:09'),m(TH,'Já paguei. E parabéns a nós ❤️','18:12'),m(ME,'Vou mandar-te uma coisa. Pus a nossa conversa toda no Ollie.','18:15'),
m(TH,'Quem é esse','18:16'),m(ME,'Uma IA. A Sandra do trabalho fez com o marido. Exportas a conversa do WhatsApp, ele lê os 14 anos, mensagem a mensagem, e escreve um relatório sobre o casal.','18:17'),m(TH,'Para quê','18:17'),m(ME,'Para alguém de fora ler. Eu já não sei explicar.','18:18'),
sh(ME,'Catorze anos, 8736 mensagens e umas saudades que eram do dentista','18:18'),m(TH,'Estou no supermercado','18:19'),
fw(ME,'Quem abrisse o vosso WhatsApp jurava que era o grupo de uma transportadora: [[“Foste buscar?” “Fui.” “Pagaste?” “Paguei.”]]\nSó no último ano foram 8736 mensagens. A palavra “saudades” aparece duas vezes. As duas são do dentista.','18:21'),
m(TH,'A do dentista está boa','18:23'),m(ME,'Não é para ter graça.','18:23'),
fw(ME,'Em março ela escreveu: “Estou cansada de uma maneira que dormir não resolve. [[Só queria que alguém me perguntasse como estou.]]”\nEle respondeu nove minutos depois: “Queres que vá buscar os miúdos?” Leu um problema de horários.','18:26'),
m(TH,'Mas eu fui buscar os miúdos','18:28'),m(ME,'Foste.','18:28'),m(TH,'Li um bocado na fila da caixa','18:41'),
fw(TH,'Quero ser justo com ele. Não escreve “amo-te”, mas em catorze anos [[nunca deixou o depósito dela chegar à reserva.]] Atesta-lhe o carro às escondidas, todas as quintas.\nÉ uma declaração de amor. Ela não a vê, porque o carro simplesmente anda.','18:42'),
m(TH,'Todas as quintas','18:42'),m(ME,'Eu achava que o carro gastava pouco.','18:43'),
fw(ME,'A frase mais honesta do chat é dela, de outubro: [[“Sabes a matrícula do meu carro de cor e não sabes como foi o meu dia.”]]\nEle leu às 22h31. Respondeu na manhã seguinte, com a lista das compras.','18:47'),
m(TH,'ZX-47-QA','18:49'),m(ME,'E o meu dia?','18:49'),m(TH,'Como foi o teu dia','18:50'),m(ME,'Agora não conta.','18:50'),m(TH,'Conta sim. Estou a perguntar','18:51'),m(ME,'Foi mau.','18:54'),m(TH,'Porquê','18:54'),m(ME,'Ainda estás na fila?','18:56'),m(TH,'Estou. Leite sem lactose ou normal?','18:57')]
PT2=[('day','Hoje'),m(TH,'então, desaparecida','01:53'),m(ME,'Acabámos em agosto, Tomás. E quem me bloqueou foste tu','07:58'),m(TH,'já te desbloqueei','08:06'),m(TH,'tenho saudades do croquete','08:06'),m(ME,'O Croquete está ótimo','08:07'),m(TH,'fiz uma coisa ontem. pus a nossa conversa toda no ollie','08:10'),m(ME,'No quê','08:10'),
m(TH,'uma IA. o meu irmão fez com a ex dele. mandas a conversa inteira do WhatsApp, ele lê tudo, os quatro anos, e escreve o que acha que aconteceu. queria ouvir alguém que não fosse nem eu nem tu','08:11'),m(ME,'E ele disse que a culpa é minha','08:12'),m(TH,'disse que é dos dois. mais minha','08:12'),
sh(TH,'Quatro anos, um rafeiro cor de mel e 17 jantares depois do fim','08:13'),m(ME,'Não vou ler isto às 8 da manhã','08:13'),
fw(TH,'Acabaram no início de agosto. Desde então ele [[“passou só para ver o Croquete”]] 21 vezes. Ficou para jantar em 17.\nEu contei: viram-se mais depois de acabar do que no último mês de namoro.','08:15'),
m(ME,'17 jantares','08:19'),m(TH,'cozinhas bem','08:19'),m(ME,'Pronto. Abri','08:31'),
fw(ME,'Em setembro ele escreveu: [[“preciso de um tempo sozinho. mas não desapareças, ok?”]] Quatro dias depois viu uma foto dela num bar e mandou “quem é esse de camisa azul?”.\nDevolveu o compromisso e ficou com os ciúmes.','08:34'),
m(ME,'O de camisa azul é meu primo, já agora','08:35'),m(TH,'agora já sei','08:35'),
fw(TH,'E ela diz que sim: ao jantar, à boleia das 5h para o aeroporto, à bicicleta dele na varanda. Até uma noite de outubro, à 1h: [[“eu não sou a tua sala de espera, Tomás.”]]\nO meu palpite: ela guarda três meses de “está tudo bem” e cobra tudo de uma vez.','08:39'),
m(ME,'Tu respondeste a isso com um polegar','08:40'),m(TH,'não sabia o que dizer','08:40'),m(ME,'Então diz agora','08:41'),m(TH,'lê a página 5 primeiro','08:46'),
fw(ME,'Uma aposta. Enquanto ele tiver o jantar, o cão e o colo sem ter de dar um nome a isto, [[não tem motivo nenhum para decidir.]]\nO que me provaria errado: ele pedir para voltar sem que ela tenha desaparecido antes.','08:49'),
m(TH,'essa doeu','08:50'),m(TH,'mas é justa','08:50'),m(ME,'E então','08:52'),m(TH,'então passo aí hoje para ver o croquete?','08:55'),m(ME,'Tomás','08:55'),m(TH,'só ver o croquete','08:56'),m(ME,'Ele vai à rua às 19h','08:57'),m(TH,'eu levo-o','08:57'),m(ME,'Eu não disse que podias','08:58')]
FR1=[('day','Aujourd’hui'),m(ME,'Tes affaires sont dans l’entrée. Dis-moi quand tu passes, je sortirai, j’ai pas envie de te croiser.','20:05'),m(TH,'ok...','20:07'),m(TH,'juste une question, mon sweat gris est dedans ?','20:08'),m(ME,'????','20:08'),m(TH,'et j’ai fait un truc cette nuit. j’ai filé toute notre conv à Ollie','20:10'),m(ME,'À qui','20:10'),
m(TH,'une IA. tu lui donnes toute la conv WhatsApp, les trois ans, il lit tout et il écrit ce qui s’est passé. je voulais l’avis de quelqu’un qui est ni toi ni moi','20:11'),m(ME,'T’as demandé à un robot qui avait raison','20:12'),m(TH,'j’ai demandé qui avait tort. il dit tous les deux','20:12'),
sh(TH,'Trois ans, un sweat gris et l’art de rompre sans jamais partir','20:13'),m(ME,'Je lis pas ça','20:13'),
fw(TH,'Vos trois ans tiennent dans un chiffre : sur 11 800 messages, elle en a envoyé 5 914 et lui 5 886.\n[[Personne ne court après l’autre. Vous tirez sur le même élastique, aussi fort l’un que l’autre.]]','20:15'),
m(ME,'28 messages d’écart','20:21'),m(ME,'bon, je l’ai ouvert','20:34'),
fw(ME,'En août, il écrit qu’il a besoin d’air. Elle répond : [[« Pareil, moi aussi je trouvais ça trop intense. »]]\nElle venait de se prendre un mur à pleine vitesse. C’est sa fierté qui tenait le volant, pour ne pas avoir l’air plus accro que lui.','20:36'),
m(ME,'j’ai jamais trouvé ça trop intense','20:37'),m(TH,'je sais maintenant','20:37'),
fw(TH,'Lui joue le mec détaché qui « ne force rien ». C’est pourtant lui qui parle de Lisbonne, du prénom du chien et de la couleur du canapé.\n[[Il ne panique jamais quand ça va mal. Il panique quand tout va bien.]]','20:41'),
m(TH,'ça pique','20:42'),fw(ME,'Chez vous, « faire une pause » dure à peu près trois jours. En octobre, elle le bloque.\n[[Il revient douze jours plus tard avec une vidéo de pizza.]] Elle répond en quatre minutes.','20:46'),
m(TH,'elle était bien cette vidéo','20:47'),m(ME,'elle était nulle','20:47'),m(TH,'et donc le sweat gris','20:57'),m(ME,'il est pas dans le carton','20:58'),m(TH,'donc tu l’as gardé','20:58'),m(ME,'il était pas avec tes affaires','20:59'),m(TH,'je passe demain 18h ?','21:03'),m(ME,'Préviens avant','21:03'),m(TH,'pour que tu sortes','21:04'),m(ME,'J’ai pas décidé','21:05')]
def notes():
    y='#DDA300'; a=f'fill="none" stroke="{y}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
    li=''.join(f'<li>{E(x)}</li>' for x in ['o primeiro “amo-te” foi dele. o último foi meu','a frase que ele mais me mandava: “logo se vê”','eu perguntava “está tudo bem?” 4 vezes por semana. ele, nunca','depois de cada discussão, quem escrevia primeiro era eu. 23 em 25 vezes','acabou em fevereiro. eu só percebi em maio'])
    return f'''<!doctype html><meta charset="utf-8"><style>{BASE}{FIX}body{{background:#fff;color:#141414}}
.st{{height:96px;padding:22px 66px 0 82px;display:flex;justify-content:space-between;align-items:center;font-size:40px;font-weight:600}}.st div{{display:flex;gap:14px;align-items:center}}
.br{{height:96px;padding:0 50px;display:flex;justify-content:space-between;align-items:center;color:{y};font-size:44px}}.br div{{display:flex;align-items:center;gap:14px}}.br .r{{gap:52px;font-weight:700}}
.d{{text-align:center;color:#9b9b9f;font-size:31px;margin:14px 0 20px}}.x{{padding:0 78px}}h1{{font-size:61px;line-height:1.17;font-weight:800;letter-spacing:-.025em}}
ul{{margin-top:34px}}li{{list-style:none;position:relative;padding-left:48px;font-size:43px;line-height:1.3;margin-bottom:20px}}li:before{{content:"–";position:absolute;left:0}}.e{{font-size:43px;margin-top:34px}}.e i{{display:inline-block;width:5px;height:52px;background:{y};vertical-align:-10px}}
.tb{{position:absolute;left:0;right:0;bottom:30px;display:flex;justify-content:space-between;padding:0 74px}}</style>
<div class="st"><span>01:52</span><div><svg width="50" height="32" viewBox="0 0 24 15" fill="#141414"><rect y="10" width="4" height="5" rx="1"/><rect x="6.300" y="7" width="4" height="8" rx="1"/><rect x="12.600" y="3.500" width="4" height="11.500" rx="1"/><rect x="19" width="4" height="15" rx="1"/></svg><svg width="44" height="33" viewBox="0 0 21 15.500" fill="none" stroke="#141414" stroke-width="2.300" stroke-linecap="round"><path d="M1.500 5.300a13 13 0 0 1 18 0M4.800 8.900a8.200 8.200 0 0 1 11.400 0"/><circle cx="10.500" cy="13" r="1.300" fill="#141414" stroke-width="1"/></svg><svg width="66" height="32" viewBox="0 0 31 15"><rect x=".8" y=".8" width="26" height="13.400" rx="4" fill="none" stroke="#a5a5a8" stroke-width="1.300"/><rect x="2.800" y="2.800" width="5" height="9.400" rx="1.800" fill="#F2382E"/><path d="M28.600 5v5c1-.4 1.700-1.400 1.700-2.500S29.600 5.400 28.600 5z" fill="#a5a5a8"/></svg></div></div>
<div class="br"><div><svg width="26" height="44" viewBox="0 0 14 22" {a}><path d="M11.500 2 2.500 11l9 9"/></svg>Notas</div><div class="r"><svg width="48" height="54" viewBox="0 0 24 27" {a}><path d="M12 17V3M7.500 7 12 2.500 16.500 7M7 11H4v13h16V11h-3"/></svg><svg width="54" height="54" viewBox="0 0 24 24" {a}><circle cx="12" cy="12" r="10"/><path d="M7.500 12h.01M12 12h.01M16.500 12h.01" stroke-width="2.800"/></svg>OK</div></div>
<div class="x"><div class="d">9 de outubro de 2026 às 01:52</div><h1>coisas que descobri quando deixei uma IA ler 3 anos de conversa com o meu ex</h1><ul>{li}</ul><div class="e" id="e">pronto. agora consigo seguir em frente 🤍<i></i></div></div>
<div class="tb"><svg width="54" height="54" viewBox="0 0 24 24" {a}><path d="M9 6h12M9 12h12M9 18h12M4 6h.01M4 12h.01M4 18h.01"/></svg><svg width="56" height="54" viewBox="0 0 24 24" {a}><path d="M12 4v16M4 12h16"/></svg><svg width="54" height="54" viewBox="0 0 24 24" {a}><path d="M5 19l1-4L17 4l3 3L9 18z"/></svg><svg width="54" height="54" viewBox="0 0 24 24" {a}><path d="M12 4H4v16h16v-8M10 14l1-3 8-8 2 2-8 8z"/></svg></div>'''
SN=BASE+OLC+FIX+f'''@font-face{{font-family:SS;src:url(data:font/woff2;base64,{SS})}}body{{background:#fff;color:#111;display:flex;flex-direction:column;justify-content:center;padding:0 28px}}
.c{{font-size:49px;line-height:62px;margin:0 0 42px}}.k{{background:#EFEAE2;border-radius:36px;padding:28px 30px 34px;display:flex;flex-direction:column;gap:12px}}
.k .dy{{align-self:center;background:#fff;border-radius:10px;font-size:26px;color:#54656F;padding:7px 20px;margin-bottom:8px}}
.k .o{{max-width:800px;border-radius:20px;padding:14px 24px;font-size:41px;line-height:51px;display:flex;align-items:flex-end;gap:20px;box-shadow:0 1px 1px rgba(0,0,0,.1)}}.k .o i{{font-style:normal;font-size:25px;line-height:30px;color:#78868d;white-space:nowrap;display:flex;gap:6px;align-items:center}}.k .o i svg{{width:30px;height:18px}}
.o.t{{align-self:flex-start;background:#fff}}.o.m{{align-self:flex-end;background:#D9FDD3}}.o.n{{margin-top:12px}}
.rp{{background:#fff;border-radius:34px;padding:46px 46px 0}}.rh{{display:flex;align-items:center;gap:22px;border-bottom:2px solid #eee;padding-bottom:28px;font-size:36px;font-weight:700}}.rh small{{display:block;font-weight:400;font-size:28px;color:#777;margin-top:2px}}.rh .ol{{width:94px;height:94px;box-shadow:0 0 0 2px #ddd}}
.rp h2{{font:400 58px/66px SS,serif;margin:34px 0 26px;letter-spacing:-.01em}}.rp p{{font-size:37px;line-height:49px;margin-bottom:24px}}.rp mark{{background:#FFD166;-webkit-box-decoration-break:clone;box-decoration-break:clone;padding:2px 3px}}'''
REP=lambda cut:f'''<div class="rp" style="height:{cut}px;overflow:hidden"><div class="rh">{OL}<div>Ollie<small>Li a conversa toda. Eis o que acho.</small></div></div><h2>Não és o namorado dela. És o carregador dela.</h2><p>Miguel, li tudo. Ela não está confusa contigo. Sabe muito bem o que és: o carregador que ela liga aos 3% e tira da tomada assim que enche.</p><p>Sempre que te afastas, ela aproxima-se. Sempre que te aproximas, ela afasta-se. Gosta de ti? Gosta. <mark>O suficiente para te manter. Não o suficiente para te escolher.</mark></p><p>Passas a vida a perguntar o que vocês são. Ela passa a vida a responder. Tu é que não gostas da resposta. Quer o teu carinho, só não quer compromisso.</p><p>Por isso, o próximo passo é este. Nada de testamentos às duas da manhã. Nada de mais uma</p></div>'''
def snip(cap,day,rows):
    s=f'<div class="dy">{day}</div>' if day else ''; pv=None
    for w,t,h in rows:
        s+=f'<div class="o {w}{" n" if pv and pv!=w else ""}">{E(t)}<i>{h}{TK if w=="m" else ""}</i></div>'; pv=w
    return f'<!doctype html><meta charset="utf-8"><style>{SN}</style><div class="c">{E(cap)}</div><div class="k">{s}</div>'
CV=lambda im,lines,sub,fs,extra='':f'''<!doctype html><meta charset="utf-8"><style>{BASE}{FIX}body{{background:#000;position:relative}}.i{{position:absolute;inset:0;background:url({im}) center top/cover}}.s{{position:absolute;inset:0;background:linear-gradient(rgba(0,0,0,0) 38%,rgba(0,0,0,.82) 70%,#000 96%)}}
.h{{position:absolute;left:0;right:0;bottom:{sub[1]}px;text-align:center;color:#fff;font:400 {fs}px/{int(fs*1.13)}px Anton;text-transform:uppercase;letter-spacing:.3px}}.h em{{font-style:normal;color:#4C97F5}}.u{{position:absolute;bottom:52px;left:0;right:0;text-align:center;color:#e6e6e6;font-size:31px;font-weight:700;letter-spacing:.3px}}</style><div class="i"></div><div class="s"></div><div class="h">{lines}</div><div class="u">{sub[0]}</div>{extra}'''
def mina():
    arrow='<div style="position:absolute;left:484px;bottom:118px;width:112px;height:112px;border-radius:20px;background:linear-gradient(#8DB6D8,#4F86B5);display:grid;place-items:center"><svg width="76" height="76" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="4.200" stroke-linecap="square"><path d="M20 12H5M11 5l-7 7 7 7"/></svg></div>'
    return CV(img('man_nacht'),'A miúda com<br>quem ando só<br>larga pérolas',('',250),146,arrow)
ST=BASE+FIX+'''body{background:#0C0C0E;color:#F1F0EE;padding:84px 76px}h1{font-size:75px;line-height:78px;font-weight:700;letter-spacing:-.03em;margin-bottom:36px}p{font-size:44px;line-height:59px;margin-bottom:29px;letter-spacing:-.008em}
.q{display:table;background:#2A2A2D;border-radius:44px;padding:23px 37px;font-size:42px;line-height:52px;margin-bottom:15px;max-width:800px}.q.w{background:#0A84FF;margin-left:auto}.q+p{margin-top:28px}.q.w{margin-bottom:0}'''
story=lambda h,body:f'<!doctype html><meta charset="utf-8"><style>{ST}</style><h1>{h}</h1>'+''.join((f'<p>{E(x[1])}</p>' if x[0]=='p' else f'<div class="q {"w" if x[0]=="w" else ""}">{E(x[1])}</div>') for x in body)
P=lambda t:('p',t); Q=lambda t:('q',t); W=lambda t:('w',t)
FR3=[('Six ans, un aller simple et le mensonge gardé pour le dernier soir',[P('Salut Camille, c’est Ollie. J’ai lu les 13 870 messages entre Hugo et toi. Six ans, qui démarrent par deux lycéens en plein débat : est-ce qu’un kebab à 11 h compte comme un petit-déj ?'),P('Vous n’êtes pas seulement sortis ensemble. Vous avez grandi ensemble. Presque toutes tes premières fois ont son prénom.'),P('Pour comprendre pourquoi ça ne te semble toujours pas fini, il faut revenir à un soir de mars 2025. Tu sais lequel.')]),
('Le soir où vous êtes devenus quittes',[P('Mars 2025. Tu lui racontes ce qui s’est passé avec Enzo, à Biarritz. Tu n’adoucis rien, tu ne demandes pas pardon. Tu écris : « je mérite pas que tu restes ». Tu essayais de partir.'),P('Neuf minutes plus tard, Hugo avoue à son tour. Le Nouvel An. Une fille, à la fête de son cousin.'),Q('donc on est quittes'),Q('personne part'),P('Tu es restée. Garde ces neuf minutes en tête. J’y reviendrai.')]),
('Vingt mois à rembourser',[P('Être quittes n’a pas allégé ta culpabilité. Ça l’a figée.'),P('Depuis ce soir-là, tu lui rembourses tout. Chaque resto, chaque plein, un café à 3 €, presque toujours dans l’heure. Cinquante-quatre fois. Tu lui rends même un collier d’anniversaire. Tu proposes de sauter vos cinq ans : « on fait rien cette année, ok ? »'),P('Tu n’étais pas froide. Chacun de ses gestes gentils ressemblait à une facture que tu ne pourrais jamais payer.'),P('Deux personnes qui se sont trompées devraient se sentir à égalité. Toi, jamais. Pendant quatre mille messages, je n’ai pas compris pourquoi. Puis je suis arrivé en novembre.')]),
('Le message qui m’a arrêté',[P('Novembre 2026. Tu venais d’atterrir à Montréal, pour de bon. À 21h47, Hugo t’écrit :'),Q('faut que je te dise un truc'),Q('je t’ai jamais trompée. jamais'),Q('j’ai inventé ça ce soir-là pour que tu partes pas'),P('Et toi, tu réponds :'),W('je crois que je le savais'),P('Je suis remonté à ces neuf minutes. Il n’y a jamais eu de fille. Pendant vingt mois, tu as remboursé quelqu’un à qui tu ne devais rien.')]),
('Pourquoi ce soir-là',[P('Pourquoi avouer après vingt mois, le soir où tu es à 5 500 kilomètres ?'),P('Il dit que c’était par honnêteté. Mon pari est différent : une vérité qu’on garde presque deux ans et qu’on sort le soir du départ, ce n’est pas un cadeau.'),P('En mars, le mensonge t’a empêchée de partir. En novembre, la vérité t’a empêchée de partir en paix. Il s’est débarrassé de sa part de culpabilité et te l’a laissée en entier, à la porte d’embarquement.'),P('Ce qui me donnerait tort : qu’il te l’ait dit n’importe quel autre soir. Il en a eu six cents.')]),
('Ce qui était vrai, et ce que je ferais',[P('Hugo n’est pas un monstre. Tous les jours, pendant six ans, il t’a demandé si tu avais mangé. Il a roulé quatre heures pour t’attendre devant l’hôpital, le jour où ton père s’est fait opérer. Il a menti parce qu’il avait plus peur de te perdre que de te mentir.'),P('Mais toi, tu as dit la vérité le pire soir de ta vie. Lui a répondu par une histoire. Toute la différence est là.'),P('Cette culpabilité, tu ne la lui dois pas. Pose-la, Camille. Tu as déjà payé. Cinquante-quatre fois.')])]
DK=BASE+OLC+FIX+'''body{background:#000;color:#fff;padding:0 44px}.z{border-radius:54px;padding:27px 38px;font-size:47px;line-height:57px;max-width:720px;margin-bottom:14px;display:table}.z.w{background:#2F8BFF;margin-left:auto}.z.q{background:#262629}
.sc{margin-left:auto;width:720px;background:#141416;border:2px solid #29292c;border-radius:54px;padding:110px 60px 120px}.sc .hd{display:flex;align-items:center;gap:16px;font-size:32px;color:#d2d2d6;margin-bottom:26px}.sc .t{font-size:46px;line-height:55px;font-weight:700;letter-spacing:-.02em}'''
def dark8(): return f'<!doctype html><meta charset="utf-8"><style>{DK}</style><div style="height:200px"></div><div class="z w">salut hugo</div><div class="z w">j’ai fait lire nos messages à ollie. les six ans</div><div class="sc"><div class="hd">{OL}Le rapport d’Ollie</div><div class="t">Six ans, un aller simple et le mensonge gardé pour le dernier soir</div></div>'
def dark9(): return f'<!doctype html><meta charset="utf-8"><style>{DK}</style><div style="height:345px"></div>'+''.join(f'<div class="z q">{t}</div>' for t in ['camille','wow','je l’ai lu au moins 3 fois','et si je t’appelais ? qu’on en parle pour de vrai'])
def tags():
    T=[[('🍻','Le groupe de potes',0),('❤️‍🔥','Ton couple',1)],[('🏡','Le groupe famille',2),('🫠','La situationship',0)],[('🥀','Ton ex',1),('💼','Le groupe du taf',0)],[('👀','Ton crush',2),('👯','Ta bestie',1)],[('📱','Ton date en cours',0),('✈️','L’amour à distance',2)],[('🦋','La nouvelle histoire',1),('💍','Mariés',0)]]
    C=['background:#fff;color:#111','background:#4C97F5;color:#fff','background:#232326;color:#fff']; rot=[-4,3,3,-2,-3,4,2,-4,-2,3,4,-3]; k=0; s=''
    for r in T:
        s+='<div style="display:flex;justify-content:center;gap:24px;margin-bottom:34px">'
        for e,t,c in r: s+=f'<span style="{C[c]};transform:rotate({rot[k]}deg);border-radius:52px;padding:22px 36px;font-size:41px;font-weight:700;white-space:nowrap">{e} {t}</span>'; k+=1
        s+='</div>'
    return f'<!doctype html><meta charset="utf-8"><style>{BASE}{FIX}body{{background:#000;color:#fff;text-align:center}}</style><div style="font:400 112px/124px Anton;margin:112px 0 92px">QUE PENSERAIT OLLIE<br>DE <span style="color:#4C97F5">TES CONVS ?</span></div>{s}<div style="position:absolute;bottom:62px;left:0;right:0;font-size:40px;font-weight:700;color:#d9d9d9">whatolliethinks.com</div>'
grad='''<!doctype html><meta charset="utf-8"><style>'''+BASE+FIX+'''body{background:radial-gradient(ellipse 62% 46% at 104% 66%,#ffca3a 0%,rgba(255,190,50,.85) 30%,rgba(255,160,40,0) 100%),linear-gradient(180deg,#ff2d55 0%,#ff4d3d 34%,#ff7a22 66%,#ff8a14 100%);display:flex;align-items:center;justify-content:center;text-align:center;color:#fff;font-weight:700;font-size:62px;line-height:77px;letter-spacing:-1px}p+p{margin-top:77px}</style><div><p>il a dit « on est<br>juste amis » alors<br>j’ai donné nos<br>9 000 messages à un<br>détective IA pour avoir<br>un deuxième avis.</p><p>le détective<br>a dit : frérot.</p></div>'''
def fusain(): return f'''<!doctype html><meta charset="utf-8"><style>{BASE}{FIX}body{{background:url({img('fusain')}) center/cover}}div{{position:absolute;left:0;right:0;bottom:150px;text-align:center;color:#fff;font:700 66px/88px 'Open Sans','Noto Sans',Inter;text-shadow:0 2px 18px rgba(0,0,0,.45)}}body:after{{content:"";position:absolute;inset:55% 0 0;background:linear-gradient(rgba(30,20,20,0),rgba(30,20,20,.72))}}div{{z-index:2}}</style><div>Il n’existe que dans tes<br>messages…</div>'''
def sheet(fs,name,cols=None):
    cols=cols or len(fs); rows=-(-len(fs)//cols); im=Image.new('RGB',(330*cols-10,415*rows-3),'#777')
    for i,f in enumerate(fs): im.paste(Image.open(f).resize((320,400),Image.LANCZOS),(330*(i%cols),415*(i//cols)))
    im.save(f'{DEST}/{name}.jpg',quality=90)
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(); p=await b.new_page(viewport=dict(width=1080,height=1350)); O={}
        O['PT_1_REL_14anos']=await chat(p,'PT_1_REL_14anos','Paulo','av_paulo','online','O relatório do Ollie',PT1)
        O['PT_2_EX_croquete']=await chat(p,'PT_2_EX_croquete','Tomás','av_tomas','online','O relatório do Ollie',PT2)
        O['PT_3_EX_notas']=[await shot(p,notes(),f'PT_3_EX_notas_{D}')]; print('notas',await p.evaluate("document.getElementById('e').getBoundingClientRect().bottom"))
        s=lambda n:f'PT_4_SIT_perolas_k{n:02d}_{D}'; S=[mina(),
         snip('ela largou mais uma pérola 😭','Sexta',[('t','porque é que acabo sempre a falar contigo a esta hora','01:47'),('t','és a minha pessoa preferida, sabias','01:50'),('m','tu também és a minha','01:53'),('t','não te habitues 😌','01:56')]),
         snip('no dia a seguir estava assim 🧊','Sábado',[('m','gostei de falar contigo ontem','11:20'),('t','ontem o quê ahah','11:23'),('m','disseste que eu era a tua pessoa preferida','11:26'),('t','estava cheia de sono','11:29')]),
         snip('4 dias sem responder e do nada isto','Quarta',[('t','com quem é que estavas ontem?','23:12'),('m','no futebol com a malta','23:13'),('t','hm','23:15'),('m','porquê?','23:16'),('t','nada. só perguntei','23:18')]),
         snip('aí perguntei-lhe diretamente','Domingo',[('m','afinal nós estamos a fazer o quê?','20:05'),('t','porque é que tens de pôr nome a tudo','20:08'),('t','deixa andar','20:11'),('m','assim não dá mais para mim','20:14'),('t','ok então 🙂','20:17')]),
         snip('3 dias depois largou a pérola final 🫠','Quarta',[('t','estás acordado?','02:09'),('t','saudades','02:10'),('t','não fiques estranho','02:12')]),
         f'<!doctype html><meta charset="utf-8"><style>{SN}</style><div class="c">então mandei a conversa toda ao ollie e ELE foi direto 😭</div><div class="k" style="padding:22px 22px 0">{REP(1010)}</div>',
         f'<!doctype html><meta charset="utf-8"><style>{SN}</style><div class="c">e depois mandei-lhe isto 😭</div><div class="k"><div style="align-self:flex-end;background:#D9FDD3;border-radius:22px;padding:14px;width:596px;height:640px;overflow:hidden"><div style="width:1000px;transform:scale(.568);transform-origin:0 0">{REP(1080)}</div></div><div class="o t n">AHAHAHAHAHAH<i>23:48</i></div><div class="o t">meu deus, estou parva 😭<i>23:49</i></div><div class="o t">já li 3 vezes<i>23:51</i></div></div>']
        O['PT_4_SIT_perolas']=[await shot(p,h,s(i)) for i,h in enumerate(S,1)]
        O['FR_1_EX_sweatgris']=await chat(p,'FR_1_EX_sweatgris','Julien','av_julien','en ligne','Le rapport d’Ollie',FR1,marge=200)
        O['FR_2_SIT_fusain']=[await shot(p,fusain(),f'FR_2_SIT_fusain_{D}')]
        s=lambda n:f'FR_3_EX_6ans_k{n:02d}_{D}'
        S=[CV(img('stel'),'Elle l’a trompé. Il<br>a dit que lui aussi.<br>Puis Ollie a lu<br><em>6 ans de messages</em>',('SWIPE POUR LA SUITE',112),112)]+[story(E(h),x) for h,x in FR3]+[dark8(),dark9(),tags()]
        O['FR_3_EX_6ans']=[]
        for i,h in enumerate(S,1):
            O['FR_3_EX_6ans'].append(await shot(p,h,s(i)))
            if 2<=i<=7: print('story',i,await p.evaluate("Math.round(document.body.lastElementChild.getBoundingClientRect().bottom)"))
        O['FR_4_BF_detective']=[await shot(p,grad,f'FR_4_BF_detective_{D}')]
        for k,f in O.items():
            if len(f)>1: sheet(f,f'overzicht_{k}',5 if len(f)>8 else 4)
        for l in ('PT','FR'): sheet([O[k][0] for k in O if k.startswith(l)],f'overzicht_{l}')
        await b.close()
asyncio.run(main())

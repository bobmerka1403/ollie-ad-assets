"""BR 25-12-2026: drie statics voor Brazilië (Braziliaans Portugees).

1. BR_1_boleto      carrousel, 8 kaarten: lichte WhatsApp-chat, getrouwd stel, alleen nog logistiek
2. BR_2_farofa      carrousel, 8 kaarten: lichte WhatsApp-chat met de ex, de hond als excuus
3. BR_3_notas       één beeld: iPhone-notitie met vijf vondsten

`python3 gen.py` schrijft de jpg's en de overzichtsbladen naar landen/2026-12-25/BR/.
De chat wordt eerst als één lange draad opgemaakt en gemeten; daarna wordt hij zo over 8 kaarten
verdeeld dat elke kaart begint met het laatste korte bericht van de vorige.
"""
import html, os, re, sys
from PIL import Image
from playwright.sync_api import sync_playwright

E = html.escape
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
OUT = os.path.join(ROOT, 'landen', '2026-12-25', 'BR')
TMP = sys.argv[1] if len(sys.argv) > 1 else '/tmp/br_landen_html'
os.makedirs(OUT, exist_ok=True)
os.makedirs(TMP, exist_ok=True)

W, H = 1080, 1350
TOP, INP = 150, 124          # hoogte kopbalk en invoerbalk
AVAIL = H - TOP - INP - 34   # ruimte voor berichten
NCARDS = 8

BASE = "*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;font-family:'Inter','Noto Color Emoji',sans-serif}"

CHAT = BASE + """
body{background:#EFEAE2;position:relative}
.top{height:150px;background:#F7F7F7;border-bottom:2px solid #DADADA;display:flex;align-items:center;padding:0 30px;gap:24px}
.back{width:28px;height:28px;border-left:6px solid #007AFF;border-bottom:6px solid #007AFF;transform:rotate(45deg);margin:0 4px 0 14px}
.av{width:96px;height:96px;border-radius:50%;color:#fff;font-size:44px;font-weight:600;display:grid;place-items:center}
.nm{color:#111B21;font-size:42px;font-weight:600;line-height:1.15}.nm small{display:block;color:#667781;font-size:29px;font-weight:400;margin-top:2px}
.ics{margin-left:auto;display:flex;gap:44px;align-items:center;margin-right:10px}
.cam{width:48px;height:34px;border:5px solid #007AFF;border-radius:9px;position:relative}.cam:after{content:"";position:absolute;right:-24px;top:3px;border:9px solid transparent;border-right:14px solid #007AFF}

.th{padding:18px 30px 0;display:flex;flex-direction:column}
.th>*{margin-top:10px}.th>.sw{margin-top:26px}.th>:first-child{margin-top:0}
.day{align-self:center;background:#fff;color:#54656F;font-size:28px;padding:8px 24px;border-radius:14px;box-shadow:0 1px 1px rgba(0,0,0,.12)}
.b{font-size:44px;line-height:1.26;padding:18px 26px 16px;border-radius:20px;max-width:840px;color:#111B21;box-shadow:0 1px 1px rgba(0,0,0,.13)}
.b i{font-style:normal;color:#667781;font-size:29px;margin-left:22px;float:right;margin-top:20px;white-space:nowrap}
.me{align-self:flex-end;background:#D9FDD3}.me.sw{border-top-right-radius:5px}
.b.me>i:after{content:" ✓✓";color:#53BDEB;letter-spacing:-7px;font-weight:700}
.them{align-self:flex-start;background:#fff}.them.sw{border-top-left-radius:5px}
.fw{display:flex;align-items:center;gap:18px;max-width:none}
.fw.me{flex-direction:row-reverse;background:none;box-shadow:none;padding:0}.fw.them{background:none;box-shadow:none;padding:0}
.fw .bb{width:880px;padding:10px 10px 10px;border-radius:20px;box-shadow:0 1px 1px rgba(0,0,0,.13)}
.fw.me .bb{background:#D9FDD3}.fw.them .bb{background:#fff}
.fw .lab{color:#667781;font-size:28px;font-style:italic;padding:2px 10px 8px}
.fw .blk{background:#0E0E10;color:#fff;border-radius:14px;padding:28px 30px;font-size:40px;line-height:1.36;font-weight:500}
.fw .blk mark{background:#FFE14D;color:#111;padding:1px 6px;border-radius:4px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.fw .tm{text-align:right;color:#667781;font-size:28px;padding:8px 8px 0}
.fw.me .tm:after{content:" ✓✓";color:#53BDEB;letter-spacing:-7px;font-weight:700}
.fw .arr{width:68px;height:68px;border-radius:50%;background:rgba(84,101,111,.28);flex:none;display:grid;place-items:center}
.shot{background:#0E0E10;border-radius:14px;padding:30px 30px 34px;color:#fff}
.shot .hd{display:flex;align-items:center;gap:16px;color:#B9BCC2;font-size:32px;font-weight:600;margin-bottom:20px}
.shot .t{font-size:54px;line-height:1.16;font-weight:800;letter-spacing:-.01em}
.ol{position:relative;display:inline-block;width:56px;height:56px;border-radius:50%;background:#fff;flex:none}
.ol:before,.ol:after{content:'';position:absolute;top:32%;width:13%;height:30%;border-radius:50%;background:#17181C}.ol:before{left:31%}.ol:after{right:31%}
.ol i{position:absolute;top:60%;width:17%;height:11%;border-radius:50%;background:#FFB3C7}.ol i:first-child{left:13%}.ol i:last-child{right:13%}
.inp{position:absolute;left:0;right:0;bottom:0;height:124px;background:#F7F7F7;border-top:2px solid #DADADA;display:flex;gap:22px;align-items:center;padding:0 26px}
.inp .pl{font-size:60px;color:#007AFF;font-weight:300;line-height:1}
.inp .f{flex:1;height:78px;border-radius:40px;background:#fff;border:2px solid #DADADA;color:#8696A0;font-size:34px;display:flex;align-items:center;padding-left:34px}
.inp .mic{width:30px;height:46px;border:5px solid #007AFF;border-radius:16px}
"""

ARROW = '<svg width="38" height="38" viewBox="0 0 24 24"><path d="M14 5l7 7-7 7v-4.2C8.5 14.8 5.2 16.3 3 20c.6-5.6 3.8-10 11-10.8z" fill="#fff"/></svg>'
PHONE = '<svg width="46" height="46" viewBox="0 0 24 24" fill="none" stroke="#007AFF" stroke-width="2.2" stroke-linejoin="round"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 006 6L16 13l5 2v4a2 2 0 01-2 2A16 16 0 013 5a2 2 0 012-2z"/></svg>'
OLLIE = '<span class="ol"><i></i><i></i></span>'


def mk(text):
    """[[...]] wordt geel gemarkeerd."""
    return re.sub(r'\[\[(.+?)\]\]', r'<mark>\1</mark>', E(text))


def item(r, sw):
    k, who = r[0], r[1] if len(r) > 1 else ''
    s = ' sw' if sw else ''
    if k == 'day':
        return f'<div class="day">{E(r[1])}</div>'
    if k == 'm':
        return f'<div class="b {who}{s}">{E(r[2])}<i>{r[3]}</i></div>'
    if k == 'fw':
        return (f'<div class="fw {who}{s}"><div class="bb"><div class="lab">↪ Encaminhada</div>'
                f'<div class="blk">{mk(r[2])}</div><div class="tm">{r[3]}</div></div><div class="arr">{ARROW}</div></div>')
    if k == 'shot':
        return (f'<div class="fw {who}{s}"><div class="bb"><div class="shot"><div class="hd">{OLLIE}<span>Relatório do Ollie</span></div>'
                f'<div class="t">{E(r[2])}</div></div><div class="tm">{r[3]}</div></div><div class="arr">{ARROW}</div></div>')
    raise ValueError(k)


def thread(rows, first_sw=True):
    h, prev = '', None
    for i, r in enumerate(rows):
        who = r[1] if r[0] != 'day' else 'day'
        h += item(r, sw=(who != prev))
        prev = who
    return h


def chat_page(name, initial, color, rows, full=False):
    top = (f'<div class="top"><div class="back"></div><div class="av" style="background:{color}">{E(initial)}</div>'
           f'<div class="nm">{E(name)}<small>online</small></div><div class="ics"><div class="cam"></div>{PHONE}</div></div>')
    inp = '' if full else '<div class="inp"><div class="pl">+</div><div class="f">Mensagem</div><div class="mic"></div></div>'
    size = '' if full else 'html,body{height:1350px;overflow:hidden}'
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CHAT}{size}</style></head><body>'
            f'{top}<div class="th" id="th">{thread(rows)}</div>{inp}</body></html>')


def pack(hs, cap, short):
    """Verdeel berichten (hoogtes hs) over kaarten van hooguit cap px; elke volgende kaart
    begint met het laatste bericht van de vorige als dat kort is."""
    cards, cur, used = [], [], 0
    i = 0
    while i < len(hs):
        if cur and used + hs[i] > cap:
            cards.append(cur)
            last = cur[-1]
            cur, used = ([last], hs[last]) if short[last] else ([], 0)
            continue
        cur.append(i)
        used += hs[i]
        i += 1
    cards.append(cur)
    return cards


def shoot(pg, htmltext, path, name):
    p = os.path.join(TMP, name + '.html')
    open(p, 'w').write(htmltext)
    pg.set_viewport_size({'width': W, 'height': H})
    pg.goto('file://' + p)
    pg.wait_for_timeout(120)
    png = os.path.join(TMP, name + '.png')
    pg.screenshot(path=png)
    Image.open(png).convert('RGB').save(path, quality=92)


def carousel(pg, slug, name, initial, color, rows):
    p = os.path.join(TMP, slug + '_full.html')
    open(p, 'w').write(chat_page(name, initial, color, rows, full=True))
    pg.goto('file://' + p)
    pg.wait_for_timeout(150)
    geo = pg.evaluate("""() => [...document.querySelectorAll('#th > *')].map(e => {
        const s = getComputedStyle(e); return e.offsetHeight + parseFloat(s.marginTop)})""")
    short = [r[0] == 'm' and geo[i] < 150 for i, r in enumerate(rows)]
    lo, hi = max(geo), AVAIL
    if len(pack(geo, hi, short)) > NCARDS:
        raise SystemExit(f'{slug}: past niet op {NCARDS} kaarten ({len(pack(geo, hi, short))})')
    while hi - lo > 2:           # kleinste kaarthoogte waarbij het nog op 8 kaarten past: gelijkmatig gevuld
        mid = (lo + hi) // 2
        if len(pack(geo, mid, short)) <= NCARDS:
            hi = mid
        else:
            lo = mid
    cards = pack(geo, hi, short)
    if len(cards) != NCARDS:
        raise SystemExit(f'{slug}: {len(cards)} kaarten in plaats van {NCARDS}')
    files = []
    for n, idx in enumerate(cards, 1):
        f = os.path.join(OUT, f'{slug}_k{n:02d}.jpg')
        shoot(pg, chat_page(name, initial, color, [rows[i] for i in idx]), f, f'{slug}_k{n:02d}')
        over = pg.evaluate("() => { const t = document.getElementById('th'); return t.offsetTop + t.offsetHeight - (1350 - 124) }")
        if over > 0:
            raise SystemExit(f'{slug} kaart {n}: {over}px te lang')
        files.append(f)
    return files


def sheet(files, path):
    im = Image.new('RGB', (432 * len(files), 540), '#fff')
    for i, f in enumerate(files):
        im.paste(Image.open(f).resize((432, 540), Image.LANCZOS), (432 * i, 0))
    im.save(path, quality=90)


# ---------------------------------------------------------------- ad 1: getrouwd stel (bron 1178879011139505)
A1 = [
    ('day', 'Hoje'),
    ('m', 'me', 'hoje a gente faz 12 anos de casados', '19:12'),
    ('m', 'me', 'e a única coisa que você me mandou foi o boleto da escola', '19:12'),
    ('m', 'them', 'vence hoje', '19:14'),
    ('m', 'me', 'eu sei que vence, Marcelo', '19:14'),
    ('m', 'them', 'então já paguei', '19:15'),
    ('m', 'them', 'e parabéns pra nós ❤️', '19:15'),
    ('m', 'me', 'vou te mandar uma coisa', '19:17'),
    ('m', 'me', 'coloquei a nossa conversa inteira no Ollie', '19:17'),
    ('m', 'them', 'quem é Ollie', '19:18'),
    ('m', 'me', 'uma IA. a Bia do trabalho fez com o marido dela', '19:19'),
    ('m', 'me', 'você exporta a conversa do WhatsApp, ele lê os 12 anos e escreve um relatório sobre o casal', '19:19'),
    ('m', 'them', 'pra quê', '19:20'),
    ('m', 'me', 'pra alguém de fora ler. eu já não consigo mais explicar', '19:21'),
    ('shot', 'me', 'Doze anos, 8.736 mensagens e uma “saudade” que veio da academia', '19:22'),
    ('m', 'them', 'tô no mercado', '19:24'),
    ('fw', 'me', 'Quem abre o WhatsApp de vocês acha que caiu no grupo de uma empresa de entregas. [[“Buscou?” “Busquei.” “Pagou?” “Paguei.”]] Só no último ano foram 8.736 mensagens. A palavra “saudade” aparece duas vezes. As duas numa mensagem encaminhada da academia.', '19:26'),
    ('m', 'them', 'a da academia é boa', '19:27'),
    ('m', 'me', 'não era pra ser engraçado', '19:27'),
    ('fw', 'me', 'Em março ela escreveu: [[“tô cansada de um jeito que dormir não resolve. só queria que alguém perguntasse como eu tô.”]] Ele respondeu nove minutos depois: “quer que eu busque as crianças?”. Ele leu um problema de agenda. Não era.', '19:29'),
    ('m', 'them', 'mas eu busquei as crianças', '19:31'),
    ('m', 'me', 'buscou', '19:31'),
    ('m', 'them', 'li um pedaço na fila do caixa', '19:36'),
    ('fw', 'me', 'Agora, sendo justo com ele: o Marcelo não escreve “eu te amo”. Mas em doze anos [[o tanque do carro dela nunca chegou na reserva.]] Ele abastece escondido, todo domingo à noite. É uma declaração de amor que ela não enxerga, porque o carro simplesmente anda.', '19:39'),
    ('m', 'them', 'todo domingo', '19:41'),
    ('m', 'me', 'eu achava que o carro era econômico', '19:42'),
    ('fw', 'me', 'A frase mais honesta da conversa é dela, de outubro: [[“você sabe de cor a placa do meu carro e não sabe me dizer como foi o meu dia.”]] Ele visualizou às 22h31. Respondeu na manhã seguinte, com a lista do mercado.', '19:46'),
    ('m', 'them', 'RTK4E27', '19:49'),
    ('m', 'me', 'e o meu dia?', '19:50'),
    ('m', 'them', 'como foi seu dia', '19:51'),
    ('m', 'me', 'agora não vale', '19:51'),
    ('m', 'them', 'vale sim. tô perguntando', '19:52'),
    ('m', 'me', 'foi ruim', '19:53'),
    ('m', 'them', 'por quê', '19:53'),
    ('m', 'me', 'você ainda tá na fila?', '19:55'),
    ('m', 'them', 'tô. café extraforte ou tradicional?', '19:56'),
]

# ---------------------------------------------------------------- ad 2: de ex en de hond (bron 1164567922755184)
A2 = [
    ('day', 'Hoje'),
    ('m', 'them', 'e aí sumida', '02:13'),
    ('m', 'me', 'a gente terminou faz quatro meses, Thiago', '08:04'),
    ('m', 'me', 'e quem me bloqueou foi você', '08:04'),
    ('m', 'them', 'já desbloqueei', '08:09'),
    ('m', 'them', 'tô com saudade do farofa', '08:09'),
    ('m', 'me', 'o Farofa tá ótimo', '08:10'),
    ('m', 'them', 'fiz um negócio ontem', '08:12'),
    ('m', 'them', 'joguei nossa conversa inteira no ollie', '08:12'),
    ('m', 'me', 'no quê?', '08:13'),
    ('m', 'them', 'uma ia. meu primo fez com a ex dele', '08:14'),
    ('m', 'them', 'ele lê os três anos e escreve o que acha que aconteceu', '08:15'),
    ('m', 'them', 'queria ouvir de alguém que não fosse nem eu nem você', '08:15'),
    ('m', 'me', 'e ele falou que a culpa é minha', '08:16'),
    ('m', 'them', 'falou que é dos dois. mais minha', '08:17'),
    ('shot', 'them', 'Três anos, um vira-lata chamado Farofa e 21 jantares depois do fim', '08:18'),
    ('m', 'me', 'não vou ler isso às 8 da manhã', '08:20'),
    ('fw', 'them', 'Vocês terminaram há quatro meses. De lá pra cá, o Thiago apareceu 27 vezes [[“só pra ver o Farofa”]] e ficou pra jantar em 21 delas. Vocês se viram mais depois do término do que no último mês de namoro.', '08:22'),
    ('m', 'me', '21 jantares', '08:24'),
    ('m', 'them', 'você cozinha bem', '08:24'),
    ('m', 'me', 'tá. abri', '08:26'),
    ('fw', 'them', 'Três semanas depois do fim, ele escreveu que precisava de um tempo sozinho, [[“mas não some não, tá?”]] Quatro dias depois viu uma foto dela num bar e perguntou quem era o cara de camisa verde. Ele devolveu o compromisso e ficou com o ciúme.', '08:29'),
    ('m', 'me', 'o de camisa verde é meu primo, aliás', '08:31'),
    ('m', 'them', 'agora eu sei', '08:32'),
    ('fw', 'them', 'Ela diz sim pra tudo: o jantar, a carona pro aeroporto às 5 da manhã, a bicicleta dele parada na varanda dela. Até uma madrugada, à 1h: [[“eu não sou seu banco de reserva, Thiago.”]] Meu palpite: ela guarda três meses de “tá tudo bem” e cobra tudo de uma vez.', '08:36'),
    ('m', 'me', 'você respondeu isso com um joinha', '08:38'),
    ('m', 'them', 'não sabia o que falar', '08:39'),
    ('m', 'me', 'então fala agora', '08:39'),
    ('m', 'them', 'lê o capítulo 5 primeiro', '08:41'),
    ('fw', 'them', 'Uma aposta: enquanto ele tiver jantar, cachorro e carinho sem precisar dar nome pra isso, [[ele não tem motivo nenhum pra escolher.]] Eu erro se ele pedir pra voltar sem que ela tenha sumido antes.', '08:44'),
    ('m', 'them', 'essa doeu. mas é justa', '08:47'),
    ('m', 'me', 'e então?', '08:48'),
    ('m', 'them', 'então posso passar aí hoje pra ver o farofa?', '08:50'),
    ('m', 'me', 'Thiago.', '08:51'),
    ('m', 'them', 'só o farofa', '08:51'),
    ('m', 'me', 'ele passeia às 19h', '08:54'),
    ('m', 'them', 'eu levo', '08:54'),
    ('m', 'me', 'eu não falei que podia', '08:55'),
]

# ---------------------------------------------------------------- ad 3: notitie (bron 2364519950991448)
NOTES = BASE + """
html,body{height:1350px;overflow:hidden}
body{background:#fff;color:#1c1c1e}
.st{height:92px;display:flex;align-items:center;justify-content:space-between;padding:0 64px 0 76px;font-size:36px;font-weight:700}
.bat{display:flex;align-items:center;gap:4px}.bat span{width:58px;height:28px;border:3px solid #9A9AA0;border-radius:8px;position:relative;display:block}
.bat span:before{content:"";position:absolute;left:3px;top:3px;bottom:3px;width:9px;border-radius:3px;background:#FF3B30}
.bat:after{content:"";width:5px;height:11px;background:#9A9AA0;border-radius:0 3px 3px 0}
.bar{height:96px;display:flex;align-items:center;justify-content:space-between;color:#E5A800;font-size:40px;padding:0 60px}
.bar .r{display:flex;align-items:center;gap:52px}.bar b{font-weight:700}
.wrap{padding:0 84px}
.d{text-align:center;color:#9A9AA0;font-size:30px;margin:8px 0 22px}
h1{font-size:62px;line-height:1.14;font-weight:800;letter-spacing:-.02em;margin-bottom:34px}
li{list-style:none;font-size:41px;line-height:1.3;margin-bottom:16px;padding-left:46px;position:relative}
li:before{content:"–";position:absolute;left:0}
.end{font-size:41px;line-height:1.3;margin-top:30px}
.cur{display:inline-block;width:5px;height:50px;background:#E5A800;vertical-align:-9px;margin-left:4px}
.tb{position:absolute;left:0;right:0;bottom:0;height:120px;border-top:2px solid #E6E6EA;background:#FAFAFA;display:flex;align-items:center;justify-content:space-around;padding:0 40px}
"""
IC = dict(fill='none', stroke='#E5A800')
SHARE = '<svg width="46" height="52" viewBox="0 0 24 28" fill="none" stroke="#E5A800" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 17V3M7 7.5L12 3l5 4.5M5 12v12h14V12"/></svg>'
TB = [
    '<svg width="52" height="52" viewBox="0 0 24 24" fill="none" stroke="#E5A800" stroke-width="2" stroke-linecap="round"><circle cx="5" cy="6" r="1.6"/><circle cx="5" cy="12" r="1.6"/><circle cx="5" cy="18" r="1.6"/><path d="M10 6h10M10 12h10M10 18h10"/></svg>',
    '<svg width="56" height="52" viewBox="0 0 26 24" fill="none" stroke="#E5A800" stroke-width="2" stroke-linejoin="round"><path d="M3 7h5l2-3h6l2 3h5v13H3z"/><circle cx="13" cy="13" r="4"/></svg>',
    '<svg width="52" height="52" viewBox="0 0 24 24" fill="none" stroke="#E5A800" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9.5"/><path d="M8 16l5.5-8 2.5 3z"/></svg>',
    '<svg width="52" height="52" viewBox="0 0 24 24" fill="none" stroke="#E5A800" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 12v8H4V4h8"/><path d="M10 14l1-4 8-8 3 3-8 8z"/></svg>',
]


def notes(clock, date, title, items, end):
    li = ''.join(f'<li>{E(i)}</li>' for i in items)
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{NOTES}</style></head><body>'
            f'<div class="st"><span>{clock}</span><div class="bat"><span></span></div></div>'
            f'<div class="bar"><span>‹ Notas</span><div class="r">{SHARE}<b>OK</b></div></div>'
            f'<div class="wrap"><div class="d">{E(date)}</div><h1>{E(title)}</h1><ul>{li}</ul>'
            f'<div class="end" id="end">{E(end)}<span class="cur"></span></div></div>'
            f'<div class="tb">{"".join(TB)}</div></body></html>')


A3 = notes('01:52', 'Hoje às 01:52',
           'coisas que eu descobri quando deixei uma IA ler 4 anos de conversa com meu ex',
           ['o primeiro “te amo” foi dele. o último foi meu',
            'a frase que ele mais mandou: “depois a gente vê”',
            'eu perguntava “tá tudo bem?” umas 5 vezes por semana. ele, nunca',
            'depois de briga, quem escrevia primeiro era eu. 27 de 30 vezes',
            'acabou em março. eu só fui entender em junho'],
           'pronto. agora dá pra seguir em frente 🤍')

with sync_playwright() as pw:
    br = pw.chromium.launch()
    pg = br.new_page(viewport={'width': W, 'height': H})
    f1 = carousel(pg, 'BR_1_boleto', 'Marcelo', 'M', '#6B8BA4', A1)
    sheet(f1, os.path.join(OUT, 'overzicht_1.jpg'))
    f2 = carousel(pg, 'BR_2_farofa', 'Thiago', 'T', '#B0845A', A2)
    sheet(f2, os.path.join(OUT, 'overzicht_2.jpg'))
    f3 = os.path.join(OUT, 'BR_3_notas.jpg')
    shoot(pg, A3, f3, 'BR_3_notas')
    endb = pg.evaluate("() => document.getElementById('end').getBoundingClientRect().bottom")
    if endb > H - 120 - 20:
        raise SystemExit(f'notitie te lang: {endb}')
    sheet([f3], os.path.join(OUT, 'overzicht_3.jpg'))
    br.close()
print(len(f1), len(f2), 1)

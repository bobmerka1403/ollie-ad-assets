# DE 21-12 en NL 21-12 "SIT opvolgers (5)": drie NIEUWE VORMEN (look) rond dezelfde bewezen bevinding.
# Waarom: drie van de vijf opvolgers leken op ads die al draaien en versleten zijn (donkere chat met kaart, compare, warning).
# Meta groepeert ads die op elkaar lijken; een opvolger krijgt daarom een nieuwe look en houdt de bewezen bevinding
# (DE-winnaar 2026-11-27_SIT_DE_1_sweetest, ROAS 1,50 op EUR 382): "zijn 10 liefste berichten kwamen allemaal binnen 24 uur nadat jij afstand nam".
# Vormen (skelet overgenomen van lang lopende families bij What Brandon Thinks; tekst, namen en cijfers zijn van ons):
#   F1 reportcarousel  rapportpagina-carrousel, 5 kaarten crème (dekblad, brief met bevindingen, slotkaart houdt hoofdstuk 6 achter)
#   F2 stripchat       lichte WhatsApp-chat, zwarte tekststroken bovenaan, Ollie-kaart die halverwege de zin vervaagt (1080x1350)
#   F3 blackletter     zwarte brief-carrousel, 5 kaarten met grote witte koppen
# Opbouw van F1 en F3 is afgeleid van generators/rel_ex_uk/gen.py (UK 13-12), fonts uit generators/rel_ex_uk/fonts.
# Cijfers overal gelijk: acht maanden, 6.148 berichten, 10 liefste berichten binnen 24 uur, 4x "wir"/"wij" (vakantie nooit geboekt), 71/29.
# Geen datums of weekdagen in beeld, geen regel "gedramatiseerd voorbeeld", geen foto's van mensen (profielplaatje is een getekende SVG).
# Draaien: python3 gen.py   (jpg's naar ../../2026-12-21-de-nl-sit-newlook, html naar ./out)
#          python3 gen.py --register   (ook in register/ads_register.json zetten; eenmalig)
import html, os, sys, base64, asyncio, io, json
from PIL import Image
from playwright.async_api import async_playwright
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__)); GEN = os.path.dirname(HERE); REPO = os.path.dirname(GEN)
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
DEST = os.path.join(REPO, '2026-12-21-de-nl-sit-newlook'); os.makedirs(DEST, exist_ok=True)
FD = os.path.join(GEN, 'rel_ex_uk', 'fonts')

def f64(name): return base64.b64encode(open(os.path.join(FD, name), 'rb').read()).decode()
def face(fam, w, st, name): return f"@font-face{{font-family:{fam};font-weight:{w};font-style:{st};src:url(data:font/woff2;base64,{f64(name)})}}"
FONTS = ''.join([face('Inter', w, 'normal', f'inter-latin-{w}-normal.woff2') for w in (400, 500, 600, 700, 800)] + [
    face('Gara', 400, 'normal', 'eb-garamond-latin-400-normal.woff2'), face('Gara', 400, 'italic', 'eb-garamond-latin-400-italic.woff2'),
    face('Gara', 500, 'normal', 'eb-garamond-latin-500-normal.woff2')])
def doc(css, body, h):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}*{{margin:0;padding:0;box-sizing:border-box}}'
            f"html,body{{width:1080px;height:{h}px;font-family:'Inter','Noto Color Emoji',sans-serif;-webkit-font-smoothing:antialiased}}"
            f'body{{position:relative;overflow:hidden}}{css}</style></head><body>{body}</body></html>')

# Ollie zoals op de site: witte bal, twee donkere ovale ogen, roze wangen, geen mond
OL = lambda d: f'<span class="ol" style="width:{d}px;height:{d}px"><i></i><i></i></span>'
OLCSS = (".ol{display:inline-flex;flex:none;border-radius:50%;background:#fff;border:2px solid #d9d2c6;align-items:center;justify-content:center;gap:16%;position:relative;vertical-align:middle}"
         ".ol i{width:13%;height:30%;border-radius:50%;background:#1d1a17;display:block;margin-top:-6%}"
         ".ol:before,.ol:after{content:'';position:absolute;bottom:26%;width:16%;height:10%;border-radius:50%;background:#f6a9b4}.ol:before{left:14%}.ol:after{right:14%}")
HL = lambda t: E(t).replace('[', '<mark>').replace(']', '</mark>')
PLAIN = lambda t: t.replace('[', '').replace(']', '')
TICK = '<svg width="34" height="22" viewBox="0 0 34 22"><path d="M2 12l6 6L20 4M14 18l1 1L28 4" fill="none" stroke="#53bdeb" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def avatar(bg, hair, shirt, skin='#F1C9A5'):
    """Getekend profielplaatje (vlakke illustratie, zelfde tekening als sit_opvolgers_nlde)."""
    top = f'<path d="M25 48 Q21 18 52 17 Q83 18 79 48 Q76 34 64 31 Q50 36 34 31 Q28 36 25 48 Z" fill="{hair}"/>'
    return f'''<svg viewBox="0 0 104 104" width="96" height="96"><rect width="104" height="104" fill="{bg}"/>
<path d="M8 104 Q10 78 36 74 L68 74 Q94 78 96 104 Z" fill="{shirt}"/>
<rect x="43" y="60" width="18" height="20" rx="8" fill="{skin}"/><ellipse cx="52" cy="45" rx="23" ry="26" fill="{skin}"/>{top}
<circle cx="43" cy="48" r="2.6" fill="#2B2B2B"/><circle cx="61" cy="48" r="2.6" fill="#2B2B2B"/>
<path d="M44 58 Q52 65 60 58" fill="none" stroke="#2B2B2B" stroke-width="2.4" stroke-linecap="round"/></svg>'''

# ------------------------------------------------------------------ teksten
L = {
 'DE': dict(
  her='Lena', him='Jannik', av=avatar('#8FC1B5', '#5A3B26', '#2F3E55'), rep='Ollies Bericht',
  rc=dict(
   sub='Lena & Jannik · acht Monate Chat',
   title='Acht Monate „mal schauen, wo das hinführt“',
   foot='6.148 Nachrichten. Ollie hat jede gelesen.',
   k2=('Du wolltest wissen, was ihr seid', ['Hallo Lena, hier ist Ollie. Ich habe alle 6.148 Nachrichten zwischen dir und Jannik gelesen. Acht Monate.',
        'Du hast mich gefragt, was ihr eigentlich seid. Ich sag es dir ehrlich. Aber vorher zeig ich dir, was ich gefunden habe.']),
   # 20-12 ronde 2: bevinding in de exacte woorden van de DE-winnaar, zijn conclusie op kaart 4; 4x wir, 71/29 en "Kapitel 6" eruit
   # (hoofdstuk 6 in het rapport is "The exact text to send"; het onderdeel "What you are, according to the chat" bestaat wel)
   k3=('I.', 'Wann er am süßesten ist', ['Ich hab nachgesehen, wann er am süßesten schreibt. „du fehlst mir.“ „muss die ganze Zeit an dich denken.“',
        '[Seine 10 süßesten Nachrichten kamen alle in den 24 Stunden, nachdem du auf Abstand gegangen bist.]',
        'Keine einzige kam an einem normalen Tag, an dem du einfach da warst.']),
   k4=('II.', 'Was das über ihn sagt', ['Ich hab mir angesehen, wann er sich meldet und wann nicht. Meine ehrliche Antwort:',
        '[Er ist nicht liebevoll. Er hat Angst, die Option zu verlieren.]', 'Und was ihr laut eurem Chat seid? Das steht auf der nächsten Seite.']),
   k5=('In deinem Bericht', 'Was ihr seid, laut eurem Chat', 'Lena liest es gerade. Deinen Bericht schreibt Ollie aus eurem Chat.', 'Vorschau gratis', '⭐ 4,7 Sterne')),
  sc=dict(
   strips=['er ist nur süß, wenn', 'ich auf abstand gehe 🙃'],
   rows=[('in', 'hey 🙂 alles gut bei dir? musste grad an dich denken', '22:47'),
         ('out', 'witzig. immer wenn ich mich zurückziehe, denkst du plötzlich an mich', '22:49'),
         ('in', 'wie meinst du das', '22:53'),
         ('out', 'ollie hat unseren chat gelesen', '22:54')],
   card=('Ollies Bericht · Kapitel 3', 'Seine 10 süßesten Nachrichten aus acht Monaten kamen alle innerhalb von 24 Stunden, nachdem du auf Abstand gegangen bist.',
         'Das heißt nicht, dass er nichts fühlt. Es heißt, dass er es erst zeigt, wenn er Angst hat, dass',
         '22:54'),
   tap='Tippe auf „Mehr dazu“, um den Rest zu lesen', bottom='Vorschau gratis · ⭐ 4,7 Sterne', ph='Nachricht'),
  bl=dict(
   # 20-12 ronde 2: kaart 1 noemt de persoon (situationship), bevinding in de exacte woorden van de DE-winnaar, kaart 4 = zijn conclusie
   k1=('Deine Situationship ist nur süß, wenn du auf Abstand gehst.', 'Wischen →'),
   k2=('Manchmal ist er plötzlich so süß.', ['„du fehlst mir.“ „muss die ganze Zeit an dich denken.“', 'Ollie hat seine zehn süßesten Nachrichten aus acht Monaten rausgesucht. Und dann nachgesehen, wann sie kamen.']),
   k3=('Seine 10 süßesten Nachrichten kamen alle in den 24 Stunden, nachdem du auf Abstand gegangen bist.', ['Keine einzige an einem Tag, an dem du einfach da warst.']),
   k4=('Ollies Antwort:', ['Er ist nicht liebevoll. Er hat Angst, die Option zu verlieren.']),
   k5=('Was ihr seid, steht längst in eurem Chat.', 'Ollie liest ihn komplett und sagt es dir in Minuten.', 'Vorschau gratis', 'whatolliethinks.com · ⭐ 4,7 Sterne'))),
 'NL': dict(
  her='Sanne', him='Daan', av=avatar('#F2B872', '#D9B45A', '#3C6E57'), rep='Ollies rapport',
  rc=dict(
   sub='Sanne & Daan · acht maanden aan appjes',
   title='Acht maanden “we zien wel waar het heen gaat”',
   foot='6.148 berichten. Ollie heeft ze allemaal gelezen.',
   k2=('Je vroeg wat jullie zijn', ['Hoi Sanne, met Ollie. Ik heb alle 6.148 berichten tussen jou en Daan gelezen. Acht maanden.',
        'Je vroeg me wat jullie nou eigenlijk zijn. Daar ga ik eerlijk over zijn. Maar kijk eerst wat ik vond.']),
   k3=('I.', 'Wanneer hij het liefst is', ['Ik heb zijn 10 liefste appjes eruit gehaald. “ik mis je.” “moet steeds aan je denken.”',
        '[Alle tien kwamen binnen 24 uur nadat jij afstand nam.]',
        'Niet één kwam op een dag waarop jij er gewoon was.']),
   k4=('II.', 'Twee dingen die je zelf niet kon zien', ['In acht maanden typte hij 4 keer “wij”. Alle vier de keren ging het over een vakantie die hij nooit heeft geboekt.',
        'En wie er verliefder is: [71% jij, 29% hij.]', '29 is geen nul. Wat dat betekent, staat in hoofdstuk 6.']),
   k5=('Hoofdstuk 6', 'Wat jullie twee echt zijn', 'Sanne leest het nu. Jouw hoofdstuk schrijft Ollie uit jullie chat.', 'Gratis preview', '⭐ 4,7 sterren')),
  sc=dict(
   strips=['hij is alleen lief', 'als ik afstand neem 🙃'],
   rows=[('in', 'hey 🙂 alles goed met je? moest net aan je denken', '22:47'),
         ('out', 'grappig. elke keer als ik afstand neem, moet je ineens aan me denken', '22:49'),
         ('in', 'hoe bedoel je', '22:53'),
         ('out', 'ollie heeft onze chat gelezen', '22:54')],
   card=('Ollies rapport · hoofdstuk 3', 'Zijn 10 liefste appjes uit acht maanden kwamen allemaal binnen 24 uur nadat jij afstand nam.',
         'Dat betekent niet dat hij niks voelt. Het betekent dat hij het pas laat zien als hij bang is dat',
         '22:54'),
   tap='Tik op “Meer informatie” om de rest te lezen', bottom='Gratis preview · ⭐ 4,7 sterren', ph='Bericht'),
  bl=dict(
   k1=('Acht maanden, tien lieve appjes en het patroon dat hij zelf nooit zag', 'Swipe →'),
   k2=('Soms is hij ineens zó lief.', ['“ik mis je.” “moet steeds aan je denken.”', 'Ollie haalde de tien liefste uit acht maanden eruit. En keek wanneer ze kwamen.']),
   k3=('Alle tien kwamen nadat jij afstand nam.', ['Allemaal binnen 24 uur.', 'Niet één op een dag dat jij er gewoon was.']),
   k4=('En dan is er nog “wij”.', ['4 keer in acht maanden. Elke keer over een vakantie die hij nooit heeft geboekt.', 'Wie er verliefder is: 71% jij, 29% hij.']),
   k5=('Wat jullie zijn, staat al in jullie chat.', 'Ollie leest hem helemaal en zegt het je in minuten.', 'Gratis preview', 'whatolliethinks.com · ⭐ 4,7 sterren'))),
}

JOBS = []   # (naam, html, hoogte)
TEXT = {}   # ad -> lijst van (kaartlabel, regels)

# ------------------------------------------------------------------ F1 rapportpagina-carrousel (1080x1080)
RC = OLCSS + '''body{background:#f7f2ea;color:#1d1a17}
.top{position:absolute;left:84px;right:84px;top:62px;display:flex;align-items:center;gap:18px;font-weight:700;font-size:28px}.top em{margin-left:auto;font-style:normal;font-weight:500;color:#8c8377;font-size:27px;letter-spacing:.04em}
.w{position:absolute;left:84px;right:84px;top:140px;bottom:70px;display:flex;flex-direction:column;justify-content:center}
.sub{font-family:Gara,serif;font-style:italic;font-size:38px;color:#8c8377;margin-bottom:20px}
h1{font-family:Gara,serif;font-weight:500;font-size:104px;line-height:1.02;letter-spacing:-.015em}
.num{font-family:Gara,serif;font-style:italic;font-size:38px;color:#8c8377;margin-bottom:4px}
h2{font-family:Gara,serif;font-weight:500;font-size:70px;line-height:1.05;letter-spacing:-.01em}
.r{width:110px;height:3px;background:#1d1a17;margin:34px 0 36px}
p{font-size:37px;line-height:1.42;margin-bottom:26px}p:last-child{margin-bottom:0}
.ft{font-size:32px;color:#5f584e}
mark{background:#ffd48a;color:#1d1a17;padding:2px 4px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.lk{display:flex;flex-direction:column;gap:20px;margin:2px 0 0;position:relative}.lk i{display:block;height:24px;border-radius:12px;background:#d8cfc1;filter:blur(1.5px)}
.lock{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:86px;height:86px;border-radius:50%;background:#1d1a17;display:grid;place-items:center}
.cta{display:flex;align-items:center;justify-content:space-between;margin-top:40px;padding-top:30px;border-top:2px solid #d8cfc1}
.cta b{background:#1d1a17;color:#fff;font-size:40px;font-weight:700;padding:20px 38px;border-radius:60px}.cta span{font-size:30px;font-weight:600;text-align:right;line-height:1.35}'''
LOCK = '<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>'

def reportcarousel(cc, x):
    r = x['rc']; nm = f'SIT_reportcarousel_{cc}'; t = []
    head = lambda i: f'<div class="top">{OL(52)}{E(x["rep"])}<em>{i}/5</em></div>'
    JOBS.append((f'{nm}_1', doc(RC, head(1) + f'<div class="w"><div class="sub">{E(r["sub"])}</div><h1>{E(r["title"])}</h1><div class="r"></div><p class="ft">{E(r["foot"])}</p></div>', 1080), 1080))
    t.append(('kaart 1', [f'{x["rep"]} 1/5', r['sub'], r['title'], r['foot']]))
    h2, ps = r['k2']
    JOBS.append((f'{nm}_2', doc(RC, head(2) + f'<div class="w"><h2>{E(h2)}</h2><div class="r"></div>' + ''.join(f'<p>{HL(p)}</p>' for p in ps) + '</div>', 1080), 1080))
    t.append(('kaart 2', [f'{x["rep"]} 2/5', h2] + ps))
    for i, key in ((3, 'k3'), (4, 'k4')):
        num, h2, ps = r[key]
        big = lambda p: ' style="font-size:46px;font-weight:600;line-height:1.3"' if (cc == 'DE' and key == 'k4' and p.startswith('[')) else ''
        JOBS.append((f'{nm}_{i}', doc(RC, head(i) + f'<div class="w"><div class="num">{E(num)}</div><h2>{E(h2)}</h2><div class="r"></div>' + ''.join(f'<p{big(p)}>{HL(p)}</p>' for p in ps) + '</div>', 1080), 1080))
        t.append((f'kaart {i}', [f'{x["rep"]} {i}/5', num, h2] + [PLAIN(p) for p in ps]))
    num, h2, line, cta, stars = r['k5']
    JOBS.append((f'{nm}_5', doc(RC, head(5) + f'<div class="w"><div class="num">{E(num)}</div><h2>{E(h2)}</h2><div class="r"></div>'
        f'<div class="lk"><i style="width:100%"></i><i style="width:92%"></i><i style="width:97%"></i><i style="width:60%"></i><div class="lock">{LOCK}</div></div>'
        f'<p style="margin-top:36px">{E(line)}</p><div class="cta"><b>{E(cta)}</b><span>whatolliethinks.com<br>{E(stars)}</span></div></div>', 1080), 1080))
    t.append(('kaart 5', [f'{x["rep"]} 5/5', num, h2, '[vier afgedekte regels met slotje]', line, cta, 'whatolliethinks.com', stars]))
    TEXT[nm] = t

# ------------------------------------------------------------------ F2 lichte chat met zwarte stroken en vervagende kaart (1080x1350)
SC = OLCSS + '''body{background:#efe7dd}
.h{height:112px;background:#f6f6f6;border-bottom:1px solid #d9d9d9;display:flex;align-items:center;padding:0 36px;gap:24px}
.bk{font-size:64px;color:#111;line-height:1;margin-right:4px}.av{width:96px;height:96px;border-radius:50%;overflow:hidden;flex:none}
.h b{font-size:44px;color:#111;display:block}.h small{font-size:30px;color:#667}
.cap{text-align:center;padding:24px 50px 0;line-height:1.48}
.cap span{background:#000;color:#fff;font-weight:800;font-size:43px;padding:6px 18px;border-radius:10px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.c{padding:24px 36px 0;display:flex;flex-direction:column;gap:13px}
.m{max-width:820px;padding:18px 26px 14px;border-radius:24px;font-size:39px;line-height:1.24;color:#111;box-shadow:0 2px 3px rgba(0,0,0,.14)}
.m i{font-style:normal;font-size:25px;color:#667781;float:right;margin:16px 0 0 20px;display:flex;gap:6px;align-items:center}
.out{background:#d9fdd3;align-self:flex-end}.in{background:#fff;align-self:flex-start}
.cd{align-self:flex-end;width:820px;background:#d9fdd3;border-radius:24px;padding:10px;box-shadow:0 2px 3px rgba(0,0,0,.14)}
.pg{background:#fbf8f2;border-radius:16px;padding:28px 34px 0;height:var(--ph);overflow:hidden;position:relative;color:#1d1a17}
.pg small{display:flex;align-items:center;gap:14px;font-size:25px;font-weight:700;letter-spacing:.04em;color:#8c8377;margin-bottom:14px}
.pg b{display:block;font-family:Gara,serif;font-weight:500;font-size:52px;line-height:1.05;margin-bottom:14px}
.pg p{font-size:34px;line-height:1.38}.pg p.f{font-weight:700;font-size:32px;margin-bottom:12px}
.pg:after{content:'';position:absolute;left:0;right:0;bottom:0;height:var(--fh);background:linear-gradient(180deg,rgba(251,248,242,0),#fbf8f2 62%)}
.pg .tp{position:absolute;left:0;right:0;bottom:26px;z-index:2;text-align:center}.pg .tp span{display:inline-block;background:#111;color:#fff;font-weight:700;font-size:31px;padding:15px 30px;border-radius:40px;box-shadow:0 0 0 16px #fbf8f2}
.tap{position:absolute;left:0;right:0;bottom:24px;text-align:center}
.tap p{display:inline-block;font-size:34px;font-weight:800;color:#1d1a17;background:#fff;padding:14px 30px;border-radius:40px;box-shadow:0 2px 3px rgba(0,0,0,.12)}'''

def stripchat(cc, x, ph=405, fh=150):
    s = x['sc']; nm = f'SIT_stripchat_{cc}'
    rows = ''.join(f'<div class="m {k}">{E(tx)}<i>{tm}{" " + TICK if k == "out" else ""}</i></div>' for k, tx, tm in s['rows'])
    kick, p1, body, tm = s['card']
    card = f'<div class="cd"><div class="pg"><small>{OL(40)}{E(kick)}</small><p class="f">{E(p1)}</p><p>{E(body)}</p><div class="tp"><span>{E(s["tap"])}</span></div></div></div>'
    cap = '<div class="cap"><span>' + '<br>'.join(E(l) for l in s['strips']) + '</span></div>'
    body_html = (f'<div class="h"><span class="bk">‹</span><div class="av">{x["av"]}</div><div><b>{E(x["him"])}</b><small>online</small></div></div>' + cap +
                 f'<div class="c">{rows}{card}</div><div class="tap"><p>{E(s["bottom"])}</p></div>')
    JOBS.append((nm, doc(SC.replace('var(--ph)', f'{ph}px').replace('var(--fh)', f'{fh}px'), body_html, 1350), 1350))
    TEXT[nm] = [('beeld', [x['him'], 'online'] + s['strips'] + [f'{tx} {tm}' for k, tx, tm in s['rows']] +
                 [kick, p1, body + ' [tekst vervaagt hier midden in de zin]', s['tap'], s['bottom']])]

# ------------------------------------------------------------------ F3 zwarte brief-carrousel (1080x1080)
BL = OLCSS + '''body{background:#0b0b0d;color:#f2f2f2}
.top{position:absolute;left:84px;right:84px;top:62px;display:flex;align-items:center;gap:16px;font-weight:700;font-size:27px;color:#cfcfd2}.top em{margin-left:auto;font-style:normal;font-weight:500;color:#77777c}
.top .ol{border-color:#0b0b0d}
.w{position:absolute;left:84px;right:84px;top:130px;bottom:80px;display:flex;flex-direction:column;justify-content:center}
h1{font-weight:800;font-size:84px;line-height:1.06;letter-spacing:-.02em;margin-bottom:40px}h1.cv{font-size:92px;margin-bottom:0}
p{font-size:42px;line-height:1.4;margin-bottom:26px;color:#e3e3e6}p:last-child{margin-bottom:0}
.sw{position:absolute;right:84px;bottom:62px;font-weight:700;font-size:30px;color:#9a9aa0;letter-spacing:.04em}
.cta{display:flex;flex-direction:column;align-items:flex-start;gap:22px;margin-top:40px}
.cta b{background:#fff;color:#0b0b0d;font-size:44px;font-weight:800;padding:22px 44px;border-radius:60px}.cta span{font-size:32px;font-weight:600;color:#cfcfd2}'''

def blackletter(cc, x):
    b = x['bl']; nm = f'SIT_blackletter_{cc}'; t = []
    top = lambda i: f'<div class="top">{OL(46)}{E(x["rep"])}<em>{i}/5</em></div>'
    h1, sw = b['k1']
    JOBS.append((f'{nm}_1', doc(BL, top(1) + f'<div class="w"><h1 class="cv">{E(h1)}</h1></div><div class="sw">{E(sw)}</div>', 1080), 1080))
    t.append(('kaart 1', [f'{x["rep"]} 1/5', h1, sw]))
    for i in (2, 3, 4):
        h1, ps = b[f'k{i}']
        if cc == 'DE' and i == 3:   # lange bevindingszin als kop: iets kleiner
            body = f'<div class="w"><h1 style="font-size:70px">{E(h1)}</h1>' + ''.join(f'<p>{E(p)}</p>' for p in ps) + '</div>'
        elif cc == 'DE' and i == 4:  # conclusie van de winnaar groot, met gele markering
            body = (f'<div class="w"><p style="font-size:40px;font-weight:700;color:#9a9aa0;margin-bottom:22px">{E(h1)}</p>'
                    + ''.join(f'<h1 style="font-size:84px;margin-bottom:0"><span style="background:#ffd84d;color:#0b0b0d;padding:0 10px;box-decoration-break:clone;-webkit-box-decoration-break:clone">{E(p)}</span></h1>' for p in ps) + '</div>')
        else:
            body = f'<div class="w"><h1>{E(h1)}</h1>' + ''.join(f'<p>{E(p)}</p>' for p in ps) + '</div>'
        JOBS.append((f'{nm}_{i}', doc(BL, top(i) + body, 1080), 1080))
        t.append((f'kaart {i}', [f'{x["rep"]} {i}/5', h1] + ps))
    h1, p, cta, small = b['k5']
    JOBS.append((f'{nm}_5', doc(BL, top(5) + f'<div class="w"><h1>{E(h1)}</h1><p>{E(p)}</p><div class="cta"><b>{E(cta)}</b><span>{E(small)}</span></div></div>', 1080), 1080))
    t.append(('kaart 5', [f'{x["rep"]} 5/5', h1, p, cta, small]))
    TEXT[nm] = t

for cc, x in L.items():
    reportcarousel(cc, x); stripchat(cc, x, ph=405 if cc == 'DE' else 450, fh=150 if cc == 'DE' else 215); blackletter(cc, x)

async def main():
    async with async_playwright() as pw:
        br = await pw.chromium.launch()
        ONLY = [x for x in os.environ.get('ONLY', '').split(',') if x]
        for nm, hh, h in JOBS:
            if ONLY and not any(nm.startswith(o) for o in ONLY): continue
            p = await br.new_page(viewport=dict(width=1080, height=h), device_scale_factor=1)
            f = f'{OUT}/{nm}.html'; open(f, 'w').write(hh)
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(250)
            ov = await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth]")
            if ov != [h, 1080]: print('LET OP', nm, 'scroll', ov)
            if await p.evaluate("!!document.querySelector('.w')"):
                # inhoud moet binnen het kader passen (geen overloop van de flexbox)
                r = await p.evaluate("(()=>{const w=document.querySelector('.w');const k=[...w.children];const a=k[0].getBoundingClientRect().top,b=k[k.length-1].getBoundingClientRect().bottom;const t=document.querySelector('.top').getBoundingClientRect().bottom;return [Math.round(a-t),Math.round(%d-b)]})()" % h)
                print(nm, 'ruimte onder kop / onder inhoud', r); assert min(r) >= 40, (nm, r)
            if 'stripchat' in nm:
                g = await p.evaluate("document.querySelector('.tap').getBoundingClientRect().top - document.querySelector('.cd').getBoundingClientRect().bottom")
                print(nm, 'ruimte tussen kaart en tik-regel', round(g)); assert g >= 20, g
            png = await p.screenshot(); await p.close()
            Image.open(io.BytesIO(png)).convert('RGB').save(f'{DEST}/{nm}.jpg', quality=95, subsampling=0)
        await br.close()
    json.dump(TEXT, open(os.path.join(HERE, 'tekst.json'), 'w'), ensure_ascii=False, indent=1)
    print('klaar', len(JOBS))

asyncio.run(main())

# ------------------------------------------------------------------ register (eenmalig, met --register)
if '--register' in sys.argv:
    sys.path.insert(0, os.path.join(REPO, 'register'))
    from register_ad import register_ad
    META = {
     'reportcarousel': dict(format='carrousel', fd='rapportpagina-carrousel, 5 kaarten crème (dekblad met serif-kop, brief van Ollie met bevindingen, slotkaart houdt hoofdstuk 6 achter)', theme='licht', media='carrousel', wh='ja'),
     'stripchat': dict(format='WhatsApp-chat met Ollie-kaart', fd='lichte WhatsApp-chat met twee zwarte tekststroken bovenaan; Ollie-kaart vervaagt midden in de zin met "tik op meer informatie"', theme='licht', media='beeld', wh='ja'),
     'blackletter': dict(format='carrousel', fd='zwarte brief-carrousel, 5 zwarte kaarten met grote witte koppen; slotkaart met gratis preview', theme='donker', media='carrousel', wh='ja'),
    }
    FIND = {'DE': ['alle 10 süßesten Nachrichten kamen innerhalb von 24 Stunden, nachdem sie auf Abstand ging', '4-mal „wir“ in acht Monaten, jedes Mal über einen nie gebuchten Urlaub', 'wer mehr verliebt ist: 71 % sie, 29 % er'],
            'NL': ['alle 10 liefste appjes kwamen binnen 24 uur nadat zij afstand nam', '4 keer “wij” in acht maanden, elke keer over een nooit geboekte vakantie', 'wie er verliefder is: 71% zij, 29% hij']}
    for nm, cards in TEXT.items():
        kind, cc = nm.split('_')[1], nm.split('_')[2]; m = META[kind]
        multi = len(cards) > 1
        alltext = '\n'.join((f'[{lab}]\n' if multi else '') + '\n'.join(lines) for lab, lines in cards)
        img = f'2026-12-21-de-nl-sit-newlook/{nm}_1.jpg' if multi else f'2026-12-21-de-nl-sit-newlook/{nm}.jpg'
        hook = cards[0][1][2] if kind == 'reportcarousel' else (cards[0][1][1] if kind == 'blackletter' else ' '.join(L[cc]['sc']['strips']))
        fnd = FIND[cc] if kind != 'stripchat' else FIND[cc][:1]
        register_ad(ad_name=f'{nm}_2026-12-21', image_path=img, generator_file='generators/sit_newlook_nlde/gen.py',
                    language=cc, country=cc, person='situationship', format=m['format'], hook=hook, all_text_on_image=alltext,
                    findings=fnd, parent='2026-11-27_SIT_DE_1_sweetest', what_changed='nieuwe vorm (look), zelfde bevinding', test_variable='vorm',
                    format_detail=m['fd'], theme=m['theme'], media_type=m['media'], answer_withheld=m['wh'], has_ollie_mascot='ja',
                    has_person_photo='nee', has_closing_line_free_preview='ja', has_star_rating='ja', status_today='concept',
                    text_source='generator (elke regel uit de generatorbron; ook op het beeld nagekeken)',
                    notes='nieuwe look voor DE/NL; vorm overgenomen van What Brandon Thinks (skelet), tekst eigen' + ('; carrousel van 5 kaarten, image_path = kaart 1' if multi else ''))
        print('geregistreerd', nm)

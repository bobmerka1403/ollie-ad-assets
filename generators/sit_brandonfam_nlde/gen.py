# DE 21-12 en NL 21-12: twee NIEUWE VORMEN uit de best lopende families van What Brandon Thinks (meting 20-12, EU-bereik),
# rond dezelfde bewezen bevinding (DE-winnaar SIT_chat_sweetest, ROAS 1,50):
#   "zijn 10 liefste appjes kwamen allemaal binnen 24 uur nadat jij afstand nam".
# Vormen (alleen opbouw en look overgenomen; tekst, namen, cijfers en beeld zijn van ons):
#   chatcarousel  familie B "lichte 1-op-1-chatcarrousel" (Brandon NL #3 3026812350999530, NL #5 2673086309831513):
#                 7 kaarten 1080x1080, één doorlopende lichte WhatsApp-chat tussen haar (groen) en hem (wit).
#                 Geen klikbare linkpreview (we weten niet dat Ollie deellinks maakt): zij stuurt een SCREENSHOT van het rapport
#                 en citeert daarna in zwarte bubbels met gele markering. Laatste kaart breekt af midden in een bericht.
#   memecover     familie C "meme-cover + donkere chatscreenshots" (Brandon NL #4 1529916242297846, DE #3 1799863874569741):
#                 6 kaarten 1080x1080: AI-foto (Higgsfield gpt_image_2_6, geen echt persoon) met grote witte caps-kop en ⬅️,
#                 4 witte kaarten met korte zin en een donkere WhatsApp-uitsnede, slotkaart met Ollie-rapportkaart.
# Cijfers overal gelijk: acht maanden, 10 liefste appjes binnen 24 uur, 4x "wij"/"wir" (vakantie nooit geboekt), 71/29.
# Geen datums, geen "gedramatiseerd voorbeeld", geen Trustpilot, geen reviews. Profielplaatje is een getekende SVG.
# Fonts: Inter en EB Garamond uit generators/rel_ex_uk/fonts, Anton (OFL) in ./fonts.
# Draaien: python3 gen.py              (jpg's naar ../../2026-12-21-de-nl-sit-brandonfam, html naar ./out, tekst naar tekst.json)
#          python3 gen.py --register   (ook in register/ads_register.json zetten; eenmalig)
import html, os, sys, base64, asyncio, io, json
from PIL import Image
from playwright.async_api import async_playwright
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__)); GEN = os.path.dirname(HERE); REPO = os.path.dirname(GEN)
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
DIRN = '2026-12-21-de-nl-sit-brandonfam'
DEST = os.path.join(REPO, DIRN); os.makedirs(DEST, exist_ok=True)
FD = os.path.join(GEN, 'rel_ex_uk', 'fonts')

def b64(p): return base64.b64encode(open(p, 'rb').read()).decode()
def face(fam, w, st, name): return f"@font-face{{font-family:{fam};font-weight:{w};font-style:{st};src:url(data:font/woff2;base64,{b64(os.path.join(FD, name))})}}"
FONTS = ''.join([face('Inter', w, 'normal', f'inter-latin-{w}-normal.woff2') for w in (400, 500, 600, 700, 800)] + [
    face('Gara', 500, 'normal', 'eb-garamond-latin-500-normal.woff2'), face('Gara', 400, 'italic', 'eb-garamond-latin-400-italic.woff2'),
    f"@font-face{{font-family:Anton;src:url(data:font/ttf;base64,{b64(os.path.join(HERE, 'fonts', 'Anton-Regular.ttf'))})}}"])
def doc(css, body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}*{{margin:0;padding:0;box-sizing:border-box}}'
            "html,body{width:1080px;height:1080px;font-family:'Inter','Noto Color Emoji',sans-serif;-webkit-font-smoothing:antialiased}"
            f'body{{position:relative;overflow:hidden}}{css}</style></head><body>{body}</body></html>')

# Ollie zoals op de site: witte bal, twee donkere ovale ogen, roze wangen, geen mond (zelfde als sit_newlook_nlde)
OL = lambda d: f'<span class="ol" style="width:{d}px;height:{d}px"><i></i><i></i></span>'
OLCSS = (".ol{display:inline-flex;flex:none;border-radius:50%;background:#fff;border:2px solid #d9d2c6;align-items:center;justify-content:center;gap:16%;position:relative;vertical-align:middle}"
         ".ol i{width:13%;height:30%;border-radius:50%;background:#1d1a17;display:block;margin-top:-6%}"
         ".ol:before,.ol:after{content:'';position:absolute;bottom:26%;width:16%;height:10%;border-radius:50%;background:#f6a9b4}.ol:before{left:14%}.ol:after{right:14%}")
HL = lambda t: E(t).replace('[', '<mark>').replace(']', '</mark>')
PLAIN = lambda t: t.replace('[', '').replace(']', '')
TICK = '<svg width="30" height="20" viewBox="0 0 34 22"><path d="M2 12l6 6L20 4M14 18l1 1L28 4" fill="none" stroke="#53bdeb" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
TICKD = TICK.replace('#53bdeb', '#53bdeb')

def avatar(bg, hair, shirt, skin='#F1C9A5'):
    """Getekend profielplaatje (vlakke illustratie, zelfde tekening als sit_newlook_nlde)."""
    top = f'<path d="M25 48 Q21 18 52 17 Q83 18 79 48 Q76 34 64 31 Q50 36 34 31 Q28 36 25 48 Z" fill="{hair}"/>'
    return f'''<svg viewBox="0 0 104 104" width="92" height="92"><rect width="104" height="104" fill="{bg}"/>
<path d="M8 104 Q10 78 36 74 L68 74 Q94 78 96 104 Z" fill="{shirt}"/>
<rect x="43" y="60" width="18" height="20" rx="8" fill="{skin}"/><ellipse cx="52" cy="45" rx="23" ry="26" fill="{skin}"/>{top}
<circle cx="43" cy="48" r="2.6" fill="#2B2B2B"/><circle cx="61" cy="48" r="2.6" fill="#2B2B2B"/>
<path d="M44 58 Q52 65 60 58" fill="none" stroke="#2B2B2B" stroke-width="2.4" stroke-linecap="round"/></svg>'''

# ------------------------------------------------------------------ teksten
# rijen: ('in'|'out', tekst, tijd)  ('q', citaat met [markering], tijd)  ('shot',)  ('day', tekst)  ('qcut', citaat dat afbreekt)
L = {
 'NL': dict(
  him='Milan', av=avatar('#9DB7D9', '#4A3222', '#7A4B3A'), day='Vandaag',
  shot=dict(top='Ollies rapport', sub='Jij & Milan · acht maanden', title='Wanneer hij het liefst is',
            body='[Zijn 10 liefste appjes kwamen allemaal binnen 24 uur nadat jij afstand nam.]', tm='23:10'),
  cards=[
   [('day',), ('in', 'hee jij 🙂', '22:41'), ('in', 'ben je me vergeten? moest net aan je denken', '22:41'),
    ('out', 'haha nee', '22:58'), ('out', 'had het gewoon even druk', '22:58'), ('in', 'ik mis je wel een beetje eigenlijk', '22:59'),
    ('in', 'zullen we snel weer iets doen?', '22:59')],
   [('out', 'grappig dat je dat zegt', '23:03'), ('out', 'ik heb onze chat aan een AI gegeven', '23:03'), ('in', 'wat', '23:04'),
    ('out', 'Ollie. die leest jullie hele whatsappchat, elk appje. en dan krijg je een rapport over jullie', '23:05'),
    ('in', 'waarom zou je dat doen', '23:06'), ('in', 'dat is toch best privé 😅', '23:06')],
   [('out', 'omdat ik na acht maanden nog steeds niet weet wat we zijn', '23:07'), ('in', 'en wat zegt die AI dan', '23:09'), ('shot',)],
   [('q', '“Ik heb zijn 10 liefste appjes uit acht maanden eruit gehaald. [Alle tien kwamen binnen 24 uur nadat jij afstand nam.]”', '23:10'),
    ('in', 'ok', '23:12'), ('in', 'ik stuur gewoon iets als ik aan je denk', '23:12'),
    ('out', 'net dus ook. twee dagen niks van me gehoord en ineens mis je me', '23:13')],
   [('out', 'en dit vond ik nog erger', '23:14'), ('q', '“In acht maanden typte hij 4 keer ‘wij’. Alle vier de keren ging het over een vakantie die hij nooit heeft geboekt.”', '23:14'),
    ('in', 'die trip komt nog wel', '23:16'), ('in', 'was gewoon druk met werk', '23:16'), ('in', 'wat staat er nog meer in', '23:16'), ('out', 'dit', '23:17')],
   [('q', '“Wie er verliefder is: [71% jij, 29% hij.]”', '23:17'), ('in', 'dat kan zo’n ding toch helemaal niet weten', '23:19'),
    ('in', '29 is ook niet niks toch', '23:19'), ('in', 'en wat zijn we dan volgens dat ding', '23:19'), ('out', 'daar heeft hij een heel hoofdstuk over', '23:20'), ('out', 'er staat ook precies in wat ik je nu moet sturen', '23:20')],
   [('in', 'en?', '23:21'), ('in', 'wat moet je sturen dan', '23:21'), ('out', 'wacht, ik typ het over', '23:22'), ('in', 'ok', '23:22'), ('out', 'hier', '23:24'),
    ('qcut', '“Wat je hem nu kunt sturen: ‘Ik vind je echt leuk. Maar ik wil niet meer alleen lief gevonden worden als ik')],
  ],
  strip=('Gratis preview', '⭐ 4,7 sterren', 'whatolliethinks.com'),
  # meme-cover
  mc=dict(
   head='MIJN SITUATIONSHIP IS ALLEEN LIEF ALS IK WEGLOOP',
   steps=[('ik reageerde twee dagen niet 😶', [('in', 'hee jij 🙂', '22:41'), ('in', 'ben je me vergeten? moest net aan je denken', '22:41'), ('in', 'ik mis je eigenlijk 🥺', '22:44')]),
          ('ik deed weer gewoon normaal', [('out', 'haha sorry, was druk. zin om zaterdag iets te doen?', '19:12'), ('in', 'misschien, laat het je nog weten', '21:47')]),
          ('ik nam weer afstand', [('in', 'alles goed met je?', '23:05'), ('in', 'je bent zo stil', '23:06'), ('in', 'moet steeds aan je denken 🙈', '23:31')]),
          ('ik zei dat ik hem ook miste.\nen toen dit 🙄', [('out', 'ik mis jou ook eigenlijk', '23:40'), ('in', 'haha', '08:12'), ('in', 'druk weekje, spreek je', '08:13')])],
   end='dus ik gaf onze chat aan Ollie', rep='Ollies rapport',
   finding='Zijn 10 liefste appjes kwamen allemaal binnen 24 uur nadat jij afstand nam.',
   cta='Gratis preview', small='⭐ 4,7 sterren\nwhatolliethinks.com')),
 'DE': dict(
  him='Felix', av=avatar('#9DB7D9', '#4A3222', '#7A4B3A'), day='Heute',
  shot=dict(top='Ollies Bericht', sub='Du & Felix · acht Monate', title='Wann er am süßesten ist',
            body='[Seine 10 süßesten Nachrichten kamen alle innerhalb von 24 Stunden, nachdem du dich zurückgezogen hast.]', tm='23:10'),
  cards=[
   [('day',), ('in', 'hey du 🙂', '22:41'), ('in', 'hast du mich vergessen? musste grad an dich denken', '22:41'),
    ('out', 'haha nein', '22:58'), ('out', 'hatte einfach viel zu tun', '22:58'), ('in', 'ich vermiss dich eigentlich schon ein bisschen', '22:59'),
    ('in', 'sollen wir bald mal wieder was machen?', '22:59')],
   [('out', 'witzig, dass du das sagst', '23:03'), ('out', 'ich hab unseren chat einer KI gegeben', '23:03'), ('in', 'was', '23:04'),
    ('out', 'Ollie. die liest euren ganzen whatsapp-chat, jede nachricht. und dann kriegst du einen bericht über euch', '23:05'),
    ('in', 'warum machst du sowas', '23:06'), ('in', 'das ist doch privat 😅', '23:06')],
   [('out', 'weil ich nach acht monaten immer noch nicht weiß, was wir sind', '23:07'), ('in', 'und was sagt die KI', '23:09'), ('shot',)],
   [('q', '„Ich hab seine 10 süßesten Nachrichten aus acht Monaten rausgesucht. [Alle zehn kamen innerhalb von 24 Stunden, nachdem du dich zurückgezogen hast.]“', '23:10'),
    ('in', 'ok', '23:12'), ('in', 'ich schreib halt, wenn ich an dich denke', '23:12'),
    ('out', 'eben. zwei tage nichts von mir gehört und plötzlich vermisst du mich', '23:13')],
   [('out', 'und das fand ich noch schlimmer', '23:14'), ('q', '„In acht Monaten hat er 4-mal ‚wir‘ geschrieben. Alle vier Male ging es um einen Urlaub, den er nie gebucht hat.“', '23:14'),
    ('in', 'der trip kommt schon noch', '23:16'), ('in', 'war halt viel los bei der arbeit', '23:16'), ('in', 'was steht da noch drin', '23:16'), ('out', 'das hier', '23:17')],
   [('q', '„Wer mehr verliebt ist: [71 % du, 29 % er.]“', '23:17'), ('in', 'das kann so ein ding doch gar nicht wissen', '23:19'),
    ('in', '29 ist ja auch nicht nichts', '23:19'), ('in', 'und was sind wir laut dem ding', '23:19'), ('out', 'darüber hat er ein ganzes kapitel geschrieben', '23:20'), ('out', 'da steht auch genau drin, was ich dir jetzt schreiben soll', '23:20')],
   [('in', 'und?', '23:21'), ('in', 'was sollst du mir denn schreiben', '23:21'), ('out', 'warte, ich tipp’s ab', '23:22'), ('in', 'ok', '23:22'), ('out', 'hier', '23:24'),
    ('qcut', '„Was du ihm jetzt schreiben kannst: ‚Ich mag dich wirklich. Aber ich will nicht mehr nur dann süß gefunden werden, wenn ich')],
  ],
  strip=('Vorschau gratis', '⭐ 4,7 Sterne', 'whatolliethinks.com'),
  mc=dict(
   # 20-12 ronde 3: kaart 2 'einen Tag' (was 'zwei Tage'), kaart 3 droog antwoord zonder 'mal schauen' (was te dicht bij de reddit-verliezer)
   # 20-12 ronde 2 (opvolger DE-winnaar 2026-11-27_SIT_DE_1_sweetest): exacte woorden van de winnaar ("auf Abstand gegangen"), zijn conclusie op de slotkaart; bijschriften met hoofdletters
   # 20-12 ronde 5: Brandon-toon (ironie en herkenning zoals DE #3 'MÄNNER IN DER KENNENLERNPHASE HAUEN NUR BANGER RAUS'):
   # ironische kop, bijschriften met knipoog, neutrale/geamuseerde coverfoto (cover_de.jpg, Higgsfield gpt_image_2_6, job 17dcc44f);
   # chatbubbels ongewijzigd; slotkaart bevinding + conclusie woordelijk van de winnaar.
   head='MEINE SITUATIONSHIP WIRD ERST ROMANTISCH, WENN ICH NICHT ANTWORTE',
   steps=[('Einen Tag nicht geantwortet und plötzlich ist er Poet 😂', [('in', 'hey du 🙂', '22:41'), ('in', 'hast du mich vergessen? musste grad an dich denken', '22:41'), ('in', 'vermiss dich irgendwie 🥺', '22:44')]),
          ('Ich bin wieder nett zu ihm. Der Poet hat Feierabend 🙃', [('out', 'haha sorry, war viel los. lust, samstag was zu machen?', '19:12'), ('in', 'samstag passt bei mir nicht', '21:47')]),
          ('Wieder auf Abstand gegangen. Ratet mal, wer wieder Poet ist 👀', [('in', 'alles gut bei dir?', '23:05'), ('in', 'du bist so still', '23:06'), ('in', 'muss die ganze zeit an dich denken 🙈', '23:31')]),
          ('Ich sag, dass ich ihn auch vermisse.\nUnd dann dieser Banger 💀', [('out', 'ich vermiss dich auch irgendwie', '23:40'), ('in', 'haha', '08:12'), ('in', 'stressige woche, meld mich', '08:13')])],
   end='Also hab ich unseren Chat Ollie gegeben', rep='Ollies Bericht',
   finding='Seine 10 süßesten Nachrichten kamen alle in den 24 Stunden, nachdem du auf Abstand gegangen bist.', concl='Er ist nicht liebevoll. Er hat Angst, die Option zu verlieren.',
   cta='Vorschau gratis', small='⭐ 4,7 Sterne\nwhatolliethinks.com')),
}

JOBS = []   # (naam, html, soort)
TEXT = {}   # ad -> lijst van (kaartlabel, regels)

# ------------------------------------------------------------------ F1 lichte 1-op-1-chatcarrousel
CC = OLCSS + '''body{background:#efe7dd}
.h{height:124px;background:#f6f6f6;border-bottom:1px solid #d9d9d9;display:flex;align-items:center;padding:0 34px;gap:22px;position:relative;z-index:3}
.bk{width:26px;height:26px;border-left:5px solid #1b8bf5;border-bottom:5px solid #1b8bf5;transform:rotate(45deg);margin:0 4px 0 10px}
.av{width:92px;height:92px;border-radius:50%;overflow:hidden;flex:none}
.h b{font-size:42px;color:#111;display:block;font-weight:600}.h small{font-size:28px;color:#667}
.ics{margin-left:auto;display:flex;gap:44px;align-items:center;margin-right:10px}
.c{position:absolute;left:0;right:0;top:0;padding:0 36px;display:flex;flex-direction:column;gap:14px}
.h ~ .c{top:124px;padding-top:24px}
.day{align-self:center;background:#fff;color:#54656f;font-size:30px;padding:9px 24px;border-radius:14px;margin-bottom:6px;box-shadow:0 1px 2px rgba(0,0,0,.1)}
.m{max-width:850px;padding:18px 28px 15px;border-radius:24px;font-size:49px;line-height:1.25;color:#111;box-shadow:0 1px 2px rgba(0,0,0,.16)}
.m i{font-style:normal;font-size:28px;color:#667781;float:right;margin:22px 0 0 22px;display:flex;gap:6px;align-items:center}
.out{background:#d9fdd3;align-self:flex-end}.in{background:#fff;align-self:flex-start}
.q{background:#111;color:#fff;align-self:flex-end;max-width:900px;font-weight:500}
.q i{color:#a9a9a9}
.q mark{background:#ffd84d;color:#111;padding:1px 4px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.sh{align-self:flex-end;background:#d9fdd3;border-radius:22px;padding:8px;box-shadow:0 1px 2px rgba(0,0,0,.16);position:relative}
.pg{width:780px;background:#fbf8f2;border-radius:15px;padding:36px 40px 40px;color:#1d1a17}
.pg .tp{display:flex;align-items:center;gap:16px;font-size:31px;font-weight:700;color:#1d1a17}
.pg .sb{font-family:Gara,serif;font-style:italic;font-size:33px;color:#8c8377;margin:20px 0 6px}
.pg h3{font-family:Gara,serif;font-weight:500;font-size:62px;line-height:1.04}
.pg .ol{border-color:#b9ae9e}.pg .r{width:80px;height:3px;background:#1d1a17;margin:20px 0 20px}
.pg p{font-size:36px;line-height:1.38}
.pg mark{background:#ffd48a;color:#1d1a17;padding:1px 3px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.pg .ln{height:20px;border-radius:10px;background:#e3dbcf;margin-top:18px}
.sh > i{position:absolute;right:22px;bottom:18px;font-style:normal;font-size:25px;color:#fff;display:flex;gap:6px;align-items:center;text-shadow:0 1px 3px rgba(0,0,0,.5)}
.strip{position:absolute;left:0;right:0;bottom:0;height:112px;background:#111;color:#fff;display:flex;align-items:center;justify-content:center;gap:22px;font-size:35px;font-weight:600;z-index:4}
.strip b{font-weight:800;background:#fff;color:#111;padding:8px 22px;border-radius:40px}.strip span{opacity:.92}
.fade{position:absolute;left:0;right:0;bottom:112px;height:56px;background:linear-gradient(180deg,rgba(239,231,221,0),#efe7dd);z-index:3}'''
ICS = ('<div class="ics"><svg width="52" height="36" viewBox="0 0 52 36"><rect x="2" y="4" width="32" height="28" rx="7" fill="none" stroke="#1b8bf5" stroke-width="4"/><path d="M36 14l13-8v24l-13-8z" fill="none" stroke="#1b8bf5" stroke-width="4" stroke-linejoin="round"/></svg>'
       '<svg width="38" height="38" viewBox="0 0 24 24"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z" fill="none" stroke="#1b8bf5" stroke-width="1.8"/></svg></div>')

def nbsp_emoji(t):
    # emoji aan het laatste woord vastmaken, zodat het nooit alleen op een regel staat
    i = t.rfind(' ')
    return t[:i] + '\u00a0' + t[i + 1:] if i > 0 and not t[-1].isalnum() else t

def row_html(r, x):
    k = r[0]
    if k == 'day': return f'<div class="day">{E(x["day"])}</div>'
    if k in ('in', 'out'):
        return f'<div class="m {k}">{nbsp_emoji(E(r[1]))}<i>{r[2]}{" " + TICK if k == "out" else ""}</i></div>'
    if k == 'q': return f'<div class="m q">{HL(r[1])}<i>{r[2]} {TICK}</i></div>'
    if k == 'qcut': return f'<div class="m q qc">{HL(r[1])}</div>'
    if k == 'shot':
        s = x['shot']
        return (f'<div class="sh"><div class="pg"><div class="tp">{OL(54)}{E(s["top"])}</div><div class="sb">{E(s["sub"])}</div>'
                f'<h3>{E(s["title"])}</h3><div class="r"></div><p>{HL(s["body"])}</p><div class="ln" style="width:96%"></div><div class="ln" style="width:88%"></div><div class="ln" style="width:64%"></div></div>'
                f'<i>{s["tm"]} {TICK}</i></div>')

def row_text(r, x):
    k = r[0]
    if k == 'day': return x['day']
    if k in ('in', 'out', 'q'): return f'{"zij" if k == "out" else ("hij" if k == "in" else "zij, zwarte citaatbubbel")}: {PLAIN(r[1])} {r[2]}'
    if k == 'qcut': return f'zij, zwarte citaatbubbel: {PLAIN(r[1])} [bericht loopt door onder de rand van de kaart]'
    if k == 'shot':
        s = x['shot']
        return f'zij: [screenshot van rapportpagina] {s["top"]} / {s["sub"]} / {s["title"]} / {PLAIN(s["body"])} [drie grijze regels] {s["tm"]}'

def chatcarousel(cc, x):
    nm = f'SIT_chatcarousel_{cc}'; t = []; n = len(x['cards'])
    for i, rows in enumerate(x['cards'], 1):
        body = ''
        lines = []
        if i == 1:
            body += f'<div class="h"><span class="bk"></span><div class="av">{x["av"]}</div><div><b>{E(x["him"])}</b><small>online</small></div>{ICS}</div>'
            lines += [x['him'], 'online']
            inner = ''
        else:
            # doorlopende chat: het laatste bericht van de vorige kaart staat afgesneden bovenaan
            # (ook op kaart 7 alleen dat ene laatste bericht, nooit meerdere berichten herhaald)
            inner = row_html(x['cards'][i - 2][-1], x).replace('class="', 'class="prev ', 1)
            lines.append(f'[bovenaan doorlopend van kaart {i - 1}, afgesneden: {row_text(x["cards"][i - 2][-1], x)}]')
        inner += ''.join(row_html(r, x) for r in rows)
        lines += [row_text(r, x) for r in rows]
        body += f'<div class="c">{inner}</div>'
        if i == n:
            a, b2, c2 = x['strip']
            body += f'<div class="fade"></div><div class="strip"><b>{E(a)}</b><span>{E(b2)}</span><span>·</span><span>{E(c2)}</span></div>'
            lines.append(f'onderstrook: {a} · {b2} · {c2}')
        JOBS.append((f'{nm}_{i}', doc(CC, body), 'cc'))
        t.append((f'kaart {i}', lines))
    TEXT[nm] = t

# ------------------------------------------------------------------ F2 meme-cover + donkere chatscreenshots
COVER = b64(os.path.join(HERE, 'cover.jpg'))
COVER_DE = b64(os.path.join(HERE, 'cover_de.jpg'))   # 20-12 ronde 5: DE eigen coverfoto (neutraal/geamuseerd); NL houdt cover.jpg
MC = OLCSS + '''body{background:#fff;color:#111}
.ph{position:absolute;inset:0;background:url(data:image/jpeg;base64,''' + COVER + ''') center/cover}
.sh{position:absolute;left:0;right:0;bottom:0;height:640px;background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.55) 55%,rgba(0,0,0,.7))}
.hd{position:absolute;left:50px;right:50px;bottom:60px;text-align:center;color:#fff;font-family:Anton,sans-serif;font-size:var(--fs);line-height:1.1;letter-spacing:.005em;text-shadow:0 3px 14px rgba(0,0,0,.45);text-wrap:balance}
.hd span{display:block;font-family:'Noto Color Emoji';font-size:84px;margin-top:22px;line-height:1}
.w{position:absolute;left:56px;right:56px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center}
.ln{font-size:50px;font-weight:500;line-height:1.3;margin-bottom:38px;text-wrap:balance}
.dk{background:#0b141a;border-radius:28px;padding:32px 30px;display:flex;flex-direction:column;gap:12px}
.b{font-size:45px;line-height:1.26;padding:18px 26px 15px;border-radius:22px;max-width:840px;color:#e9edef}
.b i{font-style:normal;color:#8696a0;font-size:26px;margin-left:18px;float:right;margin-top:21px;display:flex;gap:6px;align-items:center}
.b.out{align-self:flex-end;background:#005c4b}.b.out i{color:#9fc5bc}.b.in{align-self:flex-start;background:#202c33}
.rc{background:#fbf8f2;border:2px solid #e6dfd3;border-radius:26px;padding:40px 44px 40px}
.rc .tp{display:flex;align-items:center;gap:16px;font-size:30px;font-weight:700;margin-bottom:24px}
.rc p{font-family:Gara,serif;font-weight:500;font-size:54px;line-height:1.14}
.rc p.cl{font-family:Inter,sans-serif;font-weight:800;font-size:44px;line-height:1.2;margin-top:22px}
.rc.c2 p{font-size:46px}.rc.c2 p.cl{font-size:42px}
.rc mark{background:#ffd48a;color:#111;padding:0 5px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.ct{display:flex;align-items:center;justify-content:space-between;margin-top:36px;gap:20px}
.ct b{background:#111;color:#fff;font-size:40px;font-weight:800;padding:20px 40px;border-radius:60px;white-space:nowrap}.ct span{font-size:30px;font-weight:600;text-align:right}'''

def bubbles(rows):
    return ''.join(f'<div class="b {k}">{nbsp_emoji(E(tx))}<i>{tm}{" " + TICK if k == "out" else ""}</i></div>' for k, tx, tm in rows)

def memecover(cc, x):
    m = x['mc']; nm = f'SIT_memecover_{cc}'; t = []
    fs = 118 if cc == 'NL' else 104   # DE 20-12 ronde 5: 104 (langere ironische kop)
    css1 = MC.replace('var(--fs)', f'{fs}px')
    if cc == 'DE': css1 = css1.replace(COVER, COVER_DE)
    JOBS.append((f'{nm}_1', doc(css1, f'<div class="ph"></div><div class="sh"></div><div class="hd">{E(m["head"])}<span>⬅️</span></div>'), 'mc1'))
    t.append(('kaart 1', ['[AI-foto: jonge vrouw op de bank met telefoon, licht geamuseerd, avondlicht]' if cc == 'DE' else '[AI-foto: jonge vrouw op bed met telefoon, lamplicht]', m['head'], '⬅️']))
    for i, (ln, rows) in enumerate(m['steps'], 2):
        JOBS.append((f'{nm}_{i}', doc(MC, f'<div class="w"><div class="ln">{nbsp_emoji(E(ln)).replace(chr(10), "<br>")}</div><div class="dk">{bubbles(rows)}</div></div>'), 'mc'))
        t.append((f'kaart {i}', [ln.replace(chr(10), ' ')] + [f'{"zij" if k == "out" else "hij"}: {tx} {tm}' for k, tx, tm in rows]))
    JOBS.append((f'{nm}_6', doc(MC, f'<div class="w"><div class="ln">{E(m["end"])}</div><div class="rc{" c2" if m.get("concl") else ""}"><div class="tp">{OL(52)}{E(m["rep"])}</div>'
                 f'<p><mark>{E(m["finding"])}</mark></p>' + (f'<p class="cl">{E(m["concl"])}</p>' if m.get('concl') else '') + f'<div class="ct"><b>{E(m["cta"])}</b><span>{E(m["small"]).replace(chr(10), "<br>")}</span></div></div></div>'), 'mc'))
    t.append(('kaart 6', [m['end'], m['rep'], m['finding']] + ([m['concl']] if m.get('concl') else []) + [m['cta']] + m['small'].split('\n')))
    TEXT[nm] = t

for cc, x in L.items():
    chatcarousel(cc, x); memecover(cc, x)

CHECK_CC = """(()=>{const c=document.querySelector('.c');
 const ps=c.querySelectorAll('.prev');const p=ps.length?ps[ps.length-1]:null;
 if(p){c.style.top=(-(p.offsetTop+p.offsetHeight-58))+'px';}
 const k=[...c.children].filter(e=>!e.classList.contains('prev'));const last=k[k.length-1];
 const strip=document.querySelector('.strip');const lim=strip?strip.getBoundingClientRect().top:1080;
 if(strip){const d=(lim+90)-last.getBoundingClientRect().bottom;c.style.top=(parseFloat(c.style.top||0)+d)+'px';}
 return [Math.round(lim-last.getBoundingClientRect().bottom), Math.round(last.getBoundingClientRect().top), Math.round(lim)]})()"""

async def main():
    async with async_playwright() as pw:
        br = await pw.chromium.launch()
        ONLY = [x for x in os.environ.get('ONLY', '').split(',') if x]
        for nm, hh, kind in JOBS:
            if ONLY and not any(nm.startswith(o) for o in ONLY): continue
            p = await br.new_page(viewport=dict(width=1080, height=1080), device_scale_factor=1)
            f = f'{OUT}/{nm}.html'; open(f, 'w').write(hh)
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(250)
            if kind == 'cc':
                free, lasttop, lim = await p.evaluate(CHECK_CC)
                if nm.endswith('_7'):
                    # laatste bericht moet zichtbaar beginnen en onder de strook doorlopen (afgebroken)
                    # bovenaan precies één doorlopend bericht (van kaart 6), afgesneden door de bovenrand of met lege chatachtergrond erboven
                    npv, ft, fb = await p.evaluate("(()=>{const c=document.querySelector('.c');const r=c.firstElementChild.getBoundingClientRect();return [c.querySelectorAll('.prev').length,Math.round(r.top),Math.round(r.bottom)]})()")
                    print(nm, 'laatste bericht begint op', lasttop, 'strook op', lim, 'over de rand', -free, 'doorlopend bericht', npv, 'van', ft, 'tot', fb)
                    assert free < 0 and lim - lasttop >= 120 and npv == 1 and fb > 0, 'kaart 7: afbreken of bovenrand klopt niet'
                else:
                    print(nm, 'ruimte onder laatste bericht', free); assert 30 <= free <= 270, (nm, free)
            elif kind == 'mc':
                r = await p.evaluate("(()=>{const w=document.querySelector('.w');const k=[...w.children];return [Math.round(k[0].getBoundingClientRect().top),Math.round(1080-k[k.length-1].getBoundingClientRect().bottom)]})()")
                print(nm, 'marge boven/onder', r); assert min(r) >= 60, (nm, r)
            else:
                r = await p.evaluate("Math.round(document.querySelector('.hd').getBoundingClientRect().top)")
                print(nm, 'kop begint op', r); assert r >= 440, r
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
     'chatcarousel': dict(format='lichte 1-op-1 chatcarrousel', theme='licht', photo='nee',
        fd='7 kaarten, één doorlopende lichte WhatsApp-chat (zij groen, hij wit); zij stuurt een screenshot van Ollies rapport en citeert in zwarte bubbels met gele markering; laatste kaart breekt af midden in een bericht, onderstrook met gratis preview',
        note='Brandon-familie B (lichte 1-op-1-chatcarrousel): NL #3 3026812350999530 (EU-bereik 40.501), NL #5 2673086309831513 (28.846); familie B is #2 op bewijs (84.058 bereik NL+DE top 40) en global #1/#2. Afwijking: geen klikbare linkpreview maar een screenshot van het rapport. Carrousel van 7 kaarten, image_path = kaart 1.'),
     'memecover': dict(format='meme-cover met donkere chatscreenshots', theme='foto', photo='ja',
        fd='6 kaarten: AI-foto (vrouw op bed met telefoon) met grote witte Anton-caps-kop en ⬅️; 4 witte kaarten met korte zin en donkere WhatsApp-uitsnede (lief na afstand, droog bij normaal); slotkaart met Ollie-rapportkaart, gratis preview, sterren',
        note='Brandon-familie C (meme-cover + donkere chats): NL #4 1529916242297846 (EU-bereik 25.249, 35 dagen live), DE #3 1799863874569741 (29.954, 35 dagen); familie C 62.915 bereik NL+DE top 40, in elke taal live. Coverfoto AI-gemaakt (Higgsfield gpt_image_2_6, geen echt persoon); AI-disclosure aan. Carrousel van 6 kaarten, image_path = kaart 1.'),
    }
    FIND = {'NL': ['alle 10 liefste appjes kwamen binnen 24 uur nadat zij afstand nam', '4 keer “wij” in acht maanden, elke keer over een nooit geboekte vakantie', 'wie er verliefder is: 71% zij, 29% hij'],
            'DE': ['alle 10 süßesten Nachrichten kamen innerhalb von 24 Stunden, nachdem sie sich zurückzog', '4-mal „wir“ in acht Monaten, jedes Mal über einen nie gebuchten Urlaub', 'wer mehr verliebt ist: 71 % sie, 29 % er']}
    for nm, cards in TEXT.items():
        kind, cc = nm.split('_')[1], nm.split('_')[2]; m = META[kind]
        alltext = '\n'.join(f'[{lab}]\n' + '\n'.join(lines) for lab, lines in cards)
        hook = (L[cc]['cards'][0][1][1] + ' ' + L[cc]['cards'][0][2][1]) if kind == 'chatcarousel' else L[cc]['mc']['head']
        register_ad(ad_name=f'{nm}_2026-12-21', image_path=f'{DIRN}/{nm}_1.jpg', generator_file='generators/sit_brandonfam_nlde/gen.py',
                    language=cc, country=cc, person='situationship', format=m['format'], hook=hook, all_text_on_image=alltext,
                    findings=FIND[cc] if kind == 'chatcarousel' else FIND[cc][:1], parent='SIT_chat_sweetest',
                    what_changed='nieuwe vorm uit Brandon-familie B/C, zelfde bevinding', test_variable='vorm',
                    format_detail=m['fd'], theme=m['theme'], media_type='carrousel', answer_withheld='ja' if kind == 'chatcarousel' else 'nee',
                    has_ollie_mascot='ja', has_person_photo=m['photo'], has_closing_line_free_preview='ja', has_star_rating='ja',
                    status_today='concept', text_source='generator (elke regel uit de generatorbron; ook op het beeld nagekeken)', notes=m['note'])
        print('geregistreerd', nm)

# UK 21-12 "SIT probleem opvolgers (3)" en DE 21-12 "SIT probleem UK-winner (3)" (gebouwd 20-12 avond).
# Bron: onze sterkste winnaar SIT_apology_problem_UK_2026-12-05 (UK, ROAS 1,76 op EUR 210, 20 orders; freq 30d 2,07 -> versleten).
# Kern (letterlijk in elke ad): ze uploadde de chat om te bewijzen dat het allemaal zijn schuld was; zeven maanden berichten;
# Ollie las ze allemaal; dan het hoofdstuk "Are you the problem?" (rapporthoofdstuk 5); Ollies eerlijke antwoord was niet wat je
# verwachtte. Het ANTWOORD blijft achtergehouden. Geen andere bevindingen, geen andere cijfers dan "seven months/sieben Monate" en 4,7.
# Vormen (alleen opbouw en look overgenomen van What Brandon Thinks, meting 20-12; tekst, namen en beeld zijn van ons):
#   groupchat   familie A "groepsapp-reactie" (single, 1080x1350): donkere WhatsApp-groepschat op getekende landschap-wallpaper,
#               haar groene bericht met reactiebalk, 3 vriendinnen met gekleurde namen, haar antwoord houdt het antwoord achter.
#               Zij liet Ollie haar 1-op-1-chat met hem lezen (niet de groepschat).
#   memecover   familie C "meme-cover + donkere chats" (alleen UK; 6 kaarten 1080x1080): coverfoto ../sit_brandonfam_nlde/cover_de.jpg
#               (AI, Higgsfield job 17dcc44f, nog nooit in UK), ironische caps-kop + ⬅️, 4 witte kaarten met knipoogzin en donkere
#               chat-uitsnede, slotkaart met Ollie-rapportkaart (kern van de winnaar).
#   blackstory  familie E "zwarte verhaalcarrousel" (5 kaarten 1080x1080): foto-cover cover_bus.jpg (AI, Higgsfield gpt_image_2_6,
#               job 12b18319-4a9a-4e70-911d-4c4b1bb825b4, 1 credit) met caps-kop en blauw accent, 4 zwarte kaarten met de zinnen van de winnaar.
#   apology DE  de winnaar 1-op-1 in het Duits (uitleg/gen_apology_warning_lock.py: apology), "Sieben Monate" zoals UK "Seven months".
# Geen datums of weekdagen in beeld, geen "dramatised example", geen Trustpilot. Profielplaatjes zijn getekende SVG's.
# Draaien: python3 gen.py              (jpg's naar ../../2026-12-21-uk-de-probleem, html naar ./out, tekst naar tekst.json)
#          python3 gen.py --register   (ook in register/ads_register.json zetten; eenmalig)
import html, os, sys, base64, asyncio, io, json
from PIL import Image
from playwright.async_api import async_playwright
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__)); GEN = os.path.dirname(HERE); REPO = os.path.dirname(GEN)
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
DIRN = '2026-12-21-uk-de-probleem'
DEST = os.path.join(REPO, DIRN); os.makedirs(DEST, exist_ok=True)
FD = os.path.join(GEN, 'rel_ex_uk', 'fonts')

def b64(p): return base64.b64encode(open(p, 'rb').read()).decode()
def face(fam, w, st, name): return f"@font-face{{font-family:{fam};font-weight:{w};font-style:{st};src:url(data:font/woff2;base64,{b64(os.path.join(FD, name))})}}"
FONTS = ''.join([face('Inter', w, 'normal', f'inter-latin-{w}-normal.woff2') for w in (400, 500, 600, 700, 800)] + [
    face('Gara', 500, 'normal', 'eb-garamond-latin-500-normal.woff2'),
    f"@font-face{{font-family:Anton;src:url(data:font/ttf;base64,{b64(os.path.join(GEN, 'sit_brandonfam_nlde', 'fonts', 'Anton-Regular.ttf'))})}}"])
def doc(css, body, h=1080):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}*{{margin:0;padding:0;box-sizing:border-box}}'
            f"html,body{{width:1080px;height:{h}px;font-family:'Inter','Noto Color Emoji',sans-serif;-webkit-font-smoothing:antialiased}}"
            f'body{{position:relative;overflow:hidden}}{css}</style></head><body>{body}</body></html>')

# Ollie zoals op de site (zelfde tekening als sit_brandonfam_nlde): witte bal, twee donkere verticale ovale ogen, roze wangen, geen mond
OL = lambda d: f'<span class="ol" style="width:{d}px;height:{d}px"><i></i><i></i></span>'
OLCSS = (".ol{display:inline-flex;flex:none;border-radius:50%;background:#fff;border:2px solid #d9d2c6;align-items:center;justify-content:center;gap:16%;position:relative;vertical-align:middle}"
         ".ol i{width:13%;height:30%;border-radius:50%;background:#1d1a17;display:block;margin-top:-6%}"
         ".ol:before,.ol:after{content:'';position:absolute;bottom:26%;width:16%;height:10%;border-radius:50%;background:#f6a9b4}.ol:before{left:14%}.ol:after{right:14%}")
TICK = '<svg width="30" height="20" viewBox="0 0 34 22"><path d="M2 12l6 6L20 4M14 18l1 1L28 4" fill="none" stroke="#53bdeb" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def nbsp_emoji(t):
    # emoji aan het laatste woord vastmaken, zodat het nooit alleen op een regel staat
    i = t.rfind(' ')
    return t[:i] + '\u00a0' + t[i + 1:] if i > 0 and not t[-1].isalnum() and not t[-1] in '.?!”“"' else t

def avatar(bg, hair, shirt, skin='#F1C9A5', size=72, long_hair=True):
    """Getekend profielplaatje (vlakke illustratie, zelfde tekening als sit_brandonfam_nlde, met lang haar)."""
    back = f'<path d="M22 50 Q18 86 30 96 L74 96 Q86 86 82 50 Q80 20 52 18 Q24 20 22 50 Z" fill="{hair}"/>' if long_hair else ''
    top = f'<path d="M25 48 Q21 18 52 17 Q83 18 79 48 Q76 34 64 31 Q50 36 34 31 Q28 36 25 48 Z" fill="{hair}"/>'
    return f'''<svg viewBox="0 0 104 104" width="{size}" height="{size}"><rect width="104" height="104" fill="{bg}"/>{back}
<path d="M8 104 Q10 78 36 74 L68 74 Q94 78 96 104 Z" fill="{shirt}"/>
<rect x="43" y="60" width="18" height="20" rx="8" fill="{skin}"/><ellipse cx="52" cy="45" rx="23" ry="26" fill="{skin}"/>{top}
<circle cx="43" cy="48" r="2.6" fill="#2B2B2B"/><circle cx="61" cy="48" r="2.6" fill="#2B2B2B"/>
<path d="M44 58 Q52 65 60 58" fill="none" stroke="#2B2B2B" stroke-width="2.4" stroke-linecap="round"/></svg>'''

# ------------------------------------------------------------------ teksten
L = {
 'UK': dict(
  gc=dict(
   group='girls 🫶', members='Chloe, Mia, Priya, You',
   me1=('☝️ ok so I let Ollie, an AI, read seven months of messages with my situationship. Every single one. '
        'Only did it to prove it was all his fault\u00a0🙄 And there’s a whole chapter called “Are you the problem?” 💀', '21:02'),
   react='😭💀😂👀', rn='4',
   friends=[('Chloe', '#f5a3c7', avatar('#3b4a6b', '#2a1d16', '#c9a38a', '#E9B996'), 'and??', '21:03'),
            ('Priya', '#ffd279', avatar('#6b3b4a', '#14100e', '#e8d3b0', '#B9825C'), 'was it him or not 😭', '21:03'),
            ('Mia', '#7fd4ff', avatar('#3b6b5a', '#c99a5b', '#2f3e55'), 'send the screenshot right now', '21:04')],
   me2=[('let’s just say Ollie’s honest answer wasn’t the one I expected', '21:06'),
        ('not saying. the preview’s free, read it yourself 🙃', '21:06')],
   ph='Message'),
  mc=dict(
   head='I UPLOADED MY SITUATIONSHIP CHAT TO PROVE IT WAS ALL HIS FAULT',
   steps=[('Exhibit A: the man is allergic to plans 🙃', [('out', 'are we still on for saturday?', '19:40'), ('in', 'maybe, I’ll let you know', '23:12'), ('out', 'ok no worries!! just let me know 😊', '23:13')]),
          ('Exhibit B: hot at midnight, gone by dinner 👻', [('in', 'can’t stop thinking about you tbh', '00:41'), ('out', 'same 🥹', '00:42'), ('out', 'hey, you around tonight?', '18:05')]),
          ('Exhibit C: I asked what we are. He sent this 💀', [('out', 'can I ask what we actually are?', '22:10'), ('in', 'haha why so serious', '22:31'), ('in', '😂', '22:31')]),
          ('Exhibit D: my calm, totally normal reply', [('out', 'no totally, I’m not trying to put a label on it or anything, I just think it’s normal to wonder?? but honestly no pressure at all, sorry if that came out weird 😅', '22:33'), ('in', 'all good x', '23:58')])],
   end='So I let Ollie read all seven months. Case closed, right?', rep='Ollie’s report', chap='The chapter called',
   q='“Are you the problem?”', ans='Ollie’s honest answer wasn’t the one you expected.',
   cta='Preview free', small='⭐ 4.7 stars\nwhatolliethinks.com'),
  bs=dict(
   cover=('YOU WANTED PROOF. YOU GOT A CHAPTER CALLED ', '“ARE YOU THE PROBLEM?”'), sw='SWIPE FOR MORE',
   cards=[('You uploaded the chat to prove it was all his fault.', ['Seven months of messages with your situationship. Every late reply.', ('bub', ['sorry, crazy week', 'we’ll see x'])]),
          ('Ollie read every one.', ['Then came the chapter called “Are you the problem?”']),
          ('Ollie’s honest answer wasn’t the one you expected.', ['We won’t spoil it here. Your own chat has its own answer.'])],
   end=('Sorry (not sorry),', 'Ollie reads your whole chat and tells you in minutes.', 'Preview free', '⭐ 4.7 stars · whatolliethinks.com'),
   rep='What Ollie Thinks')),
 'DE': dict(
  gc=dict(
   group='Mädels 🫶', members='Sophie, Lea, Hanna, Du',
   me1=('☝️ ok also ich hab Ollie, eine KI, sieben Monate Nachrichten mit meiner Situationship lesen lassen. Jede einzelne. '
        'Nur um zu beweisen, dass alles an ihm liegt\u00a0🙄 Und da gibt’s ein ganzes Kapitel „Bist du das Problem?“ 💀', '21:02'),
   react='😭💀😂👀', rn='4',
   friends=[('Sophie', '#f5a3c7', avatar('#3b4a6b', '#2a1d16', '#c9a38a', '#E9B996'), 'und??', '21:03'),
            ('Hanna', '#ffd279', avatar('#6b3b4a', '#14100e', '#e8d3b0', '#B9825C'), 'war er’s jetzt oder nicht 😭', '21:03'),
            ('Lea', '#7fd4ff', avatar('#3b6b5a', '#c99a5b', '#2f3e55'), 'schick sofort den screenshot', '21:04')],
   me2=[('sagen wir so: Ollies ehrliche antwort war nicht die, mit der ich gerechnet hab', '21:06'),
        ('verrat ich nicht. die vorschau ist gratis, lies selber 🙃', '21:06')],
   ph='Nachricht'),
  bs=dict(
   cover=('DU WOLLTEST BEWEISE. DU HAST EIN KAPITEL BEKOMMEN: ', '„BIST DU DAS PROBLEM?“'), sw='SWIPE FÜR MEHR',
   cards=[('Du hast den Chat hochgeladen, um zu beweisen, dass alles an ihm liegt.', ['Sieben Monate Nachrichten mit deiner Situationship. Jede späte Antwort.', ('bub', ['sorry, stressige woche', 'mal schauen x'])]),
          ('Ollie hat jede einzelne gelesen.', ['Dann kam das Kapitel „Bist du das Problem?“']),
          ('Ollies ehrliche Antwort war nicht die, mit der du gerechnet hast.', ['Wir verraten es hier nicht. Dein eigener Chat hat seine eigene Antwort.'])],
   end=('Sorry (not sorry),', 'Ollie liest euren ganzen Chat und sagt es dir in Minuten.', 'Vorschau gratis', '⭐ 4,7 Sterne · whatolliethinks.com'),
   rep='What Ollie Thinks'),
  # winnaar 1-op-1 (UK: "Seven months of messages." / "The preview is free.")
  ap=("Wir schulden deiner Situationship eine offizielle Entschuldigung",
      ["Du hast den Chat hochgeladen, um zu beweisen, dass alles an ihm liegt. Sieben Monate Nachrichten.",
       "Ollie hat jede einzelne gelesen. Dann kam das Kapitel „Bist du das Problem?“"],
      "Ollies ehrliche Antwort war nicht die, mit der du gerechnet hast. Die Vorschau ist gratis.", "Sorry (not sorry),")),
}

JOBS = []   # (naam, html, hoogte, soort)
TEXT = {}   # ad -> lijst van (kaartlabel, regels)

# ------------------------------------------------------------------ A groepschat (donker, 1080x1350)
WALL = '''<svg class="wall" viewBox="0 0 1080 1350" preserveAspectRatio="xMidYMid slice"><defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7d8fa8"/><stop offset=".45" stop-color="#b9b3b4"/><stop offset=".62" stop-color="#d8c2a8"/><stop offset="1" stop-color="#5f6b5c"/></linearGradient>
<filter id="bl"><feGaussianBlur stdDeviation="14"/></filter><filter id="bl2"><feGaussianBlur stdDeviation="5"/></filter></defs>
<rect width="1080" height="1350" fill="url(#sky)"/>
<ellipse cx="760" cy="720" rx="420" ry="70" fill="#f2e3cf" opacity=".55" filter="url(#bl)"/>
<path d="M0 760 Q180 650 360 720 Q520 780 700 690 Q880 610 1080 700 L1080 1350 L0 1350Z" fill="#8a938a" opacity=".85" filter="url(#bl2)"/>
<path d="M0 860 Q240 760 460 840 Q700 920 1080 800 L1080 1350 L0 1350Z" fill="#66705f" filter="url(#bl2)"/>
<rect y="820" width="1080" height="120" fill="#dfe3e0" opacity=".25" filter="url(#bl)"/>
<path d="M0 990 Q300 920 560 980 Q820 1040 1080 960 L1080 1350 L0 1350Z" fill="#46503f"/>
<path d="M0 1120 Q360 1060 700 1120 Q900 1150 1080 1100 L1080 1350 L0 1350Z" fill="#323a2d"/></svg>'''
GC = '''body{background:#0b141a}
.wall{position:absolute;inset:0;width:1080px;height:1350px}.dim{position:absolute;inset:0;background:rgba(11,20,26,.42)}
.h{position:absolute;left:0;right:0;top:0;height:132px;background:#1f2c34;display:flex;align-items:center;padding:0 30px;gap:18px;z-index:3}
.bk{width:24px;height:24px;border-left:5px solid #e9edef;border-bottom:5px solid #e9edef;transform:rotate(45deg);margin:0 6px 0 12px}
.ga{width:86px;height:86px;border-radius:50%;background:#53636e;display:grid;place-items:center;font-size:46px;flex:none}
.h b{display:block;font-size:40px;font-weight:600;color:#e9edef}.h small{display:block;font-size:27px;color:#8696a0;margin-top:2px}
.vc{margin-left:auto;margin-right:12px}
.c{position:absolute;left:0;right:0;top:132px;padding:26px 30px 0;display:flex;flex-direction:column;gap:12px;z-index:2}
.m{max-width:820px;padding:16px 24px 14px;border-radius:22px;font-size:37px;line-height:1.28;color:#e9edef;box-shadow:0 1px 2px rgba(0,0,0,.3);position:relative}
.m i{font-style:normal;font-size:24px;color:#8696a0;float:right;margin:18px 0 0 18px;display:flex;gap:6px;align-items:center}
.out{background:#005c4b;align-self:flex-end}.out i{color:#9fc5bc}
.rx{align-self:flex-end;margin:-22px 34px 6px 0;background:#1f2c34;border:3px solid #0b141a;border-radius:30px;padding:4px 16px;font-size:30px;color:#e9edef;display:flex;gap:4px;align-items:center;z-index:3}
.rx span{font-size:25px;color:#8696a0;margin-left:6px}
.row{display:flex;align-items:flex-end;gap:14px;align-self:flex-start}.row .av{width:64px;height:64px;border-radius:50%;overflow:hidden;flex:none}
.in{background:#1f2c34}.in .nm{display:block;font-size:28px;font-weight:600;margin-bottom:4px}
.gap{height:8px}
.inp{position:absolute;left:0;right:0;bottom:0;height:118px;background:#0b141a;display:flex;align-items:center;padding:0 24px;gap:18px;z-index:3}
.inp .bx{flex:1;height:78px;border-radius:40px;background:#1f2c34;display:flex;align-items:center;padding:0 30px;font-size:34px;color:#8696a0}
.inp .mic{width:78px;height:78px;border-radius:50%;background:#00a884;display:grid;place-items:center}'''
VIDEO = '<svg class="vc" width="52" height="36" viewBox="0 0 52 36"><rect x="2" y="4" width="32" height="28" rx="7" fill="none" stroke="#e9edef" stroke-width="4"/><path d="M36 14l13-8v24l-13-8z" fill="none" stroke="#e9edef" stroke-width="4" stroke-linejoin="round"/></svg>'
MIC = '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>'

def groupchat(cc, x):
    g = x['gc']; nm = f'SIT_problem_groupchat_{cc}'
    t, tm = g['me1']
    body = (WALL + '<div class="dim"></div>' +
            f'<div class="h"><span class="bk"></span><div class="ga">👯‍♀️</div><div><b>{E(g["group"])}</b><small>{E(g["members"])}</small></div>{VIDEO}</div>'
            f'<div class="c"><div class="m out">{nbsp_emoji(E(t))}<i>{tm} {TICK}</i></div><div class="rx">{g["react"]}<span>{g["rn"]}</span></div>')
    lines = [g['group'], g['members'], f'zij (groen): {t} {tm}', f'[reactiebalk onder haar bericht: {g["react"]} {g["rn"]}]']
    for name, col, av, tx, tm2 in g['friends']:
        body += f'<div class="row"><div class="av">{av}</div><div class="m in"><span class="nm" style="color:{col}">{E(name)}</span>{nbsp_emoji(E(tx))}<i>{tm2}</i></div></div>'
        lines.append(f'{name}: {tx} {tm2}')
    body += '<div class="gap"></div>'
    for tx, tm2 in g['me2']:
        body += f'<div class="m out">{nbsp_emoji(E(tx))}<i>{tm2} {TICK}</i></div>'
        lines.append(f'zij (groen): {tx} {tm2}')
    body += f'</div><div class="inp"><div class="bx">{E(g["ph"])}</div><div class="mic">{MIC}</div></div>'
    lines.append(f'[invoerbalk: {g["ph"]}]')
    JOBS.append((nm, doc(GC, body, 1350), 1350, 'gc'))
    TEXT[nm] = [('beeld', lines)]

# ------------------------------------------------------------------ C meme-cover + donkere chats (1080x1080, zelfde stijl als sit_brandonfam_nlde)
COVER_MC = b64(os.path.join(GEN, 'sit_brandonfam_nlde', 'cover_de.jpg'))
MC = OLCSS + '''body{background:#fff;color:#111}
.ph{position:absolute;inset:0;background:url(data:image/jpeg;base64,''' + COVER_MC + ''') center/cover}
.sh{position:absolute;left:0;right:0;bottom:0;height:640px;background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.55) 55%,rgba(0,0,0,.7))}
.hd{position:absolute;left:50px;right:50px;bottom:60px;text-align:center;color:#fff;font-family:Anton,sans-serif;font-size:var(--fs);line-height:1.1;letter-spacing:.005em;text-shadow:0 3px 14px rgba(0,0,0,.45);text-wrap:balance}
.hd span{display:block;font-family:'Noto Color Emoji';font-size:84px;margin-top:22px;line-height:1}
.w{position:absolute;left:56px;right:56px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center}
.ln{font-size:50px;font-weight:500;line-height:1.3;margin-bottom:38px;text-wrap:balance}
.dk{background:#0b141a;border-radius:28px;padding:32px 30px;display:flex;flex-direction:column;gap:12px}
.b{font-size:43px;line-height:1.26;padding:18px 26px 15px;border-radius:22px;max-width:840px;color:#e9edef}
.b i{font-style:normal;color:#8696a0;font-size:26px;margin-left:18px;float:right;margin-top:21px;display:flex;gap:6px;align-items:center}
.b.out{align-self:flex-end;background:#005c4b}.b.out i{color:#9fc5bc}.b.in{align-self:flex-start;background:#202c33}
.rc{background:#fbf8f2;border:2px solid #e6dfd3;border-radius:26px;padding:40px 44px 40px}
.rc .tp{display:flex;align-items:center;gap:16px;font-size:30px;font-weight:700;margin-bottom:24px}
.rc .k{font-size:30px;font-weight:600;color:#8c8377;letter-spacing:.02em;margin-bottom:6px}
.rc p{font-family:Gara,serif;font-weight:500;font-size:62px;line-height:1.08}
.rc p.cl{font-family:Inter,sans-serif;font-weight:800;font-size:42px;line-height:1.22;margin-top:22px}
.ct{display:flex;align-items:center;justify-content:space-between;margin-top:36px;gap:20px}
.ct b{background:#111;color:#fff;font-size:40px;font-weight:800;padding:20px 40px;border-radius:60px;white-space:nowrap}.ct span{font-size:30px;font-weight:600;text-align:right}'''

def bubbles(rows):
    return ''.join(f'<div class="b {k}">{nbsp_emoji(E(tx))}<i>{tm}{" " + TICK if k == "out" else ""}</i></div>' for k, tx, tm in rows)

def memecover(cc, x):
    m = x['mc']; nm = f'SIT_problem_memecover_{cc}'; t = []
    JOBS.append((f'{nm}_1', doc(MC.replace('var(--fs)', '100px'), f'<div class="ph"></div><div class="sh"></div><div class="hd">{E(m["head"])}<span>⬅️</span></div>'), 1080, 'mc1'))
    t.append(('kaart 1', ['[AI-foto: jonge vrouw op de bank met telefoon, licht geamuseerd, avondlicht]', m['head'], '⬅️']))
    for i, (ln, rows) in enumerate(m['steps'], 2):
        JOBS.append((f'{nm}_{i}', doc(MC, f'<div class="w"><div class="ln">{nbsp_emoji(E(ln))}</div><div class="dk">{bubbles(rows)}</div></div>'), 1080, 'mc'))
        t.append((f'kaart {i}', [ln] + [f'{"zij" if k == "out" else "hij"}: {tx} {tm}' for k, tx, tm in rows]))
    JOBS.append((f'{nm}_6', doc(MC, f'<div class="w"><div class="ln">{E(m["end"])}</div><div class="rc"><div class="tp">{OL(52)}{E(m["rep"])}</div>'
                 f'<div class="k">{E(m["chap"])}</div><p>{E(m["q"])}</p><p class="cl">{E(m["ans"])}</p>'
                 f'<div class="ct"><b>{E(m["cta"])}</b><span>{E(m["small"]).replace(chr(10), "<br>")}</span></div></div></div>'), 1080, 'mc'))
    t.append(('kaart 6', [m['end'], m['rep'], m['chap'], m['q'], m['ans'], m['cta']] + m['small'].split('\n')))
    TEXT[nm] = t

# ------------------------------------------------------------------ E zwarte verhaalcarrousel met foto-cover (1080x1080)
COVER_BS = b64(os.path.join(HERE, 'cover_bus.jpg'))
BS = OLCSS + '''body{background:#0b0b0d;color:#f2f2f2}
.ph{position:absolute;inset:0;background:url(data:image/jpeg;base64,''' + COVER_BS + ''') center/cover}
.sh{position:absolute;left:0;right:0;bottom:0;height:620px;background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.6) 50%,rgba(0,0,0,.78))}
.hd{position:absolute;left:56px;right:56px;bottom:96px;text-align:center;color:#fff;font-family:Anton,sans-serif;font-size:var(--fs);line-height:1.08;letter-spacing:.005em;text-shadow:0 3px 14px rgba(0,0,0,.5);text-wrap:balance}
.hd em{font-style:normal;color:#5fb8ff}
.sw{position:absolute;left:0;right:0;bottom:44px;text-align:center;color:#fff;font-weight:700;font-size:24px;letter-spacing:.12em;opacity:.9}
.top{position:absolute;left:84px;right:84px;top:62px;display:flex;align-items:center;gap:16px;font-weight:700;font-size:27px;color:#cfcfd2}.top em{margin-left:auto;font-style:normal;font-weight:500;color:#77777c}
.top .ol{border-color:#0b0b0d}
.w{position:absolute;left:84px;right:84px;top:80px;bottom:80px;display:flex;flex-direction:column;justify-content:center}
.bb{display:flex;flex-direction:column;gap:14px;margin-top:10px}.bb span{align-self:flex-start;background:#fff;color:#111;font-size:40px;padding:16px 26px;border-radius:24px 24px 24px 6px}
h1{font-weight:800;font-size:var(--h);line-height:1.08;letter-spacing:-.02em;margin-bottom:40px}
p{font-size:42px;line-height:1.4;margin-bottom:26px;color:#e3e3e6}p:last-child{margin-bottom:0}
.sig{display:flex;align-items:center;gap:18px;font-size:44px;font-weight:800;margin:-14px 0 40px;letter-spacing:-.01em}.sig .ol{border-color:#0b0b0d}
.cta{display:flex;flex-direction:column;align-items:flex-start;gap:22px;margin-top:40px}
.cta b{background:#fff;color:#0b0b0d;font-size:44px;font-weight:800;padding:22px 44px;border-radius:60px}.cta span{font-size:32px;font-weight:600;color:#cfcfd2}'''

def blackstory(cc, x):
    s = x['bs']; nm = f'SIT_problem_blackstory_{cc}'; t = []; n = len(s['cards']) + 2
    a, acc = s['cover']
    fs = 96 if cc == 'UK' else 90
    JOBS.append((f'{nm}_1', doc(BS.replace('var(--fs)', f'{fs}px'), f'<div class="ph"></div><div class="sh"></div><div class="hd">{E(a)}<br><em>{E(acc)}</em></div><div class="sw">{E(s["sw"])}</div>'), 1080, 'bs1'))
    t.append(('kaart 1', ['[AI-foto: jonge vrouw met blond haar en sjaal in de bus bij schemer, kijkt sceptisch-geamuseerd naar haar telefoon]', a + acc + ' [laatste deel in blauw]', s['sw']]))
    top = lambda i: ''   # 20-12: geen kopbalk (Brandon E heeft die niet; en zo anders dan de zwarte brief-carrousel van 20-12)
    para = lambda p: (f'<div class="bb">' + ''.join(f'<span>{E(b)}</span>' for b in p[1]) + '</div>') if isinstance(p, tuple) else f'<p>{E(p)}</p>'
    ptxt = lambda p: ' / '.join(f'[witte chatbubbel van hem] {b}' for b in p[1]) if isinstance(p, tuple) else p
    for i, (h1, ps) in enumerate(s['cards'], 2):
        hs = 84 if len(h1) < 40 else (74 if len(h1) < 60 else 66)
        JOBS.append((f'{nm}_{i}', doc(BS.replace('var(--h)', f'{hs}px'), top(i) + f'<div class="w"><h1>{E(h1)}</h1>' + ''.join(para(p) for p in ps) + '</div>'), 1080, 'bs'))
        t.append((f'kaart {i}', [h1] + [ptxt(p) for p in ps]))
    h1, p, cta, small = s['end']
    JOBS.append((f'{nm}_{n}', doc(BS.replace('var(--h)', '84px'), top(n) + f'<div class="w"><h1>{E(h1)}</h1><div class="sig">{OL(60)}{E(s["rep"])}</div><p>{E(p)}</p><div class="cta"><b>{E(cta)}</b><span>{E(small)}</span></div></div>'), 1080, 'bs'))
    t.append((f'kaart {n}', [h1, s['rep'] + ' [met Ollie]', p, cta, small]))
    TEXT[nm] = t

# ------------------------------------------------------------------ winnaar 1-op-1 in het Duits (zelfde generator als het UK-origineel)
src = open(f'{GEN}/uitleg/gen_apology_warning_lock.py').read().split('V = {}')[0]
aw = {}; exec(src.replace("OUT = '/home/claude/batch1109/v2'", f"OUT = '{OUT}/_unused'"), aw)

for cc, x in L.items():
    groupchat(cc, x); blackstory(cc, x)
    if 'mc' in x: memecover(cc, x)
    if 'ap' in x:
        h, ps, bold, sign = x['ap']
        JOBS.append((f'SIT_problem_apology_{cc}', aw['apology'](h, ps, bold, sign, 1350), 1350, 'ap'))
        TEXT[f'SIT_problem_apology_{cc}'] = [('beeld', ['😔', h] + ps + [bold, sign, 'What Ollie Thinks'])]

async def main():
    async with async_playwright() as pw:
        br = await pw.chromium.launch()
        ONLY = [x for x in os.environ.get('ONLY', '').split(',') if x]
        for nm, hh, h, kind in JOBS:
            if ONLY and not any(nm.startswith(o) for o in ONLY): continue
            p = await br.new_page(viewport=dict(width=1080, height=h), device_scale_factor=1)
            f = f'{OUT}/{nm}.html'; open(f, 'w').write(hh)
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
            ov = await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth]")
            assert ov == [h, 1080], (nm, 'scroll', ov)
            if kind == 'gc':
                r = await p.evaluate("(()=>{const c=document.querySelector('.c');const k=[...c.children];const last=k[k.length-1];return [Math.round(document.querySelector('.inp').getBoundingClientRect().top-last.getBoundingClientRect().bottom), Math.round(k[0].getBoundingClientRect().top)]})()")
                print(nm, 'ruimte boven invoerbalk / eerste bericht op', r); assert r[0] >= 24, r
            elif kind in ('mc', 'bs'):
                r = await p.evaluate("(()=>{const w=document.querySelector('.w');const k=[...w.children];const t=document.querySelector('.top');return [Math.round(k[0].getBoundingClientRect().top-(t?t.getBoundingClientRect().bottom:0)),Math.round(1080-k[k.length-1].getBoundingClientRect().bottom)]})()")
                print(nm, 'marge boven/onder', r); assert min(r) >= 50, (nm, r)
            elif kind in ('mc1', 'bs1'):
                r = await p.evaluate("Math.round(document.querySelector('.hd').getBoundingClientRect().top)")
                print(nm, 'kop begint op', r); assert r >= 420, r
            elif kind == 'ap':
                r = await p.evaluate("(()=>{const a=document.querySelector('.w').getBoundingClientRect();return [a.top,1350-a.bottom]})()")
                print(nm, 'marge boven/onder', [round(v) for v in r]); assert min(r) >= 60
            png = await p.screenshot(); await p.close()
            Image.open(io.BytesIO(png)).convert('RGB').save(f'{DEST}/{nm}.jpg', quality=95, subsampling=0)
        await br.close()
    json.dump(TEXT, open(os.path.join(HERE, 'tekst.json'), 'w'), ensure_ascii=False, indent=1)
    print('klaar', len(JOBS))

asyncio.run(main())

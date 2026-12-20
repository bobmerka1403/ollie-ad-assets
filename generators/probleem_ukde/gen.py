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
# 21-12 ronde 2 (keuringslus):
#   UK blackstory vervangen door chatcarousel (Brandon familie B, licht 1-op-1, 6 kaarten, met vriendin Jess; screenshot van Ollies
#   rapport met hoofdstuk "Are you the problem?" en vervaagde tekst eronder; antwoord achtergehouden; laatste kaart breekt af);
#   blackstory UK wordt niet meer gerenderd (bestanden blijven als geschiedenis, ad op pauze).
#   groepschat UK/DE: nieuwe opening ("girls. I got a chapter called …" / "Mädels. Ich hab ein Kapitel namens …"), vriendin reageert op
#   de hoofdstuktitel, slotregel "try your own" / "probier's mit deinem eigenen", wallpaper = procedurele zachte landschapsfoto (geen AI).
#   blackstory DE: cover noemt de persoon ("… GEGEN DEINE SITUATIONSHIP …").
# 21-12 ronde 3 (sets naar 4 ads): UK + SIT_problem_compare_UK (vergelijkkaart zoals NL-winnaar 2026-12-02_NL_compare_bestevriend, 1,54 op EUR 139;
#   links WHAT YOU EXPECTED, rechts WHAT OLLIE FOUND met het hoofdstuk en een slot over het antwoord); DE + SIT_problem_chatcarousel_DE
#   (Duitse versie van de UK-chatcarrousel, Lena/Jonas, hoofdstuk „Bist du das Problem?“). Alleen deze twee renderen: ONLY=SIT_problem_compare_UK,SIT_problem_chatcarousel_DE
# Geen datums of weekdagen in beeld, geen "dramatised example", geen Trustpilot. Profielplaatjes zijn getekende SVG's.
# 21-12 r5 (keurder 2): memecover UK slot in ik-vorm ("the one I expected"); chatcarousel DE "Analyse" i.p.v. "Bericht" (DE-site noemt het product Analyse).
# Draaien: python3 gen.py              (jpg's naar ../../2026-12-21-uk-de-probleem, html naar ./out, tekst naar tekst.json)
#          python3 gen.py --register   (ook in register/ads_register.json zetten; eenmalig)
import html, os, sys, base64, asyncio, io, json
import numpy as np
from PIL import Image, ImageFilter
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
   # r2: opening anders dan onze live chat-ads ("ok so I…"); hoofdstuktitel eerst
   me1=('girls. I got a chapter called “Are you the problem?” 💀 I let Ollie, an AI, read seven months of messages with my situationship. '
        'Only did it to prove it was all his fault\u00a0🙄', '21:02'),
   react='😭💀😂👀', rn='4',
   friends=[('Chloe', '#f5a3c7', avatar('#3b4a6b', '#2a1d16', '#c9a38a', '#E9B996'), '“Are you the problem?” I’m screaming 💀', '21:03'),
            ('Priya', '#ffd279', avatar('#6b3b4a', '#14100e', '#e8d3b0', '#B9825C'), 'and?? was it him or not 😭', '21:03'),
            ('Mia', '#7fd4ff', avatar('#3b6b5a', '#c99a5b', '#2f3e55'), 'send the screenshot right now', '21:04')],
   me2=[('let’s just say Ollie’s honest answer wasn’t the one I expected', '21:06'),
        ('not saying. the preview’s free, try your own 🙃', '21:06')],
   ph='Message'),
  mc=dict(
   head='I UPLOADED MY SITUATIONSHIP CHAT TO PROVE IT WAS ALL HIS FAULT',
   # 21-12 r7 (bron-audit): kaart 2-6 = de vijf chats van Brandon C 1529916242297846 (NL) 1-op-1 vertaald, met daglabel, namen en tijden
   # zoals de bron; Tikkie -> merkloos betaalverzoek (geen echte betaallink van een bestaand persoon/merk). Kaart 7 = Brandons slotkaart met ons hoofdstuk.
   steps=[('my situationship sent another banger 😭', 'Tuesday', [('out', 'what are we actually', '23:14'), ('in', 'just us, right', '23:17'), ('out', 'jesse be normal', '23:20'), ('in', 'I am being normal, that’s just what we are', '23:23')]),
          ('after our date he sent me this 💀', 'Saturday', [('in', 'had fun tonight 😊', '23:41'), ('in', 'Can you pay me £23.50 for ‘pizza 🍕’? Sending you a payment request', '23:44'), ('out', 'you’re sending me a PAYMENT REQUEST?', '23:47'), ('in', 'we’re not a couple though 🤷', '23:50')]),
          ('I asked him to my mum’s birthday and he came back with this', 'Wednesday', [('out', 'it’s my mum’s birthday on saturday, are you coming?', '19:06'), ('in', 'in a circle with your whole family?', '19:07'), ('in', 'then they’ll think I’m your boyfriend', '19:09'), ('out', 'and what are you then', '19:10')]),
          ('6 days of nothing and then this at 1am', 'Friday', [('in', 'you still up', '01:12'), ('in', 'kinda miss you actually', '01:13'), ('out', 'you didn’t text for 6 days', '01:15'), ('in', 'yeah but I am now', '01:16')]),
          ('and then came his biggest banger', '4 weeks later', [('out', 'what do you actually want from me', '19:12'), ('in', 'just this', '19:13'), ('out', 'and what is this', '19:15'), ('in', 'fun', '19:16'), ('in', 'right? 😊', '19:18')])],
   end='so I ran the whole chat through Ollie and THIS is the chapter I got 💀', rep='What Ollie Thinks · your report', chap='A chapter called',
   q='Are you the problem?', ans='Ollie’s honest answer wasn’t the one I\u00a0expected.',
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
   # r3: opening wijkt af van de blackstory-cover (die opent met de hoofdstuktitel); titel komt nu als pointe aan het eind
   me1=('Mädels, ich muss euch was beichten\u00a0🙈 Ich hab Ollie, eine KI, sieben Monate Nachrichten mit meiner Situationship lesen lassen. '
        'Nur um zu beweisen, dass alles an ihm liegt\u00a0🙄 Und dann kam ein Kapitel namens „Bist du das Problem?“\u00a0💀', '21:02'),
   react='😭💀😂👀', rn='4',
   friends=[('Sophie', '#f5a3c7', avatar('#3b4a6b', '#2a1d16', '#c9a38a', '#E9B996'), '„Bist du das Problem?“ ich schrei 💀', '21:03'),
            ('Hanna', '#ffd279', avatar('#6b3b4a', '#14100e', '#e8d3b0', '#B9825C'), 'und?? war er’s jetzt oder nicht 😭', '21:03'),
            ('Lea', '#7fd4ff', avatar('#3b6b5a', '#c99a5b', '#2f3e55'), 'schick sofort den screenshot', '21:04')],
   me2=[('sagen wir so: Ollies ehrliche antwort war nicht die, mit der ich gerechnet hab', '21:06'),
        ('verrat ich nicht. die vorschau ist gratis, probier’s mit deinem eigenen chat 🙃', '21:06')],
   ph='Nachricht'),
  bs=dict(
   # 21-12 r7 (bron-audit): cover in Brandons formule (E 1686355423156079: "… DANN LAS BRANDON 6 JAHRE CHAT"); kaart 2 en 4 met zinnen
   # letterlijk uit Brandons tekst boven ("Das liest niemand noch mal …", "So ist das mit dem eigenen Chat …"); chatbubbels vervallen.
   cover=('SIE WOLLTE BEWEISEN, DASS IHRE SITUATIONSHIP SCHULD IST. DANN LAS OLLIE ', '7 MONATE CHAT'), sw='SWIPE FÜR MEHR',
   cards=[('Du hast den Chat hochgeladen, um zu beweisen, dass alles an ihm liegt.', ['Sieben Monate Nachrichten mit deiner Situationship. Das liest niemand noch mal. Du nicht, er nicht, deine Freundinnen nicht. Ollie schon.']),
          ('Ollie hat jede einzelne gelesen.', ['Dann kam das Kapitel „Bist du das Problem?“']),
          ('Ollies ehrliche Antwort war nicht die, mit der du gerechnet hast.', ['So ist das mit dem eigenen Chat. Du hast ihn erlebt, also glaubst du, du kennst ihn.'])],
   end=('Sorry (not sorry),', 'Ollie liest euren ganzen Chat und sagt dir in Minuten, woran du bist.', 'Vorschau gratis', '⭐ 4,7 Sterne · whatolliethinks.com'),
   rep='What Ollie Thinks'),
  # winnaar 1-op-1 (UK: "Seven months of messages." / "The preview is free.")
  ap=("Wir schulden deiner Situationship eine offizielle Entschuldigung",
      ["Du hast den Chat hochgeladen, um zu beweisen, dass alles an ihm liegt. Sieben Monate Nachrichten.",
       "Ollie hat jede einzelne gelesen. Dann kam das Kapitel „Bist du das Problem?“"],
      "Ollies ehrliche Antwort war nicht die, mit der du gerechnet hast. Die Vorschau ist gratis.", "Sorry (not sorry),")),
}

JOBS = []   # (naam, html, hoogte, soort)
PREVTXT = {}  # r7: chatcarrousel-kaart -> teksten van eerdere berichten (zichtbaarheid wordt na het renderen bepaald)
TEXT = {}   # ad -> lijst van (kaartlabel, regels)

# ------------------------------------------------------------------ A groepschat (donker, 1080x1350)
# r2: zachte landschapsfoto (procedureel, geen AI) zoals Brandon A (mistig landschap), duidelijk zichtbaar
def landscape(W=1080, H=1350, seed=7):
    """Zachte, mistige landschapsfoto (procedureel, geen AI): bergruggen in luchtperspectief, mist, meer met weerspiegeling, korrel."""
    rng = np.random.default_rng(seed)
    y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None, :]
    top = np.array([118, 136, 160]); mid = np.array([205, 196, 190]); low = np.array([232, 210, 182])
    t = np.clip(y / 0.55, 0, 1)
    sky = np.where(t < .7, top + (mid - top) * (t / .7), mid + (low - mid) * ((t - .7) / .3))
    img = np.broadcast_to(sky[:, None, :], (H, W, 3)).astype(float).copy()
    d = np.sqrt(((x - .68) * 1.3) ** 2 + ((y - .50) * 2.2) ** 2)
    img += (np.exp(-d * 5.5) * 45)[..., None] * np.array([1, .9, .7])
    def ridge(base, amp, rough, s):
        r = np.random.default_rng(s); n = np.zeros(W); f = 2
        for o in range(7):
            ph = r.uniform(0, 6.28, 3)
            n += sum(np.sin(np.linspace(0, f * 6.28, W) + p) * r.uniform(.4, 1) for p in ph) / 3 * amp / (rough ** o); f *= 2.1
        return base + n
    shore = 0.78
    layers = [(0.50, 0.035, 1.8, (150, 156, 168), .5), (0.56, 0.045, 1.9, (120, 130, 136), .45), (0.62, 0.05, 2.0, (92, 104, 104), .38),
              (0.69, 0.04, 2.1, (64, 76, 70), .25), (0.75, 0.03, 2.2, (42, 52, 46), .1)]
    for i, (b, a, r_, col, fog) in enumerate(layers):
        h = ridge(b, a, r_, seed * 10 + i)
        mask = (y >= h[None, :]) & (y < shore)
        c = np.array(col, float)
        img[mask] = c * (1 - fog) + img[mask] * fog
        # mist net onder de rug
        band = np.exp(-((y - (h[None, :] + .035)) / .03) ** 2) * (y < shore)
        img += (band * 22 * (1 - i / 6))[..., None]
    # meer: gespiegelde, vervaagde bovenkant
    hs = int(shore * H)
    refl = img[hs - (H - hs):hs][::-1].copy()
    if len(refl) < H - hs: refl = np.concatenate([refl, np.repeat(refl[-1:], H - hs - len(refl), 0)])
    refl = np.asarray(Image.fromarray(np.clip(refl, 0, 255).astype('uint8')).filter(ImageFilter.GaussianBlur(6))).astype(float)
    wv = np.linspace(0, 1, H - hs)[:, None]
    img[hs:] = refl * (.78 - .25 * wv)[..., None] + np.array([60, 70, 76]) * (.22 + .25 * wv)[..., None]
    img[hs:hs + 3] += 25
    im = Image.fromarray(np.clip(img, 0, 255).astype('uint8')).filter(ImageFilter.GaussianBlur(2.2))
    a = np.asarray(im).astype(float) + rng.normal(0, 4.5, (H, W, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype('uint8'))
_wb = io.BytesIO(); landscape().save(_wb, 'JPEG', quality=88)
WALL = '<div class="wall" style="background:url(data:image/jpeg;base64,' + base64.b64encode(_wb.getvalue()).decode() + ') center/cover"></div>'
GC = '''body{background:#0b141a}
.wall{position:absolute;inset:0;width:1080px;height:1350px}.dim{position:absolute;inset:0;background:rgba(11,20,26,.2)}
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
.rc p.cl mark{background:#ffe36b;color:#111;padding:0 6px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.rc .bl{filter:blur(5px);opacity:.85;margin-top:22px}.rc .bl div{height:20px;border-radius:10px;background:#cfc6b8;margin-top:14px}
.dy{align-self:center;background:#182229;color:#8696a0;font-size:27px;padding:7px 20px;border-radius:12px;margin-bottom:6px}
.ct{display:flex;align-items:center;justify-content:space-between;margin-top:36px;gap:20px}
.ct b{background:#111;color:#fff;font-size:40px;font-weight:800;padding:20px 40px;border-radius:60px;white-space:nowrap}.ct span{font-size:30px;font-weight:600;text-align:right}'''

def bubbles(rows):
    return ''.join(f'<div class="b {k}">{nbsp_emoji(E(tx))}<i>{tm}{" " + TICK if k == "out" else ""}</i></div>' for k, tx, tm in rows)

def memecover(cc, x):
    m = x['mc']; nm = f'SIT_problem_memecover_{cc}'; t = []
    JOBS.append((f'{nm}_1', doc(MC.replace('var(--fs)', '100px'), f'<div class="ph"></div><div class="sh"></div><div class="hd">{E(m["head"])}<span>⬅️</span></div>'), 1080, 'mc1'))
    t.append(('kaart 1', ['[AI-foto: jonge vrouw op de bank met telefoon, licht geamuseerd, avondlicht]', m['head'], '⬅️']))
    for i, (ln, day, rows) in enumerate(m['steps'], 2):
        JOBS.append((f'{nm}_{i}', doc(MC, f'<div class="w"><div class="ln">{nbsp_emoji(E(ln))}</div><div class="dk"><div class="dy">{E(day)}</div>{bubbles(rows)}</div></div>'), 1080, 'mc'))
        t.append((f'kaart {i}', [ln, f'[daglabel donkere chat] {day}'] + [f'{"zij" if k == "out" else "hij"}: {tx} {tm}' for k, tx, tm in rows]))
    n = len(m['steps']) + 2
    blur = '<div class="bl">' + ''.join(f'<div style="width:{w}%"></div>' for w in (96, 88, 92)) + '</div>'
    JOBS.append((f'{nm}_{n}', doc(MC, f'<div class="w"><div class="ln">{nbsp_emoji(E(m["end"]))}</div><div class="rc"><div class="tp">{OL(52)}{E(m["rep"])}</div>'
                 f'<div class="k">{E(m["chap"])}</div><p>{E(m["q"])}</p>{blur}<p class="cl"><mark>{E(m["ans"])}</mark></p>'
                 f'<div class="ct"><b>{E(m["cta"])}</b><span>{E(m["small"]).replace(chr(10), "<br>")}</span></div></div></div>'), 1080, 'mc'))
    t.append((f'kaart {n}', [m['end'], f'[crème rapportkaart, Ollie-logo] {m["rep"]}', m['chap'], f'{m["q"]} [groot, schreef]', '[vervaagde regels: het antwoord, onleesbaar]',
                             f'{m["ans"]} [gele markering]', m['cta']] + m['small'].split('\n')))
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


# ------------------------------------------------------------------ B lichte 1-op-1-chatcarrousel (UK, r2; zelfde look als sit_brandonfam_nlde)
# rijen: ('in'|'out', tekst, tijd)  ('q', zin met [markering], tijd)  ('shot',)  ('day',)  ('cut', bericht dat afbreekt)
# 21-12 r7 (bron-audit): gesprek met de situationship zelf, letterlijk Brandon B 2673086309831513 (NL, "gewoon vrienden") vertaald;
# Brandon -> Ollie, "zes jaar" -> "seven months of situationship" (persoon genoemd), TikTok -> Instagram, winnaarzinnen erbij;
# Brandons citaatbubbels met rapportinhoud vervallen (zouden het antwoord tonen); screenshot i.p.v. linkpreview. Ollie praat nergens.
CCX = dict(
  friend='Ryan', av=avatar('#C9D8E8', '#3B2A1E', '#4F6B54', '#E2B48F', size=92, long_hair=False), day='Today',
  shot=dict(top='Ollie’s report', sub='You & Ryan', title='Are you the problem?', tm='22:24'),
  cards=[
   [('day',), ('out', 'my mum just asked again when we’re finally getting married', '22:14'), ('in', 'haha', '22:15'), ('in', 'what did you say', '22:15'),
    ('out', 'that we’re just friends', '22:16'), ('in', 'and did she believe you', '22:16'), ('out', 'no', '22:16'),
    ('out', 'I have to show you something. I uploaded our chat to Ollie', '22:21')],
   [('in', 'to what', '22:21'),
    ('out', 'an AI, came up on my Instagram. you export your whole WhatsApp chat, it reads every message, seven months of situationship, and writes a report about you two', '22:22'),
    ('in', 'we’re not a “you two”', '22:23'), ('out', 'I know', '22:23'), ('out', 'only did it to prove it was all your fault 🙄', '22:24')],
   [('shot',), ('in', 'ok I’m reading it', '22:39')],
   [('q', '[Ollie’s honest answer wasn’t the one I expected.]', '22:58'), ('in', 'yes', '23:06'), ('out', 'yes what', '23:06')],
   [('in', 'just yes', '23:07'), ('out', 'Ryan', '23:07'), ('in', 'film at mine friday?', '23:11')],
   [('out', 'is that a date', '23:11'), ('in', 'no', '23:12'), ('out', 'ok', '23:12')],
  ],
  strip=('Preview free', '⭐ 4.7 stars', 'whatolliethinks.com'))
# 21-12 r7: Duitse 1-op-1 vertaling van de nieuwe UK-chat (Jonas); "nur freunde" = Brandons "gewoon vrienden"; productwoord Analyse.
CCX_DE = dict(
  fs=39, friend='Jonas', av=avatar('#C9D8E8', '#3B2A1E', '#4F6B54', '#E2B48F', size=92, long_hair=False), day='Heute',
  shot=dict(top='Ollies Analyse', sub='Du & Jonas', title='Bist du das Problem?', tm='22:24'),
  cards=[
   [('day',), ('out', 'meine mama hat gerade schon wieder gefragt, wann wir endlich heiraten', '22:14'), ('in', 'haha', '22:15'), ('in', 'was hast du gesagt', '22:15'),
    ('out', 'dass wir nur freunde sind', '22:16'), ('in', 'und hat sie dir das geglaubt', '22:16'), ('out', 'nein', '22:16'),
    ('out', 'ich muss dir was zeigen. ich hab unseren chat bei ollie hochgeladen', '22:21')],
   [('in', 'bei was', '22:21'),
    ('out', 'eine KI, kam bei mir auf Instagram. du exportierst euren ganzen WhatsApp-Chat, sie liest jede nachricht, sieben monate situationship, und schreibt eine analyse über euch zwei', '22:22'),
    ('in', 'wir sind kein „euch zwei“', '22:23'), ('out', 'weiß ich', '22:23'), ('out', 'hab’s nur gemacht, um zu beweisen, dass alles an dir liegt 🙄', '22:24')],
   [('shot',), ('in', 'ok ich les es', '22:39')],
   [('q', '[Ollies ehrliche Antwort war nicht die, mit der ich gerechnet hab.]', '22:58'), ('in', 'ja', '23:06'), ('out', 'ja was', '23:06')],
   [('in', 'einfach ja', '23:07'), ('out', 'Jonas', '23:07'), ('in', 'freitag film bei mir?', '23:11')],
   [('out', 'ist das ein date', '23:11'), ('in', 'nein', '23:12'), ('out', 'okay', '23:12')],
  ],
  strip=('Vorschau gratis', '⭐ 4,7 Sterne', 'whatolliethinks.com'))
HL = lambda t: E(t).replace('[', '<mark>').replace(']', '</mark>')
PLAIN = lambda t: t.replace('[', '').replace(']', '')
CC = OLCSS + """body{background:#efe7dd}
.h{height:124px;background:#f6f6f6;border-bottom:1px solid #d9d9d9;display:flex;align-items:center;padding:0 34px;gap:22px;position:relative;z-index:3}
.bk{width:26px;height:26px;border-left:5px solid #1b8bf5;border-bottom:5px solid #1b8bf5;transform:rotate(45deg);margin:0 4px 0 10px}
.av{width:92px;height:92px;border-radius:50%;overflow:hidden;flex:none}
.h b{font-size:42px;color:#111;display:block;font-weight:600}.h small{font-size:28px;color:#667}
.ics{margin-left:auto;display:flex;gap:44px;align-items:center;margin-right:10px}
.c{position:absolute;left:0;right:0;top:0;padding:0 36px;display:flex;flex-direction:column;gap:12px}
.h ~ .c{top:124px;padding-top:24px}
.day{align-self:center;background:#fff;color:#54656f;font-size:30px;padding:9px 24px;border-radius:14px;margin-bottom:6px;box-shadow:0 1px 2px rgba(0,0,0,.1)}
.m{max-width:850px;padding:18px 28px 15px;border-radius:24px;font-size:45px;line-height:1.24;color:#111;box-shadow:0 1px 2px rgba(0,0,0,.16)}
.m i{font-style:normal;font-size:28px;color:#667781;float:right;margin:22px 0 0 22px;display:flex;gap:6px;align-items:center}
.out{background:#d9fdd3;align-self:flex-end}.in{background:#fff;align-self:flex-start}
.q{background:#111;color:#fff;align-self:flex-end;max-width:900px;font-weight:500}.q i{color:#a9a9a9}
.q mark{background:#ffd84d;color:#111;padding:1px 4px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.sh{align-self:flex-end;background:#d9fdd3;border-radius:22px;padding:8px;box-shadow:0 1px 2px rgba(0,0,0,.16);position:relative}
.pg{width:780px;background:#fbf8f2;border-radius:15px;padding:36px 40px 44px;color:#1d1a17}
.pg .tp{display:flex;align-items:center;gap:16px;font-size:31px;font-weight:700;color:#1d1a17}
.pg .sb{font-family:Gara,serif;font-style:italic;font-size:33px;color:#8c8377;margin:20px 0 6px}
.pg h3{font-family:Gara,serif;font-weight:500;font-size:68px;line-height:1.04}
.pg .ol{border-color:#b9ae9e}.pg .r{width:80px;height:3px;background:#1d1a17;margin:20px 0 24px}
.pg .bl{filter:blur(5px);opacity:.85}.pg .ln{height:22px;border-radius:11px;background:#cfc6b8;margin-top:18px}.pg .ln:first-child{margin-top:0}
.sh > i{position:absolute;right:22px;bottom:18px;font-style:normal;font-size:25px;color:#8c8377;display:flex;gap:6px;align-items:center}
.strip{position:absolute;left:0;right:0;bottom:0;height:112px;background:#111;color:#fff;display:flex;align-items:center;justify-content:center;gap:22px;font-size:35px;font-weight:600;z-index:4}
.strip b{font-weight:800;background:#fff;color:#111;padding:8px 22px;border-radius:40px}.strip span{opacity:.92}
.fade{position:absolute;left:0;right:0;bottom:112px;height:56px;background:linear-gradient(180deg,rgba(239,231,221,0),#efe7dd);z-index:3}"""
ICS = ('<div class="ics"><svg width="52" height="36" viewBox="0 0 52 36"><rect x="2" y="4" width="32" height="28" rx="7" fill="none" stroke="#1b8bf5" stroke-width="4"/><path d="M36 14l13-8v24l-13-8z" fill="none" stroke="#1b8bf5" stroke-width="4" stroke-linejoin="round"/></svg>'
       '<svg width="38" height="38" viewBox="0 0 24 24"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z" fill="none" stroke="#1b8bf5" stroke-width="1.8"/></svg></div>')

def cc_row(r, x):
    k = r[0]
    if k == 'day': return f'<div class="day">{E(x["day"])}</div>'
    if k in ('in', 'out'): return f'<div class="m {k}">{nbsp_emoji(E(r[1]))}<i>{r[2]}{" " + TICK if k == "out" else ""}</i></div>'
    if k == 'q': return f'<div class="m q">{HL(r[1])}<i>{r[2]} {TICK}</i></div>'
    if k == 'cut': return f'<div class="m out qc">{E(r[1])}</div>'
    if k == 'shot':
        s = x['shot']; w = [96, 91, 97, 84, 93, 62]
        return (f'<div class="sh"><div class="pg"><div class="tp">{OL(54)}{E(s["top"])}</div><div class="sb">{E(s["sub"])}</div>'
                f'<h3>{E(s["title"])}</h3><div class="r"></div><div class="bl">' + ''.join(f'<div class="ln" style="width:{v}%"></div>' for v in w) +
                f'</div></div><i>{s["tm"]} {TICK}</i></div>')

def cc_txt(r, x):
    k = r[0]
    if k == 'day': return x['day']
    if k in ('in', 'out'): return f'{"zij" if k == "out" else x["friend"]}: {r[1]} {r[2]}'
    if k == 'q': return f'zij, zwarte bubbel met gele markering: {PLAIN(r[1])} {r[2]}'
    if k == 'cut': return f'zij: {r[1]} [bericht loopt door onder de rand van de kaart, afgebroken]'
    if k == 'shot':
        s = x['shot']; return f'zij: [screenshot van Ollies rapport] {s["top"]} / {s["sub"]} / {s["title"]} / [tekst eronder vervaagd, onleesbaar] {s["tm"]}'

def chatcarousel(cc, x):
    nm = f'SIT_problem_chatcarousel_{cc}'; t = []; n = len(x['cards'])
    for i, rows in enumerate(x['cards'], 1):
        body = ''; lines = []
        if i == 1:
            body += f'<div class="h"><span class="bk"></span><div class="av">{x["av"]}</div><div><b>{E(x["friend"])}</b><small>online</small></div>{ICS}</div>'
            lines += [x['friend'], 'online']; inner = ''
        else:
            # r7: doorlopende chat; eerdere berichten staan boven de nieuwe (onderaan verankerd), zodat elke kaart vol is
            prevs = [r for cd in x['cards'][:i - 1] for r in cd]
            inner = ''.join(cc_row(r, x).replace('class="', 'class="prev ', 1) for r in prevs)
            PREVTXT[f'{nm}_{i}'] = [cc_txt(r, x) for r in prevs]
            lines.append('@@PREV@@')
        inner += ''.join(cc_row(r, x) for r in rows); lines += [cc_txt(r, x) for r in rows]
        body += f'<div class="c">{inner}</div>'
        if i == n:
            a, b2, c2 = x['strip']
            body += f'<div class="fade"></div><div class="strip"><b>{E(a)}</b><span>{E(b2)}</span><span>·</span><span>{E(c2)}</span></div>'
            lines.append(f'onderstrook: {a} · {b2} · {c2}')
        css = CC if 'fs' not in x else CC.replace('font-size:45px;line-height:1.24', f"font-size:{x['fs']}px;line-height:1.22")
        JOBS.append((f'{nm}_{i}', doc(css, body), 1080, 'cc' + ('last' if i == n else '')))
        t.append((f'kaart {i}', lines))
    TEXT[nm] = t

# ------------------------------------------------------------------ D vergelijkkaart (UK, 21-12 ronde 3; zelfde bouw als de NL-winnaar
# 2026-12-02_NL_compare_bestevriend (ROAS 1,54 op EUR 139) via top10/out/c8.html, zoals sit_opvolgers_nlde compare; Ollie-mascotte in het watermerk)
C8 = open(f'{GEN}/top10/out/c8.html').read()
CMP = dict(
  hd='Ollie read seven months with your situationship. One chapter was about you.',
  lt='WHAT YOU EXPECTED', rt='WHAT OLLIE FOUND',
  qs=['proof it was all him', 'every message as evidence', 'case closed'],
  chap='A chapter called', q='“Are you the problem?”', ans='Ollie’s honest answer wasn’t the one you expected.',
  foot='Preview free · ⭐ 4.7 stars')
LOCK = ('<svg width="40" height="48" viewBox="0 0 20 24"><rect x="2" y="10" width="16" height="13" rx="3" fill="#ffd84d"/>'
        '<path d="M5.5 10V7a4.5 4.5 0 0 1 9 0v3" fill="none" stroke="#ffd84d" stroke-width="2.4"/><circle cx="10" cy="16" r="1.8" fill="#111"/></svg>')
CMPCSS = OLCSS + """.col{flex:1 1 0;min-width:0}.l .q{font-size:52px}
.r{padding:32px 30px 36px}.r .cp{margin-top:auto;font-size:36px;color:#d8d8d8}
.r .cq{margin-top:10px;font-size:60px;white-space:nowrap;font-weight:800;color:#ffd84d;line-height:1.04;letter-spacing:-.015em}
.r .sp{margin:48px 0 40px;border-bottom:2px solid #2c2c2c}
.r .an{font-size:43px;font-weight:700;line-height:1.3}
.r .an mark{background:#ffd84d;color:#111;padding:2px 8px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.r .lk{margin-top:44px;margin-bottom:auto;display:flex;align-items:center;gap:22px;background:#1f1f1f;border:2px solid #2c2c2c;border-radius:20px;padding:24px 24px}
.r .lk .bl{flex:1;filter:blur(6px)}.r .lk .bl div{height:20px;border-radius:10px;background:#8d8d8d;margin:12px 0}"""

def comparecard(x):
    nm = 'SIT_problem_compare_UK'
    head = C8.split('<div class="hd">')[0]
    q = ''.join(f'<div class="q">{E(v)}</div>' for v in x['qs'])
    h = head + f'''<div class="hd">{E(x["hd"])}</div>
<div class="cols"><div class="col l"><div class="ct">{E(x["lt"])}</div>{q}</div>
<div class="col r"><div class="ct">{E(x["rt"])}</div><div class="cp">{E(x["chap"])}</div><div class="cq">{E(x["q"]).replace(" the ", "<br>the ")}</div><div class="sp"></div>
<div class="an"><mark>{E(x["ans"])}</mark></div><div class="lk">{LOCK}<div class="bl"><div style="width:94%"></div><div style="width:78%"></div></div></div></div></div>
<div class="ft"><div class="wm"><span class="ol" style="width:44px;height:44px"><i></i><i></i></span><span>What <b>Ollie</b> Thinks</span></div><span>{E(x["foot"])}</span></div>'''
    # 21-12 r5: kop 72px = 3 regels (74-78px gaven 4 regels)
    h = h.replace('.hd{padding:60px 56px 36px;font-size:80px', '.hd{padding:58px 56px 34px;font-size:72px').replace('</style>', CMPCSS + '</style>', 1)
    JOBS.append((nm, h, 1350, 'cmp'))
    TEXT[nm] = [('beeld', [x['hd'], x['lt'] + ' [linkerkolom, wit]'] + x['qs'] + [x['rt'] + ' [rechterkolom, zwart]', x['chap'], x['q'] + ' [groot, geel]',
                           x['ans'] + ' [gele markering]', '[slotje + vervaagde regels: het antwoord, onleesbaar]', 'What Ollie Thinks [met Ollie]', x['foot']])]

# ------------------------------------------------------------------ winnaar 1-op-1 in het Duits (zelfde generator als het UK-origineel)
src = open(f'{GEN}/uitleg/gen_apology_warning_lock.py').read().split('V = {}')[0]
aw = {}; exec(src.replace("OUT = '/home/claude/batch1109/v2'", f"OUT = '{OUT}/_unused'"), aw)

for cc, x in L.items():
    groupchat(cc, x); blackstory(cc, x)
    if 'mc' in x: memecover(cc, x)
    if cc == 'UK': chatcarousel(cc, CCX); comparecard(CMP)
    if cc == 'DE': chatcarousel(cc, CCX_DE)
    if 'ap' in x:
        h, ps, bold, sign = x['ap']
        JOBS.append((f'SIT_problem_apology_{cc}', aw['apology'](h, ps, bold, sign, 1350), 1350, 'ap'))
        TEXT[f'SIT_problem_apology_{cc}'] = [('beeld', ['😔', h] + ps + [bold, sign, 'What Ollie Thinks'])]

CHECK_CC = """(()=>{const c=document.querySelector('.c');
 const ps=[...c.querySelectorAll('.prev')];
 const k=[...c.children].filter(e=>!e.classList.contains('prev'));const last=k[k.length-1];
 const strip=document.querySelector('.strip');const lim=strip?strip.getBoundingClientRect().top:1080;
 if(ps.length){const d=(strip?lim-50:1080-56)-last.getBoundingClientRect().bottom;c.style.top=(c.getBoundingClientRect().top+d)+'px';}
 else if(strip){const d=(lim-40)-last.getBoundingClientRect().bottom;if(d<0)c.style.top=(parseFloat(c.style.top||0)+d)+'px';}
 const vis=ps.map(e=>{const r=e.getBoundingClientRect();return r.bottom<=0?0:(r.top<0?1:2)});
 return [Math.round(lim-last.getBoundingClientRect().bottom), Math.round(k[0].getBoundingClientRect().top), Math.round(lim), vis]})()"""

async def main():
    async with async_playwright() as pw:
        br = await pw.chromium.launch()
        ONLY = [x for x in os.environ.get('ONLY', '').split(',') if x]
        for nm, hh, h, kind in JOBS:
            if ONLY and not any(nm.startswith(o) for o in ONLY): continue
            p = await br.new_page(viewport=dict(width=1080, height=h), device_scale_factor=1)
            f = f'{OUT}/{nm}.html'; open(f, 'w').write(hh)
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
            if kind in ('cc', 'cclast'): r = await p.evaluate(CHECK_CC)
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
            elif kind in ('cc', 'cclast'):
                if nm in PREVTXT:
                    vis = [(t2 if v == 2 else t2 + ' [bovenrand, deels afgesneden]') for t2, v in zip(PREVTXT[nm], r[3]) if v]
                    base, kn = nm.rsplit('_', 1); lines = TEXT[base][int(kn) - 1][1]
                    j = lines.index('@@PREV@@'); lines[j:j + 1] = ['[eerdere berichten, doorlopende chat:]'] + vis + ['[nieuw op deze kaart:]']
                if kind == 'cclast':
                    print(nm, 'ruimte boven strook', r[0], 'zichtbaar eerder', sum(1 for v in r[3] if v)); assert r[0] >= 30, r
                else:
                    print(nm, 'ruimte onder laatste bericht', r[0], 'zichtbaar eerder', sum(1 for v in r[3] if v)); assert ((30 <= r[0] <= 120) if r[3] else r[0] >= 30), (nm, r)
            elif kind == 'cmp':
                bad = await p.evaluate("[...document.querySelectorAll('.col')].map(c=>c.scrollHeight-c.clientHeight)")
                ft = await p.evaluate("document.querySelector('.ft').getBoundingClientRect().top - document.querySelector('.cols').getBoundingClientRect().bottom")
                gap = await p.evaluate("document.querySelector('.lk').getBoundingClientRect().top - document.querySelector('.an').getBoundingClientRect().bottom")
                cw = await p.evaluate("(()=>{const r=document.querySelector('.col.r');const q=document.querySelector('.cq');const g=document.createRange();g.selectNodeContents(q);return Math.round(r.getBoundingClientRect().right-30-g.getBoundingClientRect().right)})()")
                print(nm, 'overloop kolommen', bad, '| ruimte boven voetregel', round(ft), '| ruimte boven slot', round(gap), '| ruimte naast hoofdstuktitel', cw); assert bad == [0, 0] and ft >= 10 and gap >= 24 and cw >= 0
            elif kind == 'ap':
                r = await p.evaluate("(()=>{const a=document.querySelector('.w').getBoundingClientRect();return [a.top,1350-a.bottom]})()")
                print(nm, 'marge boven/onder', [round(v) for v in r]); assert min(r) >= 60
            png = await p.screenshot(); await p.close()
            Image.open(io.BytesIO(png)).convert('RGB').save(f'{DEST}/{nm}.jpg', quality=95, subsampling=0)
        await br.close()
    json.dump(TEXT, open(os.path.join(HERE, 'tekst.json'), 'w'), ensure_ascii=False, indent=1)
    print('klaar', len(JOBS))

asyncio.run(main())

# ------------------------------------------------------------------ register (eenmalig, met --register; draait na het renderen)
if '--register' in sys.argv:
    sys.path.insert(0, os.path.join(REPO, 'register'))
    from register_ad import register_ad
    TEXT = json.load(open(os.path.join(HERE, 'tekst.json')))
    PAR = 'SIT_apology_problem_UK_2026-12-05'
    W = 'winnaar SIT_apology_problem_UK_2026-12-05: UK, EUR 210, 20 orders, ROAS 1,76; freq 30d 2,07 (set 2,78) = versleten'
    COPY = {'UK': ('Still asking "what are we"? Ollie reads your whole chat and answers it in minutes. Free preview, only pay if you love it. ❤️', 'Finally Get Clarity',
                   "⭐ 4.7 stars. The honest answer you've been looking for", 'https://whatolliethinks.com/', 'UK 21-12 SIT probleem opvolgers (3)', '120252962992980354', 'OLLIE UK TESTING'),
            'DE': ('Was sind wir? Ollie liest euren Chat und sagt es dir in Minuten. Vorschau gratis, du zahlst nur, wenn sie dir gefällt. ❤️', 'Endlich Klarheit',
                   '⭐ 4,7 Sterne. Die ehrliche Antwort, nach der du gesucht hast', 'https://whatolliethinks.com/de-de/', 'DE 21-12 SIT probleem UK-winner (3)', '120252962993230354', 'OLLIE DE TESTING')}
    IDS = {'SIT_problem_groupchat_UK': '120252962995920354', 'SIT_problem_memecover_UK': '120252962998530354', 'SIT_problem_blackstory_UK': '120252962998770354',
           'SIT_problem_apology_DE': '120252963005860354', 'SIT_problem_groupchat_DE': '120252963006020354', 'SIT_problem_blackstory_DE': '120252963006150354'}
    # alleen Ollie-bevindingen: 'zeven maanden berichten' is de lengte van haar chat (context uit de winnaar), geen bevinding van Ollie
    FIND = {'UK': ['hoofdstuk "Are you the problem?" (antwoord niet getoond)'],
            'DE': ['hoofdstuk „Bist du das Problem?“ (antwoord niet getoond)']}
    HOOK = {'SIT_problem_groupchat_UK': 'ok so I let Ollie, an AI, read seven months of messages with my situationship.',
            'SIT_problem_groupchat_DE': 'ok also ich hab Ollie, eine KI, sieben Monate Nachrichten mit meiner Situationship lesen lassen.',
            'SIT_problem_memecover_UK': L['UK']['mc']['head'],
            'SIT_problem_blackstory_UK': ''.join(L['UK']['bs']['cover']), 'SIT_problem_blackstory_DE': ''.join(L['DE']['bs']['cover']),
            'SIT_problem_apology_DE': L['DE']['ap'][0]}
    META = {
     'groupchat': dict(format='WhatsApp-groepschat (donker)', theme='donker', photo='nee', media='beeld', ai='nee', fp='ja', ol='nee',   # slotregel = haar laatste bericht met 'the preview’s free' / 'die vorschau ist gratis'
        fd='donkere WhatsApp-groepschat op getekende landschap-wallpaper; haar groene bericht (Ollie las haar 1-op-1-chat met hem) met reactiebalk, 3 vriendinnen met gekleurde namen, haar antwoord houdt Ollies antwoord achter; geen productkaart, geen captionstroken',
        prov='Brandon-familie A (groepsapp-reactie): NL #1 2089801101738863 (EU-bereik 145.232), NL #2 1185611427154192 (130.473), DE #5 1171096435373725 (18.302); familie A samen 306.762 EU-bereik in NL+DE top 40, #1 op bewijs; ook 3x in de globale top 16. Alleen bereik-bewijs (geen spend/ROAS in de Ad Library).'),
     'memecover': dict(format='meme-cover met donkere chatscreenshots', theme='foto', photo='ja', media='carrousel', ai='ja', fp='ja', ol='ja',
        fd='6 kaarten: AI-foto (cover_de.jpg, vrouw op de bank, nooit in UK gebruikt) met ironische Anton-caps-kop en ⬅️; 4 witte kaarten met knipoogzin ("Exhibit A-D") en donkere WhatsApp-uitsnede; slotkaart Ollie-rapportkaart met het hoofdstuk en de achtergehouden uitkomst, gratis preview, 4,7',
        prov='Brandon-familie C (meme-cover + donkere chats): NL #4 1529916242297846 (EU-bereik 25.249, 35 dagen), DE #3 1799863874569741 (29.954, 35 dagen); familie C 62.915 bereik NL+DE top 40, in elke taal. Let op: emotiefoto\'s verloren in ons account (EUR 195, 0,28); meme-cover is bewuste uitzondering met alleen bereik-bewijs. Coverfoto AI (Higgsfield job 17dcc44f); AI-label aan.'),
     'blackstory': dict(format='zwarte verhaalcarrousel met foto-cover', theme='donker', photo='ja', media='carrousel', ai='ja', fp='ja', ol='ja',
        fd='5 kaarten: AI-foto (cover_bus.jpg, blonde vrouw in de bus bij schemer) met caps-kop en blauw accent op het hoofdstuk; 3 zwarte kaarten met grote witte kop = de zinnen van de winnaar (kaart 2 met twee witte chatbubbels van hem); slotkaart Sorry (not sorry), Ollie, gratis preview, 4,7, domein',
        prov='Brandon-familie E (zwarte verhaalcarrousel, altijd met foto-cover): DE #6 1686355423156079 (EU-bereik 16.445, waarvan 13.628 in DE), DE #22 (710), DE #29 (525); NL #35 (144). Familie E rang 8 van 17; sterk alleen in DE. Coverfoto AI (Higgsfield gpt_image_2_6 job 12b18319-4a9a-4e70-911d-4c4b1bb825b4, 1 credit); AI-label aan. Verschil met SIT_blackletter_DE (nooit gedraaid): foto-cover, geen kopbalk.'),
     'apology': dict(format='excuusbrief', theme='kleur', photo='nee', media='beeld', ai='nee', fp='ja', ol='ja',
        fd='korte excuusbrief (zelfde generator en look als de UK-winner) met achtergehouden hoofdstukvraag',
        prov='de UK-winnaar zelf, 1-op-1 vertaald (zelfde generator uitleg/gen_apology_warning_lock.py). Look "excuusbrief" verloor in DE alleen met de oude lange brief/andere inhoud (ex/allen); vraag-1-uitzondering zoals in UK.'),
    }
    WC = {('groupchat', 'UK'): ('vorm', 'nieuwe look (Brandon A, nooit in UK); kernzinnen van de winnaar in haar groepsbericht; antwoord achtergehouden; tekst boven/kop/beschrijving = winnaar'),
          ('memecover', 'UK'): ('vorm', 'nieuwe look (Brandon C, nooit in UK); ironische meme-toon; slotkaart = hoofdstuk + "Ollie’s honest answer wasn’t the one you expected."; tekst boven/kop = winnaar'),
          ('blackstory', 'UK'): ('vorm', 'nieuwe look (Brandon E met foto-cover, nooit in UK); de zinnen van de winnaar letterlijk als koppen; tekst boven/kop = winnaar'),
          ('apology', 'DE'): ('land', 'land: Duits, 1-op-1; "Sieben Monate" (was "Acht Monate" in het oude DE-concept) en "Die Vorschau ist gratis." zoals UK "The preview is free."; tekst boven/kop = bestaand DE-situationship-patroon'),
          ('groupchat', 'DE'): ('vorm+land', 'Duitse versie van de UK-groepschat (Brandon A, nooit in DE): vorm en land tegelijk = opvolger, geen zuivere test'),
          ('blackstory', 'DE'): ('vorm+land', 'Duitse versie van de UK-zwarte verhaalcarrousel (Brandon E, nooit in DE met deze inhoud): vorm en land tegelijk = opvolger, geen zuivere test')}
    for nm, cards in TEXT.items():
        kind, cc = nm.split('_')[2], nm.split('_')[3]; m = META[kind]; tv, wc = WC[(kind, cc)]
        multi = len(cards) > 1
        alltext = '\n'.join((f'[{lab}]\n' if multi else '') + '\n'.join(lines) for lab, lines in cards)
        pt, hl, ds, link, setn, setid, camp = COPY[cc]
        register_ad(ad_name=f'{nm}_2026-12-21', image_path=f'{DIRN}/{nm}_1.jpg' if multi else f'{DIRN}/{nm}.jpg', generator_file='generators/probleem_ukde/gen.py',
                    language='EN' if cc == 'UK' else 'DE', country=cc, person='situationship', format=m['format'], hook=HOOK[nm], all_text_on_image=alltext,
                    findings=FIND[cc], parent=PAR, what_changed=wc, test_variable=tv, format_detail=m['fd'], theme=m['theme'], media_type=m['media'],
                    answer_withheld='ja', has_ollie_mascot=m['ol'], has_person_photo=m['photo'], has_closing_line_free_preview=m['fp'], has_star_rating='nee' if kind == 'groupchat' else 'ja', update=True,
                    status_today='concept', ad_id=IDS[nm], creative_id='inline (concept)', adset_name=setn, adset_id=setid, campaign=camp,
                    primary_text=pt, headline=hl, description=ds, link=link, button='LEARN_MORE', url_tags_version='nieuw (met ad_id)',
                    meta_copy_source='tekst boven/kop/beschrijving van de winnaar' if cc == 'UK' else 'bestaand DE-situationship-patroon (concept SIT_apology_problem_DE)',
                    text_source='generator (elke regel uit de generatorbron; ook op het beeld nagekeken)', image_commit_live='bcc309a (geüpload 20-12)',
                    notes=f'{W}. Afkomst look: {m["prov"]} AI-label: {"aan" if m["ai"] == "ja" else "uit"}.' + (f' Carrousel van {len(cards)} kaarten, image_path = kaart 1.' if multi else ''))
        print('geregistreerd', nm)

# ------------------------------------------------------------------ register ronde 2 (eenmalig, met --register-r2; na het renderen)
if '--register-r2' in sys.argv:
    sys.path.insert(0, os.path.join(REPO, 'register'))
    from register_ad import register_ad, load, save
    TEXT = json.load(open(os.path.join(HERE, 'tekst.json')))
    W2 = 'winnaar SIT_apology_problem_UK_2026-12-05: UK, EUR 210, 20 orders, ROAS 1,76; slijt (freq 2,07, 7d ROAS 1,77 niet dalend) — winnaar blijft lopen'
    PT_DE = 'Fragst du dich immer noch, was ihr seid? Ollie liest euren ganzen Chat und beantwortet es in Minuten. Vorschau gratis, du zahlst nur, wenn sie dir gefällt. ❤️'
    def alltext(cards): return '\n'.join((f'[{lab}]\n' if len(cards) > 1 else '') + '\n'.join(lines) for lab, lines in cards)
    rows = load(os.path.join(REPO, 'register', 'ads_register.json'))
    by = {r['ad_name']: r for r in rows}
    old = 'freq 30d 2,07 (set 2,78) = versleten'
    # winnaar zelf
    w = by['SIT_apology_problem_UK_2026-12-05']
    w['notes'] = ((w.get('notes') or '') + ' ' if w.get('notes') else '') + 'Status 21-12: slijt (freq 2,07, 7d ROAS 1,77 niet dalend) — winnaar blijft lopen.'
    for nm in ['SIT_problem_groupchat_UK', 'SIT_problem_memecover_UK', 'SIT_problem_blackstory_UK', 'SIT_problem_groupchat_DE', 'SIT_problem_blackstory_DE', 'SIT_problem_apology_DE']:
        r = by[nm + '_2026-12-21']
        r['notes'] = r['notes'].replace('winnaar SIT_apology_problem_UK_2026-12-05: UK, EUR 210, 20 orders, ROAS 1,76; ' + old, W2)
        if nm in TEXT and nm != 'SIT_problem_blackstory_UK':
            r['all_text_on_image'] = alltext(TEXT[nm]); r['words_on_image'] = len(r['all_text_on_image'].split())
        if nm.endswith('_DE'):
            r['primary_text'] = PT_DE; r['meta_copy_source'] = 'tekst boven van de UK-winnaar 1-op-1 vertaald (21-12 r2); kop/beschrijving ongewijzigd'
    by['SIT_problem_groupchat_UK_2026-12-21']['hook'] = 'girls. I got a chapter called “Are you the problem?” 💀'
    by['SIT_problem_groupchat_DE_2026-12-21']['hook'] = 'Mädels, ich muss euch was beichten 🙈'  # r3
    by['SIT_problem_blackstory_DE_2026-12-21']['hook'] = ''.join(L['DE']['bs']['cover'])
    for nm in ['SIT_problem_groupchat_UK', 'SIT_problem_groupchat_DE']:
        by[nm + '_2026-12-21']['format_detail'] = by[nm + '_2026-12-21']['format_detail'].replace('getekende landschap-wallpaper', 'zachte landschapsfoto-wallpaper (procedureel, geen AI)') + '; r2: opent met de hoofdstuktitel, vriendin reageert op de titel, slot "try your own"/"probier’s mit deinem eigenen"'
    ap = by['SIT_problem_apology_DE_2026-12-21']; ap['theme'] = 'licht (lila)'; ap['has_star_rating'] = 'nee'
    bu = by['SIT_problem_blackstory_UK_2026-12-21']
    bu['status_today'] = 'pauze (concept; 21-12 r2 vervangen door SIT_problem_chatcarousel_UK, cover leek op de memecover)'
    for nm in ['SIT_problem_groupchat_UK', 'SIT_problem_groupchat_DE', 'SIT_problem_blackstory_DE']:
        by[nm + '_2026-12-21']['image_commit_live'] = 'c824d02 (geüpload 21-12 r2)'
    save(rows, os.path.join(REPO, 'register', 'ads_register.json'))
    # nieuwe ad
    nm = 'SIT_problem_chatcarousel_UK'
    register_ad(ad_name=f'{nm}_2026-12-21', image_path=f'{DIRN}/{nm}_1.jpg', generator_file='generators/probleem_ukde/gen.py',
                language='EN', country='UK', person='situationship', format='lichte 1-op-1 chatcarrousel',
                hook='jess I need to confess something 🙈 / you know how I was SO sure the whole situationship with ryan was his fault',
                all_text_on_image=alltext(TEXT[nm]), findings=['hoofdstuk "Are you the problem?" (antwoord niet getoond)'],
                parent='SIT_apology_problem_UK_2026-12-05', test_variable='vorm',
                what_changed='nieuwe look (Brandon B, nooit in UK; UK-chatads zijn donker, deze is licht); zij vertelt vriendin Jess dat ze de chat aan Ollie gaf om te bewijzen dat het zijn schuld was; screenshot van het hoofdstuk "Are you the problem?" met vervaagde tekst; zin van de winnaar "Ollie’s honest answer wasn’t the one I expected." in zwarte bubbel met gele markering; antwoord achtergehouden; tekst boven/kop = winnaar',
                format_detail='6 kaarten 1080x1080, één doorlopende lichte WhatsApp-chat (zij groen, Jess wit, beige behang), kaart 1 header "Jess / online"; kaart 3 screenshot van Ollies rapport (geen klikbare linkpreview) met hoofdstuk "Are you the problem?" en vervaagde grijze regels; zwarte bubbel met gele markering; laatste kaart breekt af midden in haar bericht boven onderstrook "Preview free · ⭐ 4.7 stars · whatolliethinks.com"',
                theme='licht', media_type='carrousel', answer_withheld='ja', has_ollie_mascot='ja', has_person_photo='nee',
                has_closing_line_free_preview='ja', has_star_rating='ja', update=True,
                status_today='concept', ad_id='120252963140480354', creative_id='inline (concept)', adset_name='UK 21-12 SIT probleem opvolgers (3)',
                adset_id='120252962992980354', campaign='OLLIE UK TESTING',
                primary_text='Still asking "what are we"? Ollie reads your whole chat and answers it in minutes. Free preview, only pay if you love it. ❤️',
                headline='Finally Get Clarity', description="⭐ 4.7 stars. The honest answer you've been looking for", link='https://whatolliethinks.com/',
                button='LEARN_MORE', url_tags_version='nieuw (met ad_id)', meta_copy_source='tekst boven/kop/beschrijving van de winnaar',
                text_source='generator (elke regel uit de generatorbron; ook op het beeld nagekeken)', image_commit_live='c824d02 (geüpload 21-12 r2)',
                notes=f'{W2}. Afkomst look: Brandon-familie B (lichte 1-op-1-chatcarrousel): NL #3 3026812350999530 (EU-bereik 40.501), NL #5 2673086309831513 (28.846); familie B samen 84.058 EU-bereik NL+DE top 40, global #1/#2. Afwijking: screenshot van het rapport in plaats van klikbare linkpreview (we weten niet dat Ollie deellinks maakt). Geen AI-beeld (getekend profielplaatje); AI-label: uit. "seven months" één keer (kaart 2). Carrousel van 6 kaarten, image_path = kaart 1.')
    print('r2 geregistreerd')

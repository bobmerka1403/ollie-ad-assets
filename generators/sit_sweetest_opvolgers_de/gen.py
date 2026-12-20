# DE 22-12 SIT sweetest opvolgers: opvolgers van de enige DE-winnaar 2026-11-27_SIT_DE_1_sweetest (ad 120252604483630354,
# lifetime €382, 35 orders, ROAS 1,5; laatste 8 dagen 1,03, frequentie 1,92 = slijt).
# Perdriau: zelfde bevinding, de woorden en conclusie van de winnaar letterlijk, tekst boven/kop/beschrijving 1-op-1 van de winnaar;
# alleen de look is nieuw. GEEN donker WhatsApp-sjabloon (look van de slijtende winnaar, foutenlog 17).
# Letterlijk uit de winnaar (beeld DE_1_sweetest.jpg in 2026-11-27-situationship/):
#   hook   "er hat 30 mal gesmasht aber wir sind immer noch nur ne situationship 💀"
#   kaart  "Seine süßesten Nachrichten" / "Seine 10 süßesten Nachrichten kamen alle in den 24 Stunden, nachdem du auf Abstand gegangen bist."
#   concl. "Er ist nicht liebevoll. Er hat Angst, die Option zu verlieren."
# Looks (bron: What Brandon Thinks, Ad Library 20-12, docs_out/analyse/brandon_statics_meting_2026-12-20.md):
#   thennow  familie G/M getekend tweepaneel (8 DE-ads, o.a. 4734512973437060, 2345160732975484 sinds 15-11). Hier NAAST elkaar,
#            vlakke pastel-cartoon (zus in "DE 21-12 SIT probleem" is lo-fi anime, boven/onder, warm interieur).
#            Illustratie: Higgsfield nano_banana_3 job f916c430-b857-4e3c-968f-cd24c805cc34 (0,5 credit) -> src/panels_raw.png
#   printed  "REVEALED"/Prüfbericht: foto van geprinte Analyse met kopbalk. Hier op een grijsblauw dekbed met gele markeerstift en
#            zwarte kopbalk (zus: houten tafel, rode stift, rood label + witte balk). Foto: job fd417ac3-bdef-4ae8-a703-8896c7b4e283 (0,5) -> src/paper_raw.png
#   candid   familie K: kandide foto zonder tekst + verhaal in de tekst boven. Hier daglicht op een vensterbank (zus: nacht in de auto).
#            Foto: job 2d3507f3-28bf-474e-8b9a-b3bda8a8e228 (0,5) -> src/candid_raw.png
#   askollie familie D (DE #1, 1489393476650670, 45.483 EU-bereik): foto-cover "X fragt [AI]" + chat MET de AI. Nooit door ons gedraaid.
#            Chat hier in licht iMessage-stijl (zus-carrousel is lichte WhatsApp met beige behang). Cover: job e38b24bb-7a33-4604-ab84-555189ca72b6 (0,5)
# Datums/weekdagen: geen; alleen "Heute" en kloktijden (past bij dinsdag 22-12).
# Draaien: python3 gen.py  -> ../../2026-12-22-de-sweetest-opvolgers/*.jpg en tekst.json
import os, io, json, base64, asyncio, html
from PIL import Image
from playwright.async_api import async_playwright
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__)); GEN = os.path.dirname(HERE); REPO = os.path.dirname(GEN)
SRC = os.path.join(HERE, 'src'); OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
DEST = os.path.join(REPO, '2026-12-22-de-sweetest-opvolgers'); os.makedirs(DEST, exist_ok=True)
FD = os.path.join(GEN, 'rel_ex_uk', 'fonts')
def b64(p): return base64.b64encode(open(p, 'rb').read()).decode()
def face(fam, w, name, fmt='woff2'): return f"@font-face{{font-family:{fam};font-weight:{w};src:url(data:font/{fmt};base64,{b64(name)})}}"
FONTS = ''.join([face('Inter', w, os.path.join(FD, f'inter-latin-{w}-normal.woff2')) for w in (400, 500, 600, 700, 800)] + [
    face('Gara', 500, os.path.join(FD, 'eb-garamond-latin-500-normal.woff2')),
    face('Caveat', 700, os.path.join(FD, 'caveat-latin-700-normal.woff2')),
    face('Anton', 400, os.path.join(GEN, 'sit_brandonfam_nlde', 'fonts', 'Anton-Regular.ttf'), 'ttf')])
W, H = 1080, 1350
def doc(css, body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}*{{margin:0;padding:0;box-sizing:border-box}}'
            f"html,body{{width:{W}px;height:{H}px;font-family:'Inter','Noto Color Emoji',sans-serif;-webkit-font-smoothing:antialiased}}"
            f'body{{position:relative;overflow:hidden}}{css}</style></head><body>{body}</body></html>')
# Ollie: ronde witte bal, twee donkere verticale ovale ogen, roze wangen, geen mond
OL = lambda d: f'<span class="ol" style="width:{d}px;height:{d}px"><i></i><i></i></span>'
OLCSS = (".ol{display:inline-flex;flex:none;border-radius:50%;background:#fff;border:2px solid #d9d2c6;align-items:center;justify-content:center;gap:16%;position:relative;vertical-align:middle}"
         ".ol i{width:13%;height:30%;border-radius:50%;background:#1d1a17;display:block;margin-top:-6%}"
         ".ol:before,.ol:after{content:'';position:absolute;bottom:26%;width:16%;height:10%;border-radius:50%;background:#f6a9b4}.ol:before{left:14%}.ol:after{right:14%}")
def img(name, size=None, crop=None):
    im = Image.open(os.path.join(SRC, name)).convert('RGB')
    if crop: im = im.crop(crop)
    if size: im = im.resize(size, Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'JPEG', quality=94); return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()

# letterlijk van de winnaar
HOOK = 'er hat 30 mal gesmasht aber wir sind immer noch nur ne situationship 💀'
TITLE = 'Seine süßesten Nachrichten'
FIND = 'Seine 10 süßesten Nachrichten kamen alle in den 24 Stunden, nachdem du auf Abstand gegangen bist.'
CONC = 'Er ist nicht liebevoll. Er hat Angst, die Option zu verlieren.'
CTA = 'Die Vorschau ist gratis · ⭐ 4,7 Sterne'
# rapportonderdeel "The exact text to send [naam] next" (regels/report-selling-points.md, hoofdstuk 6); antwoord achtergehouden
Q4 = 'Willst du sehen, was du ihm als Nächstes schreiben solltest?'
JOBS, TEXT = [], {}

# 1 thennow: getekend tweepaneel naast elkaar
def thennow():
    css = (OLCSS + "body{background:#fbf3e8}"
           ".hk{position:absolute;left:60px;right:60px;top:52px;font-size:52px;font-weight:800;line-height:1.12;color:#1d1a17;letter-spacing:-.5px}"
           ".hk span{background:linear-gradient(transparent 58%,#ffd75e 58%)}"
           f".pn{{position:absolute;left:30px;top:200px;width:1020px;height:747px;border-radius:6px;background:url({img('panels_raw.png', crop=(35, 36, 1117, 828))}) center/1020px 747px no-repeat}}"
           ".lab{position:absolute;top:224px;width:440px;text-align:center;font-size:27px;font-weight:800;color:#fff;padding:10px 14px;border-radius:16px;line-height:1.15}"
           ".l1{left:62px;background:#4f6d8f}.l2{left:578px;background:#d9566b}"
           ".bb{position:absolute;font-size:30px;font-weight:600;padding:14px 22px;border-radius:24px;box-shadow:0 4px 12px rgba(0,0,0,.18);white-space:nowrap}"
           ".b1{left:84px;top:800px;background:#fff;color:#333}.b2{left:604px;top:800px;background:#fff;color:#c2334b}"
           ".card{position:absolute;left:60px;right:60px;top:972px;background:#fff;border-radius:28px;box-shadow:0 10px 28px rgba(80,50,20,.14);padding:28px 36px 30px}"
           ".rh{display:flex;align-items:center;gap:12px;font-size:21px;font-weight:700;letter-spacing:1.6px;color:#7d7266}"
           ".ti{margin-top:12px;font-family:Gara;font-size:42px;line-height:1.05;color:#141210}"
           ".fi{margin-top:8px;font-size:26px;line-height:1.32;color:#2b2723}"
           ".co{margin-top:10px;font-size:26px;font-weight:700;line-height:1.32;color:#141210}.co span{background:#ffe27a;box-decoration-break:clone;-webkit-box-decoration-break:clone;padding:0 4px}"
           ".ft{position:absolute;left:0;right:0;bottom:14px;text-align:center;font-size:22px;font-weight:600;line-height:1.35;color:#5d554c}")
    FT1 = 'Ollie ist eine KI, die euren ganzen Chat liest. Jede Nachricht.'
    # Inhoud naar Brandon DE 2345160732975484 (G, sinds 15-11): hook "Mein „gute Nacht“ ist sein „guten Morgen“."; captions "SIE: „Telefonieren wir später?“",
    # zijn antwoord "Grad viel los. Morgen?"; kaart 8 "so schreibt brandon."; kaart 9 "brandon ist eine KI, die euren ganzen chat liest. jede nachricht".
    # Aangepast voor onze bevinding: "gute Nacht" -> "Schweigen"; rechter caption "SIE: antwortet nicht."; zijn "guten Morgen ❤️" na haar stilte.
    hook = 'Mein Schweigen ist sein „guten Morgen ❤️“.'
    l1, l2 = 'SIE, 21:04: „Telefonieren wir später?“', 'SIE: antwortet nicht.'
    b1, b2 = 'Grad viel los. Morgen?', '07:52  guten Morgen ❤️'
    body = (f'<div class="hk"><span>{E(hook)}</span></div><div class="pn"></div>'
            f'<div class="lab l1">{E(l1)}</div><div class="lab l2">{E(l2)}</div>'
            f'<div class="bb b1">{E(b1)}</div><div class="bb b2">{E(b2)}</div>'
            f'<div class="card"><div class="rh">{OL(38)}so schreibt Ollie.</div><div class="ti">{E(TITLE)}</div>'
            f'<div class="fi">{E(FIND)}</div><div class="co"><span>{E(CONC)}</span></div></div><div class="ft">{E(FT1)}<br>{E(CTA)}</div>')
    nm = 'SIT_sweetest_thennow_DE'; JOBS.append((nm, doc(css, body)))
    TEXT[nm] = dict(hook=hook, cards=[('beeld', [f'{hook} [kop, gele markering]',
        '[AI-illustratie, vlakke pastel-cartoon, twee panelen naast elkaar: links blauw, zij alleen op de bank met telefoon; rechts roze, zij lacht met vriendinnen in een café, telefoon op tafel met zwevende hartjes]',
        f'{l1} [label links]', f'{l2} [label rechts]', f'{b1} [bubbel links, van hem]', f'{b2} [bubbel rechts, van hem]',
        '[witte kaart, Ollie-logo] so schreibt Ollie.', f'{TITLE} [schreef]', FIND, f'{CONC} [gele markering]', FT1, CTA])])

# 2 printed: Prüfbericht. Inhoud naar Brandon DE 1661594395375784 (Q "Prüfbericht", sinds 16-11; weinig weergaven): formulier
# "PRÜFBERICHT / HAUPTUNTERSUCHUNG", vakjes Beziehung/Erstzulassung/Prüfer/Kilometerstand, keuzevakjes, "Festgestellte Mängel",
# "Prüfplakette: nicht zugeteilt. Nachprüfung innerhalb eines Monats.", blauw handschrift met geel, post-it "Eine KI namens Brandon hat
# 10 Jahre WhatsApp von uns gelesen. Wir sind durch die HU gefallen." Aangepast: Brandon -> Ollie, Sandra & Thomas -> du & Leon (Situationship),
# één Mangel = onze bevinding (geen bijbevindingen; "Hinweis: Humor" weggelaten), handschrift = onze conclusie.
def printed():
    css = (OLCSS + f".bg{{position:absolute;inset:0;background:url({img('paper_raw.png', (1080, 1351))}) center/1080px 1351px no-repeat}}"
           ".pg{position:absolute;left:278px;top:272px;width:544px;height:812px;padding:34px 30px 0 32px;mix-blend-mode:multiply;filter:blur(.25px);color:#161514}"
           ".h1{font-size:44px;font-weight:800;letter-spacing:.5px;line-height:1}.h2{margin-top:4px;font-size:15px;font-weight:700;letter-spacing:2.2px}"
           ".gr{margin-top:16px;border:2px solid #222;display:grid;grid-template-columns:1fr 1fr}.gr div{border:1px solid #222;padding:5px 8px 6px}"
           ".gr .w{grid-column:1/3}.gr b{display:block;font-size:10.5px;letter-spacing:1px}.gr span{font-family:'Courier New',monospace;font-size:15px;font-weight:700}"
           ".ck{margin-top:12px;border:2px solid #222;display:grid;grid-template-columns:1fr 1fr}.ck div{border:1px solid #222;padding:6px 8px;font-size:14px;font-weight:600}"
           ".mh{margin-top:14px;font-size:15px;font-weight:700;border-bottom:1.5px solid #222;padding-bottom:3px}"
           ".ml{margin-top:8px;font-size:15px;line-height:1.35;display:flex;gap:8px}.ml b{flex:none}"
           ".pp{margin-top:10px;font-size:14px;line-height:1.35}"
           ".hw{margin-top:12px;font-family:Caveat;font-size:31px;line-height:1.15;color:#1f3fa8}.hw span{background:rgba(255,230,0,.8);box-decoration-break:clone;-webkit-box-decoration-break:clone;padding:0 3px}"
           ".pi{position:absolute;left:742px;top:150px;width:290px;height:270px;background:#ffe45c;transform:rotate(4deg);box-shadow:0 8px 16px rgba(0,0,0,.25);padding:26px 24px;font-family:Caveat;font-size:34px;line-height:1.15;color:#1f3fa8}"
           ".pill{position:absolute;left:50%;transform:translateX(-50%);bottom:52px;background:#fff;color:#111;font-size:28px;font-weight:800;padding:14px 28px;border-radius:40px;box-shadow:0 4px 14px rgba(0,0,0,.3);white-space:nowrap}")
    F = dict(rel='Du & Leon (Situationship)', ez='05/2026', pr='Ollie', km='euer ganzer WhatsApp-Chat, vollständig gelesen')
    CK = ['☐ ohne Mängel', '☐ geringe Mängel', '☒ erhebliche Mängel', '☐ verkehrsunsicher']
    PP = 'Prüfplakette: nicht zugeteilt. Nachprüfung innerhalb eines Monats.'
    PI = 'Eine KI namens Ollie hat unseren ganzen Chat gelesen. Wir sind durch die HU gefallen.'
    body = (f'<div class="bg"></div><div class="pg"><div class="h1">PRÜFBERICHT</div><div class="h2">HAUPTUNTERSUCHUNG</div>'
            f'<div class="gr"><div class="w"><b>BEZIEHUNG</b><span>{E(F["rel"])}</span></div><div><b>ERSTZULASSUNG</b><span>{E(F["ez"])}</span></div>'
            f'<div><b>PRÜFER</b><span>{E(F["pr"])}</span></div><div class="w"><b>KILOMETERSTAND</b><span>{E(F["km"])}</span></div></div>'
            f'<div class="ck">' + ''.join(f'<div>{E(c)}</div>' for c in CK) + '</div>'
            f'<div class="mh">Festgestellte Mängel:</div><div class="ml"><b>1.</b><span>{E(FIND)} <b>(EM)</b></span></div>'
            f'<div class="pp"><b>Prüfplakette:</b> nicht zugeteilt. Nachprüfung innerhalb eines Monats.</div>'
            f'<div class="hw"><span>{E(CONC)}</span> O.</div></div>'
            f'<div class="pi">{E(PI)}</div><div class="pill">{E(CTA)}</div>')
    nm = 'SIT_sweetest_printed_DE'; JOBS.append((nm, doc(css, body)))
    TEXT[nm] = dict(hook=PI, cards=[('beeld', ['[AI-foto van bovenaf: geprint formulier op grijsblauw linnen dekbed, gele markeerstift, telefoon]',
        'PRÜFBERICHT', 'HAUPTUNTERSUCHUNG', f'BEZIEHUNG {F["rel"]}', f'ERSTZULASSUNG {F["ez"]}', f'PRÜFER {F["pr"]}', f'KILOMETERSTAND {F["km"]}'] + CK +
        ['Festgestellte Mängel:', f'1. {FIND} (EM)', PP, f'{CONC} O. [blauw handschrift, geel gemarkeerd]', f'{PI} [gele post-it, blauw handschrift]', f'{CTA} [witte pil]'])])

# 3 candid: foto zonder tekst (alleen bijsnijden naar 1080x1350)
def candid():
    # 20-12 laat: nieuwe foto passend bij de Brandon-bron (Straßenbahn), Higgsfield nano_banana_3 job 91fb7ec8-497d-463c-b658-111ffbc10e00 (0,5 credit)
    im = Image.open(os.path.join(SRC, 'tram_raw.png')).convert('RGB').resize((W, H), Image.LANCZOS)
    im.save(os.path.join(DEST, 'SIT_sweetest_candid_DE.jpg'), quality=95, subsampling=0)
    TEXT['SIT_sweetest_candid_DE'] = dict(hook=None, cards=[('beeld', ['[AI-foto, geen tekst: jonge vrouw in mosterdgele jas bij het raam van een tram, ochtendzon, telefoon op haar knie, kijkt naar buiten]'])])

# 4 askollie: carrousel, foto-cover + chat met Ollie (licht, iMessage-stijl)
CHATCSS = (OLCSS + "body{background:#fff}"
           ".top{position:absolute;left:0;right:0;top:0;height:170px;background:#f7f7f8;border-bottom:1px solid #ddd;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;padding-bottom:16px}"
           ".top .nm{margin-top:8px;font-size:30px;font-weight:600;color:#111}.top .sb{font-size:22px;color:#8a8a8e}"
           ".back{position:absolute;z-index:2;left:30px;top:70px;font-size:54px;color:#0a84ff;font-weight:400}"
           ".msgs{position:absolute;left:0;right:0;top:214px;padding:0 36px;display:flex;flex-direction:column;gap:22px}"
           ".day{align-self:center;font-size:24px;color:#8a8a8e;font-weight:600;margin-bottom:8px}"
           ".m{max-width:82%;font-size:42px;line-height:1.28;padding:20px 30px;border-radius:40px}"
           ".me{align-self:flex-end;background:#0a84ff;color:#fff;border-bottom-right-radius:10px}"
           ".ol2{align-self:flex-start;background:#e9e9eb;color:#111;border-bottom-left-radius:10px}"
           ".ol2 b{font-weight:700}.hl{background:#ffe27a;box-decoration-break:clone;-webkit-box-decoration-break:clone;padding:0 4px;font-weight:700}"
           ".rc{align-self:flex-start;width:90%;background:#fff;border:2px solid #e3ddd3;border-radius:28px;padding:28px 32px 30px;box-shadow:0 6px 18px rgba(0,0,0,.08)}"
           ".rc .rh{display:flex;align-items:center;gap:12px;font-size:23px;font-weight:700;letter-spacing:1.5px;color:#7d7266}"
           ".rc .ti{margin-top:14px;font-family:Gara;font-size:58px;line-height:1.05}.rc .fi{margin-top:14px;font-size:38px;line-height:1.34;color:#2b2723}"
           ".inp{position:absolute;left:30px;right:30px;bottom:34px;height:74px;border:2px solid #d5d5d8;border-radius:40px;font-size:26px;color:#aaa;padding:20px 30px}"
           ".sw{position:absolute;right:40px;bottom:130px;font-size:24px;font-weight:700;color:#0a84ff}")
def chat_top(): return f'<div class="back">‹</div><div class="top">{OL(76)}<div class="nm">Ollie</div><div class="sb">liest euren ganzen Chat</div></div>'
def askollie():
    cards, texts = [], []
    # kaart 1: cover
    css1 = (f".bg{{position:absolute;inset:0;background:url({img('cover_raw.png', (W, H))}) center/cover}}"
            ".gr{position:absolute;left:0;right:0;bottom:0;height:720px;background:linear-gradient(transparent,rgba(12,6,20,.82) 45%,rgba(12,6,20,.92))}"
            ".hd{position:absolute;left:56px;right:56px;bottom:120px;color:#fff;font-family:Anton;font-size:84px;line-height:1.06;text-transform:uppercase;text-align:left;letter-spacing:.5px}"
            ".hd em{font-style:normal;color:#ffd23f}.sm{position:absolute;left:56px;bottom:52px;color:#fff;font-size:24px;font-weight:700;letter-spacing:2px;opacity:.9}")
    hook = 'Sie fragt Ollie, warum ihre Situationship nur lieb ist, wenn sie sich zurückzieht'
    cards.append(doc(css1, '<div class="bg"></div><div class="gr"></div><div class="hd">Sie fragt Ollie, warum ihre <em>Situationship</em> nur lieb ist, wenn sie sich zurückzieht</div><div class="sm">WISCHEN ➜</div>'))
    texts.append(('kaart 1', ['[AI-foto: jonge vrouw met donkere krullen op bed, violet ledlicht, kijkt sceptisch op haar telefoon]', f'{hook.upper()} [Anton, wit, "Situationship" geel]', 'WISCHEN ➜']))
    # kaart 2
    m2 = [('me', 'ok ich hab dir unseren ganzen chat gegeben'), ('me', HOOK), ('me', 'warum ist er nur lieb, wenn ich mich zurückziehe??'),
          ('ol2', 'Ich hab jede einzelne Nachricht gelesen. Willst du die ehrliche Antwort?'), ('me', 'ja. bitte')]
    b2 = ''.join(f'<div class="m {c}">{E(t)}</div>' for c, t in m2)
    cards.append(doc(CHATCSS, chat_top() + f'<div class="msgs"><div class="day">Heute 23:41</div>{b2}</div><div class="inp">iMessage</div>'))
    texts.append(('kaart 2', ['[lichte chat met Ollie (iMessage-stijl), kop: Ollie-logo, "Ollie", "liest euren ganzen Chat"]', 'Heute 23:41'] + [f'{t} [{"zij, blauw" if c == "me" else "Ollie, grijs"}]' for c, t in m2] + ['iMessage [invoerveld]']))
    # kaart 3: Ollies kaart
    cards.append(doc(CHATCSS, chat_top() + f'<div class="msgs"><div class="m ol2">Das hier hab ich in eurem Chat gefunden:</div>'
                     f'<div class="rc"><div class="rh">{OL(40)}OLLIES ANALYSE</div><div class="ti">{E(TITLE)}</div><div class="fi">{E(FIND)}</div></div>'
                     f'<div class="m me">alle 10?? erklär</div></div><div class="inp">iMessage</div>'))
    texts.append(('kaart 3', ['Das hier hab ich in eurem Chat gefunden: [Ollie, grijs]', f'[witte kaart, Ollie-logo] OLLIES ANALYSE', f'{TITLE} [schreef]', FIND, 'alle 10?? erklär [zij, blauw]', 'iMessage [invoerveld]']))
    # kaart 4: conclusie
    cards.append(doc(CHATCSS, chat_top() + f'<div class="msgs"><div class="m ol2"><span class="hl">{E(CONC)}</span></div>'
                     f'<div class="m me">ok… hab grad hochgescrollt 😶</div><div class="m me">das hat noch nie jemand so gesagt</div>'
                     f'<div class="m ol2">{E(Q4)}</div></div><div class="inp">iMessage</div>'))
    texts.append(('kaart 4', [f'{CONC} [Ollie, grijs, gele markering]', 'ok… hab grad hochgescrollt 😶 [zij, blauw]', 'das hat noch nie jemand so gesagt [zij, blauw]', f'{Q4} [Ollie, grijs]', 'iMessage [invoerveld]']))
    # kaart 5: slot
    css5 = (OLCSS + "body{background:#f3eee6}.c{position:absolute;left:80px;right:80px;top:300px;text-align:center}"
            ".c h2{margin-top:44px;font-size:62px;font-weight:800;line-height:1.1;color:#1d1a17}.c p{margin-top:28px;font-size:34px;line-height:1.35;color:#3b352f}"
            ".c .pv{margin-top:44px;display:inline-block;background:#0a84ff;color:#fff;font-size:34px;font-weight:700;padding:20px 40px;border-radius:44px}"
            ".c .st{margin-top:34px;font-size:30px;font-weight:600;color:#3b352f}.c .dm{margin-top:14px;font-size:26px;color:#7d7266}")
    l5 = ['Was steht in eurem Chat?', 'Lade euren WhatsApp-Chat hoch. Ollie liest jede Nachricht und schreibt deine Analyse.', 'Die Vorschau ist gratis', '⭐ 4,7 Sterne', 'whatolliethinks.com']
    cards.append(doc(css5, f'<div class="c">{OL(200)}<h2>{E(l5[0])}</h2><p>{E(l5[1])}</p><div class="pv">{E(l5[2])}</div><div class="st">{E(l5[3])}</div><div class="dm">{E(l5[4])}</div></div>'))
    texts.append(('kaart 5', ['[Ollie-mascotte]', f'{l5[0]} [groot]', l5[1], f'{l5[2]} [blauwe knop]', l5[3], l5[4]]))
    for i, c in enumerate(cards, 1): JOBS.append((f'SIT_sweetest_askollie_DE_{i}', c))
    TEXT['SIT_sweetest_askollie_DE'] = dict(hook=hook, cards=texts)

thennow(); printed(); candid()  # askollie staat op pauze (Ollie heeft geen chatfunctie); beelden niet opnieuw gemaakt

async def main():
    async with async_playwright() as pw:
        br = await pw.chromium.launch()
        for nm, hh in JOBS:
            p = await br.new_page(viewport=dict(width=W, height=H), device_scale_factor=1)
            f = f'{OUT}/{nm}.html'; open(f, 'w').write(hh)
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(400)
            ov = await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth]")
            assert ov == [H, W], (nm, ov)
            png = await p.screenshot(); await p.close()
            Image.open(io.BytesIO(png)).convert('RGB').save(f'{DEST}/{nm}.jpg', quality=95, subsampling=0)
            print('ok', nm)
        await br.close()
    old = json.load(open(os.path.join(HERE, 'tekst.json'))); old.update(TEXT)
    json.dump(old, open(os.path.join(HERE, 'tekst.json'), 'w'), ensure_ascii=False, indent=1)

asyncio.run(main())

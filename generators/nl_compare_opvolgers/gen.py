# NL 22-12 compare bestevriend opvolgers: opvolgers van de enige NL-winnaar 2026-12-02_NL_compare_bestevriend
# (ad 120252679460430354, creative 1439838394886560; Meta 20-12: 7d ROAS 1,42, looptijd 1,64, freq 2,16 = slijt).
# Perdriau: zelfde bevinding, de woorden en conclusie van de winnaar letterlijk; tekst boven/kop/beschrijving 1-op-1 van de
# winnaar (Meta ads_get_creatives). Alleen de look is nieuw, en per look is de INHOUD van één echte Brandon-winnaar overgenomen
# (Ivar 24-11/13-12, coördinator 20-12 23:00): Brandon -> Ollie, en alleen het stuk dat onze bevinding draagt is vervangen.
#
# Letterlijk uit de winnaar (beeld 2026-12-02-nl/NL_3_compare_bestevriend.jpg, generator generators/nl/gen.py):
#   hook   Hij zegt “gewoon vrienden”. Zes jaar chat zegt iets anders.
#   hij    “we zijn gewoon vrienden” / “zo app ik met iedereen” / “je bent als een zusje voor me” / “ik ben blij voor jullie”
#   chat   3 min: zo snel reageert hij meestal. al zes jaar / 41× noemde hij je “my person” /
#          ½: zijn berichten halveerden elke keer dat jij iemand datete / 9 van 10 hints van hem die jij nooit zag
#
# Looks en bron (What Brandon Thinks, Ad Library, gelezen 20-12 ~23:10 in Chrome):
#   chatcarousel  familie B, NL #5 2673086309831513 (sinds 29-11, EU-bereik 28.846), 7 kaarten, Lot appt haar beste vriend
#                 Ruben. Chatregels letterlijk overgenomen; de rapportcitaten (zwarte bubbels) en de rapportkaart dragen onze
#                 bevinding. Geen klikbare linkpreview (niet bewezen dat Ollie deellinks maakt): zij stuurt een screenshot.
#   candid        familie K, NL #10 1005127458784710 (sinds 29-11, 5.082): "Op de pont naar haar werk legde Esther…".
#                 Verhaal in de tekst boven, zin voor zin gevolgd; partner -> beste vriend, Brandon -> Ollie, de bevinding van
#                 de winnaar in het midden; daarna de tekst boven van de winnaar 1-op-1. Foto: Higgsfield nano_banana_3
#                 job 1214e635-4fa6-45a2-9c28-430553c779f0 (0,5 credit), balkon in Amsterdam bij schemer, geen tekst.
#   thennow       familie G, NL #16 1778073263456367 (sinds 15-11, 2.291): getekende panelen met captions boven
#                 "HIJ ZEI: “…”" en onder het feit uit de chat. Hier één beeld met twee panelen; de "hij zei"-zinnen en
#                 feiten zijn die van onze winnaar. Illustratie: job 526477ad-4416-4699-8ec9-6bbc2f6b6a95 (0,5), inkt + aquarel.
#   printed       "REVEALED"-thumbnail EN 994541163245555 (sinds 26-11): rood label REVEALED + witte kopbalk op een foto van
#                 een tafel, avatar in cirkel. Kop = hook van de winnaar; label vertaald (ONTHULD). Foto: job
#                 da3cce55-b154-42da-ac13-6de1b3ca33ad (0,5), blanco A4 op terrazzo cafétafel; pagina door ons erop gezet.
# Datums/weekdagen in beeld: "Vandaag", kloktijden en "op 11 november" (geen weekdag meer, r4) (verleden): passen bij di 22-12.
# Draaien: python3 gen.py -> ../../2026-12-22-nl-compare-opvolgers/*.jpg en tekst.json
import os, io, json, base64, asyncio, html
from PIL import Image
from playwright.async_api import async_playwright
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__)); GEN = os.path.dirname(HERE); REPO = os.path.dirname(GEN)
SRC = os.path.join(HERE, 'src'); OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
DEST = os.path.join(REPO, '2026-12-22-nl-compare-opvolgers'); os.makedirs(DEST, exist_ok=True)
FD = os.path.join(GEN, 'rel_ex_uk', 'fonts')
def b64(p): return base64.b64encode(open(p, 'rb').read()).decode()
def face(fam, w, name, fmt='woff2'): return f"@font-face{{font-family:{fam};font-weight:{w};src:url(data:font/{fmt};base64,{b64(name)})}}"
FONTS = ''.join([face('Inter', w, os.path.join(FD, f'inter-latin-{w}-normal.woff2')) for w in (400, 500, 600, 700, 800)] + [
    face('Gara', 500, os.path.join(FD, 'eb-garamond-latin-500-normal.woff2')),
    face('Caveat', 700, os.path.join(FD, 'caveat-latin-700-normal.woff2')),
    face('Courier', 700, os.path.join(FD, 'courier-prime-latin-700-normal.woff2')),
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

HOOK = 'Hij zegt “gewoon vrienden”. Zes jaar chat zegt iets anders.'
CONC = 'Zes jaar chat zegt iets anders.'
F_MIN = ('3 min', 'zo snel reageert hij meestal. al zes jaar')
F_41 = ('41×', 'noemde hij je “my person”')
F_HALF = ('½', 'zijn berichten halveerden elke keer dat jij iemand datete')
F_HINT = ('9 van 10', 'hints van hem die jij nooit zag')
CTA = 'Gratis preview · ⭐ 4,7 sterren'
JOBS, TEXT = [], {}

# ---------------------------------------------------------------- 1 chatcarrousel (Brandon B, NL #5 2673086309831513)
# bron per regel: B = letterlijk Brandon, W = letterlijk onze winnaar, A = aangepast (zie notitie)
CHAT = [
  [('day', 'Vandaag'),
   ('out', 'mijn moeder vroeg net weer wanneer wij nou eens gaan trouwen', '22:14'),            # B
   ('in', 'haha', '22:15'), ('in', 'wat zei je', '22:15'),                                       # B
   ('out', 'dat we gewoon vrienden zijn', '22:16'),                                             # B
   ('in', 'en geloofde ze dat', '22:16'), ('out', 'nee', '22:16')],                              # B
  [('out', 'ik moet je iets laten zien. ik heb onze chat in Ollie gegooid', '22:21'),            # B (Brandon -> Ollie)
   ('in', 'in wat', '22:21'),                                                                    # B
   ('out', 'een AI. je exporteert je hele WhatsApp-chat, hij leest elk bericht, zes jaar, en schrijft een rapport over jullie twee', '22:22'),  # A: "kwam voorbij op TikTok" weg (niet te staven)
   ('in', 'wij zijn geen jullie twee', '22:23'), ('out', 'weet ik', '22:23')],                   # B
  [('shot', '22:23'),                                                                            # A: Brandon-linkpreview -> screenshot; titel = hook winnaar (W)
   ('q', [('hl', F_MIN[0] + ': ' + F_MIN[1])], '22:25')],                                         # W (citaat), plaats van Brandons zaalvoetbal-citaat; r3 (keurder BELANGRIJK 2): "zo app ik met iedereen" weg, Brandons knie-regel niet terug (verwijst naar zaalvoetbal)
  [('in', 'oké ik lees het', '22:26'),                                                           # B
   ('q', ['Je vertelt hem over elke date. De jongen van Hinge, de collega van sales, de fysio.'], '22:44'),  # B, r5: "Zij" -> "Je" (het rapport spreekt haar aan, net als de winnaarszinnen; keurder r4)
   ('q', [('hl', F_HALF[0] + ': ' + F_HALF[1] + '.')], '22:44'),  # W (eigen bubbel, keurder r1)
   ('in', 'dat is toeval', '22:45')],                                                            # B (bij Brandon van haar; hier van hem)
  [('q', [('hl', F_41[0] + ' ' + F_41[1] + '.')], '22:49'),  # W (eigen bubbel); r4 22-12: de zin "Jullie hebben een vast woord: my person" geschrapt (niet van de winnaar, keurder 21-12)
   ('q', ['Op 11 november vraag je of hij het erg vindt dat je met iemand anders uitgaat. Hij: “nee joh, veel plezier”.'], '22:58'),  # B, r5: ze -> je  # B letterlijk (r3, keurder BELANGRIJK 2: terug naar Brandons "nee joh, veel plezier")
   ('q', [('hl', F_HINT[0] + ' ' + F_HINT[1] + '.')], '22:58')],  # W (eigen bubbel); r5: naar kaart 5
  [('in', 'ja', '23:06'), ('out', 'ja wat', '23:06'), ('in', 'gewoon ja', '23:07'), ('out', 'Ruben', '23:07'),  # B; r5: kaart 6 en 7 samen (6 kaarten, elke kaart vol)
   ('in', 'film bij mij?', '23:11'),  # r4 22-12: "vrijdag" weg (eerste vrijdag na start is Eerste Kerstdag, foutenlog 28: woord zonder vaste dag)
   ('out', 'is dat een date', '23:11'),                # B
   ('in', 'nee', '23:12'), ('out', 'oké', '23:12')],  # B (slot; "trek wel die groene trui aan" geschrapt: verwijst naar Brandons rapporttitel, keurder r1)
]
TICK = '<svg width="34" height="20" viewBox="0 0 17 10"><path d="M1 5.5l2.6 2.6L9 2.5M6.5 8.1l.6.6L13.6 2.2" fill="none" stroke="#53bdeb" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CCSS = (OLCSS + "body{background:#efe7dd}"
        ".bg{position:absolute;inset:0;background:radial-gradient(circle at 20% 30%,rgba(255,255,255,.35) 0 2px,transparent 3px) 0 0/46px 46px,radial-gradient(circle at 70% 70%,rgba(160,140,110,.10) 0 2px,transparent 3px) 0 0/58px 58px}"
        ".h{position:absolute;z-index:3;left:0;right:0;top:0;height:150px;background:#f6f6f6;border-bottom:1px solid #ddd;display:flex;align-items:center;padding:0 34px;gap:22px}"
        ".h .bk{font-size:60px;color:#111;line-height:1;margin-top:-8px}.h .av{width:84px;height:84px;border-radius:50%;background:linear-gradient(135deg,#9bb7d4,#5d7fa6);color:#fff;font-size:40px;font-weight:700;display:flex;align-items:center;justify-content:center}"
        ".h b{display:block;font-size:38px;font-weight:600;color:#111}.h small{display:block;font-size:26px;color:#667}"
        ".h .ic{margin-left:auto;display:flex;gap:40px;font-size:40px;color:#111}"
        ".c{position:absolute;left:0;right:0;padding:0 34px;display:flex;flex-direction:column;gap:22px}"
        ".day{align-self:center;background:#fff;color:#555;font-size:26px;font-weight:600;padding:10px 22px;border-radius:14px;box-shadow:0 1px 1px rgba(0,0,0,.08);margin:8px 0 10px}"
        ".m{position:relative;max-width:82%;font-size:50px;line-height:1.3;padding:20px 30px 22px;border-radius:22px;box-shadow:0 1px 1px rgba(0,0,0,.10);color:#111}"
        ".m .t{float:right;margin:20px -8px -10px 22px;font-size:26px;color:#667;display:inline-flex;align-items:center;gap:6px}"
        ".out{align-self:flex-end;background:#d9fdd3;border-top-right-radius:6px}.in{align-self:flex-start;background:#fff;border-top-left-radius:6px}"
        ".q{align-self:flex-end;max-width:88%;background:#111;color:#fff;font-size:47px;line-height:1.36;padding:22px 28px 22px;border-radius:22px;border-top-right-radius:6px}"
        ".q .t{color:#9a9a9a}.q .fw{display:flex;align-items:center;gap:10px;font-size:24px;color:#9a9a9a;font-style:italic;margin-bottom:8px}"
        ".q mark{background:#ffd84d;color:#111;padding:1px 6px;font-weight:700;box-decoration-break:clone;-webkit-box-decoration-break:clone}"
        ".shot{align-self:flex-end;width:74%;background:#d9fdd3;border-radius:22px;border-top-right-radius:6px;padding:10px;box-shadow:0 1px 1px rgba(0,0,0,.1)}"
        ".shot .s{background:#0f0f10;border-radius:16px;padding:30px 30px 34px;color:#fff}"
        ".shot .k{display:flex;align-items:center;gap:14px;font-size:25px;font-weight:700;letter-spacing:1.2px;color:#bdbdbd}"
        ".shot .ti{margin-top:20px;font-size:50px;font-weight:800;line-height:1.16}"
        ".shot .bl div{height:16px;border-radius:8px;background:#5a5a5a;margin-top:16px;filter:blur(4px)}"
        ".shot .t{display:block;text-align:right;font-size:23px;color:#667;margin:10px 8px 0}"
        ".inp{position:absolute;z-index:3;left:0;right:0;bottom:0;height:118px;display:flex;align-items:center;gap:16px;padding:0 22px}"
        ".inp .fld{flex:1;height:84px;background:#fff;border-radius:42px;display:flex;align-items:center;gap:18px;padding:0 28px;font-size:34px;color:#8a8a8a}"
        ".inp .mic{width:84px;height:84px;border-radius:50%;background:#1daa61;display:flex;align-items:center;justify-content:center;font-size:36px}"
        ".strip{position:absolute;z-index:3;left:0;right:0;bottom:0;height:118px;background:#fff;border-top:1px solid #ddd;display:flex;align-items:center;justify-content:center;gap:16px;font-size:32px;font-weight:700;color:#111}")
def q_html(parts):
    return ''.join(E(p) if isinstance(p, str) else f'<mark>{E(p[1])}</mark>' for p in parts)
def q_txt(parts):
    return ''.join(p if isinstance(p, str) else p[1] for p in parts)
def row_html(r, prev=False):
    k = r[0]; cls = ' prev' if prev else ''
    if k == 'day': return f'<div class="day{cls}">{E(r[1])}</div>'
    if k in ('in', 'out'):
        tk = TICK if k == 'out' else ''
        return f'<div class="m {k}{cls}">{E(r[1])}<span class="t">{r[2]}{tk}</span></div>'
    if k == 'q':
        return f'<div class="q{cls}"><div class="fw">↪ Doorgestuurd</div>{q_html(r[1])}<span class="t m" style="all:unset;float:right;margin:14px -6px -8px 20px;font-size:23px;color:#9a9a9a">{r[2]}</span></div>'
    if k == 'shot':
        return (f'<div class="shot{cls}"><div class="s"><div class="k">{OL(46)}HET RAPPORT VAN OLLIE</div><div class="ti">{E(HOOK)}</div>'
                f'<div class="bl"><div style="width:92%"></div><div style="width:74%"></div></div></div><span class="t">{r[1]} {TICK}</span></div>')
def row_txt(r):
    k = r[0]
    if k == 'day': return r[1]
    if k == 'out': return f'Lot (groen): {r[1]} {r[2]}'
    if k == 'in': return f'Ruben (wit): {r[1]} {r[2]}'
    if k == 'q': return f'Lot, doorgestuurd citaat in zwarte bubbel ("↪ Doorgestuurd"): {q_txt(r[1])} [gemarkeerd: {" / ".join(p[1] for p in r[1] if not isinstance(p, str))}] {r[2]}'
    if k == 'shot': return f'Lot: [screenshot, zwarte kaart, Ollie-logo] HET RAPPORT VAN OLLIE / {HOOK} / [vervaagde regels, onleesbaar] {r[1]}'
def chatcarousel():
    nm = 'BF_opv_chatcarousel_NL'; texts = []; n = len(CHAT)
    for i, rows in enumerate(CHAT, 1):
        body = '<div class="bg"></div>'; lines = []
        if i == 1:
            body += f'<div class="h"><span class="bk">‹</span><div class="av">R</div><div><b>Ruben</b><small>online</small></div><div class="ic">📹 📞</div></div>'
            lines += ['[kop] Ruben / online']; top = 190; inner = ''
        else:
            # r5 22-12: alleen het laatste bericht van de vorige kaart herhaald (r4 herhaalde de hele kaart: storend, keurder r4)
            prev = CHAT[i - 2][-1]; inner = row_html(prev, True); top = 0
            lines.append(f'[bovenaan, afgesneden doorlopend van kaart {i - 1}: {row_txt(prev)}]')
        inner += ''.join(row_html(r) for r in rows); lines += [row_txt(r) for r in rows]
        body += f'<div class="c" style="top:{top}px">{inner}</div>'
        if i < n:
            body += '<div class="inp"><div class="fld">😊 <span>Bericht</span></div><div class="mic">🎤</div></div>'
        if i == n:
            body += f'<div class="strip">{OL(54)}<span>{E(CTA)}</span><span style="color:#999">·</span><span>whatolliethinks.com</span></div>'
            lines.append(f'[onderstrook, Ollie-logo] {CTA} · whatolliethinks.com')
        JOBS.append((f'{nm}_{i}', doc(CCSS, body), 'cc'))
        texts.append((f'kaart {i}', lines))
    TEXT[nm] = dict(hook=CHAT[0][1][1], cards=texts, source='Brandon NL 2673086309831513')

# ---------------------------------------------------------------- 2 kandide foto (Brandon K, NL 1005127458784710): alleen foto
def candid():
    im = Image.open(os.path.join(SRC, 'candid_raw.png')).convert('RGB')
    w, h = im.size; tw = int(h * 4 / 5)
    if tw < w: im = im.crop(((w - tw) // 2, 0, (w - tw) // 2 + tw, h))
    im.resize((W, H), Image.LANCZOS).save(os.path.join(DEST, 'BF_opv_candid_NL.jpg'), quality=95, subsampling=0)
    TEXT['BF_opv_candid_NL'] = dict(hook=None, cards=[('beeld', ['[AI-foto, geen tekst: vrouw eind twintig op een klein balkon in een Amsterdamse straat bij schemer, grijze plaid over haar jas, thee in de ene hand, telefoon in de andere, fiets en kerstlampjes op de achtergrond]'])],
                                   source='Brandon NL 1005127458784710')

# ---------------------------------------------------------------- 3 getekend tweepaneel (Brandon G, NL 1778073263456367)
P1 = ('HIJ ZEI: “ZO APP IK MET IEDEREEN.”', '3 MIN. ZO SNEL REAGEERT HIJ MEESTAL. AL ZES JAAR.')
P2 = ('HIJ ZEI: “IK BEN BLIJ VOOR JULLIE.”', 'ZIJN BERICHTEN HALVEERDEN ELKE KEER DAT JIJ IEMAND DATETE.')
def thennow():
    # bron 1024x1024: paneel 1 y 0-500, witte goot ~500-515, paneel 2 y 515-1024
    a = img('panels_raw.png', (1080, 527), (0, 0, 1024, 500)); b = img('panels_raw.png', (1080, 543), (0, 516, 1024, 1024))
    css = (OLCSS + "body{background:#fbf8f1}"
           f".p{{position:absolute;left:0;width:1080px;background-size:1080px 100%}}.p1{{top:0;height:527px;background-image:url({a})}}.p2{{top:537px;height:543px;background-image:url({b})}}"
           ".cap{position:absolute;left:14px;right:14px;text-wrap:balance;text-align:center;font-family:Courier;font-weight:700;font-size:31px;line-height:1.22;color:#fff;letter-spacing:.5px;"
           "text-shadow:0 0 6px rgba(0,0,0,.9),0 2px 3px rgba(0,0,0,.9)}"
           ".cap span{background:rgba(20,20,22,.78);padding:4px 12px;box-decoration-break:clone;-webkit-box-decoration-break:clone;line-height:1.5;text-shadow:none}"
           ".ft{position:absolute;left:0;right:0;top:1080px;bottom:0;background:#fbf8f1;padding:22px 56px 0}"
           ".ft .co{font-size:48px;font-weight:800;line-height:1.42;color:#141210}.ft .co mark{background:#ffd84d;padding:0 6px;line-height:1;box-decoration-break:clone;-webkit-box-decoration-break:clone}"
           ".ft .rw{position:absolute;left:56px;right:56px;bottom:40px;display:flex;align-items:center;justify-content:space-between;font-size:30px;font-weight:600;color:#3b352f}"
           ".ft .wm{display:flex;align-items:center;gap:14px;font-weight:700;color:#141210}.ft .wm b{color:#1fae4b}")
    body = (f'<div class="p p1"></div><div class="p p2"></div>'
            f'<div class="cap" style="top:26px"><span>{E(P1[0])}</span></div><div class="cap" style="top:420px"><span>{E(P1[1])}</span></div>'
            f'<div class="cap" style="top:566px"><span>{E(P2[0])}</span></div><div class="cap" style="top:974px"><span>{E(P2[1])}</span></div>'
            f'<div class="ft"><div class="co">Hij zegt “gewoon vrienden”. <mark>{E(CONC)}</mark></div>'
            f'<div class="rw"><div class="wm">{OL(48)}<span>What <b>Ollie</b> Thinks</span></div><span>{E(CTA)}</span></div></div>')
    nm = 'BF_opv_thennow_NL'; JOBS.append((nm, doc(css, body), 'tn'))
    TEXT[nm] = dict(hook=P1[0], cards=[('beeld', [
        '[AI-illustratie, inkt en aquarel, twee panelen boven elkaar: boven warm geel, jonge man ligt grijnzend op de bank snel te typen, kat en mok; onder koel grijsblauw, dezelfde man rechtop alleen in het donker, kijkt gekwetst naar zijn telefoon]',
        f'{P1[0]} [caption boven paneel 1]', f'{P1[1]} [caption onder paneel 1]', f'{P2[0]} [caption boven paneel 2]', f'{P2[1]} [caption onder paneel 2]',
        f'Hij zegt “gewoon vrienden”. {CONC} [slotregel, "{CONC}" geel gemarkeerd]', 'What Ollie Thinks [met Ollie]', CTA])], source='Brandon NL 1778073263456367')

# ---------------------------------------------------------------- 4 geprint rapport op cafétafel (Brandon REVEALED, EN 994541163245555)
def printed():
    import numpy as np
    raw = Image.open(os.path.join(SRC, 'paper_raw.png')).convert('RGB'); s = W / raw.width
    a = np.asarray(raw).astype(int); m = (a.min(axis=2) > 222)
    cols = np.where(m.sum(axis=0) > raw.height * 0.4)[0]; rows = np.where(m[:, cols.min():cols.max()].mean(axis=1) > 0.85)[0]
    x0, x1, y0, y1 = int(cols.min() * s), int(cols.max() * s), int(rows.min() * s), int(rows.max() * s)
    pw, ph = x1 - x0, y1 - y0
    css = (OLCSS + f".bg{{position:absolute;inset:0;background:url({img('paper_raw.png', (W, int(raw.height * s)))}) center top/{W}px auto no-repeat}}"
           f".pg{{position:absolute;left:{x0}px;top:{y0}px;width:{pw}px;height:{ph}px;padding:{int(ph*0.22)}px 34px 0 38px;mix-blend-mode:multiply;filter:blur(.3px);color:#1f1d1b}}"
           ".hd{display:flex;align-items:center;gap:10px;font-size:14px;font-weight:700;letter-spacing:1.3px;color:#3a3630}"
           ".ti{margin-top:20px;font-family:Gara;font-size:46px;line-height:1.05;color:#141210}"
           ".f{display:flex;gap:14px;align-items:baseline;margin-top:16px;border-top:1px solid #d6d0c6;padding-top:12px}"
           ".f b{flex:none;width:156px;font-size:36px;font-weight:800;color:#141210;white-space:nowrap}.f span{font-size:22px;line-height:1.28;color:#2e2a26}"
           ".ln{height:11px;border-radius:6px;background:#9d958c;margin-top:13px;filter:blur(5px);opacity:.7}"
           ".circ{position:absolute;border:4px solid #ff7a1a;border-radius:50%;mix-blend-mode:multiply;transform:rotate(-4deg)}"
           ".note{position:absolute;font-family:Caveat;font-size:46px;color:#ff6a00;line-height:1;transform:rotate(-7deg);mix-blend-mode:multiply;white-space:nowrap}"
           ".lab{position:absolute;left:50%;transform:translateX(-50%);top:44px;background:#ff6a13;color:#fff;font-family:Anton;font-size:40px;letter-spacing:2px;padding:6px 26px 4px}"
           ".box{position:absolute;left:64px;right:64px;top:104px;text-wrap:balance;background:#fff;color:#111;font-family:Anton;font-size:54px;line-height:1.14;text-align:center;padding:18px 26px 14px;box-shadow:0 8px 22px rgba(0,0,0,.28);text-transform:uppercase}"
           ".av{position:absolute;right:46px;bottom:46px;width:132px;height:132px;border-radius:50%;background:#ff6a13;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 16px rgba(0,0,0,.3)}"
           ".pill{position:absolute;left:50%;transform:translateX(-50%);bottom:60px;background:#fff;color:#111;font-size:28px;font-weight:800;padding:14px 28px;border-radius:40px;box-shadow:0 4px 14px rgba(0,0,0,.3);white-space:nowrap}")
    kick = 'HET RAPPORT VAN OLLIE'; ttl = 'Wat de chat zegt'
    fs = ''.join(f'<div class="f"><b>{E(n)}</b><span>{E(t)}</span></div>' for n, t in (F_MIN, F_41, F_HALF, F_HINT))
    lines = ''.join(f'<div class="ln" style="width:{w}%"></div>' for w in (93, 80))
    BOX = HOOK  # r4 22-12: kop + conclusie van de winnaar letterlijk in beeld (foutenlog 29); was "HIJ ZEGT: JE BENT ALS EEN ZUSJE VOOR ME."
    BOX = BOX.upper()
    body = (f'<div class="bg"></div><div class="pg" id="pg"><div class="hd">{OL(28)}{E(kick)}</div><div class="ti">{E(ttl)}</div>{fs}{lines}</div>'
            f'<div class="lab">ONTHULD</div><div class="box">{E(BOX)}</div>'
            f'<div class="av">{OL(104)}</div><div class="pill">{E(CTA)}</div>')
    nm = 'BF_opv_printed_NL'; JOBS.append((nm, doc(css, body), 'pr'))
    TEXT[nm] = dict(hook=BOX, cards=[('beeld', ['ONTHULD [oranje label]', f'{BOX} [witte kopbalk, Anton; kop en conclusie van de winnaar letterlijk]',
        '[AI-foto recht van boven: geprinte pagina op een terrazzo cafétafel met cappuccino, stroopwafel, telefoon, oranje fineliner, bril]',
        f'[op de pagina, Ollie-logo] {kick}', f'{ttl} [schreef]'] + [f'{n} {t}' for n, t in (F_MIN, F_41, F_HALF, F_HINT)] +
        ['[vervaagde regels, onleesbaar]', '[oranje cirkel om "41×"]', '[Ollie in oranje cirkel rechtsonder]', f'{CTA} [witte pil]'])],
        source='Brandon EN 994541163245555')

chatcarousel(); candid(); thennow(); printed()

FIX_CC = """(()=>{const c=document.querySelector('.c');const k=[...c.children];const last=k[k.length-1];
 const st=document.querySelector('.strip')||document.querySelector('.inp');const lim=st.getBoundingClientRect().top-26;
 const hd=document.querySelector('.h');const d=lim-last.getBoundingClientRect().bottom;
 c.style.top=(parseFloat(c.style.top||0)+d)+'px';const ft=k[0].getBoundingClientRect().top;
 return [Math.round(ft), Math.round(hd?hd.getBoundingClientRect().bottom:0)]})()"""
FIX_PR = """(()=>{const pg=document.getElementById('pg');const f=pg.querySelectorAll('.f b')[1];const r=f.getBoundingClientRect();
 const c=document.createElement('div');c.className='circ';c.style.left=(r.left-14)+'px';c.style.top=(r.top-10)+'px';c.style.width=(r.width+10)+'px';c.style.height=(r.height+20)+'px';document.body.appendChild(c);
 return [Math.round(pg.scrollHeight-pg.clientHeight)]})()"""

async def main():
    async with async_playwright() as pw:
        br = await pw.chromium.launch()
        for nm, hh, kind in JOBS:
            p = await br.new_page(viewport=dict(width=W, height=H), device_scale_factor=1)
            f = f'{OUT}/{nm}.html'; open(f, 'w').write(hh)
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(400)
            if kind == 'cc': info = await p.evaluate(FIX_CC)
            elif kind == 'pr': info = await p.evaluate(FIX_PR)
            else: info = None
            ov = await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth]")
            assert ov == [H, W], (nm, ov)
            png = await p.screenshot(); await p.close()
            Image.open(io.BytesIO(png)).convert('RGB').save(f'{DEST}/{nm}.jpg', quality=95, subsampling=0)
            print('ok', nm, info)
        await br.close()
    json.dump(TEXT, open(os.path.join(HERE, 'tekst.json'), 'w'), ensure_ascii=False, indent=1)

asyncio.run(main())

# 21-12 ronde 4 (20-12 laat): sets naar 6 looks. UK: groupchat op pauze (zelfde donkere WA-sjabloon als de UK 05-12 chat-ads die bijna
# niets kregen) en 3 nieuwe looks; DE: de eerste 2 nieuwe looks erbij (groupchat blijft).
# Kern (letterlijk uit de winnaar SIT_apology_problem_UK_2026-12-05): ze uploadde de chat om te bewijzen dat het allemaal zijn schuld was;
# zeven maanden berichten; Ollie las ze allemaal; een hoofdstuk "Are you the problem?"; Ollies eerlijke antwoord was niet wat ze verwachtte;
# de preview is gratis. Antwoord achtergehouden. Geen datums of weekdagen in beeld (alleen kloktijden).
# Looks (opbouw van What Brandon Thinks, Ad Library 20-12 laat; tekst en beeld van ons):
#   thennow   familie G/M "toen/nu"-tweepaneel getekend (EN 29573710748891052, 1499504312032278, 1790990805289112 sinds 15-11;
#             DE 2345160732975484, 4734512973437060 sinds 15-11). Illustratie AI: Higgsfield nano_banana_3 job e38192df (0,5 credit) -> thennow.jpg
#   printed   "REVEALED"-thumbnail met geprint rapport op tafel (EN 994541163245555 sinds 26-11, 2240977866796970; DE-verwant Prüfbericht
#             1661594395375784). Foto AI: Higgsfield nano_banana_3 job f7c28b4d (0,75 credit) -> paper.jpg; rapporttekst door ons erop gezet.
#   annotated alleen UK: crème kaart met rode handgeschreven aantekeningen + Ollie-kaart (EN 1801231847775662 sinds 14-11). Geen AI-beeld.
# r5 (keurder 2): printed DE "Analyse" i.p.v. "Bericht" + meer regelafstand kopbalk; printed-handschrift derde persoon (she/sie); thennow DE voetregel 28px.
# r7 (bron-audit 20-12 nacht): thennow-captions in Brandons G-vorm (995666406951043: ER SAGT: „…“ / wat de chat laat zien), geen kloktijden;
#   'MY SITUATIONSHIP IS THE PROBLEM' i.p.v. audit 'IT'S ALL HIS FAULT' (persoon genoemd + hook mag niet lijken op memecover-hook, keuring.py);
#   printed: label REVEALED/ENTHÜLLT + kop in Brandons zinsbouw (994541163245555 'THE THREE WORDS WOMEN TEXT JUST BEFORE …'); UK 'AS PROOF' (keuring: niet lijken op memecover-hook).
#   ONLY=naam1,naam2 rendert alleen die (annotated niet meer renderen).
# Draaien: python3 gen_r4.py  (jpg's naar ../../2026-12-21-uk-de-probleem, tekst naar tekst_r4.json)
import os, io, json, base64, asyncio, html
from PIL import Image
from playwright.async_api import async_playwright
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__)); GEN = os.path.dirname(HERE); REPO = os.path.dirname(GEN)
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
DIRN = '2026-12-21-uk-de-probleem'; DEST = os.path.join(REPO, DIRN)
FD = os.path.join(GEN, 'rel_ex_uk', 'fonts')
def b64(p): return base64.b64encode(open(p, 'rb').read()).decode()
def face(fam, w, name, fmt='woff2'): return f"@font-face{{font-family:{fam};font-weight:{w};src:url(data:font/{fmt};base64,{b64(name)})}}"
FONTS = ''.join([face('Inter', w, os.path.join(FD, f'inter-latin-{w}-normal.woff2')) for w in (400, 500, 600, 700, 800)] + [
    face('Gara', 500, os.path.join(FD, 'eb-garamond-latin-500-normal.woff2')),
    face('Caveat', 700, os.path.join(FD, 'caveat-latin-700-normal.woff2')),
    face('Courier', 700, os.path.join(FD, 'courier-prime-latin-700-normal.woff2')),
    face('Anton', 400, os.path.join(GEN, 'sit_brandonfam_nlde', 'fonts', 'Anton-Regular.ttf'), 'ttf')])
H = 1350
def doc(css, body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}*{{margin:0;padding:0;box-sizing:border-box}}'
            f"html,body{{width:1080px;height:{H}px;font-family:'Inter','Noto Color Emoji',sans-serif;-webkit-font-smoothing:antialiased}}"
            f'body{{position:relative;overflow:hidden}}{css}</style></head><body>{body}</body></html>')
OL = lambda d: f'<span class="ol" style="width:{d}px;height:{d}px"><i></i><i></i></span>'
OLCSS = (".ol{display:inline-flex;flex:none;border-radius:50%;background:#fff;border:2px solid #d9d2c6;align-items:center;justify-content:center;gap:16%;position:relative;vertical-align:middle}"
         ".ol i{width:13%;height:30%;border-radius:50%;background:#1d1a17;display:block;margin-top:-6%}"
         ".ol:before,.ol:after{content:'';position:absolute;bottom:26%;width:16%;height:10%;border-radius:50%;background:#f6a9b4}.ol:before{left:14%}.ol:after{right:14%}")
IMG = lambda f: 'data:image/jpeg;base64,' + b64(os.path.join(HERE, f))
JOBS, TEXT = [], {}

T = {
 'UK': dict(
  tn=dict(top=('', 'SHE SAYS: “MY SITUATIONSHIP IS THE PROBLEM.”', ''),
          bot=('', 'OLLIE READ SEVEN MONTHS OF CHAT. THEN CAME THE CHAPTER “ARE YOU THE PROBLEM?”', ''),
          foot='I uploaded the chat to prove it was all his fault. Ollie’s honest answer wasn’t the one I expected.', cta='The preview is free · ⭐ 4.7 stars'),
  pr=dict(label='REVEALED', head='THE CHAPTER SHE GOT AFTER UPLOADING THE MESSAGES AS PROOF IT WAS ALL HIS FAULT',
          kicker='OLLIE’S REPORT · YOU & YOUR SITUATIONSHIP', meta='Seven months of messages. Ollie read every one.',
          chap='A chapter called', q='Are you the problem?', ans='Ollie’s honest answer', note='wasn’t the one she expected…',
          pill='The preview is free · ⭐ 4.7 stars'),
  an=dict(quote=('“Dear Ollie, please confirm it was ', 'all him', '.”'),
          n1='7 months with my situationship 🙄', mid='Ollie read every one.', rep='What Ollie Thinks · your report', chap='A CHAPTER CALLED',
          q='Are you the problem?', lock='Ollie’s honest answer', n2='wait…', n3='Ollie’s honest answer wasn’t the one I expected.',
          foot='Your WhatsApp chat, read by Ollie. The preview is free · ⭐ 4.7 stars')),
 'DE': dict(
  tn=dict(top=('', 'SIE SAGT: „MEINE SITUATIONSHIP IST DAS PROBLEM.“', ''),
          bot=('', 'OLLIE HAT SIEBEN MONATE CHAT GELESEN. DANN KAM DAS KAPITEL „BIST DU DAS PROBLEM?“', ''),
          foot='Ich hab den Chat hochgeladen, um zu beweisen, dass alles an ihm liegt. Ollies ehrliche Antwort war nicht die, mit der ich gerechnet hab.', fs=28, cta='Die Vorschau ist gratis · ⭐ 4,7 Sterne'),
  pr=dict(label='ENTHÜLLT', head='DAS KAPITEL, DAS SIE BEKAM, NACHDEM SIE DEN CHAT HOCHGELADEN HATTE, UM ZU BEWEISEN, DASS ALLES AN IHM LIEGT',
          kicker='OLLIES ANALYSE · DU & DEINE SITUATIONSHIP', meta='Sieben Monate Nachrichten. Ollie hat jede einzelne gelesen.',
          chap='Ein Kapitel namens', q='Bist du das Problem?', ans='Ollies ehrliche Antwort', note='nicht die, mit der sie gerechnet hat…', ntop=910,
          pill='Die Vorschau ist gratis · ⭐ 4,7 Sterne')),
}

def thennow(cc, x):
    css = (f".bg{{position:absolute;inset:0;background:url({IMG('thennow.jpg')}) center/1080px 1351px no-repeat}}" +
           ".g{position:absolute;left:0;right:0}.g1{top:330px;height:332px;background:linear-gradient(transparent,rgba(10,8,12,.78))}"
           ".g2{top:925px;height:425px;background:linear-gradient(transparent,rgba(10,8,12,.55) 30%,rgba(10,8,12,.86))}"
           ".cap{position:absolute;left:54px;right:54px;color:#fff;font-family:Courier;font-weight:700;text-transform:uppercase;font-size:37px;line-height:1.22;letter-spacing:.3px;text-shadow:0 2px 6px rgba(0,0,0,.85)}"
           ".cap b{display:block;font-size:30px;color:#ffd84d;margin-bottom:6px}"
           f".c1{{bottom:{H - 642}px}}.bot{{position:absolute;left:54px;right:54px;bottom:44px}}.bot .cap{{position:static}}" +
           ".ft{margin-top:26px;color:#fff;text-shadow:0 2px 6px rgba(0,0,0,.8)}"
           f".ft p{{font-size:{x.get('fs',30)}px;font-weight:600;line-height:1.3}}"
           ".ft small{display:block;margin-top:12px;font-size:25px;font-weight:500;opacity:.92}")
    t, b = x['top'], x['bot']
    body = (f'<div class="bg"></div><div class="g g1"></div><div class="g g2"></div>'
            f'<div class="cap c1">{E(t[1])}</div>'
            f'<div class="bot"><div class="cap c2">{E(b[1])}</div>'
            f'<div class="ft"><p>{E(x["foot"])}</p><small>{E(x["cta"])}</small></div></div>')
    nm = f'SIT_problem_thennow_{cc}'; JOBS.append((nm, doc(css, body), 'tn'))
    TEXT[nm] = [('beeld', ['[AI-illustratie, twee panelen: boven zij zelfverzekerd met laptop op de bank, onder zelfde plek geschrokken, hand voor de mond]',
                           f'{t[1]} [boven, typemachine-caps, wit]', f'{b[1]} [onder, typemachine-caps, wit]', x['foot'], x['cta']])]

def printed(cc, x):
    # papier in de foto: x 239-852, y 244-1108 (1080x1351); pen rechtsonder vanaf ~y 800
    css = (f".bg{{position:absolute;inset:0;background:url({IMG('paper.jpg')}) center/1080px 1351px no-repeat}}" + OLCSS +
           ".pg{position:absolute;left:239px;top:244px;width:613px;height:864px;padding:130px 50px 0 52px;mix-blend-mode:multiply;filter:blur(.35px);color:#1f1d1b}"
           ".pg .hd{display:flex;align-items:center;gap:12px;font-size:17px;font-weight:700;letter-spacing:1.6px;color:#3a3630}"
           ".pg .mt{margin-top:22px;font-size:21px;line-height:1.4;color:#4a4540}"
           ".pg .ch{margin-top:46px;font-size:19px;font-weight:600;letter-spacing:1.4px;text-transform:uppercase;color:#6b6258}"
           ".pg .q{position:relative;display:inline-block;margin-top:8px;font-family:Gara;font-size:56px;line-height:1.05;color:#141210}"
           ".pg .an{margin-top:56px;font-size:19px;font-weight:600;letter-spacing:1.2px;text-transform:uppercase;color:#6b6258}"
           ".ln{height:15px;border-radius:8px;background:#9d958c;margin-top:16px;filter:blur(5px);opacity:.8}"
           ".circ{position:absolute;left:-26px;top:-18px;width:calc(100% + 52px);height:calc(100% + 36px);overflow:visible;mix-blend-mode:multiply}"
           ".note{position:absolute;left:292px;font-family:Caveat;font-size:40px;color:#d32424;transform:rotate(-4deg);transform-origin:left;mix-blend-mode:multiply;white-space:nowrap;line-height:1}"
           ".lab{position:absolute;left:50%;transform:translateX(-50%);top:46px;background:#e0211d;color:#fff;font-family:Anton;font-size:44px;letter-spacing:2px;padding:4px 22px 2px}"
           ".box{position:absolute;left:70px;right:70px;top:118px;background:#fff;color:#111;font-family:Anton;font-size:47px;line-height:1.2;text-align:center;padding:18px 22px 14px;box-shadow:0 6px 18px rgba(0,0,0,.35)}"
           ".av{position:absolute;right:40px;bottom:46px;width:150px;height:150px;border-radius:50%;background:#2f5d8a;border:6px solid #fff;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 18px rgba(0,0,0,.4)}"
           ".pill{position:absolute;left:40px;bottom:58px;background:rgba(255,255,255,.95);color:#111;font-size:27px;font-weight:700;padding:14px 24px;border-radius:40px;box-shadow:0 4px 14px rgba(0,0,0,.3)}")
    circ = ('<svg class="circ" viewBox="0 0 100 100" preserveAspectRatio="none"><path d="M6 52 C4 18 40 4 72 8 C96 12 99 44 95 66 C90 92 52 98 24 92 C6 88 1 70 8 40 C12 26 22 16 34 12" '
            'fill="none" stroke="#d32424" stroke-width="2.2" stroke-linecap="round" vector-effect="non-scaling-stroke" style="stroke-width:5px"/></svg>')
    lines = ''.join(f'<div class="ln" style="width:{w}%"></div>' for w in (96, 88, 93, 70))
    body = (f'<div class="bg"></div>'
            f'<div class="pg"><div class="hd">{OL(34)}{E(x["kicker"])}</div><div class="mt">{E(x["meta"])}</div>'
            f'<div class="ch">{E(x["chap"])}</div><div class="q">{E(x["q"])}{circ}</div>'
            f'<div class="an">{E(x["ans"])}</div>{lines}</div>'
            f'<div class="note" style="top:{x.get("ntop",820)}px">{E(x["note"])}</div>'
            f'<div class="lab">{E(x["label"])}</div><div class="box">{E(x["head"])}</div>'
            f'<div class="pill">{E(x["pill"])}</div><div class="av">{OL(112)}</div>')
    nm = f'SIT_problem_printed_{cc}'; JOBS.append((nm, doc(css, body), 'pr'))
    TEXT[nm] = [('beeld', [f'{x["label"]} [rood label]', f'{x["head"]} [witte kopbalk]',
                           '[AI-foto van bovenaf: geprinte pagina op houten keukentafel, thee, telefoon, rode stift]',
                           f'[op de pagina, Ollie-logo] {x["kicker"]}', x['meta'], x['chap'], f'{x["q"]} [groot, schreef, rood omcirkeld]',
                           x['ans'], '[vervaagde regels: het antwoord, onleesbaar]', f'{x["note"]} [rood handschrift]',
                           f'{x["pill"]} [witte pil]', '[Ollie in blauwe cirkel rechtsonder]'])]

def annotated(cc, x):
    css = (OLCSS + "body{background:#f6efe3}"
           ".q{position:absolute;left:84px;right:84px;top:118px;font-family:Gara;font-size:58px;line-height:1.16;color:#1c1916}"
           ".hl{position:relative;white-space:nowrap}.hl svg{position:absolute;left:-22px;top:-14px;width:calc(100% + 44px);height:calc(100% + 26px);overflow:visible}"
           ".hw{position:absolute;font-family:Caveat;color:#d1261f;line-height:1}"
           ".n1{left:400px;top:312px;font-size:52px;transform:rotate(-5deg)}"
           ".mid{position:absolute;left:84px;top:530px;font-size:40px;font-weight:700;color:#1c1916}.mid span{background:linear-gradient(transparent 55%,#ffe36b 55%)}"
           ".card{position:absolute;left:84px;right:84px;top:720px;background:#fff;border-radius:26px;box-shadow:0 10px 30px rgba(60,40,20,.16);padding:34px 40px 40px}"
           ".card .rh{display:flex;align-items:center;gap:14px;font-size:24px;font-weight:600;color:#4b4540}"
           ".card .ch{margin-top:26px;font-size:21px;font-weight:700;letter-spacing:2px;color:#8a7f73}"
           ".card .cq{margin-top:6px;font-family:Gara;font-size:66px;line-height:1.05;color:#141210}"
           ".card .lk{margin-top:24px;font-size:21px;font-weight:700;letter-spacing:1px;color:#8a7f73;text-transform:uppercase}"
           ".ln{height:16px;border-radius:8px;background:#b9b0a5;margin-top:14px;filter:blur(5px)}"
           ".n2{right:110px;top:640px;font-size:54px;transform:rotate(7deg)}"
           ".n3{left:84px;right:84px;top:1172px;font-size:44px;transform:rotate(-1.5deg);text-align:center}"
           ".ft{position:absolute;left:0;right:0;bottom:40px;text-align:center;font-size:24px;font-weight:600;color:#5d554c}")
    circ = ('<svg viewBox="0 0 100 100" preserveAspectRatio="none"><path d="M5 55 C3 20 40 6 74 9 C97 13 99 46 94 68 C88 93 50 97 22 91 C5 86 2 66 9 38 C13 25 24 15 37 11" '
            'fill="none" stroke="#d1261f" vector-effect="non-scaling-stroke" style="stroke-width:5px" stroke-linecap="round"/></svg>')
    arrow1 = ('<svg style="position:absolute;left:150px;top:262px" width="260" height="110" viewBox="0 0 300 110"><path d="M20 10 C60 80 170 96 270 70" fill="none" stroke="#d1261f" stroke-width="5" stroke-linecap="round"/>'
              '<path d="M248 58 L272 70 L250 88" fill="none" stroke="#d1261f" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    arrow2 = ('<svg style="position:absolute;left:150px;top:596px" width="120" height="110" viewBox="0 0 120 110"><path d="M30 8 C10 40 20 70 60 98" fill="none" stroke="#d1261f" stroke-width="5" stroke-linecap="round"/>'
              '<path d="M38 92 L62 100 L64 76" fill="none" stroke="#d1261f" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    lines = ''.join(f'<div class="ln" style="width:{w}%"></div>' for w in (95, 84, 90))
    q = x['quote']
    body = (f'<div class="q">{E(q[0])}<span class="hl">{E(q[1])}{circ}</span>{E(q[2])}</div>{arrow1}'
            f'<div class="hw n1">{E(x["n1"])}</div><div class="mid"><span>{E(x["mid"])}</span></div>{arrow2}'
            f'<div class="card"><div class="rh">{OL(46)}{E(x["rep"])}</div><div class="ch">{E(x["chap"])}</div><div class="cq">{E(x["q"])}</div>'
            f'<div class="lk">🔒 {E(x["lock"])}</div>{lines}</div>'
            f'<div class="hw n2">{E(x["n2"])}</div><div class="hw n3">{E(x["n3"])}</div><div class="ft">{E(x["foot"])}</div>')
    nm = f'SIT_problem_annotated_{cc}'; JOBS.append((nm, doc(css, body), 'an'))
    TEXT[nm] = [('beeld', [f'{"".join(q)} [schreefletter; \"{q[1]}\" rood omcirkeld]', f'{x["n1"]} [rood handschrift met pijl]', f'{x["mid"]} [gele markering]',
                           f'[witte Ollie-kaart, Ollie-logo] {x["rep"]}', x['chap'], f'{x["q"]} [groot, schreef]', f'🔒 {x["lock"]}', '[vervaagde regels: het antwoord, onleesbaar]',
                           f'{x["n2"]} [rood handschrift]', f'{x["n3"]} [rood handschrift]', x['foot']])]

for cc, x in T.items():
    thennow(cc, x['tn']); printed(cc, x['pr'])
    if 'an' in x: annotated(cc, x['an'])

CHK = {
 'tn': "(()=>{const r=s=>document.querySelector(s).getBoundingClientRect();return {c1top:r('.c1').top,c1bot:r('.c1').bottom,c2top:r('.c2').top,c2bot:r('.c2').bottom,ft:r('.ft').top,ftb:r('.ft').bottom}})()",
 'pr': "(()=>{const r=s=>document.querySelector(s).getBoundingClientRect();const ls=[...document.querySelectorAll('.ln')];return {boxb:r('.box').bottom,hd:r('.pg .hd').top,q:[r('.pg .q').left,r('.pg .q').right,r('.pg .q').bottom],lnb:ls[ls.length-1].getBoundingClientRect().bottom,note:[r('.note').left,r('.note').top,r('.note').right,r('.note').bottom],pill:[r('.pill').right,r('.pill').top],av:r('.av').left}})()",
 'an': "(()=>{const r=s=>document.querySelector(s).getBoundingClientRect();return {qb:r('.q').bottom,n1:[r('.n1').top,r('.n1').bottom],mid:[r('.mid').top,r('.mid').bottom,r('.mid').right],card:[r('.card').top,r('.card').bottom],n2:[r('.n2').left,r('.n2').top,r('.n2').bottom],n3:[r('.n3').top,r('.n3').bottom],ft:r('.ft').top}})()",
}

async def main():
    async with async_playwright() as pw:
        br = await pw.chromium.launch()
        ONLY = [x for x in os.environ.get('ONLY', '').split(',') if x]
        for nm, hh, kind in JOBS:
            if ONLY and not any(nm.startswith(o) for o in ONLY): continue
            p = await br.new_page(viewport=dict(width=1080, height=H), device_scale_factor=1)
            f = f'{OUT}/{nm}.html'; open(f, 'w').write(hh)
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(400)
            ov = await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth]")
            assert ov == [H, 1080], (nm, ov)
            print(nm, await p.evaluate(CHK[kind]))
            png = await p.screenshot(); await p.close()
            Image.open(io.BytesIO(png)).convert('RGB').save(f'{DEST}/{nm}.jpg', quality=95, subsampling=0)
        await br.close()
    old = json.load(open(os.path.join(HERE, 'tekst_r4.json'))); old.update(TEXT)
    json.dump(old, open(os.path.join(HERE, 'tekst_r4.json'), 'w'), ensure_ascii=False, indent=1)

asyncio.run(main())

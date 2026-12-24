# Statics-agent run 9 (25-12-2026): de drie winnende verhalen (NL beste vriend, DE situationship "sweetest", UK situationship "problem")
# in vier beeldvormen die lang lopen bij grote merken (Ad Library GB, 25-12, filter image_and_meme):
#  A wervingsbericht (BetterMe 4931239017103638, 29-9; ook Calm)   B tekstmuur met gemarkeerde woorden (Calm 1641111161133996, 30-9)
#  C tegels "herken je dit" (BetterMe MH 1928975185217143, 11-9)    D kop + stukje rapport + knop (Flo 2688687444919084, Noom 2368387880316057)
# Elk verhaal in de taal van zijn eigen winnaar. Geen AI-beeld. Draaien: python3 gen.py
import os, json, asyncio, io, html
from PIL import Image, ImageDraw, ImageFont
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
DIRN = '2026-12-25-winnaars-nieuwe-vormen'; DEST = os.path.join(REPO, DIRN); os.makedirs(DEST, exist_ok=True)
E = lambda s: html.escape(s, quote=False)
BASE = "*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden;font-family:'Inter','Noto Color Emoji',sans-serif}.serif{font-family:'Caladea','DejaVu Serif',serif}" \
 ".ol{position:relative;display:inline-block;width:52px;height:52px;border-radius:50%;background:#fff;box-shadow:0 4px 14px rgba(0,0,0,.2);flex:none}.ol:before,.ol:after{content:'';position:absolute;top:32%;width:13%;height:30%;border-radius:50%;background:#17181C}.ol:before{left:31%}.ol:after{right:31%}" \
 ".ol i{position:absolute;top:60%;width:17%;height:11%;border-radius:50%;background:#FFB3C7}.ol i:first-child{left:13%}.ol i:last-child{right:13%}.wm{display:flex;align-items:center;gap:12px;font-size:30px;font-weight:800}mark{background:#FFE14D;color:#17181C;padding:1px 8px;border-radius:6px;-webkit-box-decoration-break:clone;box-decoration-break:clone}"
WM = '<div class="wm"><span class="ol"><i></i><i></i></span><span>What Ollie Thinks</span></div>'
def doc(css, body): return f'<!doctype html><html><head><meta charset="utf-8"><style>{BASE}{css}</style></head><body>{body}</body></html>'

def notice(head, lines, cta, bg, pat):
    css = f"body{{background:{bg};padding:44px}}.fr{{height:100%;border:5px solid #17181C;border-radius:6px;padding:70px 70px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;color:#17181C;background-image:{pat}}}" \
          "h1{font-size:74px;font-weight:900;line-height:1.08;letter-spacing:-.01em;text-transform:uppercase}p{font-size:42px;line-height:1.3;font-weight:600;margin-top:44px}p.k{font-weight:800}.c{margin-top:56px;font-size:44px;font-weight:900;text-decoration:underline;text-underline-offset:10px;letter-spacing:.02em}.wm{margin-top:50px}"
    ps = ''.join(f'<p class="{"k" if i == len(lines)-1 else ""}">{E(l)}</p>' for i, l in enumerate(lines))
    return doc(css, f'<div class="fr"><h1>{E(head)}</h1>{ps}<div class="c">{E(cta)}</div>{WM}</div>')

def wall(emoji, paras, bg):
    css = f"body{{background:{bg};color:#fff;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:0 92px}}.e{{font-size:96px;margin-bottom:26px}}p{{font-size:47px;line-height:1.32;font-weight:600;margin-bottom:34px;text-shadow:0 2px 10px rgba(0,0,0,.35)}}p b{{color:#FFE14D;font-weight:800}}p.l{{font-weight:800;font-size:50px}}.wm{{margin-top:14px;color:#fff}}"
    return doc(css, f'<div class="e">{emoji}</div>' + ''.join(f'<p class="{"l" if i == len(paras)-1 else ""}">{p}</p>' for i, p in enumerate(paras)) + WM)

def tiles(head, ts, bar, btn, bg, barbg):
    css = f"body{{background:{bg};padding:64px 56px;color:#fff;display:flex;flex-direction:column}}h1{{font-family:'Caladea','DejaVu Serif',serif;font-size:74px;line-height:1.05;text-transform:uppercase;text-align:center;font-weight:700}}" \
          ".g{margin-top:44px;display:grid;grid-template-columns:repeat(3,1fr);gap:18px}.g div{background:#fff;color:#17181C;border-radius:22px;height:148px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:31px;font-weight:700;line-height:1.18;padding:0 16px}" \
          f".b{{margin-top:36px;background:{barbg};color:#17181C;border-radius:18px;padding:26px 30px;font-size:42px;font-weight:800;line-height:1.2;text-align:center}}.sp{{flex:1}}.f{{display:flex;justify-content:space-between;align-items:center}}.bt{{background:#fff;color:#17181C;font-size:34px;font-weight:800;padding:20px 34px;border-radius:60px}}.wm{{color:#fff}}"
    return doc(css, f'<h1>{E(head)}</h1><div class="g">' + ''.join(f'<div>{E(t)}</div>' for t in ts) + f'</div><div class="b">{E(bar)}</div><div class="sp"></div><div class="f">{WM}<div class="bt">{E(btn)}</div></div>')

def frag(kick, head, card, btn, bg, fg):
    css = f"body{{background:{bg};color:{fg};padding:70px 66px;display:flex;flex-direction:column}}.k{{font-size:28px;font-weight:800;letter-spacing:.15em;opacity:.7}}h1{{font-size:78px;font-weight:800;letter-spacing:-.03em;line-height:1.05;margin-top:16px}}" \
          ".cd{margin-top:44px;background:#17181C;color:#fff;border-radius:34px;padding:40px 44px;box-shadow:0 20px 50px rgba(0,0,0,.28)}.lb{font-size:24px;font-weight:800;letter-spacing:.16em;color:#FFE14D}.ti{font-family:'Caladea','DejaVu Serif',serif;font-size:66px;line-height:1.04;margin-top:14px}.su{font-family:'Caladea',serif;font-style:italic;font-size:36px;color:#B9BCC6;margin-top:8px}" \
          ".bars{margin-top:26px;height:120px;border-radius:8px;background:repeating-linear-gradient(180deg,#3A3D47 0 24px,transparent 24px 46px)}.rw{display:flex;align-items:baseline;gap:22px;margin-top:22px;border-top:2px solid #2C2E36;padding-top:20px}.rw b{font-size:60px;font-weight:800;color:#FFE14D;min-width:230px}.rw span{font-size:33px;line-height:1.2}" \
          ".hl{margin-top:24px;font-size:38px;font-weight:700;line-height:1.25}svg{display:block;margin-top:20px}.sp{flex:1}.f{display:flex;justify-content:space-between;align-items:center}.bt{background:#17181C;color:#fff;font-size:36px;font-weight:800;padding:24px 40px;border-radius:60px}"
    return doc(css, f'<div class="k">{E(kick)}</div><h1>{E(head)}</h1><div class="cd">{card}</div><div class="sp"></div><div class="f">{WM}<div class="bt">{E(btn)}</div></div>')

A = {}
def add(k, land, verhaal, vorm, bron, h, lines): A[k] = dict(land=land, verhaal=verhaal, vorm=vorm, bron=bron, html=h, lines=lines)
DOTS = "radial-gradient(rgba(255,255,255,.55) 2px,transparent 3px)"
# ---------- A wervingsbericht ----------
add('A1_BF_oproep_NL', 'NL', 'NL beste vriend', 'wervingsbericht', 'BetterMe 4931239017103638',
    notice('We zoeken vrouwen met een beste vriend die zegt: “gewoon vrienden”', ['Upload jullie chat. Ollie leest elk bericht.', 'Het duurt een paar minuten. De preview is gratis.', 'Zes jaar chat zegt iets anders.'], 'TIK OM TE BEGINNEN', '#FFD84D', DOTS + ';background-size:38px 38px'),
    ['WE ZOEKEN VROUWEN MET EEN BESTE VRIEND DIE ZEGT: “GEWOON VRIENDEN”', 'Upload jullie chat. Ollie leest elk bericht.', 'Het duurt een paar minuten. De preview is gratis.', 'Zes jaar chat zegt iets anders.', 'TIK OM TE BEGINNEN', 'What Ollie Thinks'])
add('A2_SIT_aufruf_DE', 'DE', 'DE situationship sweetest', 'wervingsbericht', 'BetterMe 4931239017103638',
    notice('Wir suchen Frauen, deren Situationship immer dann süß wird, wenn sie auf Abstand gehen', ['Lade euren Chat hoch. Ollie liest jede Nachricht.', 'Das dauert ein paar Minuten. Die Vorschau ist kostenlos.', 'Er ist nicht liebevoll. Er hat Angst, die Option zu verlieren.'], 'TIPPEN UND STARTEN', '#BFE3FF', DOTS + ';background-size:38px 38px'),
    ['WIR SUCHEN FRAUEN, DEREN SITUATIONSHIP IMMER DANN SÜSS WIRD, WENN SIE AUF ABSTAND GEHEN', 'Lade euren Chat hoch. Ollie liest jede Nachricht.', 'Das dauert ein paar Minuten. Die Vorschau ist kostenlos.', 'Er ist nicht liebevoll. Er hat Angst, die Option zu verlieren.', 'TIPPEN UND STARTEN', 'What Ollie Thinks'])
add('A3_SIT_notice_UK', 'UK', 'UK situationship problem', 'wervingsbericht', 'BetterMe 4931239017103638',
    notice('We’re looking for women who want to prove it’s all their situationship’s fault', ['Upload the chat. Ollie reads every message.', 'It takes minutes. The preview is free.', 'Then comes the chapter called “Are you the problem?”'], 'TAP TO START', '#FFC9DD', DOTS + ';background-size:38px 38px'),
    ['WE’RE LOOKING FOR WOMEN WHO WANT TO PROVE IT’S ALL THEIR SITUATIONSHIP’S FAULT', 'Upload the chat. Ollie reads every message.', 'It takes minutes. The preview is free.', 'Then comes the chapter called “Are you the problem?”', 'TAP TO START', 'What Ollie Thinks'])
# ---------- B tekstmuur ----------
add('B1_BF_tekstmuur_NL', 'NL', 'NL beste vriend', 'tekstmuur met gemarkeerde woorden', 'Calm 1641111161133996',
    wall('🫠', ['Je beste vriend zegt <b>“we zijn gewoon vrienden”</b>.', 'Je gelooft hem. Al zes jaar.', 'Ollie las elk bericht. Hij reageert meestal binnen <b>3 minuten</b>. Hij noemde je <b>41 keer “my person”</b>. Zijn berichten <b>halveerden</b> elke keer dat jij iemand datete.', '9 van zijn 10 hints heb jij nooit gezien.', 'Zes jaar chat zegt iets anders. De preview is gratis.'], 'linear-gradient(180deg,#23324F 0%,#5A4A7A 55%,#C7736A 100%)'),
    ['Je beste vriend zegt “we zijn gewoon vrienden”.', 'Je gelooft hem. Al zes jaar.', 'Ollie las elk bericht. Hij reageert meestal binnen 3 minuten. Hij noemde je 41 keer “my person”. Zijn berichten halveerden elke keer dat jij iemand datete.', '9 van zijn 10 hints heb jij nooit gezien.', 'Zes jaar chat zegt iets anders. De preview is gratis.', 'What Ollie Thinks'])
add('B2_SIT_textwand_DE', 'DE', 'DE situationship sweetest', 'tekstmuur met gemarkeerde woorden', 'Calm 1641111161133996',
    wall('💀', ['Er hat 30 mal gesmasht. Und ihr seid <b>immer noch nur ’ne Situationship</b>.', 'Du denkst: Manchmal ist er so süß. Das muss doch was heißen.', 'Ollie hat euren ganzen Chat gelesen. Seine <b>10 süßesten Nachrichten</b> kamen alle in den <b>24 Stunden</b>, nachdem du auf Abstand gegangen bist.', 'Er ist nicht liebevoll. Er hat Angst, die Option zu verlieren.', 'Die Vorschau ist kostenlos.'], 'linear-gradient(180deg,#0E1A2B 0%,#27405E 55%,#8A5A83 100%)'),
    ['Er hat 30 mal gesmasht. Und ihr seid immer noch nur ’ne Situationship.', 'Du denkst: Manchmal ist er so süß. Das muss doch was heißen.', 'Ollie hat euren ganzen Chat gelesen. Seine 10 süßesten Nachrichten kamen alle in den 24 Stunden, nachdem du auf Abstand gegangen bist.', 'Er ist nicht liebevoll. Er hat Angst, die Option zu verlieren.', 'Die Vorschau ist kostenlos.', 'What Ollie Thinks'])
add('B3_SIT_textwall_UK', 'UK', 'UK situationship problem', 'tekstmuur met gemarkeerde woorden', 'Calm 1641111161133996',
    wall('😔', ['You uploaded the chat with your situationship to prove it was <b>all his fault</b>.', 'Seven months of messages. Every late reply. Every “let’s see”.', 'Ollie read every one. Then came the chapter called <b>“Are you the problem?”</b>', 'Ollie’s honest answer <b>wasn’t the one you expected</b>.', 'The preview is free.'], 'linear-gradient(180deg,#2B1B3D 0%,#6B3A6E 55%,#E08A5B 100%)'),
    ['You uploaded the chat with your situationship to prove it was all his fault.', 'Seven months of messages. Every late reply. Every “let’s see”.', 'Ollie read every one. Then came the chapter called “Are you the problem?”', 'Ollie’s honest answer wasn’t the one you expected.', 'The preview is free.', 'What Ollie Thinks'])
# ---------- C tegels ----------
T_NL = ['reageert binnen 3 minuten', 'noemt je “my person”', 'onthoudt wat je één keer zei', 'appt minder als jij iemand date', 'zegt “ik ben blij voor jullie”', 'vraagt hoe je date was', 'appt als eerste goedemorgen', 'zegt “zo app ik met iedereen”', 'noemt je “als een zusje”', 'laat hints vallen', 'wordt stil na je datefoto', 'zegt “gewoon vrienden”']
add('C1_BF_tegels_NL', 'NL', 'NL beste vriend', 'tegels "herken je dit"', 'BetterMe MH 1928975185217143',
    tiles('Als je beste vriend dit doet', T_NL, '…dan zegt zes jaar chat iets anders dan hij.', 'Upload je chat · gratis preview', '#1E5B4F', '#BFE8FF'), ['ALS JE BESTE VRIEND DIT DOET'] + T_NL + ['…dan zegt zes jaar chat iets anders dan hij.', 'What Ollie Thinks', 'Upload je chat · gratis preview'])
T_DE = ['schreibt „du fehlst mir“', '…aber nur, wenn du still bist', 'schickt Herzen nach Funkstille', 'plant nie etwas', 'sagt „mal schauen“', 'meldet sich um 23 Uhr', 'wird süß, wenn du gehst', 'wird kühl, wenn du bleibst', 'liked deine Story sofort', 'antwortet dann drei Tage nicht', 'sagt „ich will dich nicht verlieren“', 'nennt es nie beim Namen']
add('C2_SIT_kacheln_DE', 'DE', 'DE situationship sweetest', 'tegels "herken je dit"', 'BetterMe MH 1928975185217143',
    tiles('Wenn deine Situationship das macht', T_DE, '…dann ist er nicht liebevoll. Er hat Angst, die Option zu verlieren.', 'Chat hochladen · Vorschau kostenlos', '#B3261E', '#BFE8FF'), ['WENN DEINE SITUATIONSHIP DAS MACHT'] + T_DE + ['…dann ist er nicht liebevoll. Er hat Angst, die Option zu verlieren.', 'What Ollie Thinks', 'Chat hochladen · Vorschau kostenlos'])
T_UK = ['said “no worries!”', 'stopped asking what you are', 'replied in seconds', 'waited 3 hours on purpose', 'screenshotted it for the group chat', 'typed it, then deleted it', 'said “i’m fine”', 'counted his reply time', 'turned it into a joke', 'reread the whole chat', 'blamed his job', 'uploaded it to prove it’s him']
add('C3_SIT_tiles_UK', 'UK', 'UK situationship problem', 'tegels "herken je dit"', 'BetterMe MH 1928975185217143',
    tiles('If you’ve done this in your situationship', T_UK, '…there’s a chapter called “Are you the problem?”', 'Upload your chat · free preview', '#3B2A8C', '#FFE14D'), ['IF YOU’VE DONE THIS IN YOUR SITUATIONSHIP'] + T_UK + ['…there’s a chapter called “Are you the problem?”', 'What Ollie Thinks', 'Upload your chat · free preview'])
# ---------- D kop + stukje rapport + knop ----------
add('D1_BF_rapport_NL', 'NL', 'NL beste vriend', 'kop + stukje rapport + knop', 'Flo 2688687444919084 / Noom 2368387880316057',
    frag('JIJ EN JE BESTE VRIEND', 'Hij zegt “gewoon vrienden”. Zes jaar chat zegt iets anders.',
         '<div class="lb">UIT JE RAPPORT</div><div class="rw" style="border:none;margin-top:8px"><b>3 min</b><span>zo snel reageert hij meestal. al zes jaar</span></div><div class="rw"><b>41×</b><span>noemde hij je “my person”</span></div><div class="rw"><b>9 van 10</b><span>hints van hem die jij nooit zag</span></div>',
         'Bekijk je gratis preview', '#F4F1EA', '#17181C'),
    ['JIJ EN JE BESTE VRIEND', 'Hij zegt “gewoon vrienden”. Zes jaar chat zegt iets anders.', 'UIT JE RAPPORT', '3 min', 'zo snel reageert hij meestal. al zes jaar', '41×', 'noemde hij je “my person”', '9 van 10', 'hints van hem die jij nooit zag', 'What Ollie Thinks', 'Bekijk je gratis preview'])
CURVE = '<svg width="880" height="230" viewBox="0 0 880 230"><path d="M0 190 L110 185 L150 60 L200 180 L330 186 L370 48 L420 182 L560 188 L600 40 L650 184 L780 188 L820 54 L880 180" fill="none" stroke="#FFE14D" stroke-width="7" stroke-linejoin="round"/>' + ''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="230" stroke="#6F727D" stroke-width="3" stroke-dasharray="8 8"/><text x="{x-8}" y="226" fill="#B9BCC6" font-size="22" font-family="Inter" text-anchor="end">Abstand</text>' for x in (128, 348, 578, 798)) + '</svg>'
add('D2_SIT_analyse_DE', 'DE', 'DE situationship sweetest', 'kop + stukje rapport + knop', 'Flo 2688687444919084 / Noom 2368387880316057',
    frag('DU UND DEINE SITUATIONSHIP', 'Am süßesten war er, als du Abstand nahmst.',
         '<div class="lb">AUS DEINER ANALYSE</div><div class="ti">Seine süßesten Nachrichten</div>' + CURVE + '<div class="hl">Alle 10 kamen in den 24 Stunden, nachdem du auf Abstand gegangen bist. <mark>Er ist nicht liebevoll. Er hat Angst, die Option zu verlieren.</mark></div>',
         'Kostenlose Vorschau ansehen', '#E9E4F5', '#17181C'),
    ['DU UND DEINE SITUATIONSHIP', 'Am süßesten war er, als du Abstand nahmst.', 'AUS DEINER ANALYSE', 'Seine süßesten Nachrichten', '[grafiek: vier pieken, elk vlak na “Abstand”]', 'Alle 10 kamen in den 24 Stunden, nachdem du auf Abstand gegangen bist. Er ist nicht liebevoll. Er hat Angst, die Option zu verlieren.', 'What Ollie Thinks', 'Kostenlose Vorschau ansehen'])
add('D3_SIT_report_UK', 'UK', 'UK situationship problem', 'kop + stukje rapport + knop', 'Flo 2688687444919084 / Noom 2368387880316057',
    frag('YOU AND YOUR SITUATIONSHIP', 'You uploaded the chat to prove it was all his fault.',
         '<div class="lb">FROM YOUR REPORT · SEVEN MONTHS OF MESSAGES</div><div class="ti">Are you the problem?</div><div class="su">Ollie’s honest answer</div><div class="bars"></div><div class="hl"><mark>It wasn’t the one you expected.</mark></div>',
         'See your free preview', '#DCCBDD', '#17181C'),
    ['YOU AND YOUR SITUATIONSHIP', 'You uploaded the chat to prove it was all his fault.', 'FROM YOUR REPORT · SEVEN MONTHS OF MESSAGES', 'Are you the problem?', 'Ollie’s honest answer', '[grijze balken]', 'It wasn’t the one you expected.', 'What Ollie Thinks', 'See your free preview'])

async def main():
    async with async_playwright() as pw:
        br = await pw.chromium.launch()
        for nm, v in A.items():
            p = await br.new_page(viewport=dict(width=1080, height=1350)); f = f'{OUT}/{nm}.html'; open(f, 'w').write(v['html'])
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(250)
            sh = await p.evaluate("[document.documentElement.scrollHeight,document.documentElement.scrollWidth,Math.round(Math.max(...[...document.querySelectorAll('body *')].map(e=>e.getBoundingClientRect().bottom)))]")
            Image.open(io.BytesIO(await p.screenshot())).convert('RGB').save(os.path.join(DEST, nm + '.jpg'), quality=92); await p.close()
            print(nm, sh, 'TE HOOG' if sh[2] > 1320 else '')
        await br.close()
    json.dump({k: {x: v[x] for x in ('land', 'verhaal', 'vorm', 'bron', 'lines')} for k, v in A.items()}, open(os.path.join(HERE, 'tekst.json'), 'w'), ensure_ascii=False, indent=1)
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30); ks = list(A)
    for r, lab in enumerate(['A wervingsbericht', 'B tekstmuur', 'C tegels', 'D kop + stukje rapport']):
        w, h, pad, top = 600, 750, 14, 52; im = Image.new('RGB', (pad + (w + pad) * 3, top + h + pad), '#111'); d = ImageDraw.Draw(im)
        for i, k in enumerate(ks[r * 3:r * 3 + 3]):
            x = pad + i * (w + pad); im.paste(Image.open(os.path.join(DEST, k + '.jpg')).resize((w, h), Image.LANCZOS), (x, top)); d.text((x + 4, 9), f"{k[:2]} · {A[k]['land']} · {lab[2:]}", font=f, fill='#FFE14D')
        im.save(os.path.join(DEST, f'overzicht_{lab[0]}.jpg'), quality=88)
asyncio.run(main())

# NL BF statics 8-12 (beste vriend, "is hij echt alleen een vriend?"): reddit, brief, warning,
# kaart op kleurverloop, lockscreen en drie WhatsApp-chats met kaart. De notitielijst en de compare-kaart
# van de set zijn de bestaande beelden 2026-12-02-nl/NL_2_notes_bestevriend.jpg en NL_3_compare_bestevriend.jpg.
# Draaien: python3 gen.py [map voor html]  (schrijft png's naar ../../2026-12-08-nl-bf)
import html, os, sys, asyncio
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__))
GEN = os.path.dirname(HERE)
REPO = os.path.dirname(GEN)
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out')
DEST = os.path.join(REPO, '2026-12-08-nl-bf')
os.makedirs(OUT, exist_ok=True); os.makedirs(DEST, exist_ok=True)
D = '2026-12-08'
J = {}

s = open(f'{GEN}/uitleg/genI_reddit.py').read()
rd = {}; exec(s.split('\nV = [')[0].replace("OUT = '/home/claude/pools1124/I'", f"OUT = '{OUT}'") + '\ndef page' + s.split('\ndef page')[1].split('\njobs = []')[0], rd)
rd['END'] = "Ik wist niet dat dit allemaal in onze chat stond. De preview is gratis, kijk er alsjeblieft naar als je echt de waarheid wilt weten."
rd['NOTE'] = "Gedramatiseerd voorbeeld. Jouw rapport is gebaseerd op je eigen chat."
src = open(f'{GEN}/uitleg/gen_apology_warning_lock.py').read().split('V = {}')[0]
aw = {}; exec(src.replace("OUT = '/home/claude/batch1109/v2'", f"OUT = '{OUT}/_unused'"), aw)
wsrc = open(f'{GEN}/de_mix/gen.py').read().split("\nADS = {")[0]
w = {}; exec(wsrc.replace("OUT = '/home/claude/de_mix'", f"OUT = '{OUT}/_unused2'"), w)

# 1 reddit-post
h = rd['page'](
    "Ik heb 6 jaar chat met mijn beste vriend geüpload op een website die whatolliethinks.com heet, omdat iedereen zegt dat hij me leuk vindt. Ik wist zeker dat ze ongelijk hadden.",
    ["De hints die hij gaf: 11. De hints die ik zag: 2.",
     "Elke keer dat ik iemand leerde kennen, appte hij half zo veel. Zodra het uit was, kwam alles gewoon weer terug.",
     "De rol die ik dacht te spelen: zijn beste vriendin. De rol die ik echt speel: degene aan wie hij alles als eerste vertelt.",
     "Ollies conclusie over wat hij voelt: voor hem is dit geen vriendschap. Dat zag ik niet aankomen.",
     "Ollies belangrijkste bevinding: hij zegt het al jaren op elke manier, behalve hardop."])
J[f'BF_reddit_bestevriend_v2_NL_{D}'] = h.replace('font-size:46px', 'font-size:44px').replace('gap:28px;font-size:33px', 'gap:22px;font-size:31px')

# 2 apology-brief
J[f'BF_apology_bestevriend_v2_NL_{D}'] = aw['apology']("We zijn je beste vriend een officieel excuus verschuldigd",
    ["Je uploadde de chat om te bewijzen dat jullie gewoon vrienden zijn. Zes jaar aan berichten.",
     "Ollie las ze allemaal. Toen kwam het hoofdstuk “Wat hij je probeerde te vertellen”."],
    "11 hints. Jij zag er 2. De preview is gratis.", "Sorry (not sorry),", 1350)

# 3 warning
J[f'BF_warning_v2_NL_{D}'] = aw['warning']("WAARSCHUWING", "Bijwerkingen als je Ollie de chat met je beste vriend laat lezen:",
    ["Zien wat hij echt voor je voelt", "De hints tellen die jij hebt gemist", "Niet meer elk appje ontleden met je vriendinnen",
     "Je niet meer afvragen wat hij bedoelde", "Precies weten wat je hem nu moet sturen"],
    "Ollie leest elk bericht. Aan “we zijn gewoon vrienden” doet hij niet.", 1350).replace('.t{font-size:110px', '.t{font-size:74px')

# 4 kaart op kleurverloop
J[f'BF_card_gewoonvrienden_NL_{D}'] = '''<!doctype html><html><head><meta charset="utf-8"><style>
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden;font-family:'Inter','Noto Color Emoji',sans-serif}
body{background:radial-gradient(90% 70% at 85% 80%,#FFC233 0%,#FF8A2A 38%,#FF4F4F 72%,#FF3D6E 100%);display:flex;align-items:center;justify-content:center}
.t{color:#fff;font-weight:800;font-size:72px;line-height:1.18;letter-spacing:-.02em;text-align:center;padding:0 100px;text-shadow:0 2px 14px rgba(160,40,0,.18)}
.t p+p{margin-top:86px}
</style></head><body><div class="t"><p>hij zei "we zijn gewoon vrienden" dus gaf ik een AI al onze 9.000 berichten voor een second opinion.</p><p>de AI zei: meid.</p></div></body></html>'''

# 5 lockscreen. 8 december 2026 is een dinsdag.
J[f'BF_lock_v2_NL_{D}'] = aw['lock']("23:47", "dinsdag 8 december", "Hij", "2 min geleden", "haha je bent echt mijn beste vriendin",
    "Ik heb alle 9.000 berichten gelezen. Voor hem is dit geen vriendschap. Wil je zien waarom?", 1350).replace('>now<', '>nu<')

# 6-8 WhatsApp-chats met kaart
CAP = "mijn beste vriend vindt me leuk 😭"
V = [
 ('lovemeter', 'Daan', 'D', 'niet boos worden. een ai heeft onze chat gelezen', 'Wie is er verliefder?',
  'Daan 81%. Jij 19%. Hij zegt het al twee jaar op elke manier, behalve hardop.',
  'Dit is geen vriendschapsscore. Hij wil jou.', '81%?? klopt dat', 'eerlijk gezegd... ja', '23:52'),
 ('hints', 'Thijs', 'T', 'ik heb onze hele chat in een ai gezet', 'Wat Thijs je probeerde te vertellen',
  '11 hints gegeven. 2 gezien. 9 keer maakte hij een grap over je dates.',
  'Het waren nooit grappen. Hij wil jou.', 'dus de ai denkt dat je me leuk vindt. klopt dat?', 'eerlijk gezegd... ja, klopt', '23:14'),
 ('onthoudt', 'Ruben', 'R', 'een ai heeft net 3 jaar van ons gelezen', 'Wat Ruben onthoudt',
  '14 keer kwam hij terug op iets wat jij maar één keer had gezegd. Jij deed dat 3 keer bij hem.',
  'Zo goed luistert een vriend niet. Hij wil jou.', 'onthoud je dat echt allemaal??', 'ja. alles wat jij zegt. is dat raar', '22:08'),
]
for k, name, ini, op, hd, body, hl, q, a, t in V:
    hh = w['wa'](name, ini, [('me', op, t), ('card', hd, body, hl), ('me', q, t), ('them', a, t)], caption=CAP).replace('<div>Nachricht</div>', '<div>Bericht</div>')
    J[f'BF_chat_{k}_NL_{D}'] = hh

from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        p = await b.new_page(viewport=dict(width=1080, height=1350), device_scale_factor=1)
        for k, hh in J.items():
            f = f'{OUT}/{k}.html'; open(f, 'w').write(hh)
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
            ov = await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth]")
            print(k, 'scroll', ov)
            await p.screenshot(path=f'{DEST}/{k}.png')
        await b.close()
asyncio.run(main())

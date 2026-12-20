# NL 21-12 "SIT opvolgers": SIT_reddit_40days_NL_2026-12-21
# Getrouwe Nederlandse vertaling van UK-winnaar SIT_reddit_40days_UK_2026-12-05 (reddit/en_rd0_4x5.png; 3 bestellingen op EUR 9,77).
# Zelfde reddit-look als SIT_reddit_letssee_NL (uitleg/genI_reddit.py: page). Alle getallen gelijk aan de UK-winnaar.
# Geen regel "gedramatiseerd voorbeeld", geen sterren; slotregel met "Gratis preview." vet. Knoppen Vote/Comment/Share net als letssee NL.
# Lettergrootte iets kleiner dan letssee, omdat deze post (net als de UK-versie) twee keer zoveel tekst heeft.
# Draaien: python3 gen_40days_nl.py [map voor html]  (schrijft jpg naar ../../2026-12-21-de-nl-sit-opvolgers)
import html, os, sys, asyncio, io
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__)); GEN = os.path.dirname(HERE); REPO = os.path.dirname(GEN)
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out')
DEST = os.path.join(REPO, '2026-12-21-de-nl-sit-opvolgers')
os.makedirs(OUT, exist_ok=True); os.makedirs(DEST, exist_ok=True)

s = open(f'{GEN}/uitleg/genI_reddit.py').read()
rd = {}; exec(s.split('\nV = [')[0].replace("OUT = '/home/claude/pools1124/I'", f"OUT = '{OUT}'") + '\ndef page' + s.split('\ndef page')[1].split('\njobs = []')[0], rd)

NAME = 'SIT_reddit_40days_NL'
TITLE = ("Wow. Ik heb mijn chat met de jongen met wie ik date geüpload op een site die whatolliethinks.com heet, "
         "en had in 5 minuten meer duidelijkheid dan na 40 dagen piekeren.")
PARAS = [
 "Onze matchscore: 71/100. De meeste stellen halen 58. Chemie 84, humor 88, communicatie 52.",
 "De rol die ik dacht te spelen: degene die nergens mee zit. De rol die ik echt speel: degene die het ritme erin houdt. Ik begin 33 gesprekken, hij 16.",
 "Toen ik vroeg wat we zijn, zei hij: “Waarom moet het een naam hebben?” Ik las dat als “hij wil niet dat het serieus wordt” en schreef “laat maar”. "
 "Het liet me zien wat hij bedoelde: “het is goed zo, maak me niet bang dat ik het kapotmaak”. Twee dagen later kocht hij een treinkaartje.",
 "Red flag: ik trek mijn eigen vragen weer in. Green flag: ik kom erop terug en geef het toe. Het telde de hints die ik miste (hij gaf er 4, ik zag er 2), "
 "wie er sorry zegt (hij 22 keer, ik 2 keer) en de verwijderde berichten (0, bij ons allebei). Droog appen: 2% ik, 1% hij.",
 "Daarna “Zo laat je het werken”: 3 stappen, en waar het misgaat. Over zes maanden: 62% samen.",
]
END = "Ik had geen idee dat dit allemaal in onze chat stond. Gratis preview. Check het echt even als je de waarheid wilt weten."
rd['END'] = END; rd['NOTE'] = ''
h = rd['page'](TITLE, PARAS)
h = (h.replace('h1{font-size:46px', 'h1{font-size:40px')
      .replace('.b{margin-top:26px;display:flex;flex-direction:column;gap:28px;font-size:33px;line-height:1.36',
               '.b{margin-top:20px;display:flex;flex-direction:column;gap:20px;font-size:28.5px;line-height:1.32'))
a = E('Gratis preview.'); assert h.count(a) == 1
h = h.replace(a, f'<b style="font-weight:700;color:#17181C;white-space:nowrap">{a}</b>')

from playwright.async_api import async_playwright
from PIL import Image
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        p = await b.new_page(viewport=dict(width=1080, height=1350), device_scale_factor=1)
        f = f'{OUT}/{NAME}.html'; open(f, 'w').write(h)
        await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
        ov = await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth]")
        assert ov == [1350, 1080], ov
        gap = await p.evaluate("document.querySelector('.f').getBoundingClientRect().top - document.querySelector('.n').getBoundingClientRect().bottom")
        print(NAME, 'ruimte boven de knoppen', round(gap)); assert gap >= 30
        png = await p.screenshot()
        Image.open(io.BytesIO(png)).convert('RGB').save(f'{DEST}/{NAME}.jpg', quality=95, subsampling=0)
        await b.close()
asyncio.run(main())
print('\n'.join([TITLE] + PARAS + [END, 'Vote · Comment · Share']))

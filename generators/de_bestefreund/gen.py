# DE 23-12 "beste Freund NL-winner (4)": land-test van de NL-winner 2026-12-02_NL_compare_bestevriend
# (120252679460430354; looptijd €157,81 Meta, 16 orders / €253,87 Shopify _first_ad_id, ROAS 1,61; stand 21-12).
# Kringloop: een land-test met één echte winnaar = 3 tot 5 varianten van die winnaar, één variabele per variant.
#   V1 exact: 1-op-1 vertaling van het winnaarsbeeld (zelfde compare-kaart, zelfde 4 citaten, zelfde 4 bevindingen).
#   V2-V4: alleen de kopregel bovenaan anders; elke kop is een bevinding van de winnaar zelf, in zijn eigen woorden.
# Bron van de look: generators/top10/out/c8.html (EN-origineel 2026-11-29_T10_US_8_compare_bestfriend), via generators/nl/gen.py (NL-winnaar).
# Enige vormafwijking t.o.v. de NL-winnaar: het watermerk is de echte Ollie (witte bal, ogen, wangen) i.p.v. de zwarte bal
# (Ivars regel "Ollie ziet eruit als Ollie"; zelfde tekening als sit_opvolgers_nlde ronde 3). Geen AI-beeld.
# Draaien: python3 gen.py  -> schrijft 4 jpg's (1080x1350) naar ../../2026-12-23-de-bestefreund/
import html, os, io, asyncio, json
from PIL import Image
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__)); GEN = os.path.dirname(HERE); REPO = os.path.dirname(GEN)
OUT = os.path.join(HERE, 'out'); DEST = os.path.join(REPO, '2026-12-23-de-bestefreund')
os.makedirs(OUT, exist_ok=True); os.makedirs(DEST, exist_ok=True)
C8 = open(f'{GEN}/top10/out/c8.html').read()

OLCSS = (".ol{display:inline-flex;flex:none;border-radius:50%;background:#fff;border:2px solid #d9d2c6;align-items:center;justify-content:center;gap:16%;position:relative;vertical-align:middle}"
         ".ol i{width:13%;height:30%;border-radius:50%;background:#1d1a17;display:block;margin-top:-6%}"
         ".ol:before,.ol:after{content:'';position:absolute;bottom:26%;width:16%;height:10%;border-radius:50%;background:#f6a9b4}.ol:before{left:14%}.ol:after{right:14%}")

# (EN-bron, NL-winnaar, DE) per regel op het beeld; dezelfde volgorde als in c8.html
LEFT_T = ('WHAT HE SAYS', 'WAT HIJ ZEGT', 'WAS ER SAGT')
RIGHT_T = ('WHAT THE CHAT SAYS', 'WAT DE CHAT ZEGT', 'WAS DER CHAT SAGT')
QUOTES = [("“we're just friends”", '“we zijn gewoon vrienden”', '„wir sind nur Freunde“'),
          ('“i text everyone like this”', '“zo app ik met iedereen”', '„ich schreib mit allen so“'),
          ("“you're like a sister to me”", '“je bent als een zusje voor me”', '„du bist wie eine Schwester für mich“'),
          ("“i'm happy for you two”", '“ik ben blij voor jullie”', '„ich freu mich für euch“')]
STATS = [(('3 min', 'his median reply time. for six years'), ('3 min', 'zo snel reageert hij meestal. al zes jaar'), ('3 Min.', 'so schnell antwortet er meistens – seit sechs Jahren')),
         (('41×', 'he called you “my person”'), ('41×', 'noemde hij je “my person”'), ('41×', 'nannte er dich „my person“')),
         (('½', 'his messages dropped by half every time you dated someone'), ('½', 'zijn berichten halveerden elke keer dat jij iemand datete'), ('½', 'seine Nachrichten halbierten sich jedes Mal, wenn du jemanden gedatet hast')),
         (('9 of 10', 'hints he dropped that you never noticed'), ('9 van 10', 'hints van hem die jij nooit zag'), ('9 von 10', 'Hinweise von ihm, die du nie gesehen hast'))]
FOOT = ('Free preview · ⭐ 4.7 stars', 'Gratis preview · ⭐ 4,7 sterren', 'Kostenlose Vorschau · ⭐ 4,7 Sterne')

# kopregels: (EN-bron of None, NL-bron, DE)
ADS = {
 'BF_compare_nurfreunde_DE_2026-12-23': ('He says “just friends”. Six years of chat disagree.',
     'Hij zegt “gewoon vrienden”. Zes jaar chat zegt iets anders.', 'Er sagt „nur Freunde“. Sechs Jahre Chat sagen etwas anderes.'),
 'BF_compare_nurfreunde_h41_DE_2026-12-23': ('he called you “my person” (41×)',
     'noemde hij je “my person” (41×)', '41-mal nannte er dich „my person“.'),
 'BF_compare_nurfreunde_h9von10_DE_2026-12-23': ('9 of 10 hints he dropped that you never noticed',
     '9 van 10 hints van hem die jij nooit zag', '9 von 10 Hinweisen von ihm hast du nie gesehen.'),
 'BF_compare_nurfreunde_hhalb_DE_2026-12-23': ('his messages dropped by half every time you dated someone',
     'zijn berichten halveerden elke keer dat jij iemand datete', 'Jedes Mal, wenn du jemanden gedatet hast, halbierten sich seine Nachrichten.'),
}

def build(hd):
    head = C8.split('<div class="hd">')[0].replace('</style>', OLCSS + '</style>', 1)
    q = ''.join(f'<div class="q">{E(d)}</div>' for _, _, d in QUOTES)
    st = ''.join(f'<div class="s"><b>{E(d[0])}</b><span>{E(d[1])}</span></div>' for _, _, d in STATS)
    return head + f'''<div class="hd" id="hd">{E(hd)}</div>
<div class="cols"><div class="col l"><div class="ct">{E(LEFT_T[2])}</div>{q}</div>
<div class="col r"><div class="ct">{E(RIGHT_T[2])}</div>{st}</div></div>
<div class="ft"><div class="wm"><span class="ol" style="width:44px;height:44px"><i></i><i></i></span><span>What <b>Ollie</b> Thinks</span></div><span>{E(FOOT[2])}</span></div>'''

def alltext(hd):
    L = [hd, LEFT_T[2]] + [d for _, _, d in QUOTES] + [RIGHT_T[2]]
    for _, _, d in STATS: L += [d[0], d[1]]
    return '\n'.join(L + ['What Ollie Thinks', FOOT[2]])

async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); p = await b.new_page(viewport=dict(width=1080, height=1350))
        meta = {}
        for k, (_, _, hd) in ADS.items():
            h = build(hd); f = f'{OUT}/{k}.html'; open(f, 'w').write(h)
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
            # kop krimpt alleen als hij anders de kolommen over de voetregel duwt (zelfde opbouw als c8)
            fs = 80
            while True:
                gap = await p.evaluate("document.querySelector('.ft').getBoundingClientRect().top - document.querySelector('.cols').getBoundingClientRect().bottom")
                if gap >= 24 or fs <= 56: break
                fs -= 2; await p.evaluate(f"document.getElementById('hd').style.fontSize='{fs}px'")
            # korte kop: kolommen vullen de vrije ruimte tot 27 px boven de voetregel (geen lege band)
            extra = max(0, round(gap) - 27)
            if extra:
                h = h.replace('</style>', '.col{height:%dpx}</style>' % (900 + extra), 1)
            if fs != 80 or extra:
                h = h.replace('<div class="hd" id="hd">', f'<div class="hd" id="hd" style="font-size:{fs}px">'); open(f, 'w').write(h)
                await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
            over = await p.evaluate("[...document.querySelectorAll('.col,.q,.s')].map(c=>c.scrollHeight-c.clientHeight).filter(x=>x>0)")
            gap = await p.evaluate("document.querySelector('.ft').getBoundingClientRect().top - document.querySelector('.cols').getBoundingClientRect().bottom")
            sc = await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth]")
            lines = await p.evaluate("Math.round(document.getElementById('hd').getBoundingClientRect().height/parseFloat(getComputedStyle(document.getElementById('hd')).lineHeight))")
            print(k, 'kop', fs, 'px', '| ruimte boven voetregel', round(gap), '| overloop', over, '| scroll', sc)
            assert not over and gap >= 10 and sc == [1350, 1080]
            png = await p.screenshot()
            Image.open(io.BytesIO(png)).convert('RGB').save(f'{DEST}/{k}.jpg', quality=95, subsampling=0)
            meta[k] = dict(hook=hd, font=fs, all_text_on_image=alltext(hd))
        json.dump(meta, open(f'{HERE}/meta.json', 'w'), ensure_ascii=False, indent=1)
        await b.close()
asyncio.run(main())

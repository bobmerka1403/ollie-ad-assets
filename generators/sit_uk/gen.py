# UK SIT statics 5-12: compare v2, notitielijst v2, warning situationship.
# Draaien vanuit deze map: python3 gen.py  (schrijft html + png naar ../../2026-12-05-sit en /tmp-achtige OUT)
import html, json, os, re, sys, asyncio
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__))
GEN = os.path.dirname(HERE)
REPO = os.path.dirname(GEN)
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out')
os.makedirs(OUT, exist_ok=True)
D = '2026-12-05'
J = {}

# 1 compare-kaart v2: geen "14 vs 2 dates" meer (ziet ze zelf)
c = open(f'{GEN}/top10/out/c8.html').read()
head = c.split('<div class="hd">')[0]
J[f'SIT_compare_situationship_v2_UK_{D}'] = head + '''<div class="hd">He says “let’s see where it goes”. Eight months of chat disagree.</div>
<div class="cols"><div class="col l"><div class="ct">WHAT HE SAYS</div>
<div class="q">“let’s see where it goes”</div><div class="q">“why do we need a label”</div><div class="q">“we should go away sometime”</div><div class="q">“you know i like you”</div></div>
<div class="col r"><div class="ct">WHAT THE CHAT SAYS</div>
<div class="s"><b>23×</b><span>he said “let’s see where it goes”. he never said where</span></div>
<div class="s"><b>0×</b><span>either of you said what you are</span></div>
<div class="s"><b>4×</b><span>he used “we”. all about trips he never booked</span></div>
<div class="s"><b>10 of 10</b><span>his sweetest texts came within a day of you pulling away</span></div></div></div>
<div class="ft"><div class="wm"><i></i><span>What <b>Ollie</b> Thinks</span></div><span>Free preview · ⭐ 4.7 stars</span></div>'''

# 2 warning situationship (skelet van de warning-winner / EX_warning v2)
src = open(f'{GEN}/uitleg/gen_apology_warning_lock.py').read().split('V = {}')[0]
n2 = {}; exec(src.replace("OUT = '/home/claude/batch1109/v2'", f"OUT = '{OUT}/_unused'"), n2)
J[f'SIT_warning_UK_{D}'] = n2['warning']("WARNING", "Side effects of letting Ollie read your situationship chat:",
    ["Finding out what you actually are", "Seeing who’s more in love, in %", "No more rereading his texts at 3am",
     "No more screenshots to the group chat", "Knowing exactly what to text him next"],
    "Ollie reads every message. He does not do “let’s see where it goes”.", 1350)

# 3 notitielijst v2: reactietijd-regel vervangen (ziet ze zelf)
ns = {}
g = open(f'{GEN}/notes2/gen.py').read().split('for slug,(date,title,items,end)')[0]
exec(g, ns)
date, title, items, end = ns['ADS']['4_situationship']
old = 'at 11pm he replies in 40 seconds. at 2pm it takes him 6 hours'
assert items[1] == old
items = list(items); items[1] = 'he said "we" 4 times in 5 months. all 4 were about trips he never booked'
li = ''.join(f'<li>{E(i)}</li>' for i in items)
J[f'SIT_notes_situationship_v2_UK_{D}'] = f'<!doctype html><html style="--k:1;--p:1"><head><meta charset="utf-8"><style>{ns["CSS"]}</style></head><body><div class="d">{E(date)}</div><h1>{E(title)}</h1><ul>{li}</ul><div class="end" id="end">{E(end)}<span class="cur"></span></div></body></html>'

from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        p = await b.new_page(viewport=dict(width=1080, height=1350), device_scale_factor=1)
        for k, h in J.items():
            f = f'{OUT}/{k}.html'; open(f, 'w').write(h)
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
            if '_notes_' in k:
                kk, pp = 1.0, 1.0
                for _ in range(40):
                    bot = await p.evaluate("document.getElementById('end').getBoundingClientRect().bottom")
                    if bot <= 1262: break
                    if pp > 0.62: pp -= 0.08
                    else: kk -= 0.02
                    await p.evaluate("([k,pp])=>{document.documentElement.style.setProperty('--k',k);document.documentElement.style.setProperty('--p',pp)}", [kk, pp])
                print(k, 'k', round(kk, 2), 'p', round(pp, 2), 'bottom', round(bot))
            ov = await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth]")
            print(k, 'scroll', ov)
            await p.screenshot(path=f'{REPO}/2026-12-05-sit/{k}.png')
        await b.close()
asyncio.run(main())

# SIT3 lockscreens met een nieuwe startdatum (18-12 avond): UK en NL, start zondag 20 december 2026.
# Zelfde beeld en tekst als SIT3_lock_UK_2026-12-12 en SIT3_lock_NL_2026-12-13 (generators/sit3_uk en sit3_nl); alleen de datumregel is anders.
# Bij een latere start: START aanpassen; de weekdag wordt uit de datum berekend, niet getypt.
# Draaien: python3 gen.py [map voor html]  (schrijft SIT3_lock_UK_<datum>.png en SIT3_lock_NL_<datum>.png naar ../../2026-12-20-sit3)
import html, os, sys, asyncio, datetime
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__)); GEN = os.path.dirname(HERE); REPO = os.path.dirname(GEN)
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
START = datetime.date(2026, 12, 20)
assert START.weekday() == 6  # zondag
DEST = os.path.join(REPO, '2026-12-20-sit3'); os.makedirs(DEST, exist_ok=True)
FOTO = os.path.join(REPO, '2026-12-12-sit-uk', 'foto')
D = START.isoformat()
EN_D = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']; NL_D = ['maandag', 'dinsdag', 'woensdag', 'donderdag', 'vrijdag', 'zaterdag', 'zondag']
EN_M = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
NL_M = ['januari', 'februari', 'maart', 'april', 'mei', 'juni', 'juli', 'augustus', 'september', 'oktober', 'november', 'december']
DT = {'UK': f'{EN_D[START.weekday()]} {START.day} {EN_M[START.month - 1]}', 'NL': f'{NL_D[START.weekday()]} {START.day} {NL_M[START.month - 1]}'}
BASE = "*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden;font-family:'Inter','Noto Color Emoji',sans-serif;-webkit-font-smoothing:antialiased}body{position:relative}"
OLLIE = '<div class="ol"></div>'
OLCSS = ".ol{width:76px;height:76px;border-radius:50%;background:#111;display:flex;align-items:center;justify-content:center;gap:12px;flex:none}.ol:before,.ol:after{content:'';width:11px;height:25px;border-radius:6px;background:#fff}"
CSS = f'''body{{background:#000;color:#fff}}img{{position:absolute;inset:-30px;width:1140px;height:1410px;object-fit:cover;filter:blur(7px) brightness(.62) saturate(1.1)}}
.w{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center}}
.dt{{margin-top:120px;font-size:44px;font-weight:600;opacity:.95}}.tm{{font-size:250px;font-weight:300;line-height:1;letter-spacing:-.03em;margin-top:6px}}
.ns{{position:absolute;left:44px;right:44px;top:560px;display:flex;flex-direction:column;gap:18px}}
.n{{background:rgba(245,245,245,.24);backdrop-filter:blur(30px);border-radius:40px;padding:30px 34px;display:flex;gap:26px;align-items:flex-start}}
.ic{{width:92px;height:92px;border-radius:22px;flex:none;display:flex;align-items:center;justify-content:center;font-size:50px}}.wa{{background:#25d366}}{OLCSS}.ol{{width:92px;height:92px;border-radius:22px;gap:14px}}.ol:before,.ol:after{{width:13px;height:30px}}
.n b{{font-size:38px;display:block;margin-bottom:6px}}.n p{{font-size:38px;line-height:1.28}}.n small{{margin-left:auto;font-size:30px;opacity:.75;white-space:nowrap}}.tx{{flex:1}}.hd{{display:flex}}
.bt{{position:absolute;left:0;right:0;bottom:70px;text-align:center;font-size:36px;font-weight:700}}'''
T = {
 'UK': dict(him='Him', ago='2m ago', msg='miss you x', now='now', foot='Free preview · ⭐ 4.7 stars',
            ollie='I’ve read all 8 months. I’ve worked out the odds that you two are still together in 6 months. It’s a number. Want to see it?'),
 'NL': dict(him='Daan', ago='2 min geleden', msg='mis je x', now='nu', foot='Gratis preview · ⭐ 4,7 sterren',
            ollie='Ik heb alle 8 maanden gelezen. Ik heb uitgerekend hoe groot de kans is dat jullie over 6 maanden nog samen zijn. Het is een getal. Wil je het zien?'),
}
def page(c):
    t = T[c]
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}{CSS}</style></head><body><img src="file://{FOTO}/bar.png"><div class="w"><div class="dt">{DT[c]}</div><div class="tm">01:14</div></div>
<div class="ns"><div class="n"><div class="ic wa">💬</div><div class="tx"><div class="hd"><b>{t['him']}</b><small>{t['ago']}</small></div><p>{t['msg']}</p></div></div>
<div class="n">{OLLIE}<div class="tx"><div class="hd"><b>Ollie</b><small>{t['now']}</small></div><p>{t['ollie']}</p></div></div></div>
<div class="bt">{E(t['foot'])} · whatolliethinks.com</div></body></html>'''

from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        p = await b.new_page(viewport=dict(width=1080, height=1350), device_scale_factor=1)
        for c in T:
            k = f'SIT3_lock_{c}_{D}'; f = f'{OUT}/{k}.html'; open(f, 'w').write(page(c))
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
            ov = await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth]")
            bot = await p.evaluate("Math.max(...[...document.body.querySelectorAll('*:not(img)')].map(e=>e.getBoundingClientRect().bottom))")
            if ov != [1350, 1080] or bot > 1350: print('LET OP', k, ov, bot)
            await p.screenshot(path=f'{DEST}/{k}.png'); print(k, DT[c])
        await b.close()
asyncio.run(main())

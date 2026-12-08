# SIT lockscreen NL (8-12): vervangt de chat "wij" in NL 09-12 SIT. 9 december 2026 is een woensdag.
import os, sys, asyncio, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
ns = {'__file__': os.path.join(HERE, 'gen.py')}; sys.argv = sys.argv[:2]
exec(open(os.path.join(HERE, 'gen.py')).read().split('\nL = {')[0], ns)
assert datetime.date(2026, 12, 9).weekday() == 2
h = ns['aw']['lock']("9:12", "woensdag 9 december", "Hij", "9 uur geleden", "we zien wel",
    "Ik heb alle 6.412 berichten gelezen. Ik weet wat jullie volgens de chat zijn. Het is niet wat jij denkt. Wil je het zien?", 1350)
assert '>now<' in h; h = h.replace('>now<', '>nu<')
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); p = await b.new_page(viewport=dict(width=1080, height=1350), device_scale_factor=1)
        f = ns['OUT'] + '/lock_nl.html'; open(f, 'w').write(h); await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
        await p.screenshot(path=ns['DEST'] + '/SIT_lock_NL_2026-12-09.png'); await b.close()
asyncio.run(main())

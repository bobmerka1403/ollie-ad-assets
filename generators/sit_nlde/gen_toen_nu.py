# SIT "toen / nu" met gescheurde chatfragmenten (8-12). Vorm van de Duitse static "Früher / Heute" van What Brandon Thinks,
# eigen tekst voor situationship. NL vervangt de waarschuwing, DE de tweede reddit-post.
import html, os, sys, asyncio
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__))
DEST = os.path.join(os.path.dirname(os.path.dirname(HERE)), '2026-12-09-sit')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
BASE = "*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden;font-family:'Inter','Noto Color Emoji',sans-serif}"
T1 = 'polygon(0 0,100% 0,100% 86%,96% 92%,91% 87%,86% 94%,80% 88%,74% 95%,68% 89%,61% 94%,55% 88%,48% 95%,42% 89%,35% 94%,29% 88%,22% 95%,16% 89%,9% 94%,4% 88%,0 93%)'
T2 = 'polygon(0 9%,5% 3%,11% 9%,17% 2%,24% 8%,30% 3%,37% 9%,44% 2%,50% 8%,57% 3%,63% 9%,70% 2%,76% 8%,83% 3%,89% 9%,95% 3%,100% 8%,100% 100%,0 100%)'
def page(chips, d1, b1, d2, me, th, who, text, hl):
    c = ''.join(f'<div><span>{E(x)}</span></div>' for x in chips)
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}
body{{background:#e6dfd4;padding:44px 56px 0;display:flex;flex-direction:column;align-items:center}}
.chips{{text-align:center;margin-bottom:26px}}.chips span{{display:inline-block;background:#111;color:#fff;font-weight:800;font-size:46px;line-height:1.1;padding:10px 22px 12px;border-radius:12px;margin-bottom:-2px}}
.fr{{width:100%;background:#efe7dc;padding:20px 34px 56px;filter:drop-shadow(0 6px 10px rgba(0,0,0,.18))}}.fr.b2{{padding:56px 34px 26px;margin-top:-6px}}
.in{{display:flex;flex-direction:column;gap:18px}}.day{{align-self:center;background:#fff;color:#222;font-weight:700;font-size:34px;padding:8px 26px;border-radius:14px}}
.bb{{max-width:84%;background:#fff;border-radius:22px;padding:18px 26px;font-size:44px;line-height:1.2;color:#111;display:flex;gap:20px;align-items:flex-end;flex-wrap:wrap;box-shadow:0 2px 3px rgba(0,0,0,.08)}}
.bb i{{font-style:normal;font-size:30px;color:#7c7c7c;margin-left:auto}}.bb.me{{align-self:flex-end;background:#d9fdd3}}.bb.th{{align-self:flex-start}}
.r{{width:100%;background:#fff;margin-top:24px;padding:28px 36px 32px;box-shadow:0 8px 26px rgba(0,0,0,.14)}}
.who{{display:flex;align-items:center;gap:16px;margin-bottom:18px;font-size:30px;font-weight:700;color:#333}}.av{{width:56px;height:56px;border-radius:50%;background:#111;display:flex;align-items:center;justify-content:center;gap:8px}}.av:before,.av:after{{content:"";width:8px;height:18px;border-radius:4px;background:#fff}}
.r p{{font-family:Georgia,serif;font-size:38px;line-height:1.28;color:#151515}}mark{{background:#ffd95e;padding:2px 4px}}
</style></head><body><div class="chips">{c}</div>
<div style="width:100%;clip-path:{T1}"><div class="fr"><div class="in"><div class="day">{E(d1)}</div><div class="bb th"><span>{E(b1)}</span><i>23:12</i></div></div></div></div>
<div style="width:100%;clip-path:{T2}"><div class="fr b2"><div class="in"><div class="day">{E(d2)}</div><div class="bb th"><span>{E(th)}</span><i>23:40</i></div><div class="bb me"><span>{E(me)}</span><i>23:41 ✓✓</i></div></div></div></div>
<div class="r" id="r"><div class="who"><div class="av"></div>{E(who)}</div><p>{E(text)} <mark>{E(hl)}</mark></p></div></body></html>'''
J = {
 'SIT_toen_nu_NL_2026-12-09': page(['Toen: “ik wil je zien.”', 'Nu: “kom je nog langs?”', 'Sinds wanneer eigenlijk?'], '2 mei 2026', 'ik wil je zien ❤️', 'Vandaag', 'ja is goed ❤️', 'kom je nog langs? 😊',
    'Ollie, na 8 maanden WhatsApp', 'Sanne, tot 14 september schreef hij 31 keer “ik wil je zien”. Daarna niet één keer. Sindsdien is het “kom je nog langs?”.', 'Hij vraagt niet meer naar jou. Hij vraagt of je komt.'),
 'SIT_frueher_heute_DE_2026-12-09': page(['Früher: „ich will dich sehen.“', 'Heute: „kommst du noch vorbei?“', 'Seit wann eigentlich?'], '2. Mai 2026', 'ich will dich sehen ❤️', 'Heute', 'ja klar ❤️', 'kommst du noch vorbei? 😊',
    'Ollie, nach 8 Monaten WhatsApp', 'Hannah, bis zum 14. September hat er 31-mal „ich will dich sehen“ geschrieben. Danach kein einziges Mal. Seitdem heißt es „kommst du noch vorbei?“.', 'Er fragt nicht mehr nach dir. Er fragt, ob du kommst.'),
}
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); p = await b.new_page(viewport=dict(width=1080, height=1350), device_scale_factor=1)
        for k, h in J.items():
            f = f'{OUT}/{k}.html'; open(f, 'w').write(h); await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
            print(k, await p.evaluate("[document.documentElement.scrollHeight, Math.round(document.getElementById('r').getBoundingClientRect().bottom), Math.max(...[...document.querySelectorAll('.chips span')].map(s=>s.getBoundingClientRect().right))]"))
            await p.screenshot(path=f'{DEST}/{k}.png')
        await b.close()
asyncio.run(main())

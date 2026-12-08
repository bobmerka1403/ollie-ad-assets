# SIT carrousel v2 (8-12): zelfde opbouw als de best lopende carrousel van What Brandon Thinks in NL
# (omslag, vijf appjes, rapport dat de appjes van de slides uitlegt, zijn reactie). Eigen teksten en eigen foto.
# Kaart 1 tot en met 5 zijn ongewijzigd (SIT_car1_omslag ... SIT_car5_chat uit gen.py); dit script maakt kaart 6, 7 en 8 nieuw.
# Draaien: python3 gen_car_v2.py [map voor html]
import html, os, sys, asyncio
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__))
ns = {'__file__': os.path.join(HERE, 'gen.py')}
_argv = sys.argv; sys.argv = _argv[:2]
exec(open(os.path.join(HERE, 'gen.py')).read().split('\nL = {')[0], ns)
BASE, CHAT, bubbles, chatcard, DEST, D = ns['BASE'], ns['CHAT'], ns['bubbles'], ns['chatcard'], ns['DEST'], ns['D']
OUT = ns['OUT']

def report2(cap, sub, head, paras, foot, note):
    ps = ''.join(f'<p>{p}</p>' for p in paras)
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}
body{{background:#fff;display:flex;flex-direction:column;justify-content:center;padding:0 60px;gap:26px}}
.cap{{font-size:50px;line-height:1.2;font-weight:500;color:#111;letter-spacing:-.01em}}
.r{{background:#fbf7ef;border:3px solid #efe6d6;border-radius:30px;padding:38px 44px 38px;box-shadow:0 10px 40px rgba(60,40,0,.10)}}
.who{{display:flex;align-items:center;gap:22px;padding-bottom:24px;border-bottom:2px solid #eadfcd;margin-bottom:26px}}
.av{{width:84px;height:84px;border-radius:50%;background:#111;display:flex;align-items:center;justify-content:center;gap:13px}}.av:before,.av:after{{content:"";width:12px;height:28px;border-radius:6px;background:#fff}}
.who b{{display:block;font-size:40px;color:#151515}}.who span{{font-size:28px;color:#7a7266}}
h1{{font-family:Georgia,'Times New Roman',serif;font-weight:700;font-size:62px;line-height:1.1;color:#151515;letter-spacing:-.01em;margin-bottom:24px}}
p{{font-size:35px;line-height:1.34;color:#2a2a2a}}p+p{{margin-top:20px}}mark{{background:#ffd95e;color:#151515;padding:2px 6px;border-radius:6px}}
.f{{display:flex;justify-content:space-between;align-items:center;font-size:28px;color:#6f675b;font-weight:600}}.n{{font-size:22px;color:#9a9388;font-weight:400}}
</style></head><body><div class="cap">{E(cap)}</div><div class="r" id="r"><div class="who"><div class="av"></div><div><b>Ollie</b><span>{E(sub)}</span></div></div>
<h1>{E(head)}</h1>{ps}</div><div class="f"><span>What <b style="color:#18b34a">Ollie</b> Thinks</span><span>{E(foot)}</span></div><div class="n">{E(note)}</div></body></html>'''

def reaction(cap, day, shot, t0, rows):
    b = ''.join(f'<div class="b th"><span>{E(x)}</span><i>{t}</i></div>' for x, t in rows)
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}
body{{background:#fff;display:flex;flex-direction:column;justify-content:center;padding:0 64px;gap:34px}}
.cap{{font-size:54px;line-height:1.2;font-weight:500;color:#111;letter-spacing:-.01em}}{CHAT}
.sh{{align-self:flex-end;background:#005c4b;border-radius:18px;padding:10px 10px 8px;width:56%}}
.sh .im{{height:430px;border-radius:12px;overflow:hidden;background:#fbf7ef}}.sh img{{width:100%;display:block}}
.sh i{{display:block;text-align:right;font-style:normal;font-size:24px;color:#8fa3ad;padding:6px 8px 0}}
</style></head><body><div class="cap">{E(cap)}</div><div class="c"><div class="day">{E(day)}</div>
<div class="sh"><div class="im"><img src="file://{shot}"></div><i>{t0} ✓✓</i></div>{b}</div></body></html>'''

L = {
 'NL': dict(
  c6=("en toen kwam de mooiste 🏆", 'gisteren', [('me', 'ik vind je echt leuk. wil jij dit ook?', '21:02'), ('th', 'ik vind het fijn zoals het is', '21:09'), ('me', 'en hoe is het dan', '21:10'), ('th', 'makkelijk', '21:14'), ('th', 'toch? 😊', '21:14')]),
  c7=("dus ik gaf de hele chat aan Ollie en hij was niet mild 💀", 'las je hele chat. Dit vindt hij ervan.', 'Jij zit in een relatie. Hij zit in een chat.',
      ['Ik ga eerlijk tegen je zijn, Sanne, want hij is het niet. Elke keer dat jij vraagt wat jullie zijn, krijg je een wedervraag in plaats van een antwoord. 23 keer “we zien wel”. Waarheen, zei hij nooit.',
       'En die 47 euro voor de benzine. Dat ging niet om geld. <mark>Hij rekent af, zodat er tussen jullie niets openstaat.</mark>',
       'Na 9 dagen stilte appt hij om half 2. Zijn liefste appjes komen steeds binnen een dag nadat jij afstand neemt.'],
      'Gratis preview · ⭐ 4,7 sterren', 'Gedramatiseerd voorbeeld. Jouw rapport is gebaseerd op je eigen chat.'),
  c8=("toen stuurde ik het naar hem 😅", 'vandaag', '23:46', [('wie is ollie', '23:48'), ('oké die van de benzine is terecht', '23:49'), ('kunnen we morgen praten', '23:51')])),
 'DE': dict(
  c6=("und dann kam das beste 🏆", 'Gestern', [('me', 'ich mag dich wirklich. willst du das hier auch?', '21:02'), ('th', 'ich finds gut, so wie es ist', '21:09'), ('me', 'und wie ist es', '21:10'), ('th', 'unkompliziert', '21:14'), ('th', 'oder? 😊', '21:14')]),
  c7=("also hab ich Ollie den ganzen Chat gegeben und er war nicht nett 💀", 'hat euren ganzen Chat gelesen. Das denkt er.', 'Du bist in einer Beziehung. Er ist in einem Chat.',
      ['Ich bin ehrlich zu dir, Hannah, denn er ist es nicht. Jedes Mal, wenn du fragst, was ihr seid, bekommst du eine Gegenfrage statt einer Antwort. 23-mal „mal schauen“. Wohin, hat er nie gesagt.',
       'Und die 47 Euro fürs Benzin. Da ging es nicht ums Geld. <mark>Er rechnet ab, damit zwischen euch nichts offen bleibt.</mark>',
       'Nach 9 Tagen Funkstille schreibt er um halb 2. Seine liebsten Nachrichten kommen immer innerhalb eines Tages, nachdem du auf Abstand gehst.'],
      'Kostenlose Vorschau · ⭐ 4,7 Sterne', 'Dramatisiertes Beispiel. Dein Bericht basiert auf deinem eigenen Chat.'),
  c8=("dann hab ich es ihm geschickt 😅", 'Heute', '23:46', [('wer ist ollie', '23:48'), ('ok das mit dem benzin ist berechtigt', '23:49'), ('können wir morgen reden', '23:51')])),
}

from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        p = await b.new_page(viewport=dict(width=1080, height=1350), device_scale_factor=1)
        async def shoot(k, hh, clip=None):
            f = f'{OUT}/{k}.html'; open(f, 'w').write(hh)
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
            ov = await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth, document.body.firstElementChild.getBoundingClientRect().top]")
            if ov[:2] != [1350, 1080] or ov[2] < 30: print('LET OP', k, ov)
            await p.screenshot(path=f'{DEST}/{k}.png')
            if clip:
                r = await p.evaluate("(()=>{const r=document.getElementById('r').getBoundingClientRect();return {x:r.x,y:r.y,width:r.width,height:r.height}})()")
                await p.screenshot(path=clip, clip=r)
        for cc, x in L.items():
            await shoot(f'SIT_car6_chat_{cc}_{D}', chatcard(*x['c6']))
            crop = f'{OUT}/_rapport_{cc}.png'
            await shoot(f'SIT_car7_ollie_{cc}_{D}', report2(*x['c7']), clip=crop)
            cap, day, t0, rows = x['c8']
            await shoot(f'SIT_car8_reactie_{cc}_{D}', reaction(cap, day, crop, t0, rows))
        await b.close(); print('klaar')
asyncio.run(main())

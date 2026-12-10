# NL-versie van DE 11-12 SIT3 (generators/sit_de_nach/gen.py), gemaakt zodat Ivar de teksten kan lezen; ook de basis voor een NL-opvolger.
# Zelfde bevindingen die verkopen (liefste berichten na afstand, timing, hints, procenten), nieuwe vormen en hooks.
# Vormen: carrousel met vragen, donkere foto, illustratie in twee helften, strip in twee plaatjes, waarzegster-chat (licht),
# pastel-illustratie, foto trein, carrousel met lange chat, reddit, notitielijst.
# Draaien: python3 gen.py [map voor html]  (schrijft png's naar ../../2026-12-11-sit-de, namen SIT3_*_DE_2026-12-11.png)
import html, os, sys, asyncio, datetime
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__))
GEN = os.path.dirname(HERE); REPO = os.path.dirname(GEN)
SRC = os.path.join(GEN, 'sit_nlde')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
sys.argv = [sys.argv[0], OUT]
ns = {'__file__': os.path.join(SRC, 'gen.py')}
exec(open(os.path.join(SRC, 'gen.py')).read().split('\nL = {')[0], ns)
BASE, rd, notes, cover, chatcard = (ns[k] for k in ('BASE', 'rd', 'notes', 'cover', 'chatcard'))
DEST = os.path.join(REPO, '2026-12-11-sit-nl'); os.makedirs(DEST, exist_ok=True); FOTO = os.path.join(REPO, '2026-12-11-sit-de', 'foto')
D = '2026-12-11'; assert datetime.date(2026, 12, 11).weekday() == 4  # vrijdag
FOOT = 'Gratis preview · ⭐ 4,7 sterren'; NOTE = 'Gedramatiseerd voorbeeld. Jouw rapport is gebaseerd op je eigen chat.'
J = {}; ORDER = []; NOTEKEYS = []
def add(k, h): J[f'SIT3_{k}_NL_{D}'] = h; ORDER.append(f'SIT3_{k}_NL_{D}')
def plain(f): return f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}body{{background:#000}}img{{width:1080px;height:1350px;object-fit:cover;display:block}}</style></head><body><img src="file://{FOTO}/{f}"></body></html>'''

# 1 carrousel met vragen
def qa(q, head, body):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}
body{{background:#fff;display:flex;flex-direction:column;justify-content:center;padding:0 64px;gap:30px}}
.q{{align-self:flex-end;max-width:84%;background:#005c4b;color:#e9edef;font-size:50px;line-height:1.2;padding:22px 30px;border-radius:26px 26px 6px 26px}}
.r{{background:#fbf7ef;border:3px solid #efe6d6;border-radius:30px;padding:40px 44px;box-shadow:0 10px 40px rgba(60,40,0,.10)}}
.who{{display:flex;align-items:center;gap:20px;margin-bottom:24px;font-size:38px;font-weight:700;color:#151515}}
.av{{width:76px;height:76px;border-radius:50%;background:#111;display:flex;align-items:center;justify-content:center;gap:12px}}.av:before,.av:after{{content:"";width:11px;height:25px;border-radius:6px;background:#fff}}
h1{{font-family:Georgia,'Times New Roman',serif;font-weight:700;font-size:66px;line-height:1.1;color:#151515;margin-bottom:22px}}
p{{font-size:40px;line-height:1.34;color:#2a2a2a}}mark{{background:#ffd95e;color:#151515;padding:2px 6px;border-radius:6px}}
.n{{font-size:22px;color:#9a9388}}</style></head><body><div class="q">{E(q)}</div><div class="r"><div class="who"><div class="av"></div>Ollie</div><h1>{E(head)}</h1><p>{body}</p></div><div class="n">{E(NOTE)}</div></body></html>'''
add('carA1_cover', cover(f'{FOTO}/bar.png', E('Hij laat altijd van zich horen als zij het opgeeft. Ze vraagt Ollie of ze het zich verbeeldt ➡️')))
QA = [("verbeeld ik het me?", "Nee.", "Zijn 10 liefste appjes kwamen allemaal binnen 24 uur nadat jij afstand nam. <mark>Alle 10.</mark>"),
      ("dus hij vindt me alleen leuk als ik weg ben?", "Hij merkt het dan pas.", "Als je er bent, stuurt hij gemiddeld 9 woorden. Na drie dagen stilte: 41."),
      ("en wat zijn we nu", "Volgens de chat: de praatfase.", "Al 8 maanden. Geen van jullie heeft er ooit een woord voor gebruikt. Niet één keer in 6.412 berichten."),
      ("waarom voelt dit zo vermoeiend?", "Omdat jij plant.", "Van de 31 keer afspreken stelde jij er 27 voor. <mark>Hij zegt ja. Hij stelt niets voor.</mark>"),
      ("oké. en nu?", "Nu weet je het.", "Geen giswerk meer. Je ziet wat jullie chat laat zien en beslist zelf wat je ermee doet.")]
for i, (q, hd, b) in enumerate(QA): add(f'carA{i+2}_antwort', qa(q, hd, b))
def endcard(chips):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}
body{{background:#0d0d0d;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:0 70px;text-align:center}}
h1{{font-family:'Anton',sans-serif;font-size:100px;line-height:1.08;text-transform:uppercase;letter-spacing:.5px;margin-bottom:50px}}h1 b{{color:#18b34a;font-weight:400}}
.cs{{display:flex;flex-wrap:wrap;gap:18px;justify-content:center;margin-bottom:64px}}.cs span{{background:#fff;color:#111;font-weight:700;font-size:38px;padding:14px 28px;border-radius:40px}}.cs span:nth-child(even){{background:#2a2a2a;color:#fff}}
.btn{{background:#18b34a;color:#fff;font-weight:800;font-size:56px;padding:30px 56px;border-radius:26px;letter-spacing:-.01em;box-shadow:0 10px 40px rgba(24,179,74,.35)}}
.s{{font-size:38px;color:#fff;font-weight:600;margin-top:28px}}.u{{font-size:30px;color:#9a9a9a;margin-top:14px}}</style></head><body><h1>Wat zou Ollie van <b>jullie chat</b> vinden?</h1><div class="cs">{''.join(f'<span>{E(c)}</span>' for c in chips)}</div><div class="btn">Bekijk je gratis preview</div><div class="s">Je betaalt alleen als je het geweldig vindt ❤️</div><div class="u">whatolliethinks.com</div></body></html>'''
add('carA7_ende', endcard(['Wat zijn we?', 'Meent hij het?', 'Wat heb ik gemist?', 'Wie plant er meer?']))

# 2 donkere foto, verhaal in de tekst boven de ad
add('foto_nacht', plain('nacht.png'))

# 3 illustratie in twee helften
add('haelften', f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}body{{background:#000;font-family:Inter,system-ui,sans-serif}}
img{{position:absolute;inset:0;width:1080px;height:1350px;object-fit:cover}}
.t{{position:absolute;top:44px;left:40px;right:40px;text-align:center;font-weight:800;font-size:43px;line-height:1.2;color:#3b2a22}}
.l{{position:absolute;top:238px;width:540px;text-align:center;font-weight:800;font-size:38px;color:#3b2a22}}
.b{{position:absolute;bottom:40px;left:50px;right:50px;text-align:center;color:#3b2a22}}.b p{{font-weight:800;font-size:50px;line-height:1.22;margin:0 0 14px}}.b .s{{font-weight:600;font-size:34px}}
</style></head><body><img src="file://{FOTO}/split.png"><div class="t">Hij appte 27 keer “ik mis je”.<br>Ollie keek wanneer.</div>
<div class="l" style="left:0">Zondagavond: 24</div><div class="l" style="left:540px">Zaterdagavond: 0</div>
<div class="b"><p>Jij zag alleen de 27.</p><p class="s">Upload jullie chat. Ollie leest alles.<br>{E(FOOT)}</p></div></body></html>''')

# 4 strip in twee plaatjes
add('strip', f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}body{{background:#17181c;font-family:Inter,system-ui,sans-serif}}
img{{position:absolute;inset:0;width:1080px;height:1350px;object-fit:fill}}
.c{{position:absolute;left:0;right:0;text-align:center;color:#fff;font-weight:800;letter-spacing:.14em;text-transform:uppercase;font-size:46px}}
.f{{position:absolute;left:0;right:0;bottom:16px;text-align:center;color:#cfd2d8;font-weight:600;font-size:27px}}
</style></head><body><img src="file://{FOTO}/strip.png"><div class="c" style="top:578px">Stuur als eerste.</div>
<div class="c" style="top:1248px">Dan heet het: wanhopig.</div><div class="f">Iedereen heeft een mening. Niemand las de chat. Ollie wel.</div></body></html>''')

# 5 waarzegster-chat, lichte chat op achtergrond
def light_chat(title, msgs):
    rows = ''.join(f'<div class="m {s}"><span>{E(t)}</span><i>{tm}{" ✓✓" if s == "me" else ""}</i></div>' for s, t, tm in msgs)
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}
body{{background:linear-gradient(180deg,#f7c9a3 0%,#f3a98a 38%,#c98aa0 70%,#6f7fae 100%);font-family:Inter,system-ui,sans-serif}}
.h{{height:150px;background:rgba(246,246,246,.96);border-bottom:1px solid #d9d9d9;display:flex;align-items:center;padding:0 40px;gap:26px}}
.av{{width:92px;height:92px;border-radius:50%;background:#c9b6e4;display:flex;align-items:center;justify-content:center;font-size:44px}}
.h b{{font-size:44px;color:#111;display:block}}.h small{{font-size:30px;color:#667}}
.c{{padding:36px 40px;display:flex;flex-direction:column;gap:18px}}
.m{{max-width:820px;padding:24px 30px 18px;border-radius:26px;font-size:41px;line-height:1.25;color:#111;box-shadow:0 2px 3px rgba(0,0,0,.14)}}
.m i{{display:block;text-align:right;font-style:normal;font-size:26px;color:#7a8a8f;margin-top:6px}}
.th{{background:#fff;align-self:flex-start}}.me{{background:#d9fdd3;align-self:flex-end}}
.f{{position:absolute;left:0;right:0;bottom:0;height:120px;background:rgba(246,246,246,.96);border-top:1px solid #d9d9d9;display:flex;align-items:center;padding:0 40px}}
.f div{{flex:1;height:76px;border-radius:38px;background:#fff;border:1px solid #d5d5d5;display:flex;align-items:center;padding:0 30px;font-size:34px;color:#99a}}
</style></head><body><div class="h"><div class="av">🔮</div><div><b>{E(title)}</b><small>online</small></div></div>
<div class="c">{rows}</div><div class="f"><div>Bericht</div></div></body></html>'''
add('kartenlegerin', light_chat('Waarzegster 🔮',
    [('th', 'Daan heeft gevoelens voor je, maar hij is er nog niet aan toe 🙏✨', '21:12'), ('me', 'Je bent ontslagen. Ik heb iets beters gevonden', '21:40'),
     ('me', 'Een AI die Ollie heet. Ik heb hem mijn hele chat met Daan gegeven en hij schreef een uitgebreid rapport over ons tweeën', '21:40'),
     ('me', 'Ik snap Daan eindelijk. Ollie las alle 8 maanden. Jij keek in mijn hand', '21:41')]))

# 6 pastel-illustratie met vraag
add('beschaeftigt', f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}
body{{position:relative;background:#FBC6A8}}img{{position:absolute;left:0;top:30px;width:1080px;height:1350px;object-fit:cover}}
.t{{position:absolute;left:60px;right:60px;top:74px;text-align:center;font-weight:800;font-size:68px;line-height:1.14;letter-spacing:-.02em;color:#1d1410}}
.t mark{{background:#FFD95E;color:#1d1410;padding:0 8px;border-radius:8px}}
.b{{position:absolute;left:70px;right:70px;bottom:74px;text-align:center;color:#1d1410}}.b p{{font-size:42px;line-height:1.3}}.b p.s{{font-weight:800;font-size:36px;margin-top:26px}}
</style></head><body><img src="file://{FOTO}/bank.png"><div class="t">Is hij nog <mark>‘druk’</mark>, of is dat al een antwoord?</div>
<div class="b"><p>Hij zei: “Heb het even druk.”<br>Dat was 2 maanden geleden.</p><p class="s">Upload jullie chat. Ollie leest alles en zegt wat hij ervan vindt.</p></div></body></html>''')

# 7 foto trein, verhaal in de tekst boven de ad
add('foto_zug', plain('trein.png'))

# 8 carrousel met één lange chat waarin ze hem het rapport laat zien (bevinding: procenten)
B = [("ik heb hem gestuurd wat Ollie over ons schrijft 😅", 'Vandaag', [('me', 'ik heb onze chat door een AI laten lezen', '22:04'), ('th', 'wat 😅', '22:05'), ('me', 'ollie. hij heeft alles gelezen. alle 8 maanden', '22:05'), ('th', 'en', '22:06')]),
     ("toen kwam het getal", 'Vandaag', [('me', 'hij zegt: ik ben voor 74% verliefd. jij voor 26%', '22:07'), ('th', 'onzin', '22:07'), ('me', 'ik dacht ook dat het ongeveer gelijk was', '22:08'), ('th', 'hoe wil die dat weten', '22:09')]),
     ("en toen dit 💀", 'Vandaag', [('me', 'je hebt 31 keer “ik mis je” gestuurd', '22:10'), ('me', '29 keer daarvan na 23:00', '22:10'), ('th', '...', '22:13'), ('th', 'ok dat is ongemakkelijk precies', '22:14')]),
     ("dit had ik niet verwacht", 'Vandaag', [('th', 'staat er ook iets over mij in wat ik niet weet', '22:16'), ('me', 'ja', '22:16'), ('th', 'kunnen we morgen praten', '22:19'), ('me', 'ja ❤️', '22:19')])]
for i, (cap, day, rows) in enumerate(B): add(f'carB{i+1}_chat', chatcard(cap, day, rows))
add('carB5_ende', endcard(['Wie is er verliefder?', 'Wat zijn we?', 'Meent hij het?', 'Wat heb ik gemist?']))

# 9 reddit
rd['END'] = "Dat was niet leuk om te lezen. Maar ik vraag me niet meer af of ik overdrijf. De preview is gratis, kijk ernaar als je het echt wilt weten."; rd['NOTE'] = NOTE
h = rd['page']("Ik heb 8 maanden chat met mijn situationship geüpload op een website die whatolliethinks.com heet, omdat ik dacht dat hij me aan het lijntje hield. Ik wilde weten of ik het me verbeeldde.",
    ["Wat ik dacht: hij laat van zich horen als hij zin heeft. Wat de chat volgens Ollie laat zien: zijn 10 liefste appjes kwamen allemaal binnen 24 uur nadat ik afstand had genomen.",
     "Als ik er ben, stuurt hij korte berichten. Als ik drie dagen stil ben, stuurt hij alinea's.",
     "Na 23:00 zijn zijn berichten drie keer zo lang als om 14:00.",
     "Ollies conclusie: hij wil me niet kwijt. Maar hij wil zich ook niet vastleggen. Het is allebei waar."])
h = h.replace('>Comment<', '>Reageren<').replace('>Share<', '>Delen<'); assert 'Reageren' in h
add('reddit', h.replace('font-size:46px', 'font-size:43px').replace('gap:28px;font-size:33px', 'gap:22px;font-size:31px'))

# 10 notitielijst
NOTEKEYS.append(f'SIT3_notes_NL_{D}')
add('notes', notes('29 november 2026 om 00:41', 'dingen die me nooit waren opgevallen tot een AI 8 maanden chat met mijn situationship las',
    ['zijn 10 liefste appjes kwamen allemaal binnen 24 uur nadat ik afstand nam', 'na 23:00 zijn zijn berichten drie keer zo lang als om 14:00',
     'van de 31 keer afspreken stelde ik er 27 voor', '“we zien wel” zei hij 21 keer. niet één keer waarheen',
     'de AI vroeg: “weet hij dat jij dit een relatie noemt?”'], 'wist hij niet. ik heb het hem zaterdag gevraagd'))

from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        p = await b.new_page(viewport=dict(width=1080, height=1350), device_scale_factor=1)
        for k in ORDER:
            f = f'{OUT}/{k}.html'; open(f, 'w').write(J[k])
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
            if k in NOTEKEYS:
                kk, pp = 1, 1
                for i in range(40):
                    bot = await p.evaluate("document.getElementById('end').getBoundingClientRect().bottom")
                    if bot <= 1262: break
                    if pp > 0.62: pp -= 0.08
                    else: kk -= 0.02
                    await p.evaluate("([k,pp])=>{document.documentElement.style.setProperty('--k',k);document.documentElement.style.setProperty('--p',pp)}", [kk, pp])
            ov = await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth]")
            if ov != [1350, 1080]: print('LET OP', k, ov)
            await p.screenshot(path=f'{DEST}/{k}.png')
        print('klaar', len(ORDER)); await b.close()
asyncio.run(main())

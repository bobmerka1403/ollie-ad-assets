# DE 11-12 SIT3 statics: opvolger voor de Duitse situationship-winnaars (10-12).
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
DEST = os.path.join(REPO, '2026-12-11-sit-de'); FOTO = os.path.join(DEST, 'foto')
D = '2026-12-11'; assert datetime.date(2026, 12, 11).weekday() == 4  # vrijdag
FOOT = 'Kostenlose Vorschau · ⭐ 4,7 Sterne'; NOTE = 'Dramatisiertes Beispiel. Dein Bericht basiert auf deinem eigenen Chat.'
J = {}; ORDER = []; NOTEKEYS = []
def add(k, h): J[f'SIT3_{k}_DE_{D}'] = h; ORDER.append(f'SIT3_{k}_DE_{D}')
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
add('carA1_cover', cover(f'{FOTO}/bar.png', E('Er meldet sich immer dann, wenn sie aufgibt. Sie fragt Ollie, ob sie sich das einbildet ➡️')))
QA = [("bilde ich mir das ein?", "Nein.", "Seine 10 liebsten Nachrichten kamen alle innerhalb von 24 Stunden, nachdem du dich zurückgezogen hast. <mark>Alle 10.</mark>"),
      ("also mag er mich nur, wenn ich weg bin?", "Er merkt es nur dann.", "Wenn du da bist, schreibt er im Schnitt 9 Wörter. Nach drei Tagen Funkstille: 41."),
      ("und was sind wir jetzt", "Laut Chat: Kennenlernphase.", "Seit 8 Monaten. Keiner von euch hat je ein Wort dafür benutzt. Kein einziges Mal in 6.412 Nachrichten."),
      ("warum fühlt sich das so anstrengend an?", "Weil du planst.", "Von 31 Treffen hast du 27 vorgeschlagen. <mark>Er sagt zu. Er schlägt nicht vor.</mark>"),
      ("ok. und jetzt?", "Jetzt weißt du es.", "Kein Rätselraten mehr. Du siehst, was euer Chat zeigt, und entscheidest selbst, was du damit machst.")]
for i, (q, hd, b) in enumerate(QA): add(f'carA{i+2}_antwort', qa(q, hd, b))
def endcard(chips):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}
body{{background:#0d0d0d;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:0 70px;text-align:center}}
h1{{font-family:'Anton',sans-serif;font-size:100px;line-height:1.08;text-transform:uppercase;letter-spacing:.5px;margin-bottom:50px}}h1 b{{color:#18b34a;font-weight:400}}
.cs{{display:flex;flex-wrap:wrap;gap:18px;justify-content:center;margin-bottom:64px}}.cs span{{background:#fff;color:#111;font-weight:700;font-size:38px;padding:14px 28px;border-radius:40px}}.cs span:nth-child(even){{background:#2a2a2a;color:#fff}}
.btn{{background:#18b34a;color:#fff;font-weight:800;font-size:56px;padding:30px 56px;border-radius:26px;letter-spacing:-.01em;box-shadow:0 10px 40px rgba(24,179,74,.35)}}
.s{{font-size:38px;color:#fff;font-weight:600;margin-top:28px}}.u{{font-size:30px;color:#9a9a9a;margin-top:14px}}</style></head><body><h1>Was würde Ollie zu <b>eurem Chat</b> sagen?</h1><div class="cs">{''.join(f'<span>{E(c)}</span>' for c in chips)}</div><div class="btn">Kostenlose Vorschau ansehen</div><div class="s">Du zahlst nur, wenn sie dir gefällt ❤️</div><div class="u">whatolliethinks.com</div></body></html>'''
add('carA7_ende', endcard(['Was sind wir?', 'Meint er es ernst?', 'Was hab ich übersehen?', 'Wer plant mehr?']))

# 2 donkere foto, verhaal in de tekst boven de ad
add('foto_nacht', plain('nacht.png'))

# 3 illustratie in twee helften
add('haelften', f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}body{{background:#000;font-family:Inter,system-ui,sans-serif}}
img{{position:absolute;inset:0;width:1080px;height:1350px;object-fit:cover}}
.t{{position:absolute;top:44px;left:40px;right:40px;text-align:center;font-weight:800;font-size:43px;line-height:1.2;color:#3b2a22}}
.l{{position:absolute;top:238px;width:540px;text-align:center;font-weight:800;font-size:38px;color:#3b2a22}}
.b{{position:absolute;bottom:40px;left:50px;right:50px;text-align:center;color:#3b2a22}}.b p{{font-weight:800;font-size:50px;line-height:1.22;margin:0 0 14px}}.b .s{{font-weight:600;font-size:34px}}
</style></head><body><img src="file://{FOTO}/split.png"><div class="t">Er hat 27-mal „vermiss dich“ geschrieben.<br>Ollie hat nachgesehen, wann.</div>
<div class="l" style="left:0">Sonntagabend: 24</div><div class="l" style="left:540px">Samstagabend: 0</div>
<div class="b"><p>Du hast nur die 27 gesehen.</p><p class="s">Lade euren Chat hoch. Ollie liest alles.<br>{E(FOOT)}</p></div></body></html>''')

# 4 strip in twee plaatjes
add('strip', f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}body{{background:#17181c;font-family:Inter,system-ui,sans-serif}}
img{{position:absolute;inset:0;width:1080px;height:1350px;object-fit:fill}}
.c{{position:absolute;left:0;right:0;text-align:center;color:#fff;font-weight:800;letter-spacing:.14em;text-transform:uppercase;font-size:46px}}
.f{{position:absolute;left:0;right:0;bottom:16px;text-align:center;color:#cfd2d8;font-weight:600;font-size:27px}}
</style></head><body><img src="file://{FOTO}/strip.png"><div class="c" style="top:578px">Schreib zuerst.</div>
<div class="c" style="top:1248px">Dann heißt es: verzweifelt.</div><div class="f">Alle haben eine Meinung. Keiner hat den Chat gelesen. Ollie schon.</div></body></html>''')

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
<div class="c">{rows}</div><div class="f"><div>Nachricht</div></div></body></html>'''
add('kartenlegerin', light_chat('Kartenlegerin 🔮',
    [('th', 'Jonas hat Gefühle für Sie, aber er ist noch nicht so weit 🙏✨', '21:12'), ('me', 'Sie sind gefeuert. Ich hab was Besseres gefunden', '21:40'),
     ('me', 'Eine KI namens Ollie. Ich hab ihm meinen ganzen Chat mit Jonas gegeben, und er hat mir einen ausführlichen Bericht über uns beide geschrieben', '21:40'),
     ('me', 'Ich verstehe Jonas endlich. Ollie hat alle 8 Monate gelesen. Sie haben in meine Hand geschaut', '21:41')]))

# 6 pastel-illustratie met vraag
add('beschaeftigt', f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}
body{{position:relative;background:#FBC6A8}}img{{position:absolute;left:0;top:30px;width:1080px;height:1350px;object-fit:cover}}
.t{{position:absolute;left:60px;right:60px;top:74px;text-align:center;font-weight:800;font-size:68px;line-height:1.14;letter-spacing:-.02em;color:#1d1410}}
.t mark{{background:#FFD95E;color:#1d1410;padding:0 8px;border-radius:8px}}
.b{{position:absolute;left:70px;right:70px;bottom:74px;text-align:center;color:#1d1410}}.b p{{font-size:42px;line-height:1.3}}.b p.s{{font-weight:800;font-size:36px;margin-top:26px}}
</style></head><body><img src="file://{FOTO}/bank.png"><div class="t">Ist er noch <mark>„beschäftigt“</mark>, oder ist das schon eine Antwort?</div>
<div class="b"><p>Er sagte: „Hab grad viel um die Ohren.“<br>Das war vor 2 Monaten.</p><p class="s">Lade euren Chat hoch. Ollie liest alles und sagt dir, was er denkt.</p></div></body></html>''')

# 7 foto trein, verhaal in de tekst boven de ad
add('foto_zug', plain('trein.png'))

# 8 carrousel met één lange chat waarin ze hem het rapport laat zien (bevinding: procenten)
B = [("ich hab ihm geschickt, was Ollie über uns schreibt 😅", 'Heute', [('me', 'ich hab unseren chat von einer KI lesen lassen', '22:04'), ('th', 'was 😅', '22:05'), ('me', 'ollie. er hat alles gelesen. alle 8 monate', '22:05'), ('th', 'und', '22:06')]),
     ("dann kam die zahl", 'Heute', [('me', 'er sagt: ich bin zu 74 % verliebt. du zu 26 %', '22:07'), ('th', 'quatsch', '22:07'), ('me', 'ich dachte auch, es wäre ungefähr gleich', '22:08'), ('th', 'woher will der das wissen', '22:09')]),
     ("und dann das hier 💀", 'Heute', [('me', 'du hast 31-mal „vermiss dich“ geschrieben', '22:10'), ('me', '29-mal davon nach 23 uhr', '22:10'), ('th', '...', '22:13'), ('th', 'ok das ist unangenehm genau', '22:14')]),
     ("damit hab ich nicht gerechnet", 'Heute', [('th', 'steht da auch was über mich, das ich nicht weiß', '22:16'), ('me', 'ja', '22:16'), ('th', 'können wir morgen reden', '22:19'), ('me', 'ja ❤️', '22:19')])]
for i, (cap, day, rows) in enumerate(B): add(f'carB{i+1}_chat', chatcard(cap, day, rows))
add('carB5_ende', endcard(['Wer ist mehr verliebt?', 'Was sind wir?', 'Meint er es ernst?', 'Was hab ich übersehen?']))

# 9 reddit
rd['END'] = "Das war nicht schön zu lesen. Aber ich frage mich nicht mehr, ob ich übertreibe. Die Vorschau ist kostenlos, schau sie dir an, wenn du es wirklich wissen willst."; rd['NOTE'] = NOTE
h = rd['page']("Ich habe 8 Monate Chat mit meiner Situationship auf diese Website namens whatolliethinks.com hochgeladen, weil ich dachte, er hält mich hin. Ich wollte wissen, ob ich mir das einbilde.",
    ["Was ich dachte: Er meldet sich, wenn er Lust hat. Was der Chat laut Ollie zeigt: Seine 10 liebsten Nachrichten kamen alle innerhalb von 24 Stunden, nachdem ich mich zurückgezogen hatte.",
     "Wenn ich da bin, schreibt er kurz. Wenn ich drei Tage still bin, schreibt er Absätze.",
     "Nach 23 Uhr schreibt er dreimal so lang wie um 14 Uhr.",
     "Ollies Fazit: Er will mich nicht verlieren. Er will sich aber auch nicht festlegen. Beides stimmt gleichzeitig."])
h = h.replace('>Comment<', '>Kommentieren<').replace('>Share<', '>Teilen<'); assert 'Kommentieren' in h
add('reddit', h.replace('font-size:46px', 'font-size:43px').replace('gap:28px;font-size:33px', 'gap:22px;font-size:31px'))

# 10 notitielijst
NOTEKEYS.append(f'SIT3_notes_DE_{D}')
add('notes', notes('29. November 2026 um 00:41', 'dinge, die mir nie aufgefallen sind, bis eine KI 8 monate chat mit meiner situationship gelesen hat',
    ['seine 10 liebsten nachrichten kamen alle innerhalb von 24 stunden, nachdem ich mich zurückgezogen hab', 'nach 23 uhr schreibt er dreimal so lang wie um 14 uhr',
     'von 31 treffen hab ich 27 vorgeschlagen', '„mal schauen“ hat er 21-mal gesagt. kein einziges mal, wohin',
     'die KI hat gefragt: „weiß er, dass du das hier eine beziehung nennst?“'], 'wusste er nicht. ich hab ihn am samstag gefragt'))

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

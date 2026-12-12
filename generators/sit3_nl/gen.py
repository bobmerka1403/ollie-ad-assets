# NL 13-12 SIT3 statics (12-12 avond): situationship, Nederland, alleen voor vrouwen.
# Regel van 10-12: vondst tonen met het getal, conclusie achterhouden, slotvraag "Wil je zien wat er in jullie chat staat?"; elke ad een eigen kleurwereld.
# Nederlandse versie van UK SIT3 (generators/sit3_uk) en DE SIT3 (generators/sit_de_nach), met de bevindingen uit claude/status-2026-12-12.md.
#  fadechat     lichte WhatsApp-chat, zwarte tekststroken, rapportkaart die vervaagt (uiterlijk Brandon EN, familie sinds 14-11); inhoud = eigen winner chat "liefste"
#  carB1-5      carrousel met één chat waarin ze hem het rapport laat zien, 74% / 26%
#  beichte      bekentenis-post anonieme pagina (Brandon EN 28346632785011713, sinds 18-11)  -> uitleg-static, "we zien wel" 21 keer
#  onthuld      roddelblad-kaart (Brandon EN 994541163245555, sinds 26-11), 9 hints, 1 gezien
#  darknotes    notitielijst (eigen winner) in donkere telefoon (Brandon 1676890553833428)  -> uitleg-static
#  strip        strip in twee plaatjes (Brandon DE 2994399874226774, sinds 15-11)
#  haelften     illustratie in twee helften (eigen, verkoopt in de UK), "ik mis je" 27 keer, 24 op zondagavond
#  druk         pastel-illustratie "druk", 14 keer in 8 maanden
#  lock         lockscreen (eigen winner) met foto als achtergrond, start zondag 13 december
# De tiende ad van de set is de bestaande carrousel met appjes (originele post van SIT_carrousel_appjes_v2_NL), geen nieuw beeld.
# Draaien: python3 gen.py [map voor html]  (schrijft png's naar ../../2026-12-13-sit-nl, namen SIT3_*_NL_2026-12-13.png)
import html, os, sys, asyncio, datetime
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__)); GEN = os.path.dirname(HERE); REPO = os.path.dirname(GEN)
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
DEST = os.path.join(REPO, '2026-12-13-sit-nl'); os.makedirs(DEST, exist_ok=True)
FUK = os.path.join(REPO, '2026-12-12-sit-uk', 'foto'); FDE = os.path.join(REPO, '2026-12-11-sit-de', 'foto')
D = '2026-12-13'; assert datetime.date(2026, 12, 13).weekday() == 6  # zondag
BASE = "*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden;font-family:'Inter','Noto Color Emoji',sans-serif;-webkit-font-smoothing:antialiased}body{position:relative}"
CTA = "Wil je zien wat er in jullie chat staat?"; FOOT = 'Gratis preview · ⭐ 4,7 sterren'
NOTE = 'Gedramatiseerd voorbeeld. Jouw rapport is gebaseerd op je eigen chat.'
J = {}; ORDER = []
def add(k, h): J[f'SIT3_{k}_NL_{D}'] = h; ORDER.append(f'SIT3_{k}_NL_{D}')
def doc(css, body): return f'<!doctype html><html><head><meta charset="utf-8"><style>{BASE}{css}</style></head><body>{body}</body></html>'
OLLIE = '<div class="ol"></div>'
OLCSS = ".ol{width:76px;height:76px;border-radius:50%;background:#111;display:flex;align-items:center;justify-content:center;gap:12px;flex:none}.ol:before,.ol:after{content:'';width:11px;height:25px;border-radius:6px;background:#fff}"

# 1 lichte WhatsApp-chat, zwarte tekststroken, rapportkaart die vervaagt
add('fadechat', doc(f'''body{{background:#efe7dd}}
.h{{height:150px;background:#f6f6f6;border-bottom:1px solid #d9d9d9;display:flex;align-items:center;padding:0 40px;gap:26px}}
.av{{width:92px;height:92px;border-radius:50%;background:#b9c4cc;color:#fff;font-weight:700;font-size:42px;display:flex;align-items:center;justify-content:center}}
.h b{{font-size:44px;color:#111;display:block}}.h small{{font-size:30px;color:#667}}
.st{{display:flex;flex-direction:column;align-items:center;gap:10px;margin:34px 0 26px}}.st span{{background:#000;color:#fff;font-weight:800;font-size:46px;line-height:1.15;padding:12px 22px 14px;letter-spacing:-.01em}}
.c{{padding:0 40px;display:flex;flex-direction:column;gap:18px}}
.d{{align-self:center;background:#fff;color:#54656f;font-size:28px;padding:8px 22px;border-radius:14px}}
.m{{max-width:860px;padding:22px 28px 16px;border-radius:24px;font-size:44px;line-height:1.24;color:#111;box-shadow:0 2px 3px rgba(0,0,0,.14);background:#d9fdd3;align-self:flex-end}}
.m i{{display:block;text-align:right;font-style:normal;font-size:26px;color:#53a6e0;margin-top:4px}}
.card{{align-self:flex-end;width:880px;background:#d9fdd3;border-radius:24px;padding:14px;box-shadow:0 2px 3px rgba(0,0,0,.14)}}
.in{{background:#fff;border-radius:16px;padding:40px 44px 0;height:668px;overflow:hidden;position:relative}}
.lb{{display:flex;align-items:center;gap:18px;font-weight:800;font-size:28px;letter-spacing:.08em;color:#6b6b6b;margin-bottom:22px}}{OLCSS}.ol{{transform:scale(.8);margin:-8px}}
h1{{font-family:Lora,Georgia,serif;font-weight:700;font-size:60px;line-height:1.1;color:#151515;margin-bottom:22px}}
.in p{{font-size:42px;line-height:1.36;color:#222}}.in p b{{background:#ffd95e;padding:0 6px;border-radius:6px}}
.fade{{position:absolute;left:0;right:0;bottom:0;height:230px;background:linear-gradient(180deg,rgba(255,255,255,0) 0%,rgba(255,255,255,.9) 45%,#fff 70%)}}
.pill{{position:absolute;left:50%;transform:translateX(-50%);bottom:34px;background:#111;color:#fff;font-weight:700;font-size:32px;padding:16px 34px;border-radius:50px;white-space:nowrap}}''',
 f'''<div class="h"><div class="av">D</div><div><b>Daan</b><small>online</small></div></div>
<div class="st"><span>8 maanden. hij wordt pas lief</span><span>als ik stil ben 💀</span></div>
<div class="c"><div class="d">Vandaag</div><div class="m">oké ik heb onze hele chat in een ai gezet<i>23:41 ✓✓</i></div>
<div class="card"><div class="in"><div class="lb">{OLLIE}RAPPORT VAN OLLIE · PAGINA 3</div><h1>Zijn 10 liefste appjes</h1>
<p>Ik heb Daans 10 liefste appjes uit 8 maanden chat gehaald en bij elk gekeken naar de 24 uur ervoor.</p><p style="margin-top:20px"><b>Alle 10 keer</b> had jij net hetzelfde gedaan. En het is niet wat je denkt. Wat dat zegt over wat hij voelt, staat op de volgende pagina, samen met het ene appje dat</p>
<div class="fade"></div><div class="pill">Tik op Meer informatie om verder te lezen</div></div></div></div>'''))

# 2 carrousel met één chat waarin ze hem het rapport laat zien
def chat2(cap, rows):
    rs = ''.join(f'<div class="m {a}"><span>{E(t)}</span><i>{tm}{" ✓✓" if a == "me" else ""}</i></div>' for a, t, tm in rows)
    return doc('''body{background:#2743d6;display:flex;flex-direction:column;justify-content:center;padding:0 64px;gap:34px}
.cap{font-size:56px;line-height:1.2;font-weight:700;color:#fff;letter-spacing:-.01em}
.c{background:#efe7dd;border-radius:34px;padding:34px 30px 40px;display:flex;flex-direction:column;gap:18px;box-shadow:0 18px 50px rgba(0,0,40,.35)}
.d{align-self:center;background:#fff;color:#54656f;font-size:28px;padding:8px 22px;border-radius:14px;margin-bottom:6px}
.m{max-width:780px;padding:22px 28px 16px;border-radius:24px;font-size:44px;line-height:1.24;color:#111;box-shadow:0 2px 3px rgba(0,0,0,.14)}
.m i{display:block;text-align:right;font-style:normal;font-size:26px;color:#7a8a8f;margin-top:4px}.m.me i{color:#53a6e0}
.th{background:#fff;align-self:flex-start}.me{background:#d9fdd3;align-self:flex-end}''',
        f'<div class="cap">{E(cap)}</div><div class="c"><div class="d">Vandaag</div>{rs}</div>')
B = [("ik stuurde hem wat Ollie over ons schreef 😅", [('me', 'ik heb onze hele chat door een AI laten lezen', '22:04'), ('th', 'wat 😅', '22:05'), ('me', 'ollie. hij heeft alles gelezen. alle 8 maanden', '22:05'), ('th', 'en', '22:06')]),
     ("toen kwam het getal", [('me', 'hij zegt: één van ons is voor 74% verliefd. de ander voor 26%', '22:07'), ('th', 'en wie is wie', '22:07'), ('me', 'raad maar', '22:08'), ('th', 'jij 74?', '22:09')]),
     ("dus ik stuurde hem de pagina 💀", [('me', 'lees zelf maar', '22:10'), ('th', '...', '22:13'), ('th', 'ok', '22:14'), ('th', 'dit had ik niet verwacht', '22:14')]),
     ("en toen dit", [('th', 'staat er nog meer over mij in', '22:16'), ('me', 'ja', '22:16'), ('th', 'kunnen we morgen praten', '22:19'), ('me', 'ja ❤️', '22:19')])]
for i, (cap, rows) in enumerate(B): add(f'carB{i+1}_chat', chat2(cap, rows))
add('carB5_eind', doc('''body{background:#2743d6;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:0 70px;text-align:center}
h1{font-family:'Anton',sans-serif;font-size:104px;line-height:1.08;text-transform:uppercase;letter-spacing:.5px;margin-bottom:50px;font-weight:400}h1 b{color:#ffd95e;font-weight:400}
.cs{display:flex;flex-wrap:wrap;gap:18px;justify-content:center;margin-bottom:64px}.cs span{background:#fff;color:#111;font-weight:700;font-size:38px;padding:14px 28px;border-radius:40px}.cs span:nth-child(even){background:rgba(0,0,0,.45);color:#fff}
.btn{background:#18b34a;color:#fff;font-weight:800;font-size:60px;padding:30px 60px;border-radius:26px;letter-spacing:-.01em;box-shadow:0 10px 40px rgba(0,0,0,.3)}
.s{font-size:38px;font-weight:600;margin-top:28px}.u{font-size:30px;color:rgba(255,255,255,.7);margin-top:14px}''',
 '''<h1>Wie van jullie is<br><b>de 74%</b>?</h1><div class="cs"><span>Wie is er verliefder?</span><span>Wat zijn we?</span><span>Meent hij het?</span><span>Wat heb ik gemist?</span></div>
<div class="btn">Bekijk je gratis preview</div><div class="s">Je betaalt alleen als je het geweldig vindt ❤️</div><div class="u">whatolliethinks.com</div>'''))

# 3 bekentenis-post
P = ["Mijn situationship (29M) en ik (27V) “zien wel waar het heen gaat”. Al 8 maanden. Elke keer als ik vraag wat we zijn, krijg ik hetzelfde antwoord.",
     "Denk ik hier te veel over na?",
     "Mijn vriendinnen zeggen van wel. Mijn zus zegt: “hij is gewoon niet van de labels”. Dus ik heb onze hele WhatsApp-chat geëxporteerd en door Ollie laten lezen (die site die je chat leest en eerlijk zegt wat hij ziet). De eerste zin die hij schreef:",
     "“Hij zei 21 keer ‘we zien wel’. Elke keer had jij net…"]
ghost = '<div class="g"><i style="width:70%"></i><i style="width:48%"></i></div>'
add('beichte', doc('''body{background:#e9ebee}
.g{background:#fff;height:84px;padding:20px 40px;filter:blur(3px);opacity:.75}.g i{display:block;height:20px;border-radius:10px;background:#d8dade;margin-bottom:16px}
.post{background:#fff;margin:14px 0;padding:44px 52px 0}
.hd{display:flex;align-items:center;gap:24px;margin-bottom:34px}.av{width:96px;height:96px;border-radius:50%;background:#c9ccd1;color:#fff;font-weight:700;font-size:38px;display:flex;align-items:center;justify-content:center}
.hd b{font-size:40px;color:#050505;display:block}.hd small{font-size:28px;color:#65676b}.dots{margin-left:auto;font-size:44px;color:#65676b;letter-spacing:3px}
.n{font-size:46px;color:#050505;margin-bottom:24px}p{font-size:41px;line-height:1.35;color:#050505;margin-bottom:24px}.mo{color:#65676b;font-weight:600}
.ac{display:flex;justify-content:space-around;border-top:2px solid #e4e6eb;padding:26px 0;margin-top:6px;font-size:32px;font-weight:600;color:#65676b}
.x{position:absolute;left:0;right:0;bottom:14px;text-align:center;font-size:21px;color:#8a8d91}''',
 f'''{ghost}<div class="post"><div class="hd"><div class="av">AB</div><div><b>Anonieme bekentenissen</b><small>2 u · 🌐</small></div><div class="dots">···</div></div>
<div class="n">#4127</div>{''.join(f'<p>{E(x)}</p>' for x in P[:-1])}<p>{E(P[-1])} <span class="mo">Meer weergeven</span></p>
<div class="ac"><span>👍 Vind ik leuk</span><span>💬 Reageren</span><span>↪ Delen</span></div></div>{ghost}<div class="x">{E(NOTE)}</div>'''))

# 4 roddelblad-kaart
add('onthuld', doc(f'''body{{background:#000}}img{{position:absolute;inset:0;width:1080px;height:1350px;object-fit:cover}}
.tag{{position:absolute;top:70px;left:50%;transform:translateX(-50%);background:#d62828;color:#fff;font-weight:900;font-size:58px;letter-spacing:.06em;padding:10px 34px}}
.hh{{position:absolute;top:186px;left:70px;right:70px;background:#fff;color:#111;font-family:'Anton','Arial Narrow',sans-serif;font-size:82px;line-height:1.1;text-transform:uppercase;text-align:center;padding:26px 30px;letter-spacing:.5px}}
{OLCSS}.ol{{position:absolute;right:60px;bottom:150px;width:190px;height:190px;border:8px solid #fff;gap:30px}}.ol:before,.ol:after{{width:27px;height:62px;border-radius:14px}}
.s{{position:absolute;left:0;right:0;bottom:0;background:rgba(0,0,0,.78);color:#fff;font-weight:700;font-size:34px;line-height:1.3;text-align:center;padding:22px 20px}}''',
 f'''<img src="file://{FUK}/lupe.png"><div class="tag">ONTHULD</div><div class="hh">De 9 hints die hij in 8 maanden gaf. Zij zag er 1.</div>{OLLIE}<div class="s">{E(CTA)}<br>{E(FOOT)}</div>'''))

# 5 notitielijst in donkere telefoon
NI = ["na 23:00 stuurt hij appjes die drie keer zo lang zijn als om 14:00",
      "volgens de chat zitten we in de “praatfase”. het is maand 8",
      "in de laatste maand vroeg ik 9 keer om af te spreken. 2 keer zei hij ja",
      "de AI telde de andere namen in onze chat. één daarvan kwam sinds september 14 keer voor",
      "de AI vroeg: “weet hij dat jij dit een relatie noemt?”"]
add('darknotes', doc('''body{background:#000;color:#fff;padding:0 70px}
.sb{display:flex;justify-content:space-between;align-items:center;padding:34px 6px 0;font-weight:600;font-size:32px}.sb span:last-child{font-size:26px;letter-spacing:2px}
.nav{display:flex;justify-content:space-between;align-items:center;color:#e5b93c;font-size:38px;margin:30px 0 26px}.nav b{font-weight:500}
.dt{text-align:center;color:#8e8e93;font-size:27px;margin-bottom:26px}
h1{font-size:60px;line-height:1.12;font-weight:800;letter-spacing:-.02em;margin-bottom:34px}
li{list-style:none;position:relative;padding-left:48px;font-size:42px;line-height:1.3;margin-bottom:22px;color:#f2f2f7}li:before{content:'–';position:absolute;left:0;color:#8e8e93}
.e{font-size:42px;line-height:1.3;margin-top:30px;color:#f2f2f7}.e i{display:inline-block;width:4px;height:44px;background:#e5b93c;vertical-align:-8px;margin-left:4px}''',
 f'''<div class="sb"><span>00:41</span><span>●●●● 5G ▮</span></div><div class="nav"><b>‹ Notities</b><b>Gereed</b></div><div class="dt">29 november 2026 om 00:41</div>
<h1>dingen die me nooit waren opgevallen tot een AI 8 maanden chat met mijn situationship las</h1><ul>{''.join(f'<li>{E(x)}</li>' for x in NI)}</ul><div class="e" id="end">wist hij niet. ik heb het hem zaterdag gevraagd<i></i></div>'''))

# 6 strip in twee plaatjes
add('strip', doc(f'''body{{background:#17181c}}img{{position:absolute;inset:0;width:1080px;height:1350px;object-fit:fill}}
.c{{position:absolute;left:0;right:0;text-align:center;color:#fff;font-weight:800;letter-spacing:.14em;text-transform:uppercase;font-size:46px}}
.f{{position:absolute;left:0;right:0;bottom:10px;text-align:center;color:#e3e5ea;font-weight:600;font-size:26px}}''',
 f'''<img src="file://{FUK}/strip.png"><div class="c" style="top:578px">Stuur als eerste.</div><div class="c" style="top:1240px">Dan heet het: wanhopig.</div>
<div class="f">Ollie telde wat hij stuurt nadat jij 3 dagen stil bent. Wil je het zien?</div>'''))

# 7 illustratie in twee helften
add('haelften', doc(f'''body{{background:#000}}img{{position:absolute;inset:0;width:1080px;height:1350px;object-fit:cover}}
.t{{position:absolute;top:44px;left:40px;right:40px;text-align:center;font-weight:800;font-size:43px;line-height:1.2;color:#3b2a22}}
.l{{position:absolute;top:238px;width:540px;text-align:center;font-weight:800;font-size:38px;color:#3b2a22}}
.b{{position:absolute;bottom:40px;left:50px;right:50px;text-align:center;color:#3b2a22}}.b p{{font-weight:800;font-size:50px;line-height:1.22;margin:0 0 14px}}.b .s{{font-weight:600;font-size:34px}}''',
 f'''<img src="file://{FDE}/split.png"><div class="t">Hij appte 27 keer “ik mis je”.<br>Ollie keek wanneer.</div>
<div class="l" style="left:0">Zondagavond: 24</div><div class="l" style="left:540px">Zaterdagavond: 0</div>
<div class="b"><p>Jij zag alleen de 27.</p><p class="s">{E(CTA)}<br>{E(FOOT)}</p></div>'''))

# 8 pastel-illustratie "druk"
add('druk', doc(f'''body{{background:#CDEBDC}}img{{position:absolute;left:0;top:0;width:1080px;height:1350px;object-fit:cover}}
.t{{position:absolute;left:60px;right:60px;top:74px;text-align:center;font-weight:800;font-size:68px;line-height:1.14;letter-spacing:-.02em;color:#1d1410}}
.t mark{{background:#FFD95E;color:#1d1410;padding:0 8px;border-radius:8px}}
.b{{position:absolute;left:70px;right:70px;bottom:74px;text-align:center;color:#1d1410}}.b p{{font-size:42px;line-height:1.3}}.b p.s{{font-weight:800;font-size:36px;margin-top:26px}}''',
 f'''<img src="file://{FDE}/bank_mint.png"><div class="t">Is hij nog <mark>“druk”</mark>, of is dat al een antwoord?</div>
<div class="b"><p>“Heb het even druk.”<br>14 keer in 8 maanden.<br>Ollie keek op welke dagen.</p><p class="s">{E(CTA)}</p></div>'''))

# 9 lockscreen met foto als achtergrond (start zondag 13 december)
add('lock', doc(f'''body{{background:#000;color:#fff}}img{{position:absolute;inset:-30px;width:1140px;height:1410px;object-fit:cover;filter:blur(7px) brightness(.62) saturate(1.1)}}
.w{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center}}
.dt{{margin-top:120px;font-size:44px;font-weight:600;opacity:.95}}.tm{{font-size:250px;font-weight:300;line-height:1;letter-spacing:-.03em;margin-top:6px}}
.ns{{position:absolute;left:44px;right:44px;top:560px;display:flex;flex-direction:column;gap:18px}}
.n{{background:rgba(245,245,245,.24);backdrop-filter:blur(30px);border-radius:40px;padding:30px 34px;display:flex;gap:26px;align-items:flex-start}}
.ic{{width:92px;height:92px;border-radius:22px;flex:none;display:flex;align-items:center;justify-content:center;font-size:50px}}.wa{{background:#25d366}}{OLCSS}.ol{{width:92px;height:92px;border-radius:22px;gap:14px}}.ol:before,.ol:after{{width:13px;height:30px}}
.n b{{font-size:38px;display:block;margin-bottom:6px}}.n p{{font-size:38px;line-height:1.28}}.n small{{margin-left:auto;font-size:30px;opacity:.75;white-space:nowrap}}.tx{{flex:1}}.hd{{display:flex}}
.bt{{position:absolute;left:0;right:0;bottom:70px;text-align:center;font-size:36px;font-weight:700}}''',
 f'''<img src="file://{FUK}/bar.png"><div class="w"><div class="dt">zondag 13 december</div><div class="tm">01:14</div></div>
<div class="ns"><div class="n"><div class="ic wa">💬</div><div class="tx"><div class="hd"><b>Daan</b><small>2 min geleden</small></div><p>mis je x</p></div></div>
<div class="n">{OLLIE}<div class="tx"><div class="hd"><b>Ollie</b><small>nu</small></div><p>Ik heb alle 8 maanden gelezen. Ik heb uitgerekend hoe groot de kans is dat jullie over 6 maanden nog samen zijn. Het is een getal. Wil je het zien?</p></div></div></div>
<div class="bt">{E(FOOT)} · whatolliethinks.com</div>'''))

from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        p = await b.new_page(viewport=dict(width=1080, height=1350), device_scale_factor=1)
        for k in ORDER:
            f = f'{OUT}/{k}.html'; open(f, 'w').write(J[k])
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
            ov = await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth]")
            bot = await p.evaluate("Math.max(...[...document.body.querySelectorAll('*:not(img):not(.fade):not(.g)')].map(e=>e.getBoundingClientRect().bottom))")
            if ov != [1350, 1080] or bot > 1350: print('LET OP', k, ov, bot)
            await p.screenshot(path=f'{DEST}/{k}.png')
        print('klaar', len(ORDER)); await b.close()
asyncio.run(main())

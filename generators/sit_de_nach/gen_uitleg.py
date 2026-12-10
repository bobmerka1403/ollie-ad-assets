# Drie nieuwe uitleg-vormen (10-12), naar winnende beeld-ads van What Brandon Thinks (Engels, top 20):
#  - bekentenis-post van een anonieme Facebook-pagina (28346632785011713, sinds 18-11)
#  - brief van de oprichter (2305908850254226, sinds 29-11)  -> CONCEPT: naam en feiten moeten van Ivar komen
#  - roddelblad-kaart "REVEALED" (994541163245555, sinds 26-11)
# Draaien: python3 gen_uitleg.py  (schrijft png's naar ../../2026-12-11-sit-de en ../../2026-12-11-sit-nl)
import html, os, sys, asyncio
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__)); GEN = os.path.dirname(HERE); REPO = os.path.dirname(GEN)
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
FOTO = os.path.join(REPO, '2026-12-11-sit-de', 'foto'); D = '2026-12-11'
BASE = "*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden}body{font-family:Inter,'Helvetica Neue',Arial,sans-serif;-webkit-font-smoothing:antialiased;position:relative}"

T = {
 'NL': dict(page='Anonieme bekentenissen', ini='AB', ago='2 u', num='#4127',
   p=["Mijn situationship (29M) en ik (27V) zijn al 8 maanden aan het “kijken waar het heen gaat”. Elke keer als ik afstand neem, stuurt hij ineens de liefste appjes.",
      "Verbeeld ik het me?",
      "Mijn vriendinnen zeggen van wel. Mijn zus zegt: “hij mist je gewoon”. Dus ik heb onze hele WhatsApp geëxporteerd en door Ollie laten lezen (die site die je chat leest en eerlijk zegt wat hij ziet). De eerste zin die hij schreef:",
      "“Zijn 10 liefste berichten kwamen allemaal binnen 24 uur nadat jij…"], more='Meer weergeven', like='Vind ik leuk', com='Reageren', share='Delen',
   note='Gedramatiseerd voorbeeld. Jouw rapport is gebaseerd op je eigen chat.',
   fh='Door Ollie is er al heel wat <span class="o">ruzie</span> ontstaan.',
   fb=["Dat klinkt als iets om je voor te schamen. Ik ben [naam], en ik heb Ollie gemaakt.",
       "Ollie is een AI. Je geeft hem de chat met je partner, je scharrel of je ex, uit WhatsApp of iMessage, en hij leest elk bericht dat jullie elkaar ooit stuurden. Daarna schrijft hij eerlijk op wat hij ziet.",
       "Klanten schrijven ons dat het klopt. Dat ze voor het eerst zagen waar ze echt stonden. Soms volgt daar een goed gesprek op. Soms ruzie. En sommigen beseffen dat ze hun tijd aan de verkeerde besteden.",
       "Ollie zegt tegen niemand dat hij weg moet. Hij kiest geen kant. Hij leest alles en zegt wat hij ziet. Wat je daarna doet, is aan jou.",
       "Wie blijft, blijft met open ogen. Wie gaat, weet waarom.", "<b>Niemand hoeft nog te gissen.</b>",
       "De preview is gratis. Je betaalt alleen als je het geweldig vindt."], fs='[naam]', fr='Oprichter, What Ollie Thinks',
   tag='ONTHULD', th='Wat zijn 10 liefste appjes met elkaar gemeen hebben', ts='Ollie las 8 maanden chat. Gratis preview · ⭐ 4,7 sterren'),
 'DE': dict(page='Anonyme Beichten', ini='AB', ago='2 Std.', num='#4127',
   p=["Meine Situationship (29M) und ich (27W) „schauen“ seit 8 Monaten, „wo das hinführt“. Manchmal antwortet er nach zwei Minuten, manchmal erst am nächsten Tag.",
      "Bin ich ihm egal, oder bilde ich mir das ein?",
      "Meine Freundinnen sagen: „Der hat halt viel zu tun.“ Meine Schwester sagt: „Vergiss ihn.“ Also hab ich unseren ganzen WhatsApp-Chat exportiert und Ollie lesen lassen (die Seite, die deinen Chat liest und dir ehrlich sagt, was sie sieht). Der erste Satz, den er geschrieben hat:",
      "„Er antwortet dir im Schnitt nach 4 Stunden. Außer an den Tagen, an denen du…"], more='Mehr anzeigen', like='Gefällt mir', com='Kommentieren', share='Teilen',
   note='Dramatisiertes Beispiel. Dein Bericht basiert auf deinem eigenen Chat.',
   fh='Wegen Ollie gab es schon ziemlich viel <span class="o">Streit</span>.',
   fb=["Das klingt nach etwas, wofür man sich schämen sollte. Ich bin [Name], und ich habe Ollie gebaut.",
       "Ollie ist eine KI. Du gibst ihm den Chat mit deinem Partner, deiner Situationship oder deinem Ex, aus WhatsApp oder iMessage, und er liest jede Nachricht, die ihr euch je geschickt habt. Dann schreibt er ehrlich auf, was er sieht.",
       "Kundinnen schreiben uns, dass es stimmt. Dass sie zum ersten Mal gesehen haben, wo sie wirklich stehen. Manchmal folgt darauf ein gutes Gespräch. Manchmal Streit. Und manche merken, dass sie ihre Zeit an den Falschen verschwenden.",
       "Ollie sagt niemandem, dass er gehen soll. Er ergreift keine Partei. Er liest alles und sagt, was er sieht. Was du danach machst, entscheidest du.",
       "Wer bleibt, bleibt mit offenen Augen. Wer geht, weiß warum.", "<b>Niemand muss mehr raten.</b>",
       "Die Vorschau ist kostenlos. Du zahlst nur, wenn sie dir gefällt."], fs='[Name]', fr='Gründer, What Ollie Thinks',
   tag='ENTHÜLLT', th='Er hat 4 von 31 Treffen vorgeschlagen. Was die 4 gemeinsam haben', ts='Willst du sehen, was in eurem Chat steht?<br>Kostenlose Vorschau · ⭐ 4,7 Sterne'),
}

def beichte(t):
    ps = ''.join(f'<p>{E(x)}</p>' for x in t['p'][:-1]) + f'<p>{E(t["p"][-1])} <span class="m">{E(t["more"])}</span></p>'
    ghost = '<div class="g"><i style="width:70%"></i><i style="width:48%"></i></div>'
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}
body{{background:#e9ebee;padding:0}}
.g{{background:#fff;height:84px;padding:20px 40px;filter:blur(3px);opacity:.75}}.g i{{display:block;height:20px;border-radius:10px;background:#d8dade;margin-bottom:16px}}
.post{{background:#fff;margin:14px 0;padding:36px 52px 0}}
.hd{{display:flex;align-items:center;gap:24px;margin-bottom:34px}}.av{{width:96px;height:96px;border-radius:50%;background:#c9ccd1;color:#fff;font-weight:700;font-size:38px;display:flex;align-items:center;justify-content:center}}
.hd b{{font-size:40px;color:#050505;display:block}}.hd small{{font-size:28px;color:#65676b}}.dots{{margin-left:auto;font-size:44px;color:#65676b;letter-spacing:3px}}
.n{{font-size:42px;color:#050505;margin-bottom:20px}}p{{font-size:38px;line-height:1.34;color:#050505;margin-bottom:24px}}.m{{color:#65676b;font-weight:600}}
.ac{{display:flex;justify-content:space-around;border-top:2px solid #e4e6eb;padding:26px 0;margin-top:6px;font-size:32px;font-weight:600;color:#65676b}}
.x{{position:absolute;left:0;right:0;bottom:14px;text-align:center;font-size:21px;color:#8a8d91}}
</style></head><body>{ghost}<div class="post"><div class="hd"><div class="av">{t["ini"]}</div><div><b>{E(t["page"])}</b><small>{t["ago"]} · 🌐</small></div><div class="dots">···</div></div>
<div class="n">{t["num"]}</div>{ps}<div class="ac"><span>👍 {E(t["like"])}</span><span>💬 {E(t["com"])}</span><span>↪ {E(t["share"])}</span></div></div>{ghost}<div class="x">{E(t["note"])}</div></body></html>'''

def brief(t):
    ps = ''.join(f'<p>{x}</p>' for x in t['fb'])
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}
body{{background:#fff;padding:64px 78px;color:#111}}
h1{{font-size:54px;line-height:1.2;font-weight:800;letter-spacing:-.01em;margin-bottom:34px}}
.o{{display:inline-block;padding:0 22px;border:5px solid #d62828;border-radius:50%/60%;transform:rotate(-2deg)}}
p{{font-size:34px;line-height:1.38;margin-bottom:26px;color:#1a1a1a}}
.s{{margin-top:26px;font-size:33px;font-weight:800}}.r{{font-size:28px;color:#666;margin-top:6px}}
</style></head><body><h1>{t["fh"]}</h1>{ps}<div class="s">{E(t["fs"])}</div><div class="r">{E(t["fr"])}</div></body></html>'''

def onthuld(t):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}
body{{background:#000}}img{{position:absolute;inset:0;width:1080px;height:1350px;object-fit:cover}}
.tag{{position:absolute;top:70px;left:50%;transform:translateX(-50%);background:#d62828;color:#fff;font-weight:900;font-size:58px;letter-spacing:.06em;padding:10px 34px}}
.h{{position:absolute;top:186px;left:70px;right:70px;background:#fff;color:#111;font-family:'Anton','Arial Narrow',sans-serif;font-size:82px;line-height:1.1;text-transform:uppercase;text-align:center;padding:26px 30px;letter-spacing:.5px}}
.av{{position:absolute;right:60px;bottom:120px;width:190px;height:190px;border-radius:50%;background:#111;border:8px solid #fff;display:flex;align-items:center;justify-content:center;gap:30px}}.av:before,.av:after{{content:"";width:27px;height:62px;border-radius:14px;background:#fff}}
.s{{position:absolute;left:0;right:0;bottom:0;background:rgba(0,0,0,.72);color:#fff;font-weight:700;font-size:32px;line-height:1.3;text-align:center;padding:20px 20px;white-space:nowrap}}
</style></head><body><img src="file://{FOTO}/lupe.png"><div class="tag">{E(t["tag"])}</div><div class="h">{E(t["th"])}</div><div class="av"></div><div class="s">{t["ts"]}</div></body></html>'''

from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        p = await b.new_page(viewport=dict(width=1080, height=1350), device_scale_factor=1)
        for lang, t in T.items():
            dest = os.path.join(REPO, f'2026-12-11-sit-{lang.lower()}')
            for k, h in (('beichte', beichte(t)), ('gruenderbrief_CONCEPT', brief(t) if lang == 'NL' else brief(t).replace('p{font-size:34px;line-height:1.38;margin-bottom:26px', 'p{font-size:31px;line-height:1.36;margin-bottom:21px')), ('enthuellt', onthuld(t))):
                name = f'SIT3_{k}_{lang}_{D}'; f = f'{OUT}/{name}.html'; open(f, 'w').write(h)
                await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
                ov = await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth, document.body.scrollHeight]")
                bot = await p.evaluate("Math.max(...[...document.body.querySelectorAll('*')].map(e=>e.getBoundingClientRect().bottom))")
                if ov[:2] != [1350, 1080] or bot > 1350: print('LET OP', name, ov, bot)
                await p.screenshot(path=f'{dest}/{name}.png')
        print('klaar'); await b.close()
asyncio.run(main())

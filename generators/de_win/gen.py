# DE WIN statics 8-12 (Duitsland verbreden: de vormen die in NL en DE winnen, in het Duits).
# Nieuw: notitielijst, compare-kaart, reddit, brief, kaart op kleurverloop en WhatsApp-chat voor beste vriend,
# plus een nieuwe versie van de lockscreen "effort" (oude had een verkeerde weekdag en "212 Mal zuerst geschrieben").
# De warning, de brief ex en de reddit situationship van de set zijn bestaande beelden:
# 2026-11-09/v2/C2_warning_de_v1_4x5.png, 2026-11-09/v2/C1_apology_de_ex_4x5.png, reddit/de_rd0_4x5.png.
# Draaien: python3 gen.py [map voor html]  (schrijft png's naar ../../2026-12-08-de-win)
import html, os, re, sys, asyncio
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__))
GEN = os.path.dirname(HERE)
REPO = os.path.dirname(GEN)
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out')
DEST = os.path.join(REPO, '2026-12-08-de-win')
os.makedirs(OUT, exist_ok=True); os.makedirs(DEST, exist_ok=True)
D = '2026-12-08'
J = {}

s = open(f'{GEN}/uitleg/genI_reddit.py').read()
rd = {}; exec(s.split('\nV = [')[0].replace("OUT = '/home/claude/pools1124/I'", f"OUT = '{OUT}'") + '\ndef page' + s.split('\ndef page')[1].split('\njobs = []')[0], rd)
rd['END'] = "Ich hatte keine Ahnung, dass das alles in unserem Chat steckt. Die Vorschau ist kostenlos, schau sie dir an, wenn du wirklich die Wahrheit wissen willst."
rd['NOTE'] = "Dramatisiertes Beispiel. Dein Bericht basiert auf deinem eigenen Chat."
src = open(f'{GEN}/uitleg/gen_apology_warning_lock.py').read().split('V = {}')[0]
aw = {}; exec(src.replace("OUT = '/home/claude/batch1109/v2'", f"OUT = '{OUT}/_unused'"), aw)
wsrc = open(f'{GEN}/de_mix/gen.py').read().split("\nADS = {")[0]
w = {}; exec(wsrc.replace("OUT = '/home/claude/de_mix'", f"OUT = '{OUT}/_unused2'"), w)

# 1 notitielijst beste vriend (vertaling van de NL-winner; regel "hij appt 7 van de 10 keer als eerste" vervangen)
n = open(f'{GEN}/notes2/gen.py').read()
CSS = re.search(r'CSS = """(.*?)"""', n, re.S).group(1)
date = '22. November 2026 um 00:41'
title = 'dinge, die ich gelernt hab, als eine KI 6 jahre chat mit meinem besten freund gelesen hat'
items = ['er hat mir 11 hinweise gegeben. ich hab 2 davon bemerkt',
         'er hat von jedem typen gehört, den ich gedatet hab. keiner von ihnen hat ihn je kennengelernt',
         'er nennt mich „my person“. 41-mal',
         'als ich jemanden kennengelernt hab, hat er plötzlich nur noch halb so viel geschrieben',
         'die KI hat mich gefragt: „hat dir das noch nie jemand gesagt?“']
end = "hatte mir noch nie jemand gesagt. ich sag's ihm am samstag"
li = ''.join(f'<li>{E(i)}</li>' for i in items)
NOTES = f'BF_notes_besterfreund_DE_{D}'
J[NOTES] = f'<!doctype html><html style="--k:1;--p:1"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="d">{E(date)}</div><h1>{E(title)}</h1><ul>{li}</ul><div class="end" id="end">{E(end)}<span class="cur"></span></div></body></html>'

# 2 compare-kaart beste vriend (vertaling van de NL-winner; "3 min reactietijd" vervangen door "wat hij onthoudt")
c = open(f'{GEN}/top10/out/c8.html').read()
rep = [('He says “just friends”. Six years of chat disagree.', 'Er sagt „nur Freunde“. Sechs Jahre Chat sagen etwas anderes.'),
       ('WHAT HE SAYS', 'WAS ER SAGT'), ('WHAT THE CHAT SAYS', 'WAS DER CHAT SAGT'),
       ("“we're just friends”", '„wir sind nur freunde“'), ('“i text everyone like this”', '„so schreib ich mit allen“'),
       ("“you're like a sister to me”", '„du bist wie eine schwester für mich“'), ("“i'm happy for you two”", '„ich freu mich für euch“'),
       ('<b>3 min</b><span>his median reply time. for six years</span>', '<b>14×</b><span>kam er auf etwas zurück, das du nur einmal erwähnt hast</span>'),
       ('he called you “my person”', 'hat er dich „my person“ genannt'),
       ('his messages dropped by half every time you dated someone', 'seine Nachrichten halbierten sich jedes Mal, wenn du jemanden gedatet hast'),
       ('9 of 10', '9 von 10'), ('hints he dropped that you never noticed', 'Hinweise von ihm, die du nie bemerkt hast'),
       ('Free preview · ⭐ 4.7 stars', 'Kostenlose Vorschau · ⭐ 4,7 Sterne')]
for a, b in rep:
    assert a in c, a
    c = c.replace(a, b)
J[f'BF_compare_besterfreund_DE_{D}'] = c.replace('.s b{font-size:64px', '.s b{font-size:58px').replace('.s span{font-size:32px;line-height:1.24', '.s span{font-size:29px;line-height:1.22')

# 3 reddit-post beste vriend (vertaling van NL v2)
h = rd['page'](
    "Ich habe 6 Jahre Chat mit meinem besten Freund auf diese Website namens whatolliethinks.com hochgeladen, weil alle sagen, dass er auf mich steht. Ich war mir sicher, dass sie falschliegen.",
    ["Die Hinweise, die er gegeben hat: 11. Die Hinweise, die ich bemerkt habe: 2.",
     "Jedes Mal, wenn ich jemanden kennengelernt habe, hat er nur noch halb so viel geschrieben. Sobald es vorbei war, war alles wieder wie vorher.",
     "Die Rolle, die ich dachte zu spielen: seine beste Freundin. Die Rolle, die ich wirklich spiele: die, der er alles als Erste erzählt.",
     "Ollies Fazit zu seinen Gefühlen: Für ihn ist das keine Freundschaft. Damit hatte ich nicht gerechnet.",
     "Ollies wichtigste Erkenntnis: Er sagt es seit Jahren auf jede erdenkliche Art, nur nicht laut."])
h = h.replace('>Comment<', '>Kommentieren<').replace('>Share<', '>Teilen<')
assert 'Kommentieren' in h and 'Teilen' in h
J[f'BF_reddit_besterfreund_DE_{D}'] = h.replace('font-size:46px', 'font-size:43px').replace('gap:28px;font-size:33px', 'gap:22px;font-size:31px')

# 4 apology-brief beste vriend (vertaling van NL v2)
J[f'BF_apology_besterfreund_DE_{D}'] = aw['apology']("Wir schulden deinem besten Freund eine offizielle Entschuldigung",
    ["Du hast den Chat hochgeladen, um zu beweisen, dass ihr nur Freunde seid. Sechs Jahre Nachrichten.",
     "Ollie hat sie alle gelesen. Dann kam das Kapitel „Was er dir sagen wollte“."],
    "11 Hinweise. Du hast 2 bemerkt. Die Vorschau ist kostenlos.", "Sorry (nicht sorry),", 1350)

# 5 kaart op kleurverloop
J[f'BF_card_nurfreunde_DE_{D}'] = '''<!doctype html><html><head><meta charset="utf-8"><style>
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden;font-family:'Inter','Noto Color Emoji',sans-serif}
body{background:radial-gradient(90% 70% at 85% 80%,#FFC233 0%,#FF8A2A 38%,#FF4F4F 72%,#FF3D6E 100%);display:flex;align-items:center;justify-content:center}
.t{color:#fff;font-weight:800;font-size:70px;line-height:1.18;letter-spacing:-.02em;text-align:center;padding:0 90px;text-shadow:0 2px 14px rgba(160,40,0,.18)}
.t p+p{margin-top:86px}
</style></head><body><div class="t"><p>er meinte „wir sind nur freunde“, also hab ich einer KI all unsere 9.000 nachrichten gegeben, für eine zweite meinung.</p><p>die KI meinte: mädel.</p></div></body></html>'''

# 6 WhatsApp-chat met kaart (hints)
CAP = "mein bester freund steht auf mich 😭"
t = '23:14'
J[f'BF_chat_hinweise_DE_{D}'] = w['wa']('Jonas', 'J', [('me', 'ich hab unseren ganzen chat in eine ki gepackt', t),
    ('card', 'Was Jonas dir sagen wollte', '11 Hinweise gegeben. 2 bemerkt. 9\u00a0Mal hat er einen Witz über deine Dates gemacht.', 'Das waren nie Witze. Er will dich.'),
    ('me', 'die ki denkt also, du stehst auf mich. stimmt das?', t), ('them', 'ehrlich gesagt... ja, stimmt', t)], caption=CAP)

# 7 lockscreen effort, nieuwe versie. 8 december 2026 is een dinsdag.
J[f'EFFORT_lock_DE_{D}'] = aw['lock']("9:12", "Dienstag, 8. Dezember", "Er", "vor 9 Std.", "haha",
    "Ich habe alle 11.000 Nachrichten gelesen. Ich weiß, wer hier wem hinterherläuft, und es ist nicht 50/50. Willst du es sehen?", 1350).replace('>now<', '>jetzt<')
assert '>jetzt<' in J[f'EFFORT_lock_DE_{D}']

import datetime
assert datetime.date(2026, 12, 8).weekday() == 1  # dinsdag

from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        p = await b.new_page(viewport=dict(width=1080, height=1350), device_scale_factor=1)
        for k, hh in J.items():
            f = f'{OUT}/{k}.html'; open(f, 'w').write(hh)
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
            if k == NOTES:
                kk, pp = 1, 1
                for i in range(40):
                    bot = await p.evaluate("document.getElementById('end').getBoundingClientRect().bottom")
                    if bot <= 1262: break
                    if pp > 0.62: pp -= 0.08
                    else: kk -= 0.02
                    await p.evaluate("([k,pp])=>{document.documentElement.style.setProperty('--k',k);document.documentElement.style.setProperty('--p',pp)}", [kk, pp])
                print(k, 'k', round(kk, 2), 'p', round(pp, 2), 'bottom', round(bot))
            ov = await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth]")
            print(k, 'scroll', ov)
            await p.screenshot(path=f'{DEST}/{k}.png')
        await b.close()
asyncio.run(main())

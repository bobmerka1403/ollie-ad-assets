# DE 10-12 BF statics (9-12 avond): beste vriend ("Ist er wirklich nur ein Freund?"), Duitsland, alleen voor vrouwen.
# Tien vormen, elk met een eigen hoofdbevinding:
#  1 notitielijst, 2 compare-kaart, 3 reddit, 4 brief, 5 kaart op kleurverloop, 6 WhatsApp-chat met kaart: herbouw van de
#    beste-vriend-beelden uit de_win/ (vertaling van de NL-winners), nu overal "Andeutungen" en 9 von 11 in de compare-kaart
#  7 lockscreen en 8 waarschuwing: vertaling van NL BF v2
#  9 chat met waarzegster: Brandons static (EN tekst uit de tracker, rij 25), lichte chat zoals UK SIT2
#  10 frueher / heute: vorm van Brandons Duitse static, eigen tekst voor beste vriend
# Draaien: python3 gen.py [map voor html]  (schrijft BF_*_DE_2026-12-10.png naar ../../2026-12-10-de-bf)
import html, os, sys, asyncio, datetime
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__))
GEN = os.path.dirname(HERE); REPO = os.path.dirname(GEN)
SRC = os.path.join(GEN, 'sit_nlde')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
DEST = os.path.join(REPO, '2026-12-10-de-bf'); os.makedirs(DEST, exist_ok=True)
sys.argv = [sys.argv[0], OUT]
ns = {'__file__': os.path.join(SRC, 'gen.py')}
exec(open(os.path.join(SRC, 'gen.py')).read().split('\nL = {')[0], ns)
rd, aw, w, notes, compare, card, BASE = (ns[k] for k in ('rd', 'aw', 'w', 'notes', 'compare', 'card', 'BASE'))
tn = {'__file__': os.path.join(SRC, 'gen_toen_nu.py')}
exec(open(os.path.join(SRC, 'gen_toen_nu.py')).read().split('\nJ = {')[0], tn)
D = '2026-12-10'
assert datetime.date(2026, 12, 10).weekday() == 3  # donderdag
FOOT = 'Kostenlose Vorschau · ⭐ 4,7 Sterne'; NOTE = 'Dramatisiertes Beispiel. Dein Bericht basiert auf deinem eigenen Chat.'
J = {}; NOTEKEYS = []
def add(k, h): J[f'BF_{k}_DE_{D}'] = h

# 1 notitielijst
NOTEKEYS.append(f'BF_notes_besterfreund_DE_{D}')
add('notes_besterfreund', notes('22. November 2026 um 00:41', 'dinge, die ich gelernt hab, als eine KI 6 jahre chat mit meinem besten freund gelesen hat',
    ['er hat 11 andeutungen gemacht. ich hab 2 davon bemerkt',
     'er hat von jedem typen gehört, den ich gedatet hab. keiner von ihnen hat ihn je kennengelernt',
     'er nennt mich „my person“. 41-mal',
     'als ich jemanden kennengelernt hab, hat er plötzlich nur noch halb so viel geschrieben',
     'die KI hat mich gefragt: „hat dir das noch nie jemand gesagt?“'], "hatte mir noch nie jemand gesagt. ich sag's ihm am samstag"))

# 2 compare-kaart
add('compare_besterfreund', compare('Er sagt „nur Freunde“. Sechs Jahre Chat sagen etwas anderes.', 'WAS ER SAGT', 'WAS DER CHAT SAGT',
    ['„wir sind nur freunde“', '„so schreib ich mit allen“', '„du bist wie eine schwester für mich“', '„ich freu mich für euch“'],
    [('14×', 'kam er auf etwas zurück, das du nur einmal erwähnt hast'), ('41×', 'hat er dich „my person“ genannt'),
     ('½', 'seine Nachrichten halbierten sich jedes Mal, wenn du jemanden gedatet hast'), ('9 von 11', 'Andeutungen von ihm, die du nie bemerkt hast')], FOOT))

# 3 reddit
rd['END'] = "Ich hatte keine Ahnung, dass das alles in unserem Chat steckt. Die Vorschau ist kostenlos, schau sie dir an, wenn du wirklich die Wahrheit wissen willst."; rd['NOTE'] = NOTE
h = rd['page']("Ich habe 6 Jahre Chat mit meinem besten Freund auf diese Website namens whatolliethinks.com hochgeladen, weil alle sagen, dass er auf mich steht. Ich war mir sicher, dass sie falschliegen.",
    ["Die Andeutungen, die er gemacht hat: 11. Die Andeutungen, die ich bemerkt habe: 2.",
     "Jedes Mal, wenn ich jemanden kennengelernt habe, hat er nur noch halb so viel geschrieben. Sobald es vorbei war, war alles wieder wie vorher.",
     "Die Rolle, die ich dachte zu spielen: seine beste Freundin. Die Rolle, die ich wirklich spiele: die, der er alles als Erste erzählt.",
     "Ollies Fazit zu seinen Gefühlen: Für ihn ist das keine Freundschaft. Damit hatte ich nicht gerechnet.",
     "Ollies wichtigste Erkenntnis: Er sagt es seit Jahren auf jede erdenkliche Art, nur nicht laut."])
h = h.replace('>Comment<', '>Kommentieren<').replace('>Share<', '>Teilen<'); assert 'Kommentieren' in h and 'Teilen' in h
add('reddit_besterfreund', h.replace('font-size:46px', 'font-size:43px').replace('gap:28px;font-size:33px', 'gap:22px;font-size:31px'))

# 4 brief
add('apology_besterfreund', aw['apology']("Wir schulden deinem besten Freund eine offizielle Entschuldigung",
    ["Du hast den Chat hochgeladen, um zu beweisen, dass ihr nur Freunde seid. Sechs Jahre Nachrichten.",
     "Ollie hat sie alle gelesen. Dann kam das Kapitel „Was er dir sagen wollte“."],
    "11 Andeutungen. Du hast 2 bemerkt. Die Vorschau ist kostenlos.", "Sorry (nicht sorry),", 1350))

# 5 kaart op kleurverloop
add('card_nurfreunde', card('er meinte „wir sind nur freunde“, also hab ich einer KI all unsere 9.000 nachrichten gegeben, für eine zweite meinung.', 'die KI meinte: mädel.').replace('.t p+p{', '.t p{text-wrap:balance}.t p+p{'))

# 6 WhatsApp-chat met kaart
t = '23:14'
add('chat_andeutungen', w['wa']('Jonas', 'J', [('me', 'ich hab unseren ganzen chat in eine ki gepackt', t),
    ('card', 'Was Jonas dir sagen wollte', '11 Andeutungen gemacht. 2 bemerkt. 9‑mal hat er einen Witz über deine Dates gemacht.', 'Das waren nie Witze. Er will dich.'),
    ('me', 'die ki denkt also, du stehst auf mich. stimmt das?', t), ('them', 'ehrlich gesagt... ja, stimmt', t)], caption='mein bester freund steht auf mich 😭'))

# 7 lockscreen. 10 december 2026 is een donderdag.
lk = aw['lock']("23:47", "Donnerstag, 10. Dezember", "Er", "vor 2 Min.", "haha du bist echt meine beste freundin",
    "Ich habe alle 9.000 Nachrichten gelesen. Für ihn ist das keine Freundschaft. Willst du sehen, warum?", 1350)
assert '>now<' in lk; add('lock', lk.replace('>now<', '>jetzt<'))

# 8 waarschuwing
wn = aw['warning']("WARNUNG", "Nebenwirkungen, wenn du Ollie den Chat mit deinem besten Freund lesen lässt:",
    ["Sehen, was er wirklich für dich fühlt", "Die Andeutungen zählen, die du übersehen hast", "Nicht mehr jede Nachricht mit deinen Freundinnen analysieren",
     "Dich nicht mehr fragen, was er gemeint hat", "Genau wissen, was du ihm jetzt schreiben sollst"],
    "Ollie liest jede Nachricht. Bei „wir sind nur Freunde“ macht er nicht mit.", 1350)
assert '.t{font-size:110px' in wn; add('warning', wn.replace('.t{font-size:110px', '.t{font-size:96px'))

# 9 chat met waarzegster (lichte chat, zelfde bouw als UK SIT2)
def light_chat(title, cap, msgs):
    rows = ''.join(f'<div class="m {s}"><span>{E(x)}</span><i>{tm}{" ✓✓" if s == "me" else ""}</i></div>' for s, x, tm in msgs)
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}
body{{background:#efe7dd;font-family:Inter,'Noto Color Emoji',system-ui,sans-serif}}
.h{{height:150px;background:#f6f6f6;border-bottom:1px solid #d9d9d9;display:flex;align-items:center;padding:0 40px;gap:26px}}
.av{{width:92px;height:92px;border-radius:50%;background:#c9b6e4;display:flex;align-items:center;justify-content:center;font-size:44px}}
.h b{{font-size:44px;color:#111;display:block}}.h small{{font-size:30px;color:#667}}
.cap{{margin:34px auto 4px;width:max-content;max-width:900px;background:#111;color:#fff;font-weight:800;font-size:39px;line-height:1.2;padding:14px 26px;border-radius:14px;text-align:center;text-wrap:balance}}
.c{{padding:20px 40px;display:flex;flex-direction:column;gap:14px}}
.m{{max-width:820px;padding:20px 28px 14px;border-radius:26px;font-size:40px;line-height:1.24;color:#111;box-shadow:0 2px 3px rgba(0,0,0,.12)}}
.m i{{display:block;text-align:right;font-style:normal;font-size:26px;color:#7a8a8f;margin-top:6px}}
.th{{background:#fff;align-self:flex-start}}.me{{background:#d9fdd3;align-self:flex-end}}
.f{{position:absolute;left:0;right:0;bottom:0;height:120px;background:#f6f6f6;border-top:1px solid #d9d9d9;display:flex;align-items:center;padding:0 40px}}
.f div{{flex:1;height:76px;border-radius:38px;background:#fff;border:1px solid #d5d5d5;display:flex;align-items:center;padding:0 30px;font-size:34px;color:#99a}}
</style></head><body><div class="h"><div class="av">🔮</div><div><b>{E(title)}</b><small>online</small></div></div>
<div class="cap" id="cap">{E(cap)}</div><div class="c" id="c">{rows}</div><div class="f" id="f"><div>Nachricht</div></div></body></html>'''
add('wahrsagerin', light_chat('Wahrsagerin ✨', '60 € für eine wahrsagerin: steht mein bester freund auf mich? 💀',
    [('th', 'Lukas hat Gefühle für dich, aber er ist noch nicht so weit 🙏✨', '21:12'), ('me', 'du bist gefeuert. ich hab was besseres gefunden', '21:40'),
     ('me', 'eine KI namens ollie. ich hab ihr meinen ganzen chat mit lukas gegeben und sie hat einen ganzen bericht über uns beide geschrieben', '21:40'),
     ('me', 'endlich versteh ich lukas. sie hat alle 6 jahre gelesen. du nur meine hand', '21:41')]))

# 10 frueher / heute
fh = tn['page'](['Früher: „viel spaß heute abend.“', 'Heute: „schreib, wenn du zuhause bist.“', 'Seit wann eigentlich?'], '8. Februar 2026', 'viel spaß heute abend 😊', 'Heute', 'mach ich 😊', 'schreib, wenn du zuhause bist',
    'Ollie, nach 6 Jahren WhatsApp', 'Lena, bis zum 14. März hat er dir vor jedem Date „viel Spaß“ gewünscht. 19-mal. Danach kein einziges Mal. Seitdem schreibt er „schreib, wenn du zuhause bist“.', 'So schreibt kein Kumpel. So schreibt jemand, der wartet, bis du wieder da bist.')
assert 'font-size:46px;line-height:1.1' in fh; assert '<i>23:12</i>' in fh  # 'heute abend' hoort niet om 23:12
add('frueher_heute', fh.replace('font-size:46px;line-height:1.1', 'font-size:42px;line-height:1.1').replace('<i>23:12</i>', '<i>18:42</i>'))

from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        p = await b.new_page(viewport=dict(width=1080, height=1350), device_scale_factor=1)
        for k, hh in J.items():
            f = f'{OUT}/{k}.html'; open(f, 'w').write(hh)
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
            if k in NOTEKEYS:
                kk, pp = 1, 1
                for i in range(40):
                    bot = await p.evaluate("document.getElementById('end').getBoundingClientRect().bottom")
                    if bot <= 1262: break
                    if pp > 0.62: pp -= 0.08
                    else: kk -= 0.02
                    await p.evaluate("([k,pp])=>{document.documentElement.style.setProperty('--k',k);document.documentElement.style.setProperty('--p',pp)}", [kk, pp])
                print(k, 'k', round(kk, 2), 'p', round(pp, 2), 'bottom', round(bot))
            ov = await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth, Math.round(Math.max(...[...document.body.querySelectorAll('*')].map(e=>e.getBoundingClientRect().bottom))), Math.round(Math.max(...[...document.body.querySelectorAll('*')].map(e=>e.getBoundingClientRect().right)))]")
            extra = ''
            if 'wahrsagerin' in k: extra = await p.evaluate("[Math.round(document.getElementById('cap').getBoundingClientRect().width), Math.round(document.getElementById('c').getBoundingClientRect().bottom), Math.round(document.getElementById('f').getBoundingClientRect().top)]")
            if 'frueher' in k: extra = await p.evaluate("[Math.round(document.getElementById('r').getBoundingClientRect().bottom), Math.round(Math.max(...[...document.querySelectorAll('.chips span')].map(s=>s.getBoundingClientRect().right)))]")
            if 'chat_' in k: extra = await p.evaluate("[Math.round(document.querySelector('.th').getBoundingClientRect().bottom), Math.round(document.querySelector('.inp').getBoundingClientRect().top)]")
            print(k, ov, extra, '' if ov[:2] == [1350, 1080] and ov[2] <= 1350 and ov[3] <= 1080 else 'LET OP')
            await p.screenshot(path=f'{DEST}/{k}.png')
        await b.close(); print('klaar', len(J))
asyncio.run(main())

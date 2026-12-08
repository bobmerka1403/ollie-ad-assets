# DE 09-12 SIT statics, invalshoek "goed nieuws" (8-12 avond): hij houdt je niet aan het lijntje, hij durft het niet te zeggen.
# Zelfde vormen als NL 09-12 SIT (generators/sit_nlde), andere invalshoek, elke ad een eigen bevinding.
#  - carrousel (8 kaarten), foto met chat, frueher/heute: vormen van What Brandon Thinks NL/DE
#  - chat met beste vriendin: Brandons "good news"-static (EN plek 1), inhoud letterlijk omgezet naar het Duits
#  - notitielijst, compare, reddit, brief, lockscreen, kaart op kleurverloop: eigen bewezen vormen
# Draaien: python3 gen.py [map voor html]  (schrijft png's naar ../../2026-12-09-sit, namen SIT_gut_*_DE_2026-12-09.png)
import html, os, sys, asyncio, datetime
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), 'sit_nlde')
sys.argv = sys.argv[:2]
ns = {'__file__': os.path.join(SRC, 'gen.py')}
exec(open(os.path.join(SRC, 'gen.py')).read().split('\nL = {')[0], ns)
rd, aw, w, photochat, notes, compare, card, cover, chatcard, DEST, D, OUT, FOTO = (ns[k] for k in ('rd', 'aw', 'w', 'photochat', 'notes', 'compare', 'card', 'cover', 'chatcard', 'DEST', 'D', 'OUT', 'FOTO'))
car = {'__file__': os.path.join(SRC, 'gen_car_v2.py')}
exec(open(os.path.join(SRC, 'gen_car_v2.py')).read().split('\nL = {')[0], car)
report2, reaction = car['report2'], car['reaction']
tn = {'__file__': os.path.join(SRC, 'gen_toen_nu.py')}
exec(open(os.path.join(SRC, 'gen_toen_nu.py')).read().split('\nJ = {')[0], tn)
assert datetime.date(2026, 12, 9).weekday() == 2  # woensdag
P = 'SIT_gut'; S = f'DE_{D}'
FOOT = 'Kostenlose Vorschau · ⭐ 4,7 Sterne'; NOTE = 'Dramatisiertes Beispiel. Dein Bericht basiert auf deinem eigenen Chat.'

J = {}; NOTEKEYS = []
# 1. carrousel: omslag, vijf appjes, rapport dat de appjes uitlegt, zijn reactie
J[f'{P}_car1_omslag_{S}'] = cover(f'{FOTO}/omslag_de.png', E('Was meine Situationship diesen Monat so schreibt ➡️'))
CARDS = [
 ("ich hab ganz normal gefragt 🙂", 'Dienstag', [('me', 'was sind wir eigentlich', '22:14'), ('th', 'puh', '22:17'), ('th', 'können wir das nicht schreiben, sondern reden', '22:17'), ('me', 'ok wann', '22:18'), ('th', 'mal schauen 😅', '22:23')]),
 ("nach dem wochenende kam das 💀", 'Sonntag', [('th', 'war echt schön mit dir', '20:41'), ('th', 'fast schon zu schön', '20:44'), ('me', 'was soll das heißen', '20:47'), ('th', 'nichts. vergiss es haha', '20:50')]),
 ("meine schwester heiratet im mai, also hab ich ihn gefragt", 'Mittwoch', [('me', 'kommst du mit zur hochzeit meiner schwester?', '19:06'), ('th', 'als was', '19:07'), ('me', 'als... du?', '19:08'), ('th', 'muss ich dann tanzen 😂', '19:19')]),
 ("und dann das, um halb 2 nachts", 'Freitag', [('th', 'schläfst du schon', '01:22'), ('th', 'ich wollte dir was sagen', '01:23'), ('me', 'was denn', '01:25'), ('th', 'ach egal. schlaf gut ❤️', '01:26')]),
 ("und dann kam das beste 🏆", 'Gestern', [('me', 'ich mag dich wirklich. willst du das hier auch?', '21:02'), ('th', 'du weißt doch, dass ich nicht gut in sowas bin', '21:09'), ('me', 'das ist keine antwort', '21:10'), ('th', 'ich weiß, wie du deinen kaffee trinkst. zählt das', '21:14'), ('th', '😅', '21:14')]),
]
for i, (cap, day, rows) in enumerate(CARDS):
    J[f'{P}_car{i+2}_chat_{S}'] = chatcard(cap, day, rows)
C7 = ("also hab ich Ollie den Chat gegeben. damit hab ich nicht gerechnet 😳", 'hat euren ganzen Chat gelesen. Das denkt er.', 'Er hält dich nicht hin. Er hat Angst.',
      ['Gute Nachricht, Hannah, auch wenn es sich gerade nicht so anfühlt. Jedes Mal, wenn es ernst wird, macht er einen Witz. 9-mal in 8 Monaten. Und jedes Mal fragt er noch am selben Abend, ob zwischen euch alles gut ist.',
       'Das „fast schon zu schön“ war kein Rückzieher. <mark>So schreibt jemand, der Angst hat, etwas zu verlieren.</mark>',
       'Um halb 2 wollte er dir etwas sagen. Diesen Satz hat er 4-mal angefangen und nie beendet. Ich bin ziemlich sicher, wie er endet.'], FOOT, NOTE)
C8 = ("dann hab ich es ihm geschickt 😅", 'Heute', '23:46', [('wer ist ollie', '23:48'), ('ok das mit halb 2 stimmt', '23:49'), ('kann ich vorbeikommen', '23:51')])
# 2. foto met chat (inhoud van Brandons Duitse static: 58-mal "wir", kein einziges Mal "Beziehung")
J[f'{P}_fotochat_{S}'] = photochat(f'{FOTO}/selfie.png', ['wir sind in der „kennenlernphase“.', 'seit 7 monaten.', 'ich hab eine KI unseren ganzen chat', 'lesen lassen: was sind wir eigentlich?'], 'Jonas', 'J',
    [('th', 'was machst du', '23:41'), ('me', 'hab ollie unseren chat lesen lassen', '23:52'), ('me', 'in 7 monaten hast du 58-mal „wir“ geschrieben. kein einziges mal „beziehung“', '23:52'), ('th', 'wer ist ollie 😅 und was sind wir laut ihm', '23:53')], 'online').replace('top:716px', 'top:690px')
# 3. frueher / heute
J[f'{P}_frueher_heute_{S}'] = tn['page'](['Früher: „bis dann.“', 'Heute: „bis morgen?“', 'Seit wann eigentlich?'], '2. Mai 2026', 'bis dann 👋', 'Heute', 'bis morgen ❤️', 'bis morgen? 😊',
    'Ollie, nach 8 Monaten WhatsApp', 'Hannah, bis zum 14. September hat er sich 26-mal mit „bis dann“ verabschiedet. Danach kein einziges Mal. Seitdem heißt es „bis morgen?“.', 'Er verabschiedet sich nicht mehr. Er fragt, wann er dich wiedersieht.')
# 4. chat met beste vriendin (Brandon "good news")
fr = w['wa']('Lena', 'L', [('me', 'hab unseren chat in eine ki gepackt', '22:31'),
    ('card', 'Ist er wirklich interessiert?', 'Kurze Antwort: ja, und er kann es schlecht verbergen. Er hat dir in drei Wochen 31 Rückfragen gestellt. Gelangweilte Männer stellen keine Rückfragen.', 'Er spielt nicht den Coolen. Er hat panische Angst, dich zu verschrecken.'),
    ('them', 'OK ABER DAS SIND GUTE NACHRICHTEN', '22:33'), ('them', 'warum klingst du traurig', '22:33'), ('me', 'weil ich ihm jetzt wie ein normaler mensch zurückschreiben muss', '22:34')], caption='seit 8 monaten „was sind wir“ 😭')
for a, b in [('.b{font-size:44px;line-height:1.28;padding:20px 28px 18px', '.b{font-size:37px;line-height:1.26;padding:15px 24px 14px'), ('.card{align-self:flex-end;width:760px', '.card{align-self:flex-end;width:800px'),
             ('.card .in{background:#F7F2E8;color:#1b1b1b;border-radius:14px;padding:30px 34px', '.card .in{background:#F7F2E8;color:#1b1b1b;border-radius:14px;padding:24px 30px'),
             ('font-size:50px;line-height:1.14;margin-bottom:16px', 'font-size:46px;line-height:1.14;margin-bottom:12px'), ('.card p{font-size:36px;line-height:1.4}', '.card p{font-size:33px;line-height:1.36}'),
             ('.card .hl{margin-top:20px}', '.card .hl{margin-top:14px}'), ('.th{padding:22px 40px 0;display:flex;flex-direction:column;gap:12px}', '.th{padding:18px 40px 0;display:flex;flex-direction:column;gap:10px}'),
             ('margin-left:18px;float:right;margin-top:20px}', 'margin-left:18px;float:right;margin-top:14px}')]:
    assert a in fr, a; fr = fr.replace(a, b)
J[f'{P}_chat_freundin_{S}'] = fr
# 5. notitielijst
k = f'{P}_notes_{S}'; NOTEKEYS.append(k)
J[k] = notes('23. November 2026 um 00:41', 'dinge, die ich gelernt hab, als eine KI 8 monate chat mit meiner situationship gelesen hat',
    ['er hat 12 andeutungen gemacht, dass er mehr will. ich hab 2 bemerkt', 'er hat 17-mal etwas aufgegriffen, das ich nur einmal erwähnt hab',
     'der wendepunkt war die woche vom 14. september. seitdem fragt er doppelt so oft nach meinem tag', 'wenn es ernst wird, macht er einen witz. und fragt am selben abend, ob bei uns alles gut ist',
     'die KI hat gefragt: „weiß er, dass du denkst, er will nichts festes?“'], 'wusste er nicht. ich hab’s ihm am samstag gesagt')
# 6. compare
J[f'{P}_compare_{S}'] = compare('Er sagt „mal schauen“. Acht Monate Chat sagen etwas anderes.', 'WAS ER SAGT', 'WAS DER CHAT SAGT',
    ['„mal schauen, wo das hinführt“', '„ich bin nicht gut in sowas“', '„lass uns nichts überstürzen“', '„passt doch so, wie es ist“'],
    [('14', 'pläne für nächstes jahr, in denen du vorkommst'), ('17×', 'kam er auf etwas zurück, das du nur einmal erwähnt hast'), ('23×', '„mal schauen“. jedes mal ging es um euch beide, nie um etwas anderes'),
     ('72 %', 'dass ihr in 6 monaten zusammen seid')], FOOT)
# 7. reddit
rd['END'] = "Ich hatte keine Ahnung, dass das alles in unserem Chat steckt. Die Vorschau ist kostenlos, schau sie dir an, wenn du wirklich die Wahrheit wissen willst."; rd['NOTE'] = NOTE
h = rd['page']("Ich habe 8 Monate Chat mit meiner Situationship auf diese Website namens whatolliethinks.com hochgeladen, weil ich sicher war, dass er mich nur hinhält. Ich wollte es schwarz auf weiß.",
    ["Was ich dachte, was wir sind: eine Situationship. Was der Chat laut Ollie sagt: exklusiv. Gesagt hat es nur keiner.",
     "Die Rolle, die ich dachte zu spielen: sein Zeitvertreib. Die Rolle, die ich wirklich spiele: die Person, der er alles als Erste erzählt.",
     "Wo wir laut Ollie in 6 Monaten stehen: zusammen. Wahrscheinlichkeit 72 %.",
     "Ollies Fazit: Er hält mich nicht hin. Er hat Angst, es kaputtzumachen. Damit hatte ich nicht gerechnet.",
     "Ollies wichtigste Erkenntnis: Wir wollen beide dasselbe. Wir warten nur beide darauf, dass der andere es zuerst sagt."])
h = h.replace('>Comment<', '>Kommentieren<').replace('>Share<', '>Teilen<'); assert 'Kommentieren' in h
J[f'{P}_reddit_{S}'] = h.replace('font-size:46px', 'font-size:43px').replace('gap:28px;font-size:33px', 'gap:22px;font-size:31px')
# 8. brief
J[f'{P}_apology_{S}'] = aw['apology']("Wir schulden deiner Situationship eine offizielle Entschuldigung", ["Du hast den Chat hochgeladen, um zu beweisen, dass er dich nur hinhält. Acht Monate Nachrichten.", "Ollie hat sie alle gelesen. Dann kam das Kapitel „Was er dir sagen wollte“."],
    "12 Andeutungen, dass er mehr will. Du hast 2 bemerkt. Die Vorschau ist kostenlos.", "Sorry (nicht sorry),", 1350)
# 9. lockscreen
lk = aw['lock']("9:12", "Mittwoch, 9. Dezember", "Er", "vor 9 Std.", "mal schauen",
    "Ich habe alle 6.412 Nachrichten gelesen. Ich weiß, was ihr laut Chat seid. Es ist mehr, als er zugibt. Willst du es sehen?", 1350)
assert '>now<' in lk; J[f'{P}_lock_{S}'] = lk.replace('>now<', '>jetzt<')
# 10. kaart op kleurverloop
J[f'{P}_card_{S}'] = card('er meinte „mal schauen, wo das hinführt“, also hab ich einer KI unsere 6.000 nachrichten gegeben, um zu schauen, wo das hinführt.', 'die KI meinte: in eine beziehung. er traut sich nur nicht, es zu sagen.').replace('.t p+p{', '.t p{text-wrap:balance}.t p+p{')

from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        p = await b.new_page(viewport=dict(width=1080, height=1350), device_scale_factor=1)
        async def shoot(k, hh, clip=None):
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
            ov = await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth, Math.round(Math.max(...[...document.body.querySelectorAll('*')].map(e=>e.getBoundingClientRect().bottom))), Math.round(Math.min(...[...document.body.children].map(e=>e.getBoundingClientRect().top)))]")
            if 'chat_freundin' in k: print('thread bottom', await p.evaluate("Math.round(document.querySelector('.th').getBoundingClientRect().bottom)"), 'input top', await p.evaluate("Math.round(document.querySelector('.inp').getBoundingClientRect().top)"))
            print(k, ov, '' if ov[:2] == [1350, 1080] and ov[2] <= 1350 and ov[3] >= 0 else 'LET OP')
            await p.screenshot(path=f'{DEST}/{k}.png')
            if clip:
                r = await p.evaluate("(()=>{const r=document.getElementById('r').getBoundingClientRect();return {x:r.x,y:r.y,width:r.width,height:r.height}})()")
                await p.screenshot(path=clip, clip=r)
        for k, hh in J.items(): await shoot(k, hh)
        crop = f'{OUT}/_rapport_gut.png'
        await shoot(f'{P}_car7_ollie_{S}', report2(*C7), clip=crop)
        cap, day, t0, rows = C8
        await shoot(f'{P}_car8_reactie_{S}', reaction(cap, day, crop, t0, rows))
        await b.close(); print('klaar')
asyncio.run(main())

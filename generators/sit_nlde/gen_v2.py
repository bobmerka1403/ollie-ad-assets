# SIT statics 9-12, ronde 2 (8-12): elke ad een eigen bevinding die ze zelf niet kan zien (Ivar 8-12).
# Nieuw gemaakt: fotochat, notitielijst, compare, reddit, brief (NL en DE); DE ook lockscreen en tweede reddit
# (die vervangen de twee chats, want die draaien al in DE 27-11 POOL SIT).
# Ongewijzigd uit gen.py: warning, kaart op kleurverloop, de twee NL-chats; carrousel: gen_car_v2.py.
# Draaien: python3 gen_v2.py [map voor html]
import os, sys, asyncio, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
ns = {'__file__': os.path.join(HERE, 'gen.py')}
sys.argv = sys.argv[:2]
exec(open(os.path.join(HERE, 'gen.py')).read().split('\nL = {')[0], ns)
rd, aw, photochat, notes, compare, DEST, D, OUT, FOTO = (ns[k] for k in ('rd', 'aw', 'photochat', 'notes', 'compare', 'DEST', 'D', 'OUT', 'FOTO'))
assert datetime.date(2026, 12, 9).weekday() == 2  # woensdag

L = {
 'NL': dict(
  pc=(['we zijn “aan het daten”.', 'al 7 maanden.', 'ik liet een AI onze hele chat', 'lezen: wat zijn wij eigenlijk?'], 'Jesse', 'J',
      [('th', 'wat doe je', '23:41'), ('me', 'ik heb ollie onze chat laten lezen', '23:52'), ('me', 'in 7 maanden was je verste plan met mij 6 dagen vooruit', '23:52'), ('th', 'wie is ollie 😅 en wat zijn wij volgens hem', '23:53')], 'online'),
  notes=('23 november 2026 om 00:41', 'dingen die ik leerde toen een AI 8 maanden chat met mijn situationship las',
         ['hij gaf 9 hints dat hij geen relatie wil. ik zag er 1', '7 van zijn 10 vragen gingen over wanneer ik kon komen. bijna geen over hoe het met me ging',
          'het kantelpunt was de week van 14 september. sindsdien vraagt hij half zo vaak naar mijn dag', 'één naam noemde hij vóór september nooit. daarna 14 keer',
          'de AI vroeg: "weet hij dat jij dit een relatie noemt?"'], 'wist hij niet. ik heb het hem zaterdag gevraagd'),
  cmp=('Hij zegt “ik heb het druk”. Acht maanden chat zeggen iets anders.', 'WAT HIJ ZEGT', 'WAT DE CHAT ZEGT',
       ['“ik heb het gewoon druk”', '“we zien wel waar het heen gaat”', '“we moeten een keer weg samen”', '“ik ben gewoon slecht in appen”'],
       [('44 van 50', 'zijn liefste appjes kwamen na 22:00'), ('23×', 'schreef hij “we zien wel”. waarheen zei hij nooit'), ('6 dagen', 'zijn verste plan met jou ooit. in 8 maanden'),
        ('11 van 11', 'keer dat jij een dag stil was, appte hij als eerste')], 'Gratis preview · ⭐ 4,7 sterren'),
  rds=[('SIT_reddit_v2', "Ik heb 8 maanden chat met mijn situationship geüpload op een website die whatolliethinks.com heet, omdat ik wilde weten wat wij nou zijn. Ik dacht dat ik het antwoord al wist.",
      ["Wat ik dacht dat we waren: bijna een relatie. Wat de chat volgens Ollie zegt: praatfase. Na 8 maanden.",
       "De rol die ik dacht te spelen: zijn vriendin in wording. De rol die ik echt speel: degene die er altijd is als het hem uitkomt.",
       "Wie er verliefder is: ik 74%, hij 26%. Ik dacht dat het ongeveer gelijk was.", "Ollies conclusie: ik zit in een relatie, hij zit in een chat. Dat deed pijn om te lezen.",
       "Ollies belangrijkste bevinding: hij is niet in de war. Hij vindt het goed zoals het is."])],
  rdend=("Ik wist niet dat dit allemaal in onze chat stond. De preview is gratis, kijk er alsjeblieft naar als je echt de waarheid wilt weten.", "Gedramatiseerd voorbeeld. Jouw rapport is gebaseerd op je eigen chat.", None),
  ap=("We zijn je situationship een officieel excuus verschuldigd", ["Je uploadde de chat om eindelijk te weten wat jullie zijn. Acht maanden aan berichten.", "Ollie las ze allemaal. Toen kwam het hoofdstuk “Wat hij je probeerde te vertellen”."],
      "9 hints dat hij geen relatie wil. Jij zag er 1. De preview is gratis.", "Sorry (not sorry),")),
 'DE': dict(
  pc=(['wir „daten“.', 'seit 7 monaten.', 'ich hab eine KI unseren ganzen chat', 'lesen lassen: was sind wir eigentlich?'], 'Jonas', 'J',
      [('th', 'was machst du', '23:41'), ('me', 'hab ollie unseren chat lesen lassen', '23:52'), ('me', 'in 7 monaten hast du nie weiter als 6 tage mit mir geplant', '23:52'), ('th', 'wer ist ollie 😅 und was sind wir laut ihm', '23:53')], 'online'),
  notes=('23. November 2026 um 00:41', 'dinge, die ich gelernt hab, als eine KI 8 monate chat mit meiner situationship gelesen hat',
         ['er hat 9 andeutungen gemacht, dass er keine beziehung will. ich hab 1 bemerkt', '7 von 10 seiner fragen waren, wann ich vorbeikommen kann. fast keine, wie es mir geht',
          'der wendepunkt war die woche vom 14. september. seitdem fragt er halb so oft nach meinem tag', 'einen namen hat er vor september nie erwähnt. danach 14-mal',
          'die KI hat gefragt: „weiß er, dass du das eine beziehung nennst?“'], 'wusste er nicht. ich hab ihn am samstag gefragt'),
  cmp=('Er sagt „ich hab viel zu tun“. Acht Monate Chat sagen etwas anderes.', 'WAS ER SAGT', 'WAS DER CHAT SAGT',
       ['„ich hab grad einfach viel zu tun“', '„mal schauen, wo das hinführt“', '„wir sollten mal wegfahren“', '„ich bin einfach schlecht im schreiben“'],
       [('44 von 50', 'seiner liebsten nachrichten kamen nach 22 uhr'), ('23×', 'hat er „mal schauen“ geschrieben. wohin, hat er nie gesagt'), ('6 Tage', 'weiter hat er mit dir nie geplant. in 8 monaten'),
        ('11 von 11', 'mal, als du einen tag still warst, hat er zuerst geschrieben')], 'Kostenlose Vorschau · ⭐ 4,7 Sterne'),
  rds=[('SIT_reddit_v2', "Ich habe 8 Monate Chat mit meiner Situationship auf diese Website namens whatolliethinks.com hochgeladen, weil ich wissen wollte, was wir eigentlich sind. Ich dachte, ich kenne die Antwort schon.",
      ["Was ich dachte, was wir sind: fast eine Beziehung. Was der Chat laut Ollie sagt: Kennenlernphase. Nach 8 Monaten.",
       "Die Rolle, die ich dachte zu spielen: seine Fast-Freundin. Die Rolle, die ich wirklich spiele: die, die immer da ist, wenn es ihm passt.",
       "Wer mehr verliebt ist: ich 74 %, er 26 %. Ich dachte, es wäre ungefähr gleich.", "Ollies Fazit: Ich bin in einer Beziehung, er ist in einem Chat. Das zu lesen tat weh.",
       "Ollies wichtigste Erkenntnis: Er ist nicht verwirrt. Er findet es gut, so wie es ist."]),
       ('SIT_reddit_still', "Ich habe 8 Monate Chat mit meiner Situationship auf whatolliethinks.com hochgeladen, weil er immer genau dann süß wird, wenn ich fast weg bin. Ich wollte wissen, ob ich mir das einbilde.",
      ["Jedes Mal, wenn ich einen Tag still war, hat er zuerst geschrieben. 11 von 11 Malen. Sonst so gut wie nie.",
       "Der Wendepunkt war die Woche vom 14. September. Seitdem fragt er halb so oft nach meinem Tag.",
       "Weiter als 6 Tage hat er mit mir nie geplant. In 8 Monaten.", "Ollies Fazit: Er will mich nicht verlieren. Er will mich aber auch nicht haben.",
       "Ollies wichtigste Erkenntnis: Ich bilde mir das nicht ein. Es ist ein Muster."])],
  rdend=("Ich hatte keine Ahnung, dass das alles in unserem Chat steckt. Die Vorschau ist kostenlos, schau sie dir an, wenn du wirklich die Wahrheit wissen willst.", "Dramatisiertes Beispiel. Dein Bericht basiert auf deinem eigenen Chat.", ('Kommentieren', 'Teilen')),
  ap=("Wir schulden deiner Situationship eine offizielle Entschuldigung", ["Du hast den Chat hochgeladen, um endlich zu wissen, was ihr seid. Acht Monate Nachrichten.", "Ollie hat sie alle gelesen. Dann kam das Kapitel „Was er dir sagen wollte“."],
      "9 Andeutungen, dass er keine Beziehung will. Du hast 1 bemerkt. Die Vorschau ist kostenlos.", "Sorry (nicht sorry),")),
}
J = {}; NOTEKEYS = []
for cc, x in L.items():
    J[f'SIT_fotochat_v2_{cc}_{D}'] = photochat(f'{FOTO}/selfie.png', *x['pc'])
    k = f'SIT_notes_v2_{cc}_{D}'; NOTEKEYS.append(k); J[k] = notes(*x['notes'])
    J[f'SIT_compare_v2_{cc}_{D}'] = compare(*x['cmp'])
    end, note, btn = x['rdend']
    rd['END'] = end; rd['NOTE'] = note
    for name, t, ps in x['rds']:
        h = rd['page'](t, ps)
        if btn:
            h = h.replace('>Comment<', f'>{btn[0]}<').replace('>Share<', f'>{btn[1]}<'); assert btn[0] in h
        J[f'{name}_{cc}_{D}'] = h.replace('font-size:46px', 'font-size:43px').replace('gap:28px;font-size:33px', 'gap:22px;font-size:31px')
    J[f'SIT_apology_v2_{cc}_{D}'] = aw['apology'](*x['ap'], 1350)
lk = aw['lock']("9:12", "Mittwoch, 9. Dezember", "Er", "vor 9 Std.", "mal schauen",
    "Ich habe alle 6.412 Nachrichten gelesen. Ich weiß, was ihr laut Chat seid. Es ist nicht das, was du denkst. Willst du es sehen?", 1350)
assert '>now<' in lk; J[f'SIT_lock_DE_{D}'] = lk.replace('>now<', '>jetzt<')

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
            ov = await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth]")
            if ov != [1350, 1080]: print('LET OP', k, 'scroll', ov)
            await p.screenshot(path=f'{DEST}/{k}.png')
        print('klaar', len(J)); await b.close()
asyncio.run(main())

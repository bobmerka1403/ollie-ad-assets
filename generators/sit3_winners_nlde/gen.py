# De twee verkopende UK-situationship-ads (UK 05-12 SIT statics), vertaald naar Duits en Nederlands (16-12 avond).
#  - brief "problem"   = 2026-12-04-uitleg/2026-11-25_L_situ.png  (live als SIT_apology_problem_UK_2026-12-05)
#  - reddit "let's see" = 2026-12-04-uitleg/2026-11-25_I_situ.png  (live als SIT_reddit_letssee_UK_2026-12-05)
# Zo letterlijk mogelijk vertaald; opmaak ongewijzigd. Extra ads in de concepten DE 11-12 SIT3 en NL 13-12 SIT3.
# Draaien: python3 gen.py [map voor html]  (schrijft png's naar ../../2026-12-17-sit-winners)
import html, os, sys, asyncio
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__)); GEN = os.path.dirname(HERE); REPO = os.path.dirname(GEN)
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out')
DEST = os.path.join(REPO, '2026-12-17-sit-winners')
os.makedirs(OUT, exist_ok=True); os.makedirs(DEST, exist_ok=True)
D = '2026-12-17'

s = open(f'{GEN}/uitleg/genI_reddit.py').read()
rd = {}; exec(s.split('\nV = [')[0].replace("OUT = '/home/claude/pools1124/I'", f"OUT = '{OUT}'") + '\ndef page' + s.split('\ndef page')[1].split('\njobs = []')[0], rd)
src = open(f'{GEN}/uitleg/gen_apology_warning_lock.py').read().split('V = {}')[0]
aw = {}; exec(src.replace("OUT = '/home/claude/batch1109/v2'", f"OUT = '{OUT}/_unused'"), aw)

L = {
 'EN': dict(  # het origineel, ter controle naast de bronbeelden
  rd=("I uploaded 8 months of “let’s see where it goes” to this website called whatolliethinks.com. Turns out the chat already knew what we were.",
      ["What we are, according to the chat: situationship. Nobody said a label. He used “we” 4 times. All about holidays he never booked.",
       "Who’s more in love: 61% me, 39% him.",
       "Ollie’s #1 finding: I stopped asking what we are in June, and he took that as “she’s fine with this”.",
       "Then the exact text to send him next. I sent it. We’re having dinner on Friday."],
      "I did not know any of this was in our chat. The preview is free, please check it out if you really want to know the truth.",
      "Dramatised example. Your report is based on your own chat.", None),
  ap=("We owe your situationship a formal apology",
      ["You uploaded the chat to prove it was all his fault. Seven months of messages.", "Ollie read every one. Then came the chapter called “Are you the problem?”"],
      "Ollie’s honest answer wasn’t the one you expected. The preview is free.", "Sorry (not sorry),")),
 'DE': dict(
  rd=("Ich habe 8 Monate „mal schauen, wo das hinführt“ auf diese Website namens whatolliethinks.com hochgeladen. Der Chat wusste längst, was wir sind.",
      ["Was wir laut Chat sind: Situationship. Keiner hat es je benannt. Er hat 4-mal „wir“ geschrieben. Immer ging es um Urlaube, die er nie gebucht hat.",
       "Wer mehr verliebt ist: 61 % ich, 39 % er.",
       "Ollies wichtigste Erkenntnis: Im Juni habe ich aufgehört zu fragen, was wir sind, und er hat das als „für sie passt das so“ verstanden.",
       "Dann die genaue Nachricht, die ich ihm als Nächstes schicken soll. Ich habe sie geschickt. Am Freitag gehen wir essen."],
      "Ich hatte keine Ahnung, dass das alles in unserem Chat steckt. Die Vorschau ist kostenlos, schau sie dir an, wenn du wirklich die Wahrheit wissen willst.",
      "Dramatisiertes Beispiel. Dein Bericht basiert auf deinem eigenen Chat.", ('Kommentieren', 'Teilen')),
  ap=("Wir schulden deiner Situationship eine offizielle Entschuldigung",
      ["Du hast den Chat hochgeladen, um zu beweisen, dass alles seine Schuld ist. Sieben Monate Nachrichten.", "Ollie hat jede einzelne gelesen. Dann kam das Kapitel „Bist du das Problem?“"],
      "Ollies ehrliche Antwort war nicht die, die du erwartet hast. Die Vorschau ist kostenlos.", "Sorry (nicht sorry),")),
 'NL': dict(
  rd=("Ik heb 8 maanden “we zien wel waar het heen gaat” geüpload op een website die whatolliethinks.com heet. Blijkt dat de chat allang wist wat we waren.",
      ["Wat we zijn, volgens de chat: situationship. Niemand gaf het ooit een naam. Hij schreef 4 keer “wij”. Alle vier over vakanties die hij nooit heeft geboekt.",
       "Wie is er verliefder: 61% ik, 39% hij.",
       "Ollies belangrijkste bevinding: in juni stopte ik met vragen wat we zijn, en hij vatte dat op als “zij vindt het prima zo”.",
       "Daarna het exacte appje om hem nu te sturen. Ik heb het gestuurd. Vrijdag gaan we uit eten."],
      "Ik wist niet dat dit allemaal in onze chat stond. De preview is gratis, kijk er alsjeblieft naar als je echt de waarheid wilt weten.",
      "Gedramatiseerd voorbeeld. Jouw rapport is gebaseerd op je eigen chat.", None),
  ap=("We zijn je situationship een officieel excuus verschuldigd",
      ["Je uploadde de chat om te bewijzen dat het allemaal aan hem lag. Zeven maanden aan berichten.", "Ollie las ze allemaal. Toen kwam het hoofdstuk “Ben jij het probleem?”"],
      "Ollies eerlijke antwoord was niet wat je verwachtte. De preview is gratis.", "Sorry (not sorry),")),
}
J = {}
for cc, x in L.items():
    t, ps, end, note, btn = x['rd']
    rd['END'] = end; rd['NOTE'] = note
    h = rd['page'](t, ps)
    if btn:
        h = h.replace('>Comment<', f'>{btn[0]}<').replace('>Share<', f'>{btn[1]}<'); assert btn[0] in h
    J[f'SIT3_reddit_letssee_{cc}_{D}'] = h
    J[f'SIT3_apology_problem_{cc}_{D}'] = aw['apology'](*x['ap'], 1350)

from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        p = await b.new_page(viewport=dict(width=1080, height=1350), device_scale_factor=1)
        for k, hh in J.items():
            f = f'{OUT}/{k}.html'; open(f, 'w').write(hh)
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
            ov = await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth]")
            if ov != [1350, 1080]: print('LET OP', k, 'scroll', ov)
            if 'reddit' in k:
                gap = await p.evaluate("document.querySelector('.f').getBoundingClientRect().top - document.querySelector('.n').getBoundingClientRect().bottom")
                print(k, 'ruimte boven de knoppen', round(gap))
            dest = OUT if '_EN_' in k else DEST
            await p.screenshot(path=f'{dest}/{k}.png')
        await b.close()
asyncio.run(main())

# NL 23-12 "SIT probleem UK-winner (4)": land-test van één winnaar (kringloop: 3 tot 5 varianten, één variabele per variant).
# Winnaar: SIT_apology_problem_UK_2026-12-05 (UK ad 120252722984160354; beeld 2026-12-04-uitleg/2026-11-25_L_situ.png,
#   generator uitleg/gen_apology_warning_lock.py: apology). Zelfde generator en look; alleen de taal is anders.
# Variant 1 (exact): de winnaar 1-op-1 in het Nederlands. Varianten 2-4: zelfde beeld en zelfde lopende tekst, alleen de kop (hook)
#   is een andere zin uit de woorden van de winnaar, steeds met de persoon ("situationship") erin.
# Geen opvolger-looks (kringloop: opvolgertest en vertaalde winnaar niet mengen). Geen AI-beeld (AI-label uit).
# Hoofdstuktitel "Ben jij het probleem?" = onze vertaling van rapporthoofdstuk 5 "Are you the problem? Ollie's honest answer"
#   (de NL-naam in het rapport is niet gecontroleerd; report-selling-points.md).
# Draaien: python3 gen.py  (jpg's naar ../../2026-12-23-nl-probleem, html naar ./out, tekst naar tekst.json)
import os, json, asyncio, io
from PIL import Image
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); GEN = os.path.dirname(HERE); REPO = os.path.dirname(GEN)
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
DIRN = '2026-12-23-nl-probleem'; DEST = os.path.join(REPO, DIRN); os.makedirs(DEST, exist_ok=True)

src = open(os.path.join(GEN, 'uitleg', 'gen_apology_warning_lock.py')).read().split('V = {}')[0]
aw = {}; exec(src.replace("OUT = '/home/claude/batch1109/v2'", f"OUT = '{OUT}/_unused'"), aw)

# ---- de winnaar, zin voor zin (UK origineel -> NL) ----
UK = dict(head='We owe your situationship a formal apology',
          ps=['You uploaded the chat to prove it was all his fault. Seven months of messages.',
              'Ollie read every one. Then came the chapter called “Are you the problem?”'],
          bold='Ollie’s honest answer wasn’t the one you expected. The preview is free.',
          sign='Sorry (not sorry),')
NL = dict(head='We zijn je situationship een officieel excuus verschuldigd',
          ps=['Je uploadde de chat om te bewijzen dat het allemaal aan hem lag. Zeven maanden aan appjes.',
              'Ollie las ze allemaal. Toen kwam het hoofdstuk “Ben jij het probleem?”'],
          bold='Ollies eerlijke antwoord was niet wat je had verwacht. De preview is gratis.',
          sign='Sorry (not sorry),')
# zin-voor-zin naast elkaar (voor register en contactblad)
PAIRS = [(UK['head'], NL['head']), (UK['ps'][0], NL['ps'][0]), (UK['ps'][1], NL['ps'][1]), (UK['bold'], NL['bold']), (UK['sign'], NL['sign'])]

# ---- varianten: alleen de kop wisselt; elke kop komt uit de woorden van de winnaar ----
VAR = {
 'SIT_probleem_exact_NL':   dict(head=NL['head'], uk=UK['head'], bron='kop van de winnaar, 1-op-1'),
 'SIT_probleem_hkvraag_NL': dict(head='Ben jij het probleem in je situationship?', uk='Are you the problem? (chapter) + your situationship (hook)',
                                 bron='hoofdstukvraag van de winnaar ("Are you the problem?") + persoonswoord uit de kop van de winnaar'),
 'SIT_probleem_hkschuld_NL': dict(head='Je wilde bewijzen dat het allemaal aan je situationship lag', uk='...to prove it was all his fault (zin 1; "his" = your situationship)',
                                 bron='zin 1 van de winnaar ("to prove it was all his fault"), "hem" ingevuld met het persoonswoord van de winnaar'),
 'SIT_probleem_hkmaanden_NL': dict(head='Zeven maanden appjes met je situationship', uk='Seven months of messages (zin 1) + your situationship (hook)',
                                 bron='"Seven months of messages" uit zin 1 van de winnaar + persoonswoord uit de kop van de winnaar'),
}
JOBS, TEXT = [], {}
for nm, v in VAR.items():
    JOBS.append((nm, aw['apology'](v['head'], NL['ps'], NL['bold'], NL['sign'], 1350)))
    TEXT[nm] = dict(hook=v['head'], hook_uk=v['uk'], hook_bron=v['bron'],
                    lines=['😔', v['head']] + NL['ps'] + [NL['bold'] + ' [vet]', NL['sign'], 'What Ollie Thinks [met Ollie]'],
                    pairs=[(v['uk'], v['head'])] + PAIRS[1:])

async def main():
    async with async_playwright() as pw:
        br = await pw.chromium.launch()
        for nm, hh in JOBS:
            p = await br.new_page(viewport=dict(width=1080, height=1350), device_scale_factor=1)
            f = f'{OUT}/{nm}.html'; open(f, 'w').write(hh)
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
            ov = await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth]")
            assert ov == [1350, 1080], (nm, ov)
            m = await p.evaluate("(()=>{const w=document.querySelector('.w').getBoundingClientRect();return [Math.round(w.top),Math.round(1350-w.bottom)]})()")
            assert min(m) >= 80, (nm, 'marge', m)
            png = await p.screenshot(); await p.close()
            Image.open(io.BytesIO(png)).convert('RGB').save(f'{DEST}/{nm}.jpg', quality=95, subsampling=0)
            print('ok', nm, 'marge boven/onder', m)
        await br.close()
    json.dump(TEXT, open(os.path.join(HERE, 'tekst.json'), 'w'), ensure_ascii=False, indent=1)

asyncio.run(main())

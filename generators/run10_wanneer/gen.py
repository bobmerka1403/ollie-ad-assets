# Statics-agent run 10 (25-12-2026): wat het account zegt dat we nu moeten maken.
# 1. UK situationship: reeks "Ollie checked when" in de vorm van SIT2_split_missyou_UK_2026-12-09 (Shopify 1,71 op €42, dun) met vier nieuwe timing-beweringen.
# 2. NL beste vriend (persoon van de NL-winnaar) in twee vormen die elders in het account verkochten: tweepaneel "Ollie keek wanneer" en de
#    tekstkaart "second opinion" (US beste vriend 1,15 op €107; UK praatfase 1,18).
# 3. DE situationship: de UK-tweepaneel vertaald, en twee nieuwe timing-beweringen in de vorm van de Duitse winnaar (chat met Ollie-kaart).
# Illustraties: Higgsfield nano_banana_3, 0,75 credit per stuk (AI-label AAN bij de tweepanelen). DE gebruikt het bestaande split.png.
import os, json, asyncio, io, html
from PIL import Image, ImageDraw, ImageFont
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); GEN = os.path.dirname(HERE); REPO = os.path.dirname(GEN)
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
DEST = os.path.join(REPO, '2026-12-25-wanneer'); FOTO = os.path.join(DEST, 'foto')
E = lambda s: html.escape(s, quote=False)
dm = {}; exec(open(os.path.join(GEN, 'de_mix', 'gen.py')).read().split('\nNOTES = BASE')[0].replace("OUT = '/home/claude/de_mix'", f"OUT = '{OUT}/_u'"), dm)

def split(img, title, l, r, big, sub, old=False):
    ty, ly = (44, 238) if old else (56, 292)
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1350px;overflow:hidden;background:#000;font-family:Inter,'Noto Color Emoji',system-ui,sans-serif}}
img{{position:absolute;inset:0;width:1080px;height:1350px;object-fit:cover}}
.t{{position:absolute;top:{ty}px;left:50px;right:50px;text-align:center;font-weight:800;font-size:{48 if old else 54}px;line-height:1.18;color:#3b2a22;text-wrap:balance}}
.l{{position:absolute;top:{ly}px;width:540px;padding:0 26px;text-align:center;font-weight:800;font-size:36px;line-height:1.15;color:#3b2a22}}
.b{{position:absolute;bottom:{40 if old else 70}px;left:50px;right:50px;text-align:center;color:#3b2a22}}.b p{{font-weight:800;font-size:54px;line-height:1.22;margin:0 0 16px}}.b .s{{font-weight:600;font-size:34px}}
</style></head><body><img src="file://{img}"><div class="t">{E(title)}</div><div class="l" style="left:0">{E(l)}</div><div class="l" style="left:540px">{E(r)}</div>
<div class="b"><p>{E(big)}</p><p class="s">{sub}</p></div></body></html>'''
def card(p1, p2, bg):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1350px;overflow:hidden;font-family:'Inter','Noto Color Emoji',sans-serif}}
body{{background:{bg};display:flex;align-items:center;justify-content:center}}.t{{color:#fff;font-weight:800;font-size:76px;line-height:1.18;letter-spacing:-.02em;text-align:center;padding:0 110px;text-shadow:0 2px 14px rgba(160,40,0,.18)}}.t p+p{{margin-top:86px}}</style></head><body><div class="t"><p>{E(p1)}</p><p>{E(p2)}</p></div></body></html>'''
def chat(cap, name, opener, title, text, hl, follow, reply, t='23:41'):
    return dm['wa'](name, name[0], [('me', opener, t), ('card', title, text, hl), ('me', follow, t), ('them', reply, t)], caption=cap)

SUB_EN = 'Upload your chat. Ollie reads all of it.<br>Free preview · ⭐ 4.7 stars'
A = {}
def add(k, land, persoon, vorm, bron, h, lines, ai): A[k] = dict(land=land, persoon=persoon, vorm=vorm, bron=bron, html=h, lines=lines, ai=ai)
UK = [('UK1_SIT_when_thinking', 'thinking', 'He texted “thinking of you” 31 times. Ollie checked when.', 'When you went quiet: 29', 'When you were around: 2', 'You only saw the 31.'),
      ('UK2_SIT_when_plans', 'plans', 'He said “we should do something” 19 times. Ollie checked when.', 'Same night, after 9pm: 17', 'More than a day ahead: 0', 'You only saw the 19.'),
      ('UK3_SIT_when_busy', 'busy', 'He texted “sorry, crazy week” 14 times. Ollie checked when.', 'Weeks you asked what you are: 12', 'Every other week: 2', 'You only saw the 14.'),
      ('UK4_SIT_when_notready', 'notready', 'He said “i’m not ready for a relationship” 6 times. Ollie checked when.', 'Right after a weekend together: 6', 'Any other time: 0', 'You only saw the 6.')]
for k, f, t, l, r, b in UK:
    add(k, 'UK', 'situationship', 'getekend tweepaneel "Ollie checked when"', 'eigen winnaar SIT2_split_missyou_UK_2026-12-09', split(f'{FOTO}/{f}.png', t, l, r, b, SUB_EN), [t, l, r, b, 'Upload your chat. Ollie reads all of it.', 'Free preview · ⭐ 4.7 stars'], True)
t, l, r, b = 'Je beste vriend noemde je 41 keer “my person”. Ollie keek wanneer.', 'Toen jij single was: 38', 'Toen jij iemand datete: 3', 'Jij zag alleen de 41.'
add('NL1_BF_wanneer_myperson', 'NL', 'beste vriend', 'getekend tweepaneel "Ollie keek wanneer"', 'vorm SIT2_split_missyou_UK; bevinding van de NL-winnaar (41× my person, berichten halveerden als zij datete)',
    split(f'{FOTO}/myperson.png', t, l, r, b, 'Upload je chat. Ollie leest alles.<br>Gratis preview · ⭐ 4,7 sterren'), [t, l, r, b, 'Upload je chat. Ollie leest alles.', 'Gratis preview · ⭐ 4,7 sterren'], True)
p1, p2 = 'hij zei “we zijn gewoon vrienden” dus gaf ik een AI al onze 9.000 berichten voor een second opinion.', 'de AI zei: meid.'
add('NL2_BF_kaart_secondopinion', 'NL', 'beste vriend', 'tekstkaart op kleurverloop', '2026-11-25_USM_friends (US, 1,15 op €107), woord voor woord vertaald',
    card(p1, p2, 'radial-gradient(90% 70% at 85% 80%,#FFC233 0%,#FF8A2A 38%,#FF4F4F 72%,#FF3D6E 100%)'), [p1, p2], False)
t, l, r, b = 'Er schrieb 27 mal „vermiss dich“. Ollie hat geschaut, wann.', 'Sonntagabend: 24', 'Samstagabend: 0', 'Du hast nur die 27 gesehen.'
add('DE1_SIT_wann_vermissdich', 'DE', 'situationship', 'getekend tweepaneel', 'SIT2_split_missyou_UK_2026-12-09, zin voor zin vertaald, zelfde beeld',
    split(os.path.join(REPO, '2026-12-09-sit-uk', 'foto', 'split.png'), t, l, r, b, 'Lade deinen Chat hoch. Ollie liest alles.<br>Kostenlose Vorschau · ⭐ 4,7 Sterne', old=True), [t, l, r, b, 'Lade deinen Chat hoch. Ollie liest alles.', 'Kostenlose Vorschau · ⭐ 4,7 Sterne'], True)
DE = [('DE2_SIT_chat_wir', 'Jonas', '8 monate und er wechselt jedes mal das thema. immer noch nur ne situationship 💀', 'ok ich hab unseren ganzen chat in ne ki gepackt', 'Das Wort, dem er ausweicht',
       'Du hast 23 mal „wir“ geschrieben. 21 mal kam innerhalb von zwei Nachrichten ein Witz von ihm.', 'Er ist nicht verwirrt. Er hört es jedes Mal.', '21 von 23?? erklär', 'ok… war mir nicht klar, dass ich das mach. sorry'),
      ('DE3_SIT_chat_keinstress', 'Finn', 'ich schreib meiner situationship ständig „kein stress!“ 🙃', 'hab ne ki unseren ganzen chat lesen lassen', 'Was „kein Stress“ bewirkt',
       'Du hast 19 mal „kein Stress!“ geschrieben. Sein nächster Plan dauerte danach jedes Mal doppelt so lange.', 'Er liest das nicht als entspannt. Er liest es als Erlaubnis.', 'erlaubnis??', 'ok fair. dachte, für dich passt das')]
for k, nm, cap, op, ti, tx, hl, fo, re_ in DE:
    add(k, 'DE', 'situationship', 'WhatsApp-chat met Ollie-kaart (vorm van de DE-winnaar)', 'vorm 2026-11-27_SIT_DE_1_sweetest; nieuwe timing-bewering', chat(cap, nm, op, ti, tx, hl, fo, re_), [cap, nm, op, ti, tx, hl, fo, re_], False)

async def main():
    async with async_playwright() as pw:
        br = await pw.chromium.launch()
        for nm, v in A.items():
            p = await br.new_page(viewport=dict(width=1080, height=1350)); f = f'{OUT}/{nm}.html'; open(f, 'w').write(v['html'])
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(400)
            Image.open(io.BytesIO(await p.screenshot())).convert('RGB').save(os.path.join(DEST, nm + '.jpg'), quality=92); await p.close(); print(nm)
        await br.close()
    json.dump({k: {x: v[x] for x in ('land', 'persoon', 'vorm', 'bron', 'lines', 'ai')} for k, v in A.items()}, open(os.path.join(HERE, 'tekst.json'), 'w'), ensure_ascii=False, indent=1)
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30); ks = list(A)
    for name, grp in (('UK', ks[:4]), ('NL_DE', ks[4:])):
        w, h, pad, top = 600, 750, 14, 52; im = Image.new('RGB', (pad + (w + pad) * len(grp), top + h + pad), '#111'); d = ImageDraw.Draw(im)
        for i, k in enumerate(grp):
            x = pad + i * (w + pad); im.paste(Image.open(os.path.join(DEST, k + '.jpg')).resize((w, h), Image.LANCZOS), (x, top)); d.text((x + 4, 9), f"{k[:3]} · {A[k]['persoon']}", font=f, fill='#FFE14D')
        im.save(os.path.join(DEST, f'overzicht_{name}.jpg'), quality=88)
asyncio.run(main())

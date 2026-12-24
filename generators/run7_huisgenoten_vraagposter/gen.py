# Statics-agent run 7 (24-12-2026 laat, gesprek met Ivar: "Ja, bouw de ads en laat ze hier zien").
# Concept 1: UK, getrouwd / lange relatie "we leven als huisgenoten": foto zonder tekst + verhaal boven de ad.
#   Bronnen: Brandon 2678874695952318 (22 jaar, zelfde bed), 1633968168462327 (het lange bericht), 952017831179442 (terugscrollen),
#   PairGrow 1103772695358292 (opbouw; eigen woorden, in de derde persoon). Foto's: Higgsfield nano_banana_3, 0,75 credit per stuk (AI-label AAN).
# Concept 2: NL, situationship: vraagposter (bron BetterMe 1367229295622453 / NL 4777144395837838). Geen AI-beeld.
# Draaien: python3 gen.py
import os, json, asyncio, io, html
from PIL import Image
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
D1 = os.path.join(REPO, '2026-12-25-uk-huisgenoten'); D2 = os.path.join(REPO, '2026-12-25-nl-vraagposter')
E = html.escape
END = 'Free preview, only pay if you love it. ❤️'
DESC = "⭐ 4.7 stars. The honest answer you've been looking for"
UK = {
 'REL_photo_samebed_UK': dict(foto='bed', bron='Brandon 2678874695952318', kop='Same Bed. Two Phones. When Did They Stop Talking?', tekst=[
   'Claire and Mark have been married 22 years. They share a bed, but they hardly talk any more.',
   'Their last message: “boiler service tomorrow 9am”.',
   'One night she gave all their messages to Ollie, an AI, to understand what happened to them…',
   'Nobody decides to drift apart. It happens one “ok” at a time. Then the kids grow up, and the house goes quiet.',
   'Ollie read every message, from their first WhatsApp message to last night. The kids’ school years. The holidays. Getting the keys to the new house. The tired years.',
   'Then Ollie wrote her a full report about the two of them. Not just what went wrong. The whole story. Even the parts she had forgotten.',
   'She woke Mark up. They read it together in bed, both phones facing the same way for once. They laughed. She cried a little. Then they talked until 3am, for the first time in years.',
   'The love is still in the chat. Sometimes someone just has to read it.', END]),
 'REL_photo_longmessage_UK': dict(foto='message', bron='Brandon 1633968168462327', kop='She Was About To Send The Long Message', tekst=[
   'Emma wrote her husband the long message. Everything she feels. Her thumb has been over “send” for ten minutes. How will he take it?',
   'First, she gave Ollie, an AI, every message they ever sent each other…',
   'Everyone writes this message once. The one that says everything. How it felt. What you need. What has to change.',
   'And everyone wonders: how will he read it?',
   'The answer is already in the chat. Years of it. How he reacts when she’s upset. When he listens. When he shuts down.',
   'Ollie read all of it and wrote her a full report about the two of them. One chapter was the exact text to send him next.',
   'She didn’t send the long message. She sent one line: “Can we talk tonight?” They talked until midnight.',
   'Read the chat before you send the message.', END]),
 'REL_photo_scrollback_UK': dict(foto='cafe', bron='Brandon 952017831179442', kop='Every Morning She Scrolled Back To Find When It Changed', tekst=[
   'Every morning over her coffee, Helen scrolls up the chat with her husband, looking for when it was still easy. She always loses her place.',
   'Then she found Ollie, an AI that reads the whole thing in minutes…',
   'Coffee. Scroll. Scroll. She’d find a sweet message from years ago. Then lose her place.',
   'Twelve years of messages doesn’t fit on one screen. Or in one head.',
   'Ollie read every message. The thing she’d been trying to do for a month. Then Ollie wrote her a full report about the two of them.',
   'Yes, it showed her the moment things started to change. But it also showed her what was good. The things David always did without being asked. The joke they had forgotten. How kind he still is, more often than she thought.',
   'She stopped scrolling. She had the whole story now. The good part too.',
   'Stop scrolling. Start reading.', END]),
 'REL_photo_flatmates_UK': dict(foto='kitchen', bron='PairGrow 1103772695358292 (opbouw; eigen woorden, derde persoon)', kop='Stop Living Like Flatmates', tekst=[
   'It took Rachel two years of “we’re just tired” to see it. She and her husband weren’t fighting. They were flatmates with a mortgage.',
   'She had tried the date nights. The “how was your day”. The book her sister sent. None of it stuck, because she was guessing at what had changed.',
   'So one night, while he was on his phone by the kettle, she gave fourteen years of their messages to Ollie, an AI that reads the whole chat and writes a report about the two of you.',
   'It showed her the moment things started to change. What she used to say to him and doesn’t any more. And what he still does that she had stopped noticing.',
   'She didn’t need another tip. She needed to see it written down.',
   'That night she asked him to read it with her. They’re not fixed. But they’re talking.', END]),
}
EXTRA = {'REL_photo_car_UK_man (extra, niet in de set: verhaal voor mannen)': dict(foto='car', bron='Brandon 1144790975083661')}

def poster(q, sub, btn, bg, fg, accent, serif=True):
    css = f"""*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1350px;overflow:hidden;font-family:'Inter','Noto Color Emoji',sans-serif;color:{fg}}}
body{{background:{bg};padding:90px 84px;display:flex;flex-direction:column}}
.k{{font-size:30px;font-weight:800;letter-spacing:.16em;opacity:.75}}
h1{{font-family:{"'Caladea','DejaVu Serif',serif" if serif else "'Inter',sans-serif"};font-size:{128 if serif else 112}px;line-height:1.02;font-weight:{700 if serif else 800};letter-spacing:-.02em;margin-top:60px;text-wrap:balance}}
.sp{{flex:1}}.s{{font-size:40px;line-height:1.3;font-weight:500;max-width:860px}}
.b{{margin-top:40px;display:inline-block;align-self:flex-start;background:{accent};color:#17181C;font-size:44px;font-weight:800;padding:26px 54px;border-radius:70px}}
.ft{{margin-top:54px;display:flex;justify-content:space-between;align-items:center;font-size:30px;font-weight:600}}
.wm{{display:flex;align-items:center;gap:14px;font-size:32px;font-weight:800}}.wm b{{color:{accent}}}
.ol{{position:relative;display:inline-block;width:56px;height:56px;border-radius:50%;background:#fff;box-shadow:0 4px 14px rgba(0,0,0,.2)}}
.ol:before,.ol:after{{content:"";position:absolute;top:32%;width:13%;height:30%;border-radius:50%;background:#17181C}}.ol:before{{left:31%}}.ol:after{{right:31%}}
.ol i{{position:absolute;top:60%;width:17%;height:11%;border-radius:50%;background:#FFB3C7}}.ol i:first-child{{left:13%}}.ol i:last-child{{right:13%}}"""
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body><div class="k">VOOR WIE IN EEN SITUATIONSHIP ZIT</div><h1>{E(q)}</h1><div class="sp"></div><div class="s">{E(sub)}</div><div class="b">{E(btn)}</div><div class="ft"><div class="wm"><span class="ol"><i></i><i></i></span><span>What <b>Ollie</b> Thinks</span></div><span>⭐ 4,7 sterren</span></div></body></html>'
SUB = 'Ollie leest je hele chat. Het antwoord staat erin. De preview is gratis.'
NL = {
 'SIT_vraag_probleem_NL': dict(html=poster('Ben ik het probleem in mijn situationship?', SUB, 'Upload je chat', 'radial-gradient(120% 90% at 20% 10%,#2E3A2F 0%,#16201A 60%,#0E1410 100%)', '#F4F1EA', '#FFE14D'),
     lines=['VOOR WIE IN EEN SITUATIONSHIP ZIT', 'Ben ik het probleem in mijn situationship?', SUB, 'Upload je chat', 'What Ollie Thinks', '⭐ 4,7 sterren'], bron='BetterMe 1367229295622453 / NL 4777144395837838; vraag van onze UK-winnaar'),
 'SIT_vraag_verliefd_NL': dict(html=poster('Wie is er meer verliefd: ik of mijn situationship?', SUB, 'Upload je chat', 'linear-gradient(160deg,#F7E3EC 0%,#E9D3F2 55%,#D4C2F0 100%)', '#221A2E', '#6C4BD8', serif=False),
     lines=['VOOR WIE IN EEN SITUATIONSHIP ZIT', 'Wie is er meer verliefd: ik of mijn situationship?', SUB, 'Upload je chat', 'What Ollie Thinks', '⭐ 4,7 sterren'], bron='vorm BetterMe 1367229295622453; vraag = rapportonderdeel Who’s more in love (eigen vraag)'),
}
def feed(nm, v, img):
    t = E(v['tekst'][0]); t2 = E(v['tekst'][1])
    return f'''<div class="c"><div class="p"><span class="ol"></span><div><b>What Ollie Thinks</b><br><small>Sponsored</small></div></div>
<div class="t">{t}<br><br>{t2} <u>…See more</u></div><img src="file://{img}"><div class="h"><div><small>WHATOLLIETHINKS.COM</small><b>{E(v["kop"])}</b><small>{E(DESC)}</small></div><span>Learn more</span></div></div>'''
async def main():
    async with async_playwright() as pw:
        br = await pw.chromium.launch()
        for nm, v in UK.items():
            im = Image.open(os.path.join(D1, 'foto', v['foto'] + '.png')).convert('RGB')
            w, h = im.size; th = round(w * 1350 / 1080); top = (h - th) // 2
            im.crop((0, top, w, top + th)).resize((1080, 1350), Image.LANCZOS).save(os.path.join(D1, nm + '.jpg'), quality=93)
        for nm, v in NL.items():
            p = await br.new_page(viewport=dict(width=1080, height=1350)); f = f'{OUT}/{nm}.html'; open(f, 'w').write(v['html'])
            await p.goto('file://' + f); await p.wait_for_timeout(300)
            assert await p.evaluate("document.documentElement.scrollHeight") == 1350, nm
            Image.open(io.BytesIO(await p.screenshot())).convert('RGB').save(os.path.join(D2, nm + '.jpg'), quality=93); await p.close()
        # overzicht zoals in de feed (eerste twee alinea's + foto + kop)
        css = "body{margin:0;background:#E9EBEE;font-family:Inter,sans-serif;display:flex;gap:18px;padding:18px;width:max-content}.c{width:520px;background:#fff;border-radius:10px;overflow:hidden}.p{display:flex;gap:10px;align-items:center;padding:12px 14px;font-size:15px}.p small{color:#65676B}.ol{width:38px;height:38px;border-radius:50%;background:#17181C;display:inline-block}.t{padding:0 14px 12px;font-size:15.5px;line-height:1.35}.t u{color:#65676B;text-decoration:none}img{width:520px;display:block}.h{display:flex;justify-content:space-between;align-items:center;gap:10px;background:#F0F2F5;padding:10px 14px}.h small{display:block;color:#65676B;font-size:12px}.h b{display:block;font-size:16px;line-height:1.2;margin:2px 0}.h span{flex:none;background:#E4E6EB;border-radius:6px;padding:9px 12px;font-weight:700;font-size:14px}.n{position:absolute;margin:6px;background:#FFE14D;font-weight:800;padding:2px 9px;border-radius:6px}"
        body = ''.join(feed(nm, v, os.path.join(D1, nm + '.jpg')) for nm, v in UK.items())
        p = await br.new_page(viewport=dict(width=2200, height=900), device_scale_factor=1.5); f = f'{OUT}/feed.html'
        open(f, 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{body}</body></html>')
        await p.goto('file://' + f); await p.wait_for_timeout(500)
        await p.screenshot(path=os.path.join(D1, 'overzicht_UK_huisgenoten_feed.jpg'), full_page=True, type='jpeg', quality=88); await br.close()
    fs = [os.path.join(D2, k + '.jpg') for k in NL]; sh = Image.new('RGB', (1080 * 2 + 20, 1350), 'white')
    for i, f in enumerate(fs): sh.paste(Image.open(f), (i * 1100, 0))
    sh.resize((1090, 675)).save(os.path.join(D2, 'overzicht_NL_vraagposter.jpg'), quality=90)
    json.dump(dict(UK={k: dict(kop=v['kop'], beschrijving=DESC, bron=v['bron'], tekst_boven=v['tekst']) for k, v in UK.items()}, NL={k: dict(lines=v['lines'], bron=v['bron']) for k, v in NL.items()}),
              open(os.path.join(HERE, 'tekst.json'), 'w'), ensure_ascii=False, indent=1)
    md = ['# UK 25-12 huisgenoten: tekst boven de ad, per ad\n']
    for k, v in UK.items(): md += [f'## {k}\nBron: {v["bron"]}\nKop: {v["kop"]}\nBeschrijving: {DESC}\n', '\n\n'.join(v['tekst']), '']
    open(os.path.join(D1, 'teksten.md'), 'w').write('\n'.join(md))
asyncio.run(main()); print('klaar')

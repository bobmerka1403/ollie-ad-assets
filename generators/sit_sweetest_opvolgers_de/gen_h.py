# Vervanger voor askollie (20-12 laat, coördinator: Ollie heeft GEEN chat-/vragenfunctie, dus nooit Ollie live laten antwoorden).
# Look: Brandon-familie H (lichte chat + zwarte captionstroken + rapportkaart die naar onder vervaagt), single.
# Bewijs: What Brandon Thinks NL 1459098918885903 (NL #6, sinds 14-11, 36 dagen, 25.956 EU-bereik). DE: in de Ad Library (20-12 laat,
# Chrome, page 1173578719177352, land DE + taal Duits, actief, afbeeldingen: ~10 resultaten) geen H-variant gevonden; de meting van
# 20-12 (top 40 van ~110 DE-statics) had ook geen H. Het bewijs komt dus uit NL.
# Anders dan zus SIT_problem_chatcarousel_DE (carrousel, beige behang, chat tussen vriendinnen): single, koel leisteenblauw behang,
# 1-op-1-chat met hém, Analyse-kaart in haar bubbel die naar onder vervaagt. Geen Ollie die praat. (Een eerste versie met weggelakte regels is
# vervangen: weglakken staat niet in de Brandon-bron; de zwarte balken van H zijn captionstroken.)
# Letterlijk uit de winnaar: titel, bevinding, conclusie. Kloktijden alleen, "Heute"; past bij dinsdag 22-12.
import os, io, json, asyncio, html
from PIL import Image
from playwright.async_api import async_playwright
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__)); GEN = os.path.dirname(HERE); REPO = os.path.dirname(GEN)
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
DEST = os.path.join(REPO, '2026-12-22-de-sweetest-opvolgers')
FD = os.path.join(GEN, 'rel_ex_uk', 'fonts')
import base64
def b64(p): return base64.b64encode(open(p, 'rb').read()).decode()
def face(fam, w, name, fmt='woff2'): return f"@font-face{{font-family:{fam};font-weight:{w};src:url(data:font/{fmt};base64,{b64(name)})}}"
FONTS = ''.join([face('Inter', w, os.path.join(FD, f'inter-latin-{w}-normal.woff2')) for w in (400, 500, 600, 700, 800)] + [
    face('Gara', 500, os.path.join(FD, 'eb-garamond-latin-500-normal.woff2'))])
W, H = 1080, 1350
OL = lambda d: f'<span class="ol" style="width:{d}px;height:{d}px"><i></i><i></i></span>'
OLCSS = (".ol{display:inline-flex;flex:none;border-radius:50%;background:#fff;border:2px solid #d9d2c6;align-items:center;justify-content:center;gap:16%;position:relative;vertical-align:middle}"
         ".ol i{width:13%;height:30%;border-radius:50%;background:#1d1a17;display:block;margin-top:-6%}"
         ".ol:before,.ol:after{content:'';position:absolute;bottom:26%;width:16%;height:10%;border-radius:50%;background:#f6a9b4}.ol:before{left:14%}.ol:after{right:14%}")
TITLE = 'Seine süßesten Nachrichten'
FIND = 'Seine 10 süßesten Nachrichten kamen alle in den 24 Stunden, nachdem du auf Abstand gegangen bist.'
CONC = 'Er ist nicht liebevoll. Er hat Angst, die Option zu verlieren.'
# Inhoud letterlijk naar Brandon NL 1459098918885903 (afgelezen 20-12 laat):
#   kop "Weekendje weg ⛺ / Esmee, Thomas, Lars, Jij"; stroken "Brandon las onze groepsapp van 6 jaar." / "Thomas zegt alleen maar 'haha'.";
#   groen "heb de groepsapp door Brandon gehaald 😂" 21:40 + kaart "De stille in de groep: Thomas / Thomas leest alles en zegt bijna niks. /
#   Zijn haha telt als antwoord. / [geel] Thomas zegt niks. Thomas is ook nooit weggegaan."; Esmee "Thomas??" 21:42; Thomas "👀" 21:43.
# Hier: 1-op-1-chat met hem (persoon situationship), Brandon -> Ollie, kaart = titel/bevinding/conclusie van onze winnaar, "Esmee: Thomas??" -> zij: "Leon??".
S1, S2 = 'Ollie hat unseren Chat gelesen.', 'Leon ist nur lieb, wenn ich Abstand nehme.'
SENT = 'hab unseren Chat durch Ollie gejagt 😂'
CTA = 'Ollies Analyse · Vorschau gratis · ⭐ 4,7 Sterne'
css = (OLCSS + "body{background:#c9d3e3}"
       ".hdr{position:absolute;left:0;right:0;top:0;height:150px;background:#f7f8fb;display:flex;align-items:flex-end;padding:0 34px 22px;gap:22px;box-shadow:0 1px 0 #d4d9e2}"
       ".hdr .bk{font-size:56px;color:#1d7a5e;line-height:1}.hdr .av{width:84px;height:84px;border-radius:50%;background:#8c9ab0;color:#fff;font-size:40px;font-weight:600;display:flex;align-items:center;justify-content:center}"
       ".hdr .nm{font-size:34px;font-weight:600;color:#111}.hdr .on{font-size:24px;color:#667}"
       ".st{position:absolute;left:50%;transform:translateX(-50%);background:#0b0b0b;color:#fff;font-size:40px;font-weight:700;padding:10px 22px;white-space:nowrap;border-radius:4px}"
       ".s1{top:182px}.s2{top:250px}"
       ".msgs{position:absolute;left:34px;right:34px;top:350px;display:flex;flex-direction:column;gap:16px}"
       ".b{max-width:86%;padding:16px 22px 12px;border-radius:20px;font-size:34px;line-height:1.3;box-shadow:0 1px 1px rgba(0,0,0,.12)}"
       ".me{align-self:flex-end;background:#d9fdd3;color:#111;border-top-right-radius:4px}"
       ".him{align-self:flex-start;background:#fff;border-top-left-radius:4px}"
       ".t{display:block;text-align:right;font-size:21px;color:#6f8a77;margin-top:4px}.him .t{color:#7a8390}"
       ".card{background:#fff;border-radius:16px;margin:12px 0 2px;padding:26px 30px 0;position:relative;overflow:hidden;height:330px}"
       ".card .rh{display:flex;align-items:center;gap:10px;font-size:19px;font-weight:700;letter-spacing:1.4px;color:#6b7280}"
       ".card .ti{margin-top:10px;font-size:40px;font-weight:800;line-height:1.1;color:#111}"
       ".card .fi{margin-top:10px;font-size:28px;line-height:1.36;color:#222}"
       ".card .co{margin-top:10px;font-size:28px;font-weight:600;line-height:1.5;color:#111}.card .co span{background:#ffe27a;box-decoration-break:clone;-webkit-box-decoration-break:clone;padding:2px 4px}"
       ".card:after{content:'';position:absolute;left:0;right:0;bottom:0;height:70px;background:linear-gradient(rgba(255,255,255,0),#fff)}"
       ".bar{position:absolute;left:0;right:0;bottom:0;height:120px;background:#f7f8fb;display:flex;align-items:center;padding:0 30px;gap:20px}"
       ".bar .in{flex:1;height:64px;border-radius:32px;background:#fff;border:1px solid #d9dde4}.bar .pl{font-size:48px;color:#333}.bar .mic{width:66px;height:66px;border-radius:50%;background:#25a36a}"
       ".cta{position:absolute;left:50%;transform:translateX(-50%);bottom:140px;background:#fff;color:#111;font-size:26px;font-weight:700;padding:12px 26px;border-radius:30px;box-shadow:0 3px 10px rgba(0,0,0,.18);white-space:nowrap}")
card = (f'<div class="card"><div class="rh">{OL(34)}OLLIES ANALYSE</div><div class="ti">{E(TITLE)}</div><div class="fi">{E(FIND)}</div>'
        f'<div class="co"><span>{E(CONC)}</span></div></div>')
msgs = (f'<div class="b me">{E(SENT)}<span class="t">21:40 ✓✓</span>{card}<span class="t">21:40 ✓✓</span></div>'
        f'<div class="b me">Leon??<span class="t">21:42 ✓✓</span></div>'
        f'<div class="b him">👀<span class="t">21:43</span></div>')
body = (f'<div class="hdr"><div class="bk">‹</div><div class="av">L</div><div><div class="nm">Leon</div><div class="on">online</div></div></div>'
        f'<div class="msgs">{msgs}</div><div class="st s1">{E(S1)}</div><div class="st s2">{E(S2)}</div>'
        f'<div class="cta">{E(CTA)}</div><div class="bar"><span class="pl">+</span><span class="in"></span><span class="mic"></span></div>')
DOC = (f'<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}*{{margin:0;padding:0;box-sizing:border-box}}'
       f"html,body{{width:{W}px;height:{H}px;font-family:'Inter','Noto Color Emoji',sans-serif;-webkit-font-smoothing:antialiased}}"
       f'body{{position:relative;overflow:hidden}}{css}</style></head><body>{body}</body></html>')
NM = 'SIT_sweetest_lightchat_DE'
TEXT = dict(hook=f'{S1} {S2}', cards=[('beeld', [
    '[lichte WhatsApp-chat, effen leisteenblauw behang, kop: "L", Leon, online]', f'{S1} [zwarte strook, wit]', f'{S2} [zwarte strook, wit]',
    f'{SENT} 21:40 ✓✓ [zij, groen]', '[witte kaart in haar bubbel, vervaagt naar onder, Ollie-logo] OLLIES ANALYSE', f'{TITLE} [vet]', FIND, f'{CONC} [gele markering]',
    '21:40 ✓✓', 'Leon?? 21:42 ✓✓ [zij, groen]', '👀 21:43 [hij, wit]', f'{CTA} [witte pil]', '[invoerbalk]'])])

async def main():
    async with async_playwright() as pw:
        br = await pw.chromium.launch(); p = await br.new_page(viewport=dict(width=W, height=H))
        f = f'{OUT}/{NM}.html'; open(f, 'w').write(DOC)
        await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(400)
        assert await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth]") == [H, W]
        print(await p.evaluate("(()=>{const m=[...document.querySelectorAll('.b')];return {msgsBottom:m[m.length-1].getBoundingClientRect().bottom,cta:document.querySelector('.cta').getBoundingClientRect().top,s2:document.querySelector('.s2').getBoundingClientRect().right}})()"))
        png = await p.screenshot(); await br.close()
        Image.open(io.BytesIO(png)).convert('RGB').save(f'{DEST}/{NM}.jpg', quality=95, subsampling=0)
    t = json.load(open(os.path.join(HERE, 'tekst.json'))); t[NM] = TEXT
    json.dump(t, open(os.path.join(HERE, 'tekst.json'), 'w'), ensure_ascii=False, indent=1)
asyncio.run(main())

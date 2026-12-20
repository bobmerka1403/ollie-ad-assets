# Vervanger voor askollie (20-12 laat, coördinator: Ollie heeft GEEN chat-/vragenfunctie, dus nooit Ollie live laten antwoorden).
# Look: Brandon-familie H (lichte chat + zwarte captionstroken + rapportkaart die naar onder vervaagt), single.
# Bewijs: What Brandon Thinks NL 1459098918885903 (NL #6, sinds 14-11, 36 dagen, 25.956 EU-bereik). DE: in de Ad Library (20-12 laat,
# Chrome, page 1173578719177352, land DE + taal Duits, actief, afbeeldingen: ~10 resultaten) geen H-variant gevonden; de meting van
# 20-12 (top 40 van ~110 DE-statics) had ook geen H. Het bewijs komt dus uit NL.
# Anders dan zus SIT_problem_chatcarousel_DE (carrousel, beige behang, chat tussen vriendinnen): single, koel leisteenblauw behang,
# chat met hém, zijn liefste berichten zwart weggelakt (alleen de tijden blijven), Analyse-kaart vervaagt naar onder. Geen Ollie die praat.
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
S1, S2 = 'ich hab gestern einfach mal nicht geantwortet', 'und dann kam das hier von meiner situationship 💀'
HIS = [('07:52', [70, 46]), ('08:30', [82]), ('09:14', [64, 88, 40]), ('12:40', [76, 52]), ('13:05', [90])]
CTA = 'Ollies Analyse · Vorschau gratis · ⭐ 4,7 Sterne'
css = (OLCSS + "body{background:#cdd6e4}"
       ".hdr{position:absolute;left:0;right:0;top:0;height:150px;background:#fff;display:flex;align-items:flex-end;padding:0 34px 22px;gap:22px;box-shadow:0 1px 0 #d4d9e2}"
       ".hdr .bk{font-size:56px;color:#1d7a5e;line-height:1}.hdr .av{width:84px;height:84px;border-radius:50%;background:#9aa7ba;color:#fff;font-size:40px;font-weight:600;display:flex;align-items:center;justify-content:center}"
       ".hdr .nm{font-size:34px;font-weight:600;color:#111}.hdr .on{font-size:24px;color:#667}"
       ".st{position:absolute;left:50%;transform:translateX(-50%);background:#0b0b0b;color:#fff;font-size:38px;font-weight:700;padding:10px 20px;white-space:nowrap;border-radius:4px}"
       ".s1{top:182px}.s2{top:246px}"
       ".day{position:absolute;left:50%;top:330px;transform:translateX(-50%);background:#fff;color:#556;font-size:22px;font-weight:600;padding:8px 18px;border-radius:10px}"
       ".msgs{position:absolute;left:34px;right:34px;top:384px;display:flex;flex-direction:column;gap:12px}"
       ".b{max-width:70%;padding:16px 20px 12px;border-radius:18px;font-size:30px;line-height:1.3;box-shadow:0 1px 1px rgba(0,0,0,.12)}"
       ".me{align-self:flex-end;background:#d9fdd3;color:#111;border-top-right-radius:4px}"
       ".him{align-self:flex-start;background:#fff;border-top-left-radius:4px;min-width:620px}"
       ".red{display:block;height:28px;background:#0b0b0b;margin:6px 0 8px;border-radius:2px}"
       ".t{display:block;text-align:right;font-size:20px;color:#7a8390;margin-top:2px}"
       ".fade{position:absolute;left:0;right:0;top:830px;height:120px;background:linear-gradient(rgba(205,214,228,0),rgba(205,214,228,1))}"
       ".card{position:absolute;left:46px;right:46px;top:880px;bottom:0;background:#fff;border-radius:28px 28px 0 0;box-shadow:0 -6px 24px rgba(30,40,60,.18);padding:30px 40px 0;overflow:hidden}"
       ".card .rh{display:flex;align-items:center;gap:12px;font-size:22px;font-weight:700;letter-spacing:1.6px;color:#6b7280}"
       ".card .ti{margin-top:14px;font-family:Gara;font-size:50px;line-height:1.05;color:#111}"
       ".card .fi{margin-top:12px;font-size:30px;line-height:1.36;color:#222}"
       ".card .co{margin-top:12px;font-size:30px;font-weight:700;line-height:1.36;color:#111}.card .co span{background:#ffe27a;box-decoration-break:clone;-webkit-box-decoration-break:clone;padding:0 4px}"
       ".card .ln{height:20px;border-radius:10px;background:#c9ced6;margin-top:16px}"
       ".card:after{content:'';position:absolute;left:0;right:0;bottom:0;height:190px;background:linear-gradient(rgba(255,255,255,0),#fff 75%)}"
       ".cta{position:absolute;left:0;right:0;bottom:34px;text-align:center;font-size:26px;font-weight:700;color:#1d1a17;z-index:2}")
def red(ws): return ''.join(f'<span class="red" style="width:{w}%"></span>' for w in ws)
msgs = ''.join(f'<div class="b him">{red(ws)}<span class="t">{t}</span></div>' for t, ws in HIS)
body = (f'<div class="hdr"><div class="bk">‹</div><div class="av">L</div><div><div class="nm">Leon</div><div class="on">online</div></div></div>'
        f'<div class="msgs">{msgs}</div><div class="fade"></div>'
        f'<div class="st s1">{E(S1)}</div><div class="st s2">{E(S2)}</div><div class="day">Heute</div>'
        f'<div class="card"><div class="rh">{OL(40)}OLLIES ANALYSE</div><div class="ti">{E(TITLE)}</div><div class="fi">{E(FIND)}</div>'
        f'<div class="co"><span>{E(CONC)}</span></div><div class="ln" style="width:92%"></div><div class="ln" style="width:78%"></div></div>'
        f'<div class="cta">{E(CTA)}</div>')
DOC = (f'<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}*{{margin:0;padding:0;box-sizing:border-box}}'
       f"html,body{{width:{W}px;height:{H}px;font-family:'Inter','Noto Color Emoji',sans-serif;-webkit-font-smoothing:antialiased}}"
       f'body{{position:relative;overflow:hidden}}{css}</style></head><body>{body}</body></html>')
NM = 'SIT_sweetest_redacted_DE'
TEXT = dict(hook=f'{S1} / {S2}', cards=[('beeld', [
    '[lichte chat, koel leisteenblauw behang, kop: "L", Leon, online]', f'{S1} [zwarte strook, wit]', f'{S2} [zwarte strook, wit]', 'Heute',
    ] + [f'[bericht van hem, zwart weggelakt] {t}' for t, _ in HIS] + [
    '[witte kaart die naar onder vervaagt, Ollie-logo] OLLIES ANALYSE', f'{TITLE} [schreef]', FIND, f'{CONC} [gele markering]', '[grijze regels, vervaagd]', CTA])])

async def main():
    async with async_playwright() as pw:
        br = await pw.chromium.launch(); p = await br.new_page(viewport=dict(width=W, height=H))
        f = f'{OUT}/{NM}.html'; open(f, 'w').write(DOC)
        await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(400)
        assert await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth]") == [H, W]
        print(await p.evaluate("(()=>{const r=s=>document.querySelector(s).getBoundingClientRect();const m=[...document.querySelectorAll('.b')];return {msgsBottom:m[m.length-1].getBoundingClientRect().bottom,s2:r('.s2').right,card:r('.card').top}})()"))
        png = await p.screenshot(); await br.close()
        Image.open(io.BytesIO(png)).convert('RGB').save(f'{DEST}/{NM}.jpg', quality=95, subsampling=0)
    t = json.load(open(os.path.join(HERE, 'tekst.json'))); t[NM] = TEXT
    json.dump(t, open(os.path.join(HERE, 'tekst.json'), 'w'), ensure_ascii=False, indent=1)
asyncio.run(main())

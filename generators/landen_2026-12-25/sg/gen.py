# Singapore (SG), 25-12-2026: drie statics naar de top 3 van What Brandon Thinks in SG, omgebouwd voor What Ollie Thinks.
# Bron: concurrenten/statics/brandon/top3_per_markt_2026-12-25.md, hoofdstuk SINGAPORE. Opdracht: bouwopdracht_landen.md.
#  1 brief-tekstkaart (bron 2305908850254226)   2 WhatsApp-chat met waarzegster (bron 1620536069756329)
#  3 nachtfoto zonder tekst (bron 995209806529544; verhaal staat in tekst.md)
# Foto's in assets/ zijn gemaakt met Higgsfield generate_image (4:5, zonder tekst). Draaien: python3 gen.py
import os, io, html, asyncio, base64
from PIL import Image
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
DEST = os.path.join(REPO, 'landen', '2026-12-25', 'SG'); os.makedirs(DEST, exist_ok=True)
ASSETS = os.path.join(HERE, 'assets')
E = lambda s: html.escape(s, quote=False)
BASE = "*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden;font-family:'Inter','Noto Color Emoji',sans-serif}"
OL = ".ol{position:relative;display:inline-block;width:56px;height:56px;border-radius:50%;background:#fff;box-shadow:0 0 0 2px #D9D9DE,0 4px 12px rgba(0,0,0,.12);flex:none}.ol:before,.ol:after{content:'';position:absolute;top:32%;width:13%;height:30%;border-radius:50%;background:#17181C}.ol:before{left:31%}.ol:after{right:31%}.ol i{position:absolute;top:60%;width:17%;height:11%;border-radius:50%;background:#FFB3C7}.ol i:first-child{left:13%}.ol i:last-child{right:13%}"


def doc(css, body):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{BASE}{css}</style></head><body>{body}</body></html>'


# ---------- 1. brief ----------
LETTER_HEAD = ('An honest report will make some couples ', 'call it quits.')
LETTER = [
    "We can’t tell you how many, and we won’t make up a number. But we’d rather admit it upfront. We’re the team at What Ollie Thinks.",
    "Ollie is an AI. You upload your chat with your partner, from WhatsApp or iMessage. Ollie reads every message and writes a report on the two of you.",
    "Some couples will read it together in bed and still be talking at 2am, finally saying what they’ve swallowed for years.",
    "Others will read it together and say: okay, this is where we stop.",
    "A strange thing to build, maybe. We don’t see it that way. Plenty of couples run on autopilot: work, the flat, the kids. Nobody asks where it’s actually going.",
    "Ollie never tells anyone to leave and doesn’t take sides. It shows who’s more in love and the moment things started to change. What you do next is yours.",
    "Stay, and you stay knowing what you’ve got. Go, and you know why. <b>Either way, the guessing is over.</b>",
    "We made Ollie to make relationships better. Sometimes that means fixing one. Sometimes it means letting one end.",
]
LETTER_SIGN = ('The team at What Ollie Thinks', 'whatolliethinks.com · Free preview')


def letter():
    css = OL + """body{background:#fff;color:#111;padding:54px 74px 0}
h1{font-size:52px;line-height:1.2;font-weight:800;letter-spacing:-.015em;margin-bottom:30px}
h1 span{position:relative;display:inline-block;white-space:nowrap;padding:0 6px;margin-left:16px}
h1 svg{position:absolute;left:-16px;top:-8px;width:calc(100% + 32px);height:calc(100% + 18px);overflow:visible}
p{font-size:32px;line-height:1.36;margin-bottom:19px}p b{font-weight:800}
.sg{display:flex;align-items:center;gap:20px;margin-top:26px}.sg b{display:block;font-size:34px;font-weight:800}.sg small{display:block;font-size:28px;color:#77777D;margin-top:4px}"""
    oval = '<svg viewBox="0 0 400 90" preserveAspectRatio="none"><path d="M26 52 C 8 20, 120 2, 220 6 C 330 9, 398 24, 392 50 C 386 78, 270 88, 170 84 C 70 81, 2 70, 14 40 C 22 22, 60 12, 110 9" fill="none" stroke="#E0262B" stroke-width="5" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>'
    ps = ''.join(f'<p>{p}</p>' for p in LETTER)
    return doc(css, f'<h1>{E(LETTER_HEAD[0])}<span>{E(LETTER_HEAD[1])}{oval}</span></h1>{ps}'
                    f'<div class="sg"><span class="ol"><i></i><i></i></span><div><b>{E(LETTER_SIGN[0])}</b><small>{E(LETTER_SIGN[1])}</small></div></div>')


# ---------- 2. chat met waarzegster ----------
CHAT_NAME = 'Fortune Teller Auntie 🔮'
CHAT = [
    ('them', 'Darren’s heart is with you, girl. He just needs more time 🙏✨', '10:18 PM'),
    ('me', 'Thanks auntie but you’re sacked. I found something more accurate', '10:46 PM'),
    ('me', 'it’s an AI called Ollie. I uploaded my whole chat with Darren and it wrote a full report on the two of us', '10:47 PM'),
    ('me', 'now I finally get him. it even shows the exact moment he started pulling back, and who’s more into who', '10:47 PM'),
]


def b64(path):
    return 'data:image/jpeg;base64,' + base64.b64encode(open(path, 'rb').read()).decode()


def chat():
    wall = os.path.join(ASSETS, 'reservoir.jpg')
    bg = f"url({b64(wall)}) center/cover" if os.path.exists(wall) else "linear-gradient(#3B2A4A,#B4603C 55%,#1B2A33)"
    css = f"""body{{background:{bg};position:relative}}
body:before{{content:'';position:absolute;inset:0;background:rgba(6,14,18,.30)}}
.st{{position:relative;height:74px;background:#1F2C34;color:#E9EDEF;font-size:32px;font-weight:600;display:flex;align-items:center;justify-content:space-between;padding:0 54px}}
.st span:last-child{{display:flex;gap:12px;align-items:center}}
.sig{{display:flex;gap:5px;align-items:flex-end}}.sig i{{width:8px;background:#E9EDEF;border-radius:2px;display:block}}
.bat{{width:52px;height:26px;border:3px solid #E9EDEF;border-radius:8px;padding:3px}}.bat i{{display:block;width:70%;height:100%;background:#E9EDEF;border-radius:3px}}
.top{{position:relative;height:158px;background:#1F2C34;display:flex;align-items:center;padding:0 34px;gap:26px}}
.back{{width:30px;height:30px;border-left:6px solid #E9EDEF;border-bottom:6px solid #E9EDEF;transform:rotate(45deg);margin:0 6px 0 14px}}
.av{{width:108px;height:108px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#7B4BB5,#2B1647);font-size:58px;display:grid;place-items:center}}
.nm{{color:#E9EDEF;font-size:44px;font-weight:600;line-height:1.15}}.nm small{{display:block;color:#A9B6BD;font-size:29px;font-weight:400;margin-top:4px}}
.th{{position:relative;padding:22px 36px 0;display:flex;flex-direction:column;gap:14px}}
.day{{align-self:center;background:#1D2A32;color:#C5CFD4;font-size:29px;padding:10px 28px;border-radius:14px;margin-bottom:6px}}
.b{{font-size:44px;line-height:1.25;padding:18px 28px 12px;border-radius:26px;max-width:880px;box-shadow:0 2px 4px rgba(0,0,0,.3)}}
.b i{{font-style:normal;font-size:28px;display:block;text-align:right;margin-top:6px}}
.them{{align-self:flex-start;background:#fff;color:#111B21;border-top-left-radius:6px}}.them i{{color:#667781}}
.me{{align-self:flex-end;background:#005C4B;color:#E9EDEF;border-top-right-radius:6px}}.me i{{color:#A6CFC6}}
.me i:after{{content:' ✓✓';color:#53BDEB;letter-spacing:-6px}}
.inp{{position:absolute;left:24px;right:24px;bottom:28px;display:flex;gap:18px;align-items:center}}
.inp div{{flex:1;height:92px;border-radius:50px;background:#1F2C34;color:#A9B6BD;font-size:36px;display:flex;align-items:center;padding-left:44px}}
.inp span{{width:92px;height:92px;border-radius:50%;background:#00A884;display:block}}"""
    rows = ''.join(f'<div class="b {k}">{E(t)}<i>{tm}</i></div>' for k, t, tm in CHAT)
    body = ('<div class="st"><span>10:49</span><span><span class="sig"><i style="height:10px"></i><i style="height:16px"></i><i style="height:22px"></i><i style="height:28px"></i></span><span class="bat"><i></i></span></span></div>'
            f'<div class="top"><div class="back"></div><div class="av">🔮</div><div class="nm">{E(CHAT_NAME)}<small>online</small></div></div>'
            f'<div class="th"><div class="day">Today</div>{rows}</div><div class="inp"><div>Message</div><span></span></div>')
    return doc(css, body)


def cover(src, dst):
    im = Image.open(src).convert('RGB'); w, h = im.size; r = 1080 / 1350
    if w / h > r:
        nw = int(h * r); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else:
        nh = int(w / r); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    im.resize((1080, 1350), Image.LANCZOS).save(dst, quality=92)


def sheet(files, dst):
    im = Image.new('RGB', (432 * len(files), 540), '#111')
    for i, f in enumerate(files):
        im.paste(Image.open(f).resize((432, 540), Image.LANCZOS), (432 * i, 0))
    im.save(dst, quality=90)


async def main():
    ads = {'SG_1_letter': letter(), 'SG_2_fortune-teller': chat()}
    async with async_playwright() as pw:
        br = await pw.chromium.launch()
        for nm, h in ads.items():
            p = await br.new_page(viewport=dict(width=1080, height=1350)); f = f'{OUT}/{nm}.html'; open(f, 'w').write(h)
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
            m = await p.evaluate("[Math.round(Math.max(...[...document.querySelectorAll('.b,.sg,p')].map(e=>e.getBoundingClientRect().bottom))),Math.round(Math.max(...[...document.querySelectorAll('body *')].map(e=>e.getBoundingClientRect().right))),Math.min(...[...document.querySelectorAll('body *')].filter(e=>e.childNodes.length&&[...e.childNodes].some(n=>n.nodeType==3&&n.textContent.trim())).map(e=>parseFloat(getComputedStyle(e).fontSize)))]")
            Image.open(io.BytesIO(await p.screenshot())).convert('RGB').save(os.path.join(DEST, nm + '.jpg'), quality=92); await p.close()
            print(nm, 'onder/rechts/kleinste px:', m, 'TE HOOG' if m[0] > 1350 else '')
        await br.close()
    photo = os.path.join(ASSETS, 'balcony.jpg')
    if os.path.exists(photo):
        cover(photo, os.path.join(DEST, 'SG_3_unopened-message.jpg'))
    for n, nm in enumerate(['SG_1_letter', 'SG_2_fortune-teller', 'SG_3_unopened-message'], 1):
        f = os.path.join(DEST, nm + '.jpg')
        if os.path.exists(f):
            sheet([f], os.path.join(DEST, f'overzicht_{n}.jpg'))

asyncio.run(main())

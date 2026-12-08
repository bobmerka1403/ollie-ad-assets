# UK EFFORT statics 8-12 (ik doe al het werk, "always the one trying"): reddit, brief, warning, compare-kaart,
# kaart op kleurverloop, lockscreen en drie WhatsApp-chats met kaart.
# Bestaande beelden in deze set: reddit/en_rd3_4x5.png (winner) en 2026-11-29-notes/NT_8_effort.jpg.
# Draaien: python3 gen.py [map voor html]  (schrijft png's naar ../../2026-12-08-effort)
import html, os, sys, asyncio
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__))
GEN = os.path.dirname(HERE)
REPO = os.path.dirname(GEN)
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out')
DEST = os.path.join(REPO, '2026-12-08-effort')
os.makedirs(OUT, exist_ok=True); os.makedirs(DEST, exist_ok=True)
D = '2026-12-08'
J = {}

# generators uit de repo inladen
s = open(f'{GEN}/uitleg/genI_reddit.py').read()
rd = {}; exec(s.split('\nV = [')[0].replace("OUT = '/home/claude/pools1124/I'", f"OUT = '{OUT}'") + '\ndef page' + s.split('\ndef page')[1].split('\njobs = []')[0], rd)
src = open(f'{GEN}/uitleg/gen_apology_warning_lock.py').read().split('V = {}')[0]
aw = {}; exec(src.replace("OUT = '/home/claude/batch1109/v2'", f"OUT = '{OUT}/_unused'"), aw)
wsrc = open(f'{GEN}/de_mix/gen.py').read().split("\nADS = {")[0]
w = {}; exec(wsrc.replace("OUT = '/home/claude/de_mix'", f"OUT = '{OUT}/_unused2'"), w)

# 1 apology-brief (skelet van de apology-winner)
J[f'EFFORT_apology_boyfriend_UK_{D}'] = aw['apology']("We owe your boyfriend a formal apology",
    ["You uploaded the chat to prove you’re the only one trying. Three years of messages.",
     "Ollie read every one. You were right about the texting. Then came the chapter called “Who has the upper hand: you or him?”."],
    "It wasn’t who you thought. The preview is free.", "Sorry (not sorry),", 1350)

# 2 warning (skelet van de warning-winner)
J[f'EFFORT_warning_UK_{D}'] = aw['warning']("WARNING", "Side effects of letting Ollie read your chat with him:",
    ["Seeing who chases whom, in %", "Seeing who says sorry first", "No more counting who texted first",
     "No more “am i asking too much?”", "Knowing exactly what to text him next"],
    "Ollie reads every message. He does not do “i’ve just been busy”.", 1350)

# 3 compare-kaart (cijfers gelijk aan de reddit-winner rd3: sorry 29 tegen 4, vragen 412 tegen 97)
c = open(f'{GEN}/top10/out/c8.html').read()
head = c.split('<div class="hd">')[0]
J[f'EFFORT_compare_imtrying_UK_{D}'] = head + '''<div class="hd">He says “i’m trying”. Three years of chat have the numbers.</div>
<div class="cols"><div class="col l"><div class="ct">WHAT HE SAYS</div>
<div class="q">“i’m trying”</div><div class="q">“you know i care”</div><div class="q">“i’ve just been busy”</div><div class="q">“i’m not a big texter”</div></div>
<div class="col r"><div class="ct">WHAT THE CHAT SAYS</div>
<div class="s"><b>71% · 29%</b><span>who chases whom. you’re the 71</span></div>
<div class="s"><b>29 vs 4</b><span>times you said sorry, against his</span></div>
<div class="s"><b>412 vs 97</b><span>questions you asked, against his</span></div>
<div class="s"><b>58% · 42%</b><span>who’s more in love. you’re the 58</span></div></div></div>
<div class="ft"><div class="wm"><i></i><span>What <b>Ollie</b> Thinks</span></div><span>Free preview · ⭐ 4.7 stars</span></div>'''

# 4 kaart op kleurverloop (zelfde vorm als SITV_card_letssee)
J[f'EFFORT_card_imtrying_UK_{D}'] = '''<!doctype html><html><head><meta charset="utf-8"><style>
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden;font-family:'Inter','Noto Color Emoji',sans-serif}
body{background:radial-gradient(90% 70% at 85% 80%,#FFC233 0%,#FF8A2A 38%,#FF4F4F 72%,#FF3D6E 100%);display:flex;align-items:center;justify-content:center}
.t{color:#fff;font-weight:800;font-size:76px;line-height:1.18;letter-spacing:-.02em;text-align:center;padding:0 110px;text-shadow:0 2px 14px rgba(160,40,0,.18)}
.t p+p{margin-top:86px}
</style></head><body><div class="t"><p>he said "i am trying" so i gave an AI all 11,000 of our messages for a second opinion.</p><p>the AI said: girl.</p></div></body></html>'''

# 5 lockscreen (skelet van de lockscreen-winner effort). 9 december 2026 is een woensdag (startdag van de set).
J[f'EFFORT_lock_UK_{D}'] = aw['lock']("9:12", "Wednesday 9 December", "Him", "9 hours ago", "haha",
    "I’ve read all 11,000 messages. I know who’s chasing whom, and it isn’t 50/50. Want to see it?", 1350)

# 6-8 WhatsApp-chats met kaart (skelet van de situationship-chats / Brandon "good news")
CAP = "i always text first so i put our chat in an AI 💀"
V = [
 ('chases', 'Josh', 'J', 'ok so i put our whole chat in an ai', 'Who chases whom',
  'You reach out first 71% of the time. In your first 3 months it was 50/50.',
  "It flipped the month you moved in. He didn't pull back. He stopped having to chase.", 'is that true?',
  "i didn't know you were counting", '23:14'),
 ('sorry', 'Liam', 'L', "don't be mad. i let an ai read our chat", 'Who says sorry',
  'You: 29 times. Him: 4. After a fight you say it first 9 times out of 10.',
  "3 of his 4 came this month. He has started to notice.", "have you?",
  "yeah. i'm sorry it took me this long", '22:58'),
 ('itsfine', 'Tom', 'T', 'i let an ai read all our messages', "The sentence you use when you've given up asking",
  '"it\'s fine, don\'t worry about it." You have sent it 46 times.',
  "He took it literally all 46 times. He thinks everything is fine.", 'did you really think it was fine?',
  "you said it was??", '00:21'),
]
for k, name, ini, op, hd, body, hl, q, a, t in V:
    h = w['wa'](name, ini, [('me', op, t), ('card', hd, body, hl), ('me', q, t), ('them', a, t)], caption=CAP).replace('<div>Nachricht</div>', '<div>Message</div>')
    J[f'EFFORT_chat_{k}_UK_{D}'] = h

from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        p = await b.new_page(viewport=dict(width=1080, height=1350), device_scale_factor=1)
        for k, h in J.items():
            f = f'{OUT}/{k}.html'; open(f, 'w').write(h)
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
            ov = await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth]")
            print(k, 'scroll', ov)
            await p.screenshot(path=f'{DEST}/{k}.png')
        await b.close()
asyncio.run(main())

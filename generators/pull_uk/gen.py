# UK PULL statics 7-12 (hij trekt zich terug, "what changed?"): reddit, brief, warning, compare-kaart,
# kaart op kleurverloop, lockscreen en drie WhatsApp-chats met kaart.
# De notitielijst in deze set is het bestaande beeld 2026-11-29-notes/NT_7_pullingaway.jpg.
# Draaien: python3 gen.py [map voor html]  (schrijft png's naar ../../2026-12-07-pull)
import html, os, sys, asyncio
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__))
GEN = os.path.dirname(HERE)
REPO = os.path.dirname(GEN)
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out')
DEST = os.path.join(REPO, '2026-12-07-pull')
os.makedirs(OUT, exist_ok=True); os.makedirs(DEST, exist_ok=True)
D = '2026-12-07'
J = {}

# generators uit de repo inladen
s = open(f'{GEN}/uitleg/genI_reddit.py').read()
rd = {}; exec(s.split('\nV = [')[0].replace("OUT = '/home/claude/pools1124/I'", f"OUT = '{OUT}'") + '\ndef page' + s.split('\ndef page')[1].split('\njobs = []')[0], rd)
src = open(f'{GEN}/uitleg/gen_apology_warning_lock.py').read().split('V = {}')[0]
aw = {}; exec(src.replace("OUT = '/home/claude/batch1109/v2'", f"OUT = '{OUT}/_unused'"), aw)
wsrc = open(f'{GEN}/de_mix/gen.py').read().split("\nADS = {")[0]
w = {}; exec(wsrc.replace("OUT = '/home/claude/de_mix'", f"OUT = '{OUT}/_unused2'"), w)

# 1 reddit-post (skelet van onze winner reddit rd0)
J[f'PULL_reddit_theweek_UK_{D}'] = rd['page'](
    "My boyfriend has been pulling away for months and I couldn’t work out why, so I uploaded our whole chat to this website called whatolliethinks.com. It found the week it started.",
    ["There’s a graph of how affectionate we both were, week by week. His drops in one week in March and never comes back up.",
     "Hints he gave that something was wrong: 11. Hints I caught: 2.",
     "Who goes dry: him, 78% of the time since that week.",
     "Ollie’s #1 finding: he didn’t stop caring. He stopped telling me things after I missed the first few.",
     "Then the exact text to send him next. I sent it. We talked for three hours."])

# 2 apology-brief (skelet van de apology-winner)
J[f'PULL_apology_boyfriend_UK_{D}'] = aw['apology']("We owe your boyfriend a formal apology",
    ["You uploaded the chat to find out why he’s gone quiet. Two years of messages.",
     "Ollie read every one. Then came the chapter called “The moment things started to change between you”."],
    "It names the week. The preview is free.", "Sorry (not sorry),", 1350)

# 3 warning (skelet van de warning-winner)
J[f'PULL_warning_UK_{D}'] = aw['warning']("WARNING", "Side effects of letting Ollie read your chat with him:",
    ["Finding the week it changed", "Seeing who’s more in love, in %", "No more rereading his texts at 3am",
     "No more group chat screenshots", "Knowing exactly what to text him next"],
    "Ollie reads every message. He does not do “i’m just tired”.", 1350)

# 4 compare-kaart
c = open(f'{GEN}/top10/out/c8.html').read()
head = c.split('<div class="hd">')[0]
J[f'PULL_compare_nothingchanged_UK_{D}'] = head + '''<div class="hd">He says “nothing’s changed”. Two years of chat disagree.</div>
<div class="cols"><div class="col l"><div class="ct">WHAT HE SAYS</div>
<div class="q">“nothing’s changed”</div><div class="q">“i’m just tired”</div><div class="q">“work’s been mad”</div><div class="q">“we’re fine”</div></div>
<div class="col r"><div class="ct">WHAT THE CHAT SAYS</div>
<div class="s"><b>1 week</b><span>in March where his affection drops. it never came back up</span></div>
<div class="s"><b>78%</b><span>of the dry replies since then are his</span></div>
<div class="s"><b>11 vs 2</b><span>hints he gave, against hints you caught</span></div>
<div class="s"><b>54% · 46%</b><span>who’s more in love. you’re the 54</span></div></div></div>
<div class="ft"><div class="wm"><i></i><span>What <b>Ollie</b> Thinks</span></div><span>Free preview · ⭐ 4.7 stars</span></div>'''

# 5 kaart op kleurverloop (zelfde vorm als SITV_card_letssee)
J[f'PULL_card_justtired_UK_{D}'] = '''<!doctype html><html><head><meta charset="utf-8"><style>
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden;font-family:'Inter','Noto Color Emoji',sans-serif}
body{background:radial-gradient(90% 70% at 85% 80%,#FFC233 0%,#FF8A2A 38%,#FF4F4F 72%,#FF3D6E 100%);display:flex;align-items:center;justify-content:center}
.t{color:#fff;font-weight:800;font-size:76px;line-height:1.18;letter-spacing:-.02em;text-align:center;padding:0 110px;text-shadow:0 2px 14px rgba(160,40,0,.18)}
.t p+p{margin-top:86px}
</style></head><body><div class="t"><p>he said "i'm just tired" so i gave an AI all 14,000 of our messages for a second opinion.</p><p>the AI said: girl.</p></div></body></html>'''

# 6 lockscreen (skelet van de lockscreen-winner). 7 december 2026 is een maandag.
J[f'PULL_lock_UK_{D}'] = aw['lock']("23:47", "Monday 7 December", "Him", "3h ago", "yeah sorry, long day",
    "I’ve read all 14,000 messages. I found the week he started pulling away. Want to see it?", 1350)

# 7-9 WhatsApp-chats met kaart (skelet van de situationship-chats / Brandon "good news")
CAP = "he's been distant for months so i put our chat in an AI 💀"
V = [
 ('theweek', 'Josh', 'J', 'ok so i put our whole chat in an ai', 'The week it changed',
  'Your affection is steady for 2 years. His drops in the second week of March and stays down.',
  "That's the week he didn't get the job. He told you once.", 'is that when it started?',
  "yeah. i didn't think you'd noticed", '23:14'),
 ('dry', 'Liam', 'L', "don't be mad. i let an ai read our chat", 'Who goes dry',
  'Since March, 78% of the dry replies are his. Before March you were even.',
  "It started the week his hours got cut. Not after anything you said.", "why didn't you tell me?",
  "i didn't want to put it on you", '22:58'),
 ('hints', 'Tom', 'T', 'i let an ai read all our messages', 'What Tom tried to tell you',
  'He hinted that something was wrong 11 times. You picked up on 2.',
  "He isn't pulling away. He thinks you stopped listening.", 'is that true??',
  "kind of. yeah", '00:21'),
]
for k, name, ini, op, hd, body, hl, q, a, t in V:
    h = w['wa'](name, ini, [('me', op, t), ('card', hd, body, hl), ('me', q, t), ('them', a, t)], caption=CAP).replace('<div>Nachricht</div>', '<div>Message</div>')
    J[f'PULL_chat_{k}_UK_{D}'] = h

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

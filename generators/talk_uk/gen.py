# UK TALK statics 6-12 (praatfase, "does he actually like me?"): reddit, brief, warning, compare-kaart,
# kaart op kleurverloop, lockscreen en drie WhatsApp-chats met kaart.
# Draaien: python3 gen.py [map voor html]  (schrijft png's naar ../../2026-12-06-talk)
import html, os, sys, asyncio
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__))
GEN = os.path.dirname(HERE)
REPO = os.path.dirname(GEN)
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out')
DEST = os.path.join(REPO, '2026-12-06-talk')
os.makedirs(OUT, exist_ok=True); os.makedirs(DEST, exist_ok=True)
D = '2026-12-06'
J = {}

# generators uit de repo inladen
s = open(f'{GEN}/uitleg/genI_reddit.py').read()
rd = {}; exec(s.split('\nV = [')[0].replace("OUT = '/home/claude/pools1124/I'", f"OUT = '{OUT}'") + '\ndef page' + s.split('\ndef page')[1].split('\njobs = []')[0], rd)
src = open(f'{GEN}/uitleg/gen_apology_warning_lock.py').read().split('V = {}')[0]
aw = {}; exec(src.replace("OUT = '/home/claude/batch1109/v2'", f"OUT = '{OUT}/_unused'"), aw)
wsrc = open(f'{GEN}/de_mix/gen.py').read().split("\nADS = {")[0]
w = {}; exec(wsrc.replace("OUT = '/home/claude/de_mix'", f"OUT = '{OUT}/_unused2'"), w)

# 1 reddit-post (skelet van onze winner reddit rd0)
J[f'TALK_reddit_3weeks_UK_{D}'] = rd['page'](
    "I’ve been talking to a guy for 3 weeks and couldn’t tell if he actually likes me, so I uploaded our whole chat to this website called whatolliethinks.com. Turns out the chat already knew.",
    ["What we are, according to the chat: talking. How into each other we are: 71 me, 84 him. I did not see that coming.",
     "He asked me 34 follow-up questions in 3 weeks. Ollie’s note: bored men don’t ask follow-up questions.",
     "The hints he dropped: 9. The hints I caught: 1.",
     "Ollie’s #1 finding: he isn’t playing it cool. He’s scared of coming on too strong.",
     "Then the exact text to send him next. I sent it. We’re getting drinks on Thursday."])

# 2 apology-brief (skelet van de apology-winner)
J[f'TALK_apology_talkingstage_UK_{D}'] = aw['apology']("We owe the guy you’re talking to a formal apology",
    ["You uploaded the chat to find out if he actually likes you. Three weeks of messages.",
     "Ollie read every one. Then came the chapter called “What his texts really mean”."],
    "He was never playing it cool. The preview is free.", "Sorry (not sorry),", 1350)

# 3 warning (skelet van de warning-winner)
J[f'TALK_warning_UK_{D}'] = aw['warning']("WARNING", "Side effects of letting Ollie read your talking stage chat:",
    ["Finding out if he’s actually into you", "A score for who’s more into who", "No more rereading his texts at 3am",
     "No more group chat screenshots", "Knowing exactly what to text him next"],
    "Ollie reads every message. He does not do mixed signals.", 1350)

# 4 compare-kaart
c = open(f'{GEN}/top10/out/c8.html').read()
head = c.split('<div class="hd">')[0]
J[f'TALK_compare_talking_UK_{D}'] = head + '''<div class="hd">He says “no pressure”. Three weeks of chat disagree.</div>
<div class="cols"><div class="col l"><div class="ct">WHAT HE SAYS</div>
<div class="q">“no pressure”</div><div class="q">“haha nice”</div><div class="q">“we should do something sometime”</div><div class="q">“sleep well”</div></div>
<div class="col r"><div class="ct">WHAT THE CHAT SAYS</div>
<div class="s"><b>34×</b><span>he asked you a follow-up question. bored men don’t</span></div>
<div class="s"><b>19 of 21</b><span>days he asked about your day before you asked about his</span></div>
<div class="s"><b>9×</b><span>he brought up something you only said once</span></div>
<div class="s"><b>84 vs 71</b><span>how into you he is, against how into him you are</span></div></div></div>
<div class="ft"><div class="wm"><i></i><span>What <b>Ollie</b> Thinks</span></div><span>Free preview · ⭐ 4.7 stars</span></div>'''

# 5 kaart op kleurverloop (zelfde vorm als SITV_card_letssee)
J[f'TALK_card_nopressure_UK_{D}'] = '''<!doctype html><html><head><meta charset="utf-8"><style>
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden;font-family:'Inter','Noto Color Emoji',sans-serif}
body{background:radial-gradient(90% 70% at 85% 80%,#FFC233 0%,#FF8A2A 38%,#FF4F4F 72%,#FF3D6E 100%);display:flex;align-items:center;justify-content:center}
.t{color:#fff;font-weight:800;font-size:76px;line-height:1.18;letter-spacing:-.02em;text-align:center;padding:0 110px;text-shadow:0 2px 14px rgba(160,40,0,.18)}
.t p+p{margin-top:86px}
</style></head><body><div class="t"><p>he said "no pressure" so i gave an AI all 2,000 of our messages for a second opinion.</p><p>the AI said: girl.</p></div></body></html>'''

# 6 lockscreen (skelet van de lockscreen-winner). 6 december 2026 is een zondag.
J[f'TALK_lock_UK_{D}'] = aw['lock']("23:19", "Sunday 6 December", "Him", "2m ago", "haha no pressure though",
    "I’ve read all 2,000 messages. He isn’t playing it cool. Want to see what he’s really doing?", 1350)

# 7-9 WhatsApp-chats met kaart (skelet van de situationship-chats / Brandon "good news")
CAP = "3 weeks of talking and i still can't tell if he likes me 💀"
V = [
 ('followup', 'Callum', 'C', 'ok so i put our whole chat in an ai', 'Is he actually interested?',
  'He asked you 34 follow-up questions in 3 weeks. Bored men don’t ask follow-up questions.',
  "He isn't playing it cool. He's scared of scaring you off.", 'is that true??',
  "ok... yeah. i didn't want to come on too strong", '22:41'),
 ('remembers', 'Harry', 'H', "don't be mad. i let an ai read our chat", 'What Harry remembers',
  '9 times he brought up something you only said once. You did that twice.',
  "That isn't small talk. He's paying attention.", 'you remember all of that??',
  "obviously. i remember everything you say. is that weird", '23:12'),
 ('day', 'Ethan', 'E', 'i let an ai read all our messages', 'Who asks first',
  'He asked about your day before you asked about his. 19 days out of 21.',
  "He isn't being polite. He's checking in on you.", 'so you do like me?',
  "i thought that was obvious 😭 yes", '00:07'),
]
for k, name, ini, op, hd, body, hl, q, a, t in V:
    h = w['wa'](name, ini, [('me', op, t), ('card', hd, body, hl), ('me', q, t), ('them', a, t)], caption=CAP).replace('<div>Nachricht</div>', '<div>Message</div>')
    J[f'TALK_chat_{k}_UK_{D}'] = h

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

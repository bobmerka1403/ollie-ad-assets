# UK BF2 statics 16-12 (beste vriend / "just friends", UK, alleen voor vrouwen): de vier eigen winner-vormen
# reddit, brief, warning en lockscreen. De andere vijf ads van de set komen uit rel_ex_uk/ (2026-12-13-rel-ex-uk/UK-BF2_gewoon-vrienden).
# Draaien: python3 gen.py [map voor html]  (schrijft png's naar ../../2026-12-16-bf-uk)
import os, sys, asyncio, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); GEN = os.path.dirname(HERE); REPO = os.path.dirname(GEN)
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out')
DEST = os.path.join(REPO, '2026-12-16-bf-uk'); os.makedirs(OUT, exist_ok=True); os.makedirs(DEST, exist_ok=True)
D = '2026-12-16'; assert datetime.date(2026, 12, 16).weekday() == 2  # woensdag
J = {}
s = open(f'{GEN}/uitleg/genI_reddit.py').read()
rd = {}; exec(s.split('\nV = [')[0].replace("OUT = '/home/claude/pools1124/I'", f"OUT = '{OUT}'") + '\ndef page' + s.split('\ndef page')[1].split('\njobs = []')[0], rd)
src = open(f'{GEN}/uitleg/gen_apology_warning_lock.py').read().split('V = {}')[0]
aw = {}; exec(src.replace("OUT = '/home/claude/batch1109/v2'", f"OUT = '{OUT}/_unused'"), aw)

# 1 reddit-post (skelet van onze winner reddit rd0)
J[f'BF2_reddit_justfriends_UK_{D}'] = rd['page'](
    "I uploaded 6 years of chat with my guy best friend to this website called whatolliethinks.com because everyone says he likes me. I was sure they were wrong.",
    ["What we are, according to the chat: not just friends. I laughed. Then I kept reading.",
     "His sweetest messages all turn up in the same place: right after I’ve gone quiet for a few days. 14 times in 6 years.",
     "The message that got him: one I sent in 2023 and forgot about. He has brought it up 9 times since.",
     "Six months from now, according to Ollie: together, if one of us says it first."])  # slotalinea zet de generator zelf
# 2 apology-brief (skelet van de apology-winner)
J[f'BF2_apology_justfriends_UK_{D}'] = aw['apology']("We owe your best friend a formal apology",
    ["You uploaded the chat to prove you two are just friends. Six years of messages.",
     "Ollie read every one. Then came the chapter called “What his texts really mean”."],
    "He was never just being nice. The preview is free.", "Sorry (not sorry),", 1350)
# 3 warning (skelet van de warning-winner)
J[f'BF2_warning_UK_{D}'] = aw['warning']("WARNING", "Side effects of letting Ollie read the chat with your guy best friend:",
    ["Finding out if he’s really just a friend", "Seeing what you two are, according to the chat", "Reading what his texts really mean",
     "No more asking the group chat", "Knowing where you two will be in six months"],
    "Ollie reads every message. He does not do mixed signals.", 1350)
# 4 lockscreen (skelet van de lockscreen-winner). 16 december 2026 is een woensdag.
J[f'BF2_lock_UK_{D}'] = aw['lock']("01:07", "Wednesday 16 December", "Him", "2m ago", "you still up?",
    "I’ve read all 6 years of messages. He isn’t just checking in. Want to see what he’s really saying?", 1350)

from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        p = await b.new_page(viewport=dict(width=1080, height=1350), device_scale_factor=1)
        for k, h in J.items():
            f = f'{OUT}/{k}.html'; open(f, 'w').write(h)
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
            print(k, 'scroll', await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth]"))
            await p.screenshot(path=f'{DEST}/{k}.png')
        await b.close()
asyncio.run(main())

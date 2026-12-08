# UK SIT statics 2 (9-12): tweede situationship-set voor de UK met vormen die daar nog niet draaien.
# Vormen van What Brandon Thinks (NL/DE toplijst beeld, 8-12) met eigen Engelse tekst en eigen beelden:
#  1 carrousel "pareltjes" (NL 1529916242297846)  2 foto met chat (DE 1157186270006600, bevinding van hem)
#  3 toen / nu (DE 1138256832122188)  4 chat met helderziende (NL 1488323796761537)  5 pastel-illustratie (NL 1147810298000806)
#  6 donkere selfie met chat (NL 1147779074507508, daar ex)  7 gewone foto, verhaal in de tekst boven de ad (NL 1005127458784710)
#  10 carrousel "ze vraagt Ollie wat ze zijn" (vorm van NL 4665176373759384, rapportkaarten in plaats van een chat met de AI)
# Eigen vormen: 8 lockscreen, 9 notitielijst met nieuwe regels.
# Alles vanuit een vrouw. Draaien: python3 gen.py [map voor html]
import html, os, sys, asyncio, datetime
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__))
GEN = os.path.dirname(HERE); REPO = os.path.dirname(GEN)
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
DEST = os.path.join(REPO, '2026-12-09-sit-uk'); FOTO = os.path.join(DEST, 'foto'); NLF = os.path.join(REPO, '2026-12-09-sit', 'foto')
D = '2026-12-09'
assert datetime.date(2026, 12, 9).weekday() == 2  # woensdag
_argv = sys.argv; sys.argv = [_argv[0], OUT]
ns = {'__file__': os.path.join(GEN, 'sit_nlde', 'gen.py')}
exec(open(os.path.join(GEN, 'sit_nlde', 'gen.py')).read().split('\nL = {')[0], ns)
cv = {'__file__': os.path.join(GEN, 'sit_nlde', 'gen_car_v2.py')}
exec(open(os.path.join(GEN, 'sit_nlde', 'gen_car_v2.py')).read().split('\nL = {')[0], cv)
tn = {'__file__': os.path.join(GEN, 'sit_nlde', 'gen_toen_nu.py')}
exec(open(os.path.join(GEN, 'sit_nlde', 'gen_toen_nu.py')).read().split('\nJ = {')[0], tn)
BASE, CHAT, cover, chatcard, photochat, notes, aw, w = (ns[k] for k in ('BASE', 'CHAT', 'cover', 'chatcard', 'photochat', 'notes', 'aw', 'w'))
report2, reaction, page_tn = cv['report2'], cv['reaction'], tn['page']
FOOT = 'Free preview · ⭐ 4.7 stars'; NOTE = 'Dramatised example. Your report is based on your own chat.'
J = {}; ORDER = []
def add(k, h): J[f'{k}_UK_{D}'] = h; ORDER.append(f'{k}_UK_{D}')

# 1 carrousel pareltjes
add('SIT2_carA1_cover', cover(f'{NLF}/omslag_nl.png', E('What my situationship texted me this month ➡️')))
A = [("i asked like a normal person 🙂", 'Tuesday', [('me', 'what are we', '22:14'), ('th', 'why does everything need a label', '22:17'), ('me', "because it's been 8 months", '22:18'), ('th', "exactly, it's going fine", '22:23')]),
     ("after our weekend away i got this 💀", 'Sunday', [('th', 'had such a good weekend 😊', '20:41'), ('th', 'can you send me £40 for petrol?', '20:44'), ('me', 'are you serious?', '20:47'), ('th', "we're not a couple haha", '20:50')]),
     ("my sister's getting married in may, so i asked him", 'Wednesday', [('me', "do you want to come to my sister's wedding?", '19:06'), ('th', 'as what', '19:07'), ('me', 'as... you?', '19:08'), ('th', "i'll see how things are by then", '19:19')]),
     ("9 days of nothing and then this, at half 1", 'Friday', [('th', 'you up', '01:22'), ('th', 'was thinking about you', '01:23'), ('me', "you haven't texted me in 9 days", '01:25'), ('th', "yeah been busy. but i'm thinking about you now", '01:26')]),
     ("and then came the best one 🏆", 'yesterday', [('me', 'i really like you. do you want this too?', '21:02'), ('th', 'i like it how it is', '21:09'), ('me', 'and how is it', '21:10'), ('th', 'easy', '21:14'), ('th', 'right? 😊', '21:14')])]
for i, (cap, day, rows) in enumerate(A): add(f'SIT2_carA{i+2}_chat', chatcard(cap, day, rows))
REP = report2("so i gave Ollie the whole chat and he did not hold back 💀", "read your whole chat. Here's what he thinks.", "You're in a relationship. He's in a chat.",
    ["I'm going to be honest with you, Hannah, because he isn't. Every time you ask what you two are, you get a question back instead of an answer. He said “let's see” 23 times. He never said where.",
     "And that £40 for petrol. That wasn't about money. <mark>He settles up so nothing stays open between you.</mark>",
     "After 9 days of silence he texts at half 1. His sweetest messages always come within a day of you pulling away."], FOOT, NOTE)
add('SIT2_carA7_ollie', REP)
RK = f'SIT2_carA8_reply_UK_{D}'; ORDER.append(RK)

# 2 foto met chat
add('SIT2_fotochat', photochat(f'{NLF}/selfie.png', ["we've been “seeing each other”.", 'for 7 months.', 'i let an AI read our whole chat:', 'what are we actually?'], 'Jamie', 'J',
    [('th', 'what you up to', '23:41'), ('me', 'i had ollie read our chat', '23:52'), ('me', 'in 7 months you wrote “we” 58 times. not once “relationship”', '23:52'), ('th', "who's ollie 😅 and what are we according to him", '23:53')], 'online'))

# 3 toen / nu
add('SIT2_then_now', page_tn(['Then: “i want to see you.”', 'Now: “you coming over?”', 'Since when, actually?'], '2 May 2026', 'i want to see you ❤️', 'Today', 'yeah ok ❤️', 'you coming over? 😊',
    'Ollie, after 8 months of WhatsApp', "Hannah, until 14 September he wrote “i want to see you” 31 times. After that, not once. Since then it's “you coming over?”.", "He's stopped asking for you. He's asking if you'll turn up."))

# 4 chat met helderziende: lichte chat (8-12 avond: geen donkere WhatsApp-chat meer, die vorm draait al in de UK)
def light_chat(title, cap, msgs):
    rows = ''.join(f'<div class="m {s}"><span>{E(t)}</span><i>{tm}{" ✓✓" if s == "me" else ""}</i></div>' for s, t, tm in msgs)
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}
body{{background:#efe7dd;font-family:Inter,system-ui,sans-serif}}
.h{{height:150px;background:#f6f6f6;border-bottom:1px solid #d9d9d9;display:flex;align-items:center;padding:0 40px;gap:26px}}
.av{{width:92px;height:92px;border-radius:50%;background:#c9b6e4;display:flex;align-items:center;justify-content:center;font-size:44px}}
.h b{{font-size:44px;color:#111;display:block}}.h small{{font-size:30px;color:#667}}
.cap{{margin:44px auto 10px;width:max-content;max-width:960px;background:#111;color:#fff;font-weight:800;font-size:39px;padding:14px 26px;border-radius:14px;text-align:center;white-space:nowrap}}
.c{{padding:24px 40px;display:flex;flex-direction:column;gap:18px}}
.m{{max-width:800px;padding:24px 30px 18px;border-radius:26px;font-size:43px;line-height:1.26;color:#111;box-shadow:0 2px 3px rgba(0,0,0,.12)}}
.m i{{display:block;text-align:right;font-style:normal;font-size:26px;color:#7a8a8f;margin-top:6px}}
.th{{background:#fff;align-self:flex-start}}.me{{background:#d9fdd3;align-self:flex-end}}
.f{{position:absolute;left:0;right:0;bottom:0;height:120px;background:#f6f6f6;border-top:1px solid #d9d9d9;display:flex;align-items:center;padding:0 40px}}
.f div{{flex:1;height:76px;border-radius:38px;background:#fff;border:1px solid #d5d5d5;display:flex;align-items:center;padding:0 30px;font-size:34px;color:#99a}}
</style></head><body><div class="h"><div class="av">🔮</div><div><b>{E(title)}</b><small>online</small></div></div>
<div class="cap">{E(cap)}</div><div class="c">{rows}</div><div class="f"><div>Message</div></div></body></html>'''
add('SIT2_psychic', light_chat('Psychic Reading ✨', 'i paid a psychic £60 to tell me what he feels 💀',
    [('th', "Mark has feelings for you, he's just not ready yet 🙏✨", '21:12'), ('me', "you're fired. i found something better", '21:40'),
     ('me', "it's an AI called ollie. i gave it my whole chat with mark and it wrote a full report on the two of us", '21:40'),
     ('me', 'i finally get mark. it read all 8 months. you read my palm', '21:41')]))

# 5 pastel-illustratie
add('SIT2_busy', f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}
body{{position:relative;background:#FBC6A8}}img{{position:absolute;left:0;top:30px;width:1080px;height:1350px;object-fit:cover}}
.t{{position:absolute;left:70px;right:70px;top:74px;text-align:center;font-weight:800;font-size:76px;line-height:1.12;letter-spacing:-.02em;color:#1d1410}}
.t mark{{background:#FFD95E;color:#1d1410;padding:0 8px;border-radius:8px}}
.b{{position:absolute;left:80px;right:80px;bottom:74px;text-align:center;color:#1d1410}}.b p{{font-size:42px;line-height:1.3}}.b p.s{{font-weight:800;font-size:38px;margin-top:26px}}
</style></head><body><img src="file://{FOTO}/bank.png"><div class="t">Is he still <mark>‘busy’</mark>, or is that already an answer?</div>
<div class="b"><p>He said: I’m just busy.<br>That was 2 months ago.</p><p class="s">Upload your chat. Ollie reads all of it and tells you what he thinks.</p></div></body></html>''')

# 6 donkere selfie met chat
add('SIT2_darkselfie', f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}
body{{position:relative;background:#000}}img.bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 0%}}
.chips{{position:absolute;left:0;right:0;top:30px;text-align:center}}.chips div{{margin-bottom:-2px}}
.chips span{{display:inline-block;background:#fff;color:#111;font-weight:800;font-size:44px;line-height:1.1;padding:9px 20px 11px;border-radius:12px;letter-spacing:-.01em}}
.w{{position:absolute;left:150px;right:150px;top:760px;border-radius:26px;overflow:hidden;box-shadow:0 14px 50px rgba(0,0,0,.6)}}
.hd{{background:#1f2c34;display:flex;align-items:center;gap:18px;padding:18px 22px}}.hd .a{{width:60px;height:60px;border-radius:50%;background:#6b7c85;color:#fff;font-weight:700;font-size:30px;display:flex;align-items:center;justify-content:center}}
.hd b{{display:block;color:#e9edef;font-size:32px}}.hd span{{color:#8696a0;font-size:22px}}
.c{{background:#0b141a;padding:22px 20px 26px;display:flex;flex-direction:column;gap:11px}}
.b{{max-width:86%;padding:12px 16px 11px;border-radius:14px;color:#e9edef;font-size:31px;line-height:1.22;display:flex;gap:12px;align-items:flex-end;background:#202c33;align-self:flex-start}}
.b i{{font-style:normal;font-size:18px;color:#8fa3ad;margin-left:auto;white-space:nowrap}}
.o{{align-self:flex-end;max-width:88%;background:#fbf7ef;border-radius:14px;padding:16px 20px 18px;margin-top:6px}}
.o .n{{display:flex;align-items:center;gap:10px;font-weight:700;font-size:22px;color:#333;margin-bottom:8px}}
.o .v{{width:34px;height:34px;border-radius:50%;background:#111;display:flex;align-items:center;justify-content:center;gap:5px}}.o .v:before,.o .v:after{{content:"";width:5px;height:11px;border-radius:3px;background:#fff}}
.o p{{font-family:Georgia,serif;font-size:31px;line-height:1.25;color:#151515}}.o mark{{background:#ffd95e;padding:1px 4px}}
</style></head><body><img class="bg" src="file://{FOTO}/donker.png"><div class="chips"><div><span>he texted “you up?” after 9 days.</span></div><div><span>i let an AI read it first</span></div><div><span>before i replied 💀</span></div></div>
<div class="w"><div class="hd"><div class="a">C</div><div><b>Callum</b><span>online</span></div></div><div class="c">
<div class="b"><span>you up?</span><i>01:22</i></div><div class="b"><span>been thinking about you</span><i>01:23</i></div>
<div class="o"><div class="n"><div class="v"></div>Ollie</div><p>He isn’t asking how you are. He’s checking <mark>if the door’s still open.</mark></p></div></div></div></body></html>''')

# 7 gewone foto, geen tekst in beeld
add('SIT2_train', f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}body{{background:#000}}img{{width:1080px;height:1350px;object-fit:cover;display:block}}</style></head><body><img src="file://{FOTO}/trein.png"></body></html>''')

# 7b tweede gewone foto, geen tekst in beeld
add('SIT2_kitchen', f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}body{{background:#000}}img{{width:1080px;height:1350px;object-fit:cover;display:block}}</style></head><body><img src="file://{FOTO}/keuken.png"></body></html>''')

# 7c illustratie in twee helften (vervangt de notitielijst). Bevinding: wanneer hij "miss you" stuurt.
add('SIT2_split', f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}body{{background:#000;font-family:Inter,system-ui,sans-serif}}
img{{position:absolute;inset:0;width:1080px;height:1350px;object-fit:cover}}
.t{{position:absolute;top:44px;left:50px;right:50px;text-align:center;font-weight:800;font-size:54px;line-height:1.18;color:#3b2a22}}
.l{{position:absolute;top:238px;width:540px;text-align:center;font-weight:800;font-size:38px;color:#3b2a22}}
.b{{position:absolute;bottom:40px;left:50px;right:50px;text-align:center;color:#3b2a22}}.b p{{font-weight:800;font-size:50px;line-height:1.22;margin:0 0 14px}}.b .s{{font-weight:600;font-size:34px}}
</style></head><body><img src="file://{FOTO}/split.png"><div class="t">He texted “miss you” 27 times.<br>Ollie checked when.</div>
<div class="l" style="left:0">Sunday night: 24</div><div class="l" style="left:540px">Saturday night: 0</div>
<div class="b"><p>You only saw the 27.</p><p class="s">Upload your chat. Ollie reads all of it.<br>Free preview · ⭐ 4.7 stars</p></div></body></html>''')

# 8 lockscreen
add('SIT2_lock', aw['lock']("9:12", "Wednesday 9 December", "Him", "9h ago", "let's see",
    "I've read all 6,412 messages. I know what you two are according to the chat. It's not what you think. Want to see it?", 1350))

# 9 notitielijst met nieuwe regels
NK = f'SIT2_notes_UK_{D}'
add('SIT2_notes', notes('23 November 2026 at 00:41', 'things i found out when i let an ai read 8 months of chat with my situationship',
    ["he dropped 9 hints that he doesn't want a relationship. i caught 1", '7 out of 10 of his questions were about when i could come over. almost none about how i was',
     'the turning point was the week of 14 september. since then he asks about my day half as often', "there's one name he never mentioned before september. 14 times since",
     'the ai asked: "does he know you call this a relationship?"'], "he didn't. i asked him on saturday"))

# 10 carrousel: ze vraagt Ollie wat ze zijn
def qa(q, head, body):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}
body{{background:#fff;display:flex;flex-direction:column;justify-content:center;padding:0 64px;gap:30px}}
.q{{align-self:flex-end;max-width:84%;background:#005c4b;color:#e9edef;font-size:50px;line-height:1.2;padding:22px 30px;border-radius:26px 26px 6px 26px}}
.r{{background:#fbf7ef;border:3px solid #efe6d6;border-radius:30px;padding:40px 44px;box-shadow:0 10px 40px rgba(60,40,0,.10)}}
.who{{display:flex;align-items:center;gap:20px;margin-bottom:24px;font-size:38px;font-weight:700;color:#151515}}
.av{{width:76px;height:76px;border-radius:50%;background:#111;display:flex;align-items:center;justify-content:center;gap:12px}}.av:before,.av:after{{content:"";width:11px;height:25px;border-radius:6px;background:#fff}}
h1{{font-family:Georgia,'Times New Roman',serif;font-weight:700;font-size:66px;line-height:1.1;color:#151515;margin-bottom:22px}}
p{{font-size:40px;line-height:1.34;color:#2a2a2a}}mark{{background:#ffd95e;color:#151515;padding:2px 6px;border-radius:6px}}
.n{{font-size:22px;color:#9a9388}}</style></head><body><div class="q">{E(q)}</div><div class="r"><div class="who"><div class="av"></div>Ollie</div><h1>{E(head)}</h1><p>{body}</p></div><div class="n">{E(NOTE)}</div></body></html>'''
add('SIT2_carB1_cover', cover(f'{NLF}/omslag_de.png', E('She asked an AI what she and her situationship actually are ➡️')))
B = [("8 months. what are we?", "According to your chat: the talking stage.", "Not a relationship, not nothing. Neither of you has ever said a label. Not once in 6,412 messages."),
     ("but he says he likes me", "He does.", "<mark>He likes it exactly the way it is.</mark> He said “let's see where it goes” 23 times and never said where."),
     ("so who's more into who", "You: 74%. Him: 26%.", "You thought it was about even. It hasn't been since month two."),
     ("did i miss something?", "9 hints. You caught 1.", "He told you 9 times, in his own way, that he doesn't want a relationship. <mark>You answered 8 of them with a heart.</mark>"),
     ("ok. what do i text him now", "One sentence.", "Your report ends with the exact text to send him next. It's the first message in 8 months he can't answer with “let's see”.")]
for i, (q, hd, bd) in enumerate(B): add(f'SIT2_carB{i+2}_answer', qa(q, hd, bd))
chips = ['Your situationship', 'Your ex', 'Your crush', 'Your best friend', 'Your boyfriend', 'The talking stage']
add('SIT2_carB7_end', f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}
body{{background:#0d0d0d;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:0 70px;text-align:center}}
h1{{font-family:'Anton',sans-serif;font-size:104px;line-height:1.08;text-transform:uppercase;letter-spacing:.5px;margin-bottom:50px}}h1 b{{color:#18b34a;font-weight:400}}
.cs{{display:flex;flex-wrap:wrap;gap:18px;justify-content:center;margin-bottom:64px}}.cs span{{background:#fff;color:#111;font-weight:700;font-size:38px;padding:14px 28px;border-radius:40px}}.cs span:nth-child(even){{background:#2a2a2a;color:#fff}}
.btn{{background:#18b34a;color:#fff;font-weight:800;font-size:60px;padding:30px 64px;border-radius:26px;letter-spacing:-.01em;box-shadow:0 10px 40px rgba(24,179,74,.35)}}
.s{{font-size:38px;color:#fff;font-weight:600;margin-top:28px}}.u{{font-size:30px;color:#9a9a9a;margin-top:14px}}</style></head><body><h1>What would Ollie think of <b>your chat?</b></h1><div class="cs">{''.join(f'<span>{E(c)}</span>' for c in chips)}</div><div class="btn">Get your free preview</div><div class="s">Only pay if you love it ❤️</div><div class="u">whatolliethinks.com</div></body></html>''')

from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        p = await b.new_page(viewport=dict(width=1080, height=1350), device_scale_factor=1)
        async def shoot(k, hh, clip=None):
            f = f'{OUT}/{k}.html'; open(f, 'w').write(hh)
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
            if k == NK:
                kk, pp = 1, 1
                for i in range(40):
                    bot = await p.evaluate("document.getElementById('end').getBoundingClientRect().bottom")
                    if bot <= 1262: break
                    if pp > 0.62: pp -= 0.08
                    else: kk -= 0.02
                    await p.evaluate("([k,pp])=>{document.documentElement.style.setProperty('--k',k);document.documentElement.style.setProperty('--p',pp)}", [kk, pp])
            ov = await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth]")
            if ov != [1350, 1080]: print('LET OP', k, ov)
            await p.screenshot(path=f'{DEST}/{k}.png')
            if clip:
                r = await p.evaluate("(()=>{const r=document.getElementById('r').getBoundingClientRect();return {x:r.x,y:r.y,width:r.width,height:r.height}})()")
                await p.screenshot(path=clip, clip=r)
        crop = f'{OUT}/_report_uk.png'
        for k in ORDER:
            if k == RK:
                await shoot(k, reaction('then i sent it to him 😅', 'today', crop, '23:46', [("who's ollie", '23:48'), ('ok the petrol one is fair', '23:49'), ('can we talk tomorrow', '23:51')]))
            else:
                await shoot(k, J[k], clip=crop if 'carA7' in k else None)
        print('klaar', len(ORDER)); await b.close()
asyncio.run(main())

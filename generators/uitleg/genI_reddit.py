import json, os, html
E = html.escape
OUT = '/home/claude/pools1124/I'
END = "I did not know any of this was in our chat. The preview is free, please check it out if you really want to know the truth."
NOTE = "Dramatised example. Your report is based on your own chat."

V = [
 ("husband", "I uploaded 12 years of texts with my husband to this website called whatolliethinks.com because we only talk about bills now. I wasn’t ready for what it found.",
  ["Our match score: 68/100. Most couples get 58. Humour 81, communication 49.",
   "The affection curve: high every week until 2019. Then flat. Not lower, just flat.",
   "The role I thought I played: the one holding it together. The role I actually play: the one who stopped asking how his day was. He still asks me. Every day.",
   "Then “How to make this work”: 3 steps, and where it’s going wrong. Six months from now: 74% together."]),
 ("hinge", "I uploaded my chat with a guy from Hinge to this website called whatolliethinks.com after three weeks of “crazy week, sorry”. It took 2 minutes.",
  ["How into each other are we: he replies in a median of 41 minutes. I take 3.",
   "Who chases whom: me, 71% of the time. Other names in his chat with me: zero. So it isn’t someone else.",
   "Red flag: he cancels by text, never rebooks. Green flag: he always apologises. It counted 6 cancellations.",
   "Six months from now: unclear. It told me exactly what to ask him instead of guessing."]),
 ("situ", "I uploaded 8 months of “let’s see where it goes” to this website called whatolliethinks.com. Turns out the chat already knew what we were.",
  ["What we are, according to the chat: situationship. Nobody said a label. He used “we” 4 times. All about holidays he never booked.",
   "Who’s more in love: 61% me, 39% him.",
   "Ollie’s #1 finding: I stopped asking what we are in June, and he took that as “she’s fine with this”.",
   "Then the exact text to send him next. I sent it. We’re having dinner on Friday."]),
 ("ex", "I uploaded the chat with my ex to this website called whatolliethinks.com because he keeps coming back with “hey stranger”. It found the pattern in 2 minutes.",
  ["He came back 4 times. Each time 6 to 9 weeks after I stopped replying. Every first message: “hope you’re well”.",
   "Red flags: “I’ve changed” 11 times. Green flags: he’s kind, just not consistent.",
   "Who says sorry: me 31 times, him 8. I apologised for things he did.",
   "Six months from now: drifting. I muted him. First time I didn’t read it at 2am."]),
 ("boyfriend4", "I uploaded my chat with my boyfriend of 4 years to this website called whatolliethinks.com because it felt like we were roommates. It wasn’t what I expected.",
  ["Our match score: 74/100. Most couples get 58. Values 90, communication 55.",
   "Who goes dry: me, 18%. Him, 6%. I thought it was the other way round.",
   "The misunderstanding that quietly drove us apart: he thinks I stopped needing him. I think he stopped noticing.",
   "Then “How to make this work”: 3 steps. Step one was one sentence. I said it that night."]),
 ("divorced", "I’m 47, divorced, and I uploaded my first new chat in 20 years to this website called whatolliethinks.com. I had no idea how texting works now.",
  ["How into each other are we: he replies faster than I do. I didn’t notice.",
   "The hints he dropped: 5. The hints I caught: 1. He asked me to dinner three different ways.",
   "Red flag: I answer questions with questions. Green flag: I’m funny in text, apparently.",
   "Six months from now: 69% together. I said yes to dinner."]),
 ("bestfriend", "I uploaded my chat with my best friend of 15 years to this website called whatolliethinks.com because it felt like I was always the one reaching out.",
  ["Who chases whom: me, 66% of the time. But she starts the long conversations.",
   "Who says sorry: her 19 times, me 4.",
   "The role I thought I played: the one who makes the effort. The role I actually play: the one who keeps it light when she needs to talk.",
   "Then 3 steps. I called her instead of texting. We talked for two hours."]),
 ("pulling", "I uploaded my chat with the man I’ve been seeing to this website called whatolliethinks.com because his texts got shorter. I wanted to know when.",
  ["The affection curve: peak in week 6, dip from week 11. Right after I met his friends.",
   "Who goes dry: him, 14%. Me, 3%.",
   "Ollie’s #1 finding: he went quiet after I joked about moving in. He took it seriously.",
   "Then the exact text to send him next. It wasn’t what I would have written."]),
 ("notready", "He said he’s “not ready for a relationship”, so I uploaded our chat to this website called whatolliethinks.com. Six months of texting every single night.",
  ["What we are, according to the chat: exclusive in everything but the word.",
   "Who’s more in love: 52% him, 48% me. I did not expect that.",
   "Typed, then deleted: him 23 times, me 9.",
   "Six months from now: 58% together. It told me what he’s actually scared of."]),
 ("night", "I uploaded my chat with the guy who only texts after 11pm to this website called whatolliethinks.com. I needed to know if it was just me.",
  ["How into each other are we: 84% of his messages arrive after 10pm. Mine are spread through the day.",
   "Red flag: “u up?” 37 times. Green flag: he does ask about my day, just at midnight.",
   "Who chases whom: me in the day, him at night.",
   "Six months from now: drifting. That answer saved me another six months."]),
 ("crush", "I uploaded my chat with my crush to this website called whatolliethinks.com because I’ve been reading his “haha” for weeks. I wanted a second opinion that wasn’t my group chat.",
  ["Who’s more in love: 57% me, 43% him. Closer than I thought.",
   "The hints he dropped: 3. The hints I caught: 0.",
   "The message that got him: a voice note I almost didn’t send.",
   "Then “How to make this work”: 3 steps. Step one: stop answering in 2 minutes."]),
 ("lefton", "I uploaded my chat with the guy who leaves me on read to this website called whatolliethinks.com. I wanted the numbers, not my friends’ opinions.",
  ["Left on read: him 64 times, me 7.",
   "How into each other are we: he replies in a median of 6 hours. I take 4 minutes.",
   "Red flag: he only replies when I go quiet. Green flag: none from him, honestly.",
   "Six months from now: drifting. I needed someone to say it out loud."]),
 ("fights", "I uploaded my chat with my partner to this website called whatolliethinks.com because every fight starts over text. I thought it was him.",
  ["What we’re really fighting about: not the dishes. Who plans the weekends.",
   "Who goes quiet first in a fight: me, 70% of the time.",
   "Red flag: I say “fine” when I’m not. Green flag: he always comes back first.",
   "Then 3 steps, and where it’s going wrong. We tried step one that weekend."]),
 ("datingagain", "I’m 52 and dating again, so I uploaded my chat with a man I met at a friend’s birthday to this website called whatolliethinks.com. I didn’t trust my own reading.",
  ["Our match score: 77/100. Most couples get 58. Humour 89.",
   "How into each other are we: he asks 3 times more questions than I do.",
   "The role I thought I played: cautious. The role I actually play: cold. He’s been waiting for me.",
   "Six months from now: 71% together. I asked him to lunch."]),
 ("long", "I uploaded my long-distance chat with my boyfriend to this website called whatolliethinks.com because I couldn’t tell if the distance was winning.",
  ["The affection curve: dips every time we’re apart longer than 3 weeks. Then back up.",
   "Who chases whom: 50/50. Which honestly made me cry.",
   "Who goes dry: both of us on Sundays.",
   "Six months from now: 76% together. It told us exactly what to fix."]),
 ("reconnect", "I uploaded my chat with the man I dated 10 years ago to this website called whatolliethinks.com. He found me again in September.",
  ["What we are, according to the chat: talking. Again.",
   "Who’s more in love: 55% him, 45% me.",
   "Red flag: we both avoid talking about why it ended. Green flag: we laugh at the same things we did then.",
   "Then the exact text to send him next. It mentions the thing we never talk about."]),
 ("busy", "I uploaded my chat with the man who’s “just really busy right now” to this website called whatolliethinks.com. It has been “right now” since August.",
  ["The affection curve: peak in August. Every week lower since.",
   "Who chases whom: me, 78%.",
   "Ollie’s #1 finding: he answers every question, but never asks one back.",
   "Six months from now: drifting. I stopped waiting."]),
 ("amiproblem", "I uploaded my chat with my boyfriend to this website called whatolliethinks.com and asked the question I was scared of: am I the problem?",
  ["Are you the problem? Ollie’s honest answer: partly. I double text when I’m anxious, 41 times.",
   "But: he leaves my serious messages on read, 22 times.",
   "Red and green flags: 3 each. One of my red flags starts with “sorry, ignore that”.",
   "Then 3 steps for both of us. Fairer than I expected."]),
 ("ghost", "I uploaded my chat with the guy who slowly ghosted me to this website called whatolliethinks.com. I wanted to know if I missed the signs.",
  ["The moment things started to change: 19 days before his last message.",
   "Who goes dry: him, from 2% to 21% in three weeks.",
   "Typed, then deleted: me 14 times. I almost sent the same message every night.",
   "Six months from now: unclear. But I stopped blaming myself for the silence."]),
 ("worknight", "I uploaded my chat with my husband to this website called whatolliethinks.com because he works nights and we mostly text. I wanted to know if we’re still okay.",
  ["Our match score: 81/100. Most couples get 58.",
   "How you each show it: he sends photos of things that remind him of me. 140 of them. I never counted.",
   "Red flag: I only text logistics. Green flag: he never misses a goodnight.",
   "Six months from now: 88% together. I printed that one."]),
 ("sameplace", "I uploaded my chat with the man I’ve been seeing since spring to this website called whatolliethinks.com because we’re stuck in the same place.",
  ["What we are, according to the chat: talking stage. For 7 months.",
   "Who’s more in love: 50/50. Neither of us says it first.",
   "The conversation we’re having without saying it: who goes first.",
   "Then the exact text to send him next. I sent it. He replied in 4 minutes."]),
 ("rebound", "I uploaded my chat with the man I met after my divorce to this website called whatolliethinks.com. My friends think he’s a rebound. I wanted to know.",
  ["Our match score: 72/100. Most couples get 58. Values 88.",
   "Who chases whom: him, 63%.",
   "Red flag: I compare him to my ex in text, 9 times. Green flag: he never does.",
   "Six months from now: 70% together. Not a rebound, apparently."]),
 ("friendzone", "I uploaded my chat with my closest male friend to this website called whatolliethinks.com because I couldn’t tell if it was more. I needed to know before I said anything.",
  ["Who’s more in love: 58% him, 42% me.",
   "The hints he dropped: 7. The hints I caught: 2.",
   "Other names in his chat with me: none in months.",
   "Then “How to make this work”: 3 steps. Step one: stop calling him “mate”."]),
 ("weekends", "I uploaded my chat with my boyfriend to this website called whatolliethinks.com because I felt like I planned every weekend alone. I was right, just not how I thought.",
  ["Who chases whom: me for plans, him for everything else.",
   "Questions asked: me 412, him 97. But he starts most of the funny conversations.",
   "The role I thought I played: the planner. The role I actually play: the one who doesn’t let him plan.",
   "Then 3 steps, and where it’s going wrong. He planned Saturday."]),
 ("afterfight", "I uploaded our chat after our worst fight to this website called whatolliethinks.com. I wanted to know who was right. It told me something better.",
  ["What we’re really fighting about: feeling ignored, both of us.",
   "Who says sorry first: him 18 times, me 5.",
   "The sentence he uses when he’s given up asking: “it’s fine, don’t worry”.",
   "Then the exact text to send him next. We stopped fighting about who’s right."]),
]

def page(title, paras):
    body = ''.join(f'<p>{E(p)}</p>' for p in paras + [END])
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1350px}}
body{{background:#F2440E;font-family:'Inter',sans-serif;color:#1A1A1B;padding:26px}}
.c{{background:#fff;border-radius:34px;height:100%;padding:50px 56px 40px;display:flex;flex-direction:column}}
h1{{font-size:46px;font-weight:700;line-height:1.24;letter-spacing:-.01em}}
.b{{margin-top:26px;display:flex;flex-direction:column;gap:28px;font-size:33px;line-height:1.36;color:#1F1F20}}
.n{{margin-top:14px;font-size:19px;color:#8A8C90}}
.sp{{flex:1}}
.f{{display:flex;align-items:center;gap:40px;font-size:36px;font-weight:600;color:#55575C}}
.f .v{{color:#F2440E;display:flex;align-items:center;gap:10px}}
.f span{{display:flex;align-items:center;gap:10px}}
.ch{{margin-left:auto;width:104px;height:104px;border-radius:50%;background:#F2440E;display:grid;place-items:center}}
svg{{display:block}}
</style></head><body><div class="c">
<h1>{E(title)}</h1><div class="b">{body}</div><div class="n">{E(NOTE)}</div><div class="sp"></div>
<div class="f">
<span class="v"><svg width="44" height="46" viewBox="0 0 24 26"><path d="M12 1 L23 13 H16 V25 H8 V13 H1 Z" fill="#F2440E"/></svg>Vote</span>
<span><svg width="40" height="44" viewBox="0 0 24 26"><path d="M12 25 L23 13 H16 V1 H8 V13 H1 Z" fill="none" stroke="#55575C" stroke-width="2"/></svg></span>
<span><svg width="46" height="44" viewBox="0 0 26 24"><path d="M13 2C6.9 2 2 6.1 2 11.2c0 2.6 1.3 5 3.4 6.6L4.5 22l4.6-2.4c1.2.4 2.5.6 3.9.6 6.1 0 11-4.1 11-9.1S19.1 2 13 2z" fill="none" stroke="#55575C" stroke-width="2"/></svg>Comment</span>
<span><svg width="46" height="40" viewBox="0 0 26 22"><path d="M15 2 L25 10.5 L15 19 V14 C8 14 4 16 1 21 C2 13 6 8 15 7 Z" fill="none" stroke="#55575C" stroke-width="2" stroke-linejoin="round"/></svg>Share</span>
<div class="ch"><svg width="50" height="48" viewBox="0 0 26 24"><path d="M13 2C6.9 2 2 6.1 2 11.2c0 2.6 1.3 5 3.4 6.6L4.5 22l4.6-2.4c1.2.4 2.5.6 3.9.6 6.1 0 11-4.1 11-9.1S19.1 2 13 2z" fill="#fff"/></svg></div>
</div></div></body></html>'''

jobs = []; man = []
for s, t, ps in V:
    slug = f'2026-11-25_I_{s}'
    p = f'{OUT}/_{slug}.html'
    open(p, 'w').write(page(t, ps))
    jobs.append(dict(html=p, png=f'{OUT}/out/{slug}.png', w=1080, h=1350))
    man.append(dict(slug=slug, head=t))
os.makedirs(f'{OUT}/out', exist_ok=True)
json.dump(jobs, open(f'{OUT}/jobs.json', 'w')); json.dump(man, open(f'{OUT}/man.json', 'w'), ensure_ascii=False)
print(len(V))

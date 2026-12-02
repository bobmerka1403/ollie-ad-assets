import json
src = open('/home/claude/imsg_mix/gen.py').read().split("\nADS = {")[0]
g = {}; exec(src, g)
E = g['E']

HOOKS = [
 ('justfriends', "he said \"we're just friends\" so i put our whole chat in an ai 💀"),
 ('6years',      "6 years of chat with my guy best friend. i let an ai read all of it"),
 ('goodmorning', "he texts \"good morning\" every single day. he also says we're \"just friends\""),
 ('3minutes',    "my guy best friend replies to me in 3 minutes. so i asked an ai what that means"),
 ('crack',       "my guy best friend wants to crack me 💀 the ai said it, not me"),
]
# slug, heading, body, highlight   ({N} = his name, {O} = other guy)
CARDS = [
 ('names',     'Other names in your chat', "You mentioned {O} 34 times. {N}'s replies got three times shorter every time.", "That isn't boredom. It's jealousy. He wants you."),
 ('dating',    'When you started seeing someone', "His messages dropped by half the week you started dating {O}. The week it ended, they doubled.", "He didn't get busy. He stepped back. He wants you."),
 ('nights',    'The nights he wrote the most', "His 10 longest messages all came within a day of you mentioning another guy.", "That's not a coincidence. He wants you."),
 ('remembers', 'What {N} remembers', "34 times he brought up something you only said once, weeks earlier. You did that 3 times.", "Friends forget. He doesn't. He wants you."),
 ('hints',     'What {N} tried to tell you', "23 hints given. You caught 2. He joked about your dates 9 times.", "They were never jokes. He wants you."),
 ('myperson',  'What {N} calls you', "\"My person.\" 41 times. Never once about anyone else in 6 years of chat.", "That's not a nickname. He wants you."),
]
NAMES = ['Mason', 'Liam', 'Noah', 'Ethan', 'Josh', 'Dylan', 'Ryan', 'Tyler']
OTHERS = ['Jake', 'Chris', 'Matt', 'Alex', 'Connor']
OPEN = ["i put our whole chat in an ai", "ok so i uploaded our chat to an ai", "i let an ai read all our messages",
        "don't be mad. an ai read our chat", "an ai just read every text we ever sent", "i ran our whole chat through an ai",
        "so i uploaded all our texts to this ai thing"]
QA = [("so the ai thinks you want me. is it true?", "to be honest... it's true"),
      ("it says you want me. true or false", "ngl... true"),
      ("be honest. is the ai right about you?", "ok yeah. it's right"),
      ("so it thinks you want me. tell me it's wrong", "i can't. it's true"),
      ("it literally says you want me. is that true", "i mean... it's not wrong"),
      ("is this real or is the ai tripping", "...it's real. i just didn't know how to say it"),
      ("explain this. now", "ok. yeah. it's been true for a while"),
      ("the ai says you want me. yes or no", "honestly? yes")]
SNAP = '<div class="snap" style="position:absolute;left:0;right:0;top:268px;background:rgba(70,70,74,.82);color:#fff;font-size:{fs}px;font-weight:500;text-align:center;padding:20px 34px;z-index:9;line-height:1.18">{t}</div>'
man = []
import os
TY=set(open('ty.txt').read().split()) if os.path.exists('ty.txt') else set()
n = 0
for hi, (hs, hook) in enumerate(HOOKS):
    for ci, (cs, head, body, hl) in enumerate(CARDS):
        idx = (hi * 6 + ci)
        name = NAMES[(hi * 3 + ci) % 8]; av = (hi * 3 + ci) % 8
        other = OTHERS[(hi + ci) % 5]
        op = OPEN[(hi * 2 + ci + 1) % len(OPEN)]
        q, a = QA[(hi * 3 + ci * 5) % len(QA)]
        head_, body_ = head.format(N=name, O=other), body.format(N=name, O=other)
        two = len(hook) > 46
        rows = [('pad',)] * 3 + [('gap',), ('me', op), ('card', head_, body_, hl), ('sg',), ('me', q), ('sg',), ('them', a)]
        if f'BF2_{hi+1}{chr(97+ci)}_{hs}_{cs}' in TY: rows = rows + [('ty',)]
        h = g['imsg'](name, name[0], rows)
        h = h.replace('<div class="fade">', SNAP.format(t=E(hook), fs=44 if two else 50) + '<div class="fade">')
        h = h.replace(f'<div class="av">{E(name[0])}</div>', f'<div class="av" style="background:url(/home/claude/bf2/av/g{av}.jpg) center 25%/cover"></div>')
        h = h.replace('</style>', '.card p{font-size:32px!important}.snap{top:262px!important}</style>', 1)
        slug = f'BF2_{hi+1}{chr(97+ci)}_{hs}_{cs}'
        open(f'out/{slug}.html', 'w').write(h)
        man.append(dict(slug=slug, hook=hook, name=name, opener=op, head=head_, body=body_, hl=hl, q=q, a=a))
json.dump(man, open('manifest.json', 'w'), indent=1, ensure_ascii=False)
print(len(man))

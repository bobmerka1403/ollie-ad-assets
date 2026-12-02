import html, json, os
E = html.escape
OUT = '/home/claude/imsg_mix'
os.makedirs(OUT + '/out', exist_ok=True)

BASE = """*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:'Inter','Noto Color Emoji',sans-serif}"""

IM = BASE + """
body{background:#000;position:relative}
.top{height:250px;position:relative;display:flex;flex-direction:column;align-items:center;padding-top:34px;z-index:5;background:#000}
.ic{position:absolute;top:44px;width:100px;height:100px;border-radius:50%;background:#1C1C1E}
.back{left:38px}.back:after{content:"";position:absolute;left:41px;top:33px;width:26px;height:26px;border-left:6px solid #fff;border-bottom:6px solid #fff;transform:rotate(45deg)}
.cam{right:38px}.cam i{position:absolute;left:24px;top:33px;width:38px;height:32px;border:5px solid #fff;border-radius:9px}
.cam b{position:absolute;left:63px;top:38px;border:11px solid transparent;border-right:15px solid #fff;border-left:0;transform:scaleX(-1)}
.av{width:164px;height:164px;border-radius:50%;background:linear-gradient(#B4B8C2,#80848E);color:#fff;font-size:74px;font-weight:600;display:grid;place-items:center}
.nm{margin-top:-22px;background:#1C1C1E;color:#fff;font-size:38px;font-weight:600;padding:14px 30px;border-radius:40px;position:relative}
.nm span{color:#8E8E93;font-weight:400;margin-left:8px}
.fade{position:absolute;left:0;right:0;top:250px;height:54px;background:linear-gradient(#000,rgba(0,0,0,0));z-index:4}
.th{position:absolute;left:0;right:0;top:232px;bottom:0;padding:0 44px;display:flex;flex-direction:column;gap:12px}
.b{font-size:44px;line-height:1.26;padding:24px 36px;border-radius:50px;max-width:800px;position:relative}
.me{align-self:flex-end;background:#0A7CFF;color:#fff}
.th_{align-self:flex-start;background:#26262A;color:#fff}
.gap{height:26px;flex:none}.sg{height:6px;flex:none}.pad{height:44px;flex:none}
.ts{align-self:center;color:#8E8E93;font-size:30px;font-weight:600;margin:10px 0 6px}
.dl{align-self:flex-end;color:#8E8E93;font-size:28px;font-weight:600;margin:0 18px 0 0}
.ty{align-self:flex-start;margin-top:8px;background:#26262A;border-radius:50px;padding:36px 40px;display:flex;gap:13px}
.ty i{width:24px;height:24px;border-radius:50%;background:#9A9AA0;display:block}.ty i:nth-child(2){opacity:.7}.ty i:nth-child(3){opacity:.45}
.cut{opacity:.85}
.react{position:absolute;top:-30px;font-size:34px;background:#26262A;border-radius:50%;width:66px;height:66px;display:grid;place-items:center;border:4px solid #000}
.me .react{left:-26px}.th_ .react{right:-26px}
.card{align-self:flex-end;width:680px;background:#F7F2E8;color:#1b1b1b;border-radius:0 0 40px 40px;padding:0 38px 28px;margin-top:-6px}
.card h4{font-family:'Lora',serif;font-weight:500;font-size:48px;line-height:1.1;padding-top:6px;margin-bottom:14px}
.card p{font-size:34px;line-height:1.38}
.card mark{background:#FFD479;color:#1b1b1b;padding:3px 6px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.card .hl{margin-top:18px}
"""


def page(css, body):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{body}</body></html>'


def imsg(name, initial, rows):
    """rows: ('me'|'them', text[, reaction]) | ('ts', text) | ('gap',) | ('cutme', text) | ('card', heading, body, highlight) | ('dl', text) | ('ty',)"""
    h = ''
    for r in rows:
        k = r[0]
        if k in ('me', 'them'):
            re = f'<span class="react">{r[2]}</span>' if len(r) > 2 else ''
            h += f'<div class="b {"me" if k == "me" else "th_"}">{re}{E(r[1])}</div>'
        elif k == 'cutme':
            h += f'<div class="b me cut">{E(r[1])}</div>'
        elif k == 'ts':
            h += f'<div class="ts">{E(r[1])}</div>'
        elif k == 'gap':
            h += '<div class="gap"></div>'
        elif k in ('sg', 'pad'):
            h += f'<div class="{k}"></div>'
        elif k == 'card':
            h += f'<div class="card"><h4>{E(r[1])}</h4><p>{E(r[2])}</p><p class="hl"><mark>{E(r[3])}</mark></p></div>'
        elif k == 'dl':
            h += f'<div class="dl">{E(r[1])}</div>'
        elif k == 'ty':
            h += '<div class="ty"><i></i><i></i><i></i></div>'
    body = f'''<div class="top"><div class="ic back"></div><div class="ic cam"><i></i><b></b></div>
<div class="av">{E(initial)}</div><div class="nm">{E(name)}<span>›</span></div></div><div class="fade"></div><div class="th">{h}</div>'''
    return page(IM, body)


NOTES = BASE + """
body{background:#fff;color:#1c1c1e;padding:150px 96px 0}
.d{text-align:center;color:#9A9AA0;font-size:32px;margin-bottom:26px}
h1{font-size:74px;line-height:1.14;font-weight:800;letter-spacing:-.02em;margin-bottom:54px}
li{list-style:none;font-size:45px;line-height:1.34;margin-bottom:20px;padding-left:44px;position:relative}
li:before{content:"-";position:absolute;left:0}
.end{font-size:45px;line-height:1.34;margin-top:50px}
.cur{display:inline-block;width:5px;height:50px;background:#E5A800;vertical-align:-8px;margin-left:3px}
"""


def notes(date, title, items, end):
    li = ''.join(f'<li>{E(i)}</li>' for i in items)
    return page(NOTES, f'<div class="d">{E(date)}</div><h1>{E(title)}</h1><ul>{li}</ul><div class="end">{E(end)}<span class="cur"></span></div>')


CARD = BASE + """
body{background:radial-gradient(circle at 78% 62%,#FFC23A 0,#FF8A1F 28%,#FF4D3A 62%,#FF2E57 100%);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;color:#fff;padding:0 130px}
p{font-size:74px;line-height:1.2;font-weight:800;letter-spacing:-.01em}
p+p{margin-top:86px}
"""


def card(a, b):
    return page(CARD, f'<p>{E(a)}</p><p>{E(b)}</p>')


ADS = {
    # 1. kale chat, ex (verhaal: Josh)
    'M1_ex': imsg('Jake', 'J', [
        ('cutme', 'take care jake'),
        ('ts', 'Today 23:52'),
        ('me', 'hey'),
        ('me', "i know we don't talk anymore"),
        ('me', 'but i put our whole chat in an ai'),
        ('sg',),
        ('them', 'what'),
        ('sg',),
        ('me', 'you said "i love you" 47 times'),
        ('me', 'and "we\'ll see" 68 times'),
        ('dl', 'Delivered'),
        ('ty',),
    ]),
    # 2. kale chat, langeafstand (verhaal: Leo)
    'M2_distance': imsg('Noah ✈️', 'N', [
        ('pad',),
        ('them', 'good morning from 8 hours ahead'),
        ('gap',),
        ('me', 'i put our 16 months in ollie last night'),
        ('gap',),
        ('them', 'and?'),
        ('gap',),
        ('me', 'we said goodnight 437 times'),
        ('me', 'you never fell asleep first. not once'),
        ('gap',),
        ('them', 'because i wanted to hear you say it 🤍', '❤️'),
    ]),
    # 3. chat met rapport, praatfase, goed nieuws (verhaal: Bea)
    'M3_talking': imsg('Mia', 'M', [
        ('card', 'Is he actually interested?',
         "Short answer: yes, and he's bad at hiding it. He asked you a follow-up question 34 times in three weeks. Bored men do not ask follow-up questions.",
         "He isn't playing it cool. He's terrified of scaring you off."),
        ('gap',),
        ('them', 'WAIT. THIS IS GOOD NEWS'),
        ('them', 'why do you sound sad??'),
        ('gap',),
        ('me', 'because now i have to text him back like a normal person', '😂'),
        ('dl', 'Delivered'),
    ]),
    # 4. chat met rapport, situationship (verhaal: Lauren)
    'M4_situationship': imsg('Chloe 🫶', 'C', [
        ('card', 'Where is this going?',
         'Ryan replies in 40 seconds at 11pm and in 6 hours at 2pm. He has said "let\'s see where it goes" 21 times and has never once said where.',
         "He doesn't want a girlfriend. He wants a girlfriend's attention with a stranger's commitment."),
        ('sg',),
        ('them', 'STOP'),
        ('them', '"a stranger\'s commitment" 💀'),
        ('them', 'are you sending this to him'),
        ('sg',),
        ('me', 'should i'),
        ('dl', 'Delivered'),
        ('ty',),
    ]),
    # 5. notitie-lijst, beste vriend (verhaal: best mate)
    'M5_notes': notes('22 November 2026 at 00:41',
                      'things i found out when i let an ai read 6 years of chat with my best friend',
                      ['he texts first 7 times out of 10',
                       "he's heard about every guy i dated. none of them met him",
                       'he calls me "my person". 41 times',
                       'when i started seeing someone, his messages dropped by half',
                       'the ai asked me: "has nobody told you?"'],
                      "nobody had. i'm telling him on saturday"),
    # 6. tekstkaart, "we're just friends" (verhaal: detective said bro)
    'M6_friends': card('he said "we\'re just friends" so i gave an AI all 9,000 of our messages for a second opinion.',
                       'the AI said: girl.'),
}

jobs = []
for slug, h in ADS.items():
    p = f'{OUT}/out/{slug}.html'
    open(p, 'w').write(h)
    jobs.append({'html': p, 'png': f'{OUT}/out/{slug}.png', 'w': 1080, 'h': 1350})
json.dump(jobs, open(f'{OUT}/jobs.json', 'w'))
print(len(jobs))

import html, json, os
E = html.escape
OUT = '/home/claude/de_mix'
os.makedirs(OUT + '/out', exist_ok=True)

BASE = """*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:'Inter','Noto Color Emoji',sans-serif}"""

WA = BASE + """
body{background:#0B141A;position:relative}
.top{height:170px;background:#1F2C34;display:flex;align-items:center;padding:0 34px;gap:26px;position:relative;z-index:5}
.back{width:30px;height:30px;border-left:6px solid #E9EDEF;border-bottom:6px solid #E9EDEF;transform:rotate(45deg);margin:0 6px 0 14px}
.av{width:104px;height:104px;border-radius:50%;background:linear-gradient(#8696A0,#5D6B74);color:#fff;font-size:48px;font-weight:600;display:grid;place-items:center}
.nm{color:#E9EDEF;font-size:42px;font-weight:600;line-height:1.15}.nm small{display:block;color:#8696A0;font-size:28px;font-weight:400;margin-top:4px}
.ics{margin-left:auto;display:flex;gap:46px;align-items:center}
.cam{width:50px;height:36px;border:5px solid #E9EDEF;border-radius:9px;position:relative}.cam:after{content:"";position:absolute;right:-24px;top:5px;border:9px solid transparent;border-right:14px solid #E9EDEF}
.ph{width:10px;height:10px;border-radius:50%;background:#E9EDEF;box-shadow:0 -18px 0 #E9EDEF,0 18px 0 #E9EDEF;margin-right:10px}
.inp{position:absolute;left:24px;right:24px;bottom:30px;display:flex;gap:18px;align-items:center}
.inp div{flex:1;height:96px;border-radius:50px;background:#1F2C34;color:#8696A0;font-size:38px;display:flex;align-items:center;padding-left:44px}
.inp span{width:96px;height:96px;border-radius:50%;background:#00A884;display:block}
.cap{margin:22px auto 0;text-align:center;padding:0 60px}
.cap span{display:inline;background:#fff;color:#111;font-size:40px;font-weight:800;line-height:1.5;padding:5px 14px;border-radius:10px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.th{padding:22px 40px 0;display:flex;flex-direction:column;gap:12px}
.day{align-self:center;background:#1D2A32;color:#8696A0;font-size:28px;padding:10px 26px;border-radius:14px;margin-bottom:10px}
.b{font-size:44px;line-height:1.28;padding:20px 28px 18px;border-radius:24px;max-width:820px;color:#E9EDEF;position:relative}
.b i{font-style:normal;color:#8696A0;font-size:25px;margin-left:18px;float:right;margin-top:20px}
.me{align-self:flex-end;background:#005C4B;border-top-right-radius:6px}.me i{color:#9FC5BC}
.me i:after{content:" ✓✓";color:#53BDEB;letter-spacing:-6px}
.th_{align-self:flex-start;background:#202C33;border-top-left-radius:6px}
.gap{height:12px;flex:none}
.ty{align-self:flex-start;background:#202C33;border-radius:24px;border-top-left-radius:6px;padding:30px 34px;display:flex;gap:12px;margin-top:8px}
.ty b{width:20px;height:20px;border-radius:50%;background:#8696A0;display:block}.ty b:nth-child(2){opacity:.7}.ty b:nth-child(3){opacity:.45}
.card{align-self:flex-end;width:760px;background:#005C4B;border-radius:24px;border-top-right-radius:6px;padding:14px}
.card .in{background:#F7F2E8;color:#1b1b1b;border-radius:14px;padding:30px 34px}
.card h4{font-family:'Lora',serif;font-weight:500;font-size:50px;line-height:1.14;margin-bottom:16px}
.card p{font-size:36px;line-height:1.4}
.card mark{background:#FFD479;color:#1b1b1b;padding:3px 6px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.card .hl{margin-top:20px}
"""


def page(css, body):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{body}</body></html>'


def wa(name, initial, rows, caption=None, sub='online'):
    h = ''
    for r in rows:
        k = r[0]
        if k in ('me', 'them'):
            h += f'<div class="b {"me" if k == "me" else "th_"}">{E(r[1])}<i>{r[2]}</i></div>'
        elif k == 'gap':
            h += '<div class="gap"></div>'
        elif k == 'day':
            h += f'<div class="day">{E(r[1])}</div>'
        elif k == 'ty':
            h += '<div class="ty"><b></b><b></b><b></b></div>'
        elif k == 'card':
            h += f'<div class="card"><div class="in"><h4>{E(r[1])}</h4><p>{E(r[2])}</p><p class="hl"><mark>{E(r[3])}</mark></p></div></div>'
    cap = f'<div class="cap"><span>{E(caption)}</span></div>' if caption else ''
    top = f'''<div class="top"><div class="back"></div><div class="av">{E(initial)}</div><div class="nm">{E(name)}<small>{E(sub)}</small></div><div class="ics"><div class="cam"></div><div class="ph"></div></div></div>'''
    return page(WA, top + cap + f'<div class="th">{h}</div><div class="inp"><div>Nachricht</div><span></span></div>')


NOTES = BASE + """
body{background:#fff;color:#1c1c1e;padding:0 92px}
.bar{height:150px;display:flex;align-items:center;justify-content:space-between;color:#E5A800;font-size:40px;font-weight:500;margin:0 -30px}
.bar b{font-weight:700}
.d{text-align:center;color:#9A9AA0;font-size:31px;margin:24px 0 26px}
h1{font-size:70px;line-height:1.15;font-weight:800;letter-spacing:-.02em;margin-bottom:48px}
li{list-style:none;font-size:44px;line-height:1.34;margin-bottom:20px;padding-left:44px;position:relative}
li:before{content:"–";position:absolute;left:0}
.end{font-size:44px;line-height:1.34;margin-top:44px}
.cur{display:inline-block;width:5px;height:50px;background:#E5A800;vertical-align:-8px;margin-left:3px}
"""


def notes(date, title, items, end):
    li = ''.join(f'<li>{E(i)}</li>' for i in items)
    return page(NOTES, f'<div class="bar"><span>‹ Notizen</span><b>Fertig</b></div><div class="d">{E(date)}</div><h1>{E(title)}</h1><ul>{li}</ul><div class="end">{E(end)}<span class="cur"></span></div>')


ADS = {
    # zijn Duitse notitie-lijst (de01-14, 19.244 bereik DE)
    'D3_notizen': notes('17. November 2026 um 01:52',
                        'dinge, die ich gelernt hab, als eine KI 4 jahre chat mit meinem ex gelesen hat',
                        ['das erste „ich liebe dich“ kam von ihm. das letzte von mir',
                         'seine häufigste antwort: „mal schauen“',
                         'ich hab 5-mal pro woche „alles ok?“ gefragt. er kein einziges mal',
                         'nach streits hab fast immer ich zuerst geschrieben. 27 von 30 mal',
                         'vorbei war es im märz. gemerkt hab ich’s im juni'],
                        'okay. jetzt kann ich damit abschließen 🤍'),
    # zijn nr 1 in VK (Josh), vertaald
    'D4_ex': wa('Jonas', 'J', [
        ('day', 'Heute'),
        ('me', 'hey', '23:52'),
        ('me', 'ich weiß, wir reden nicht mehr', '23:52'),
        ('me', 'aber ich hab unseren ganzen chat von einer ki lesen lassen', '23:53'),
        ('gap',),
        ('them', 'was', '23:54'),
        ('gap',),
        ('me', 'du hast 47-mal „ich liebe dich“ geschrieben', '23:54'),
        ('me', 'und 68-mal „mal schauen“', '23:54'),
        ('ty',),
    ], sub='schreibt …'),
    # zijn grootste Duitse static (de01-11, 67.492 bereik DE), zonder selfie
    'D5_kennenlernphase': wa('Lukas', 'L', [
        ('them', 'was machst du so', '22:41'),
        ('gap',),
        ('me', 'hab unseren chat von ollie lesen lassen', '22:43'),
        ('me', 'in 8 monaten hast du 61-mal „wir“ geschrieben', '22:43'),
        ('me', '„beziehung“ kein einziges mal', '22:44'),
        ('gap',),
        ('them', 'wer ist ollie 😂', '22:45'),
        ('them', 'und was sind wir laut ihm', '22:45'),
    ], caption='wir sind in der kennenlernphase. seit 8 monaten. ich hab eine KI unseren ganzen chat lesen lassen: was sind wir eigentlich?'),
    # zijn winnende verhaal (EN 219.745 VK, DE 111.356 + 26.148): ik was het zelf
    'D6_toxisch': wa('Hannah 🫶', 'H', [
        ('day', 'Heute'),
        ('me', 'ein jahr lang hab ich allen erzählt, mein ex wär toxisch', '00:17'),
        ('me', 'dann hab ich unseren chat von einer ki lesen lassen. um es zu beweisen', '00:18'),
        ('gap',),
        ('them', 'und??', '00:18'),
        ('gap',),
        ('me', 'titel vom report: „lea, das problem bist du (zu 80 % bestätigt)“', '00:19'),
        ('gap',),
        ('them', 'NEIN 💀', '00:19'),
        ('ty',),
    ]),
}

jobs = []
for slug, h in ADS.items():
    p = f'{OUT}/out/{slug}.html'
    open(p, 'w').write(h)
    jobs.append({'html': p, 'png': f'{OUT}/out/{slug}.png', 'w': 1080, 'h': 1350})
json.dump(jobs, open(f'{OUT}/jobs.json', 'w'))
print(len(jobs))

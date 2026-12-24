# Statics-agent run 6 (24-12-2026 avond), volgens claude/statics-verversplan.md.
# Set Y  "UK 25-12 SIT probleem uitleg (4)": opvolger van de versleten UK-winnaar SIT_apology_problem_UK_2026-12-05
#        (persoon situationship, bevinding hoofdstuk "Are you the problem?", antwoord achtergehouden), in vier uitleg-looks
#        die het product laten zien (blok D: gat in de funnel). Woorden van de winnaar letterlijk.
# Set X  "NL 25-12 PRAATFASE hij zegt geen haast (5)": bewezen NL-vorm (vergelijkkaart, NL-winnaar beste vriend) voor een
#        nieuwe persoon (praatfase), plus vier looks die in NL geen eerlijke test hadden (blok A).
# Geen AI-beeld (AI-label uit). Geen datums of weekdagen in beeld. Draaien: python3 gen.py
import os, json, asyncio, io, html
from PIL import Image
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); GEN = os.path.dirname(HERE); REPO = os.path.dirname(GEN)
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
DIR_Y = '2026-12-25-uk-sit-uitleg'; DIR_X = '2026-12-25-nl-praatfase'
E = html.escape

BASE = """*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden;font-family:'Inter','Noto Color Emoji',sans-serif;color:#17181C}
.serif{font-family:'Caladea','DejaVu Serif',serif}
.ol{position:relative;display:inline-block;width:var(--s,56px);height:var(--s,56px);border-radius:50%;background:#fff;box-shadow:0 4px 14px rgba(0,0,0,.16);flex:none}
.ol:before,.ol:after{content:"";position:absolute;top:32%;width:13%;height:30%;border-radius:50%;background:#17181C}
.ol:before{left:31%}.ol:after{right:31%}
.ol i{position:absolute;top:60%;width:17%;height:11%;border-radius:50%;background:#FFB3C7}.ol i:first-child{left:13%}.ol i:last-child{right:13%}
.wm{display:flex;align-items:center;gap:14px;font-size:32px;font-weight:800;letter-spacing:-.02em}.wm b{color:#1FA855}
.ft{position:absolute;left:64px;right:64px;bottom:44px;display:flex;justify-content:space-between;align-items:center;font-size:30px;font-weight:600}
mark{background:#FFE14D;color:inherit;padding:2px 8px;border-radius:6px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
"""
OLLIE = '<span class="ol"><i></i><i></i></span>'
def wm(): return f'<div class="wm">{OLLIE}<span>What <b>Ollie</b> Thinks</span></div>'
def doc(css, body): return f'<!doctype html><html><head><meta charset="utf-8"><style>{BASE}{css}</style></head><body>{body}</body></html>'

# ---------- 1. RAPPORTPAGINA (crème papier, schreefkop, antwoord vervaagd) ----------
def reportpage(label, chap, h1, sub, paras, hl, blur, pill, stars, meter=None):
    css = ("h1{font-size:%dpx !important}" % (84 if meter else 104)) + (".rule{margin:22px 0 !important}.bl{margin-top:20px !important}" if meter else ".bl{--bh:262px}") + """body{background:#D9D2C3;padding:46px 50px}
.pg{position:relative;background:#FBF8F1;height:100%;border-radius:10px;box-shadow:0 18px 50px rgba(60,40,10,.28);padding:60px 66px}
.lb{font-size:27px;font-weight:800;letter-spacing:.13em;color:#8A8172}
.ch{margin-top:38px;display:inline-block;background:#17181C;color:#FFE14D;font-size:26px;font-weight:800;letter-spacing:.16em;padding:10px 18px;border-radius:8px}
h1{font-family:'Caladea','DejaVu Serif',serif;font-size:104px;line-height:.98;letter-spacing:-.01em;margin-top:26px;font-weight:700;text-transform:uppercase}
.sb{font-family:'Caladea',serif;font-style:italic;font-size:46px;color:#55524A;margin-top:14px}
.rule{height:3px;background:#17181C;margin:30px 0 30px}
p{font-size:38px;line-height:1.36;color:#2B2C31;margin-bottom:22px}p b{color:#17181C}
.hl{font-size:42px;font-weight:700;line-height:1.3;color:#17181C;margin-top:6px}
.bl{position:relative;margin-top:26px}.bl p{display:none}.bl:before{content:'';display:block;height:var(--bh,150px);border-radius:6px;background:repeating-linear-gradient(180deg,#CFC8BA 0 26px,transparent 26px 50px)}
.pill{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);background:#17181C;color:#fff;font-size:34px;font-weight:700;padding:18px 34px;border-radius:60px;white-space:nowrap;box-shadow:0 8px 24px rgba(0,0,0,.3)}
.ft{left:66px;right:66px;bottom:44px}
.mt{margin-top:26px;background:#6C4BD8;border-radius:26px;padding:26px 32px 30px;color:#fff}
.mt .t{font-size:24px;font-weight:800;letter-spacing:.16em;opacity:.85}
.mt .bar{position:relative;height:22px;border-radius:12px;background:rgba(255,255,255,.28);margin-top:44px}
.mt .bar u{position:absolute;left:0;top:0;bottom:0;width:42%;border-radius:12px;background:#fff}
.mt .bar s{position:absolute;left:42%;top:50%;transform:translate(-50%,-50%);font-size:50px;text-decoration:none}
.mt .pc{display:flex;justify-content:space-between;margin-top:26px;font-size:40px;font-weight:800}.mt .pc span b{filter:blur(9px)}
"""
    ps = ''.join(f'<p>{x}</p>' for x in paras)
    m = ''
    if meter:
        m = f'<div class="mt"><div class="t">{E(meter[0])}</div><div class="bar"><u></u><s>💜</s></div><div class="pc"><span>{E(meter[1])} <b>42%</b></span><span>{E(meter[2])} <b>58%</b></span></div></div>'
    return doc(css, f'<div class="pg"><div class="lb">{E(label)}</div><div class="ch">{E(chap)}</div><h1>{E(h1)}</h1><div class="sb">{E(sub)}</div><div class="rule"></div>{ps}<div class="hl"><mark>{E(hl)}</mark></div>{m}<div class="bl"><p>{E(blur)}</p><div class="pill">{E(pill)}</div></div><div class="ft">{wm()}<span>{E(stars)}</span></div></div>')

# ---------- 2. DRIE STAPPEN (uitleg: upload -> Ollie leest -> hoofdstuk) ----------
def steps(kick, title, st, foot, stars, art3):
    css = """body{background:#EEF3FF;padding:56px 60px}
.k{font-size:28px;font-weight:800;letter-spacing:.14em;color:#3D5BD9}
h1{font-size:70px;font-weight:800;letter-spacing:-.03em;line-height:1.06;margin-top:16px}
.st{margin-top:30px;display:flex;flex-direction:column;gap:20px}
.s{background:#fff;border-radius:30px;padding:28px 32px;display:flex;gap:26px;align-items:center;box-shadow:0 6px 22px rgba(40,60,140,.10)}
.n{flex:none;width:84px;height:84px;border-radius:50%;background:#17181C;color:#fff;font-size:46px;font-weight:800;display:grid;place-items:center}
.tx{flex:1}.tx b{display:block;font-size:44px;font-weight:800;letter-spacing:-.02em;line-height:1.14}.tx span{display:block;font-size:34px;line-height:1.3;color:#4A4D57;margin-top:10px}
.art{flex:none;width:180px;height:170px;border-radius:22px;display:grid;place-items:center}
.a1{background:#E7F8EC}.a1 .f{width:92px;height:112px;border-radius:14px;background:#25D366;position:relative}.a1 .f:before{content:".txt";position:absolute;left:0;right:0;bottom:16px;text-align:center;color:#fff;font-weight:800;font-size:26px}.a1 .f:after{content:"";position:absolute;right:0;top:0;border:16px solid;border-color:#E7F8EC #E7F8EC #1DA851 #1DA851;border-radius:0 0 0 8px}
.a2{background:#FFF3C9;--s:96px}
.a3{background:#17181C;color:#FFE14D;font-size:22px;font-weight:800;letter-spacing:.06em;text-align:center;line-height:1.25;padding:10px}.a3 em{display:block;font-style:normal;font-size:44px;margin-bottom:6px}
.fo{margin-top:24px;font-size:38px;font-weight:700;line-height:1.3}
"""
    arts = ['<div class="art a1"><div class="f"></div></div>', f'<div class="art a2">{OLLIE}</div>', f'<div class="art a3"><div><em>🔒</em>{art3}</div></div>']
    rows = ''.join(f'<div class="s"><div class="n">{i+1}</div><div class="tx"><b>{E(a)}</b><span>{E(b)}</span></div>{arts[i]}</div>' for i, (a, b) in enumerate(st))
    return doc(css, f'<div class="k">{E(kick)}</div><h1>{E(title)}</h1><div class="st">{rows}</div><div class="fo">{foot}</div><div class="ft">{wm()}<span>{E(stars)}</span></div>')

# ---------- 3. HOOFDSTUKKENLIJST (donker, hoofdstuk 5 gemarkeerd) ----------
def chapters(kick, title, items, hi, tag, foot, more, stars):
    css = """body{background:#141519;color:#fff;padding:58px 60px}
.k{font-size:27px;font-weight:800;letter-spacing:.14em;color:#FFE14D}
h1{font-size:60px;font-weight:800;letter-spacing:-.03em;line-height:1.08;margin-top:16px}
ol{list-style:none;margin-top:36px;display:flex;flex-direction:column;gap:13px}
li{display:flex;gap:22px;align-items:center;background:#1F2127;border-radius:20px;padding:19px 26px;font-size:36px;line-height:1.2;color:#C9CBD3}
li i{flex:none;width:52px;font-style:normal;font-weight:800;color:#6F727D;font-size:30px}
li.h{background:#FFE14D;color:#17181C;padding:30px 26px;display:block}
li.h .r{display:flex;gap:22px;align-items:center;font-size:50px;font-weight:800;letter-spacing:-.02em}li.h i{color:#17181C;font-size:38px}
li.h .t{margin:12px 0 0 74px;font-size:33px;font-weight:600;line-height:1.25}
.m{margin-top:14px;font-size:29px;color:#8E919C;font-weight:600}
.fo{margin-top:24px;font-size:42px;font-weight:700;line-height:1.26}
.wm{color:#fff}.wm b{color:#5BE38D}.ft{color:#fff}
"""
    li = ''
    for n, t in items:
        if n == hi: li += f'<li class="h"><div class="r"><i>{n}</i><span>{E(t)}</span></div><div class="t">{E(tag)}</div></li>'
        else: li += f'<li><i>{n}</i><span>{E(t)}</span></li>'
    return doc(css, f'<div class="k">{E(kick)}</div><h1>{E(title)}</h1><ol>{li}</ol><div class="m">{E(more)}</div><div class="fo">{E(foot)}</div><div class="ft">{wm()}<span>{E(stars)}</span></div>')

# ---------- 4. VRAGEN VOORAF (vraag en antwoord, licht roze) ----------
def questions(kick, title, qa, foot, stars):
    css = """body{background:#FFF1EC;padding:58px 62px}
.k{font-size:27px;font-weight:800;letter-spacing:.14em;color:#D9482B}
h1{font-family:'Caladea','DejaVu Serif',serif;font-size:100px;font-weight:700;line-height:1.02;letter-spacing:-.01em;margin-top:18px}
.qa{margin-top:48px;display:flex;flex-direction:column;gap:28px}
.q{border-left:8px solid #17181C;padding:4px 0 4px 26px}
.q b{display:block;font-size:54px;font-weight:800;letter-spacing:-.02em;line-height:1.16}
.q span{display:block;font-size:39px;line-height:1.3;color:#3F4149;margin-top:10px}
.q.l{border-color:#D9482B;background:#fff;border-radius:0 22px 22px 0;padding:28px 28px}
.fo{margin-top:26px;font-size:35px;font-weight:700}
"""
    rows = ''.join(f'<div class="q{" l" if i == len(qa)-1 else ""}"><b>{E(q)}</b><span>{a}</span></div>' for i, (q, a) in enumerate(qa))
    return doc(css, f'<div class="k">{E(kick)}</div><h1>{E(title)}</h1><div class="qa">{rows}</div><div class="fo">{E(foot)}</div><div class="ft">{wm()}<span>{E(stars)}</span></div>')

# ---------- bestaande generators: brief, reddit, vergelijkkaart ----------
src = open(os.path.join(GEN, 'uitleg', 'gen_apology_warning_lock.py')).read().split('V = {}')[0]
aw = {}; exec(src.replace("OUT = '/home/claude/batch1109/v2'", f"OUT = '{OUT}/_unused'"), aw)
rsrc = open(os.path.join(GEN, 'uitleg', 'genI_reddit.py')).read().split('jobs = []')[0]
rd = {}; exec(rsrc.replace("OUT = '/home/claude/pools1124/I'", f"OUT = '{OUT}/_unused'"), rd)

def reddit_nl(title, paras, end):
    rd['END'] = end
    h = rd['page'](title, paras)
    a = h.index('<div class="n">'); b = h.index('</div>', a) + 6
    h = h[:a] + h[b:]                                   # regel "Dramatised example" weg (mag niet in beeld)
    for x, y in (('</svg>Vote</span>', '</svg>Stem</span>'), ('</svg>Comment</span>', '</svg>Reageer</span>'), ('</svg>Share</span>', '</svg>Delen</span>')):
        assert x in h, x; h = h.replace(x, y)
    assert 'font-size:33px;line-height:1.36' in h and 'h1{font-size:46px' in h
    h = h.replace('font-size:33px;line-height:1.36', 'font-size:38px;line-height:1.36').replace('h1{font-size:46px', 'h1{font-size:52px')
    return h

def compare_nl(rep):
    c = open(os.path.join(GEN, 'top10', 'out', 'c8.html')).read()
    for a, b in rep:
        hit = [v for v in (a, html.escape(a, quote=False), a.replace("'", "&#x27;")) if v in c]
        assert hit, a
        for v in hit: c = c.replace(v, b)
    a = '.wm i{width:40px;height:40px;border-radius:50%;background:#111;'; assert a in c
    c = c.replace(a, '.wm i{width:44px;height:44px;border-radius:50%;background:#fff;box-shadow:0 3px 10px rgba(0,0,0,.18);')
    a = 'border-radius:3px;background:#fff}'; assert a in c
    c = c.replace(a, 'border-radius:3px;background:#17181C}')
    return c.replace('.s b{font-size:64px', '.s b{font-size:62px')

# ================= TEKSTEN =================
# ---- Set Y (UK): woorden van de winnaar ----
W1 = 'You uploaded the chat to prove it was all his fault.'
W2 = 'Seven months of messages.'
W3 = 'Ollie read every one.'
W4 = 'Then came the chapter called “Are you the problem?”'
W5 = 'Ollie’s honest answer wasn’t the one you expected.'
W6 = 'The preview is free.'
STARS = '⭐ 4.7 stars'; STERREN = '⭐ 4,7 sterren'
Y = {}
Y['SIT_problem_reportpage_UK'] = dict(
  html=reportpage('YOUR SITUATIONSHIP, ACCORDING TO THE CHAT', 'A CHAPTER IN YOUR REPORT', 'Are you the problem?', 'Ollie’s honest answer',
                  [f'{W1} <b>{W2}</b> {W3}'], W5,
                  'It starts in the second month, on the night you stopped asking and he took the silence as an answer. From there the pattern in your messages is hard to miss once somebody points at it for you.',
                  '🔒 ' + W6, STARS),
  hook='YOUR SITUATIONSHIP, ACCORDING TO THE CHAT / ARE YOU THE PROBLEM?',
  lines=['YOUR SITUATIONSHIP, ACCORDING TO THE CHAT', 'A CHAPTER IN YOUR REPORT', 'ARE YOU THE PROBLEM?', 'Ollie’s honest answer', f'{W1} {W2} {W3}', W5 + ' [geel gemarkeerd]', '[grijze balken, geen tekst]', '🔒 ' + W6, 'What Ollie Thinks [met Ollie]', STARS],
  look='rapportpagina (crème papier, schreefkop, antwoord als grijze balken)')
Y['SIT_problem_steps_UK'] = dict(
  html=steps('3 STEPS. ONE SITUATIONSHIP.', 'You uploaded the chat to prove it was all his fault.',
             [('You upload the chat', 'Exported from WhatsApp. Seven months of messages.'),
              ('Ollie reads every one', 'Your report is ready in minutes.'),
              ('Then comes the chapter called “Are you the problem?”', W5)],
             'The preview is free. Only pay if you love it.', STARS, 'CHAPTER 5'),
  hook='3 STEPS. ONE SITUATIONSHIP. / You uploaded the chat to prove it was all his fault.',
  lines=['3 STEPS. ONE SITUATIONSHIP.', W1, '1 You upload the chat', 'Exported from WhatsApp. Seven months of messages.', '[icoon chatbestand .txt]', '2 Ollie reads every one', 'Your report is ready in minutes.', '[Ollie]', '3 Then comes the chapter called “Are you the problem?”', W5, '[🔒 CHAPTER 5]', 'The preview is free. Only pay if you love it.', 'What Ollie Thinks [met Ollie]', STARS],
  look='drie stappen (uitleg-static, lichtblauw, genummerde kaarten)')
Y['SIT_problem_chapters_UK'] = dict(
  html=chapters('WHAT’S IN THE REPORT ON YOUR SITUATIONSHIP', 'Seven months of messages. Ollie read every one.',
                [(1, 'Who’s more in love: you or him?'), (2, 'What his texts really mean'), (3, 'The conversation you two are having without saying it'),
                 (4, 'The moment things started to change between you'), (5, 'Are you the problem?'), (6, 'The exact text to send him next')],
                5, 'You uploaded the chat to prove it was all his fault.', W5 + ' ' + W6, '+ 8 more chapters. 14 in total.', STARS),
  hook='WHAT’S IN THE REPORT ON YOUR SITUATIONSHIP / Seven months of messages. Ollie read every one.',
  lines=['WHAT’S IN THE REPORT ON YOUR SITUATIONSHIP', 'Seven months of messages. Ollie read every one.', '1 Who’s more in love: you or him?', '2 What his texts really mean', '3 The conversation you two are having without saying it', '4 The moment things started to change between you', '5 Are you the problem? [geel gemarkeerd]', W1, '6 The exact text to send him next', '+ 8 more chapters. 14 in total.', W5 + ' ' + W6, 'What Ollie Thinks [met Ollie]', STARS],
  look='hoofdstukkenlijst (donker, hoofdstuk 5 geel gemarkeerd)')
Y['SIT_problem_questions_UK'] = dict(
  html=questions('BEFORE YOU UPLOAD YOUR SITUATIONSHIP', '4 things people ask first',
                 [('Will he know?', 'No. Your report stays in your account.'),
                  ('How long does it take?', 'Ollie reads every one of your messages. Your report is ready in minutes.'),
                  ('What does it cost to look?', 'Nothing. The preview is free. Only pay if you love it.'),
                  ('What if I’m the problem?', 'There’s a chapter called “Are you the problem?” Ollie’s honest answer isn’t always the one you expected.')],
                 '', STARS),
  hook='BEFORE YOU UPLOAD YOUR SITUATIONSHIP / 4 things people ask first',
  lines=['BEFORE YOU UPLOAD YOUR SITUATIONSHIP', '4 things people ask first', 'Will he know?', 'No. Your report stays in your account.', 'How long does it take?', 'Ollie reads every one of your messages. Your report is ready in minutes.', 'What does it cost to look?', 'Nothing. The preview is free. Only pay if you love it.', 'What if I’m the problem?', 'There’s a chapter called “Are you the problem?” Ollie’s honest answer isn’t always the one you expected.', 'What Ollie Thinks [met Ollie]', STARS],
  look='vragen vooraf (vraag en antwoord, roze, schreefkop)')

# ---- Set X (NL): praatfase, "hij zegt geen haast" ----
X = {}
CMP = [('He says “just friends”. Six years of chat disagree.', 'Je date zegt “ik heb geen haast”. Drie maanden chat zegt iets anders.'),
       ('WHAT HE SAYS', 'WAT HIJ ZEGT'), ('WHAT THE CHAT SAYS', 'WAT DE CHAT ZEGT'),
       ("“we're just friends”", '“ik heb geen haast”'), ('“i text everyone like this”', '“we zien wel hoe het loopt”'),
       ("“you're like a sister to me”", '“ik ben gewoon slecht in appen”'), ("“i'm happy for you two”", '“drukke week, sorry”'),
       ('<b>3 min</b>', '<b>4 min</b>'), ('his median reply time. for six years', 'zijn reactietijd. die van jou: 11 min'),
       ('<b>41×</b>', '<b>58%</b>'), ('he called you “my person”', 'hij is meer verliefd dan jij, volgens de chat. jij: 42%'),
       ('<b>½</b>', '<b>21%</b>'), ('his messages dropped by half every time you dated someone', 'van jouw antwoorden is kortaf. van hem: 9%'),
       ('9 of 10', '71%'), ('hints he dropped that you never noticed', 'kans dat jullie over zes maanden samen zijn'),
       ('Free preview · ⭐ 4.7 stars', 'Gratis preview · ⭐ 4,7 sterren')]
X['TALK_compare_geenhaast_NL'] = dict(html=compare_nl(CMP),
  hook='Je date zegt “ik heb geen haast”. Drie maanden chat zegt iets anders.',
  lines=['Je date zegt “ik heb geen haast”. Drie maanden chat zegt iets anders.', 'WAT HIJ ZEGT', '“ik heb geen haast”', '“we zien wel hoe het loopt”', '“ik ben gewoon slecht in appen”', '“drukke week, sorry”', 'WAT DE CHAT ZEGT', '4 min', 'zijn reactietijd. die van jou: 11 min', '58%', 'hij is meer verliefd dan jij, volgens de chat. jij: 42%', '21%', 'van jouw antwoorden is kortaf. van hem: 9%', '71%', 'kans dat jullie over zes maanden samen zijn', 'What Ollie Thinks', 'Gratis preview · ⭐ 4,7 sterren'],
  look='vergelijkkaart (zelfde sjabloon als de NL-winnaar)')
B = dict(head='We zijn je date een officieel excuus verschuldigd',
         ps=['Je uploadde de chat om te bewijzen dat hij je aan het lijntje houdt. Drie maanden aan appjes.',
             'Ollie las ze allemaal. Toen kwam het hoofdstuk over wie er meer verliefd is: jij of hij.'],
         bold='Ollies eerlijke antwoord was niet wat je had verwacht. De preview is gratis.', sign='Sorry (not sorry),')
X['TALK_brief_verliefd_NL'] = dict(html=aw['apology'](B['head'], B['ps'], B['bold'], B['sign'], 1350), hook=B['head'],
  lines=['😔', B['head']] + B['ps'] + [B['bold'] + ' [vet]', B['sign'], 'What Ollie Thinks [met Ollie]'],
  look='korte excuusbrief (zelfde generator als de UK-winnaar)')
RT = 'Ik heb 3 maanden “we zien wel hoe het loopt” geüpload naar een website die whatolliethinks.com heet. Blijkt dat de chat allang wist hoe het zat.'
RP = ['Wat we zijn volgens de chat: nog steeds “aan het daten”. Niemand heeft er ooit een naam aan gegeven.',
      'Wie er meer verliefd is: 58% hij, 42% ik.',
      'Ollies belangrijkste bevinding: hij gaf 9 hints en ik zag er 2. Hij dacht dat ik geen interesse had.',
      'Daarna precies het appje om hem te sturen. Ik heb het gestuurd. Volgende week gaan we uit eten.']
REND = 'Ik wist niet dat dit allemaal in onze chat stond. De preview is gratis, kijk zelf als je echt de waarheid wilt weten.'
X['TALK_reddit_geenhaast_NL'] = dict(html=reddit_nl(RT, RP, REND), hook=RT, lines=[RT] + RP + [REND, 'Stem · Reageer · Delen'],
  look='reddit-post (zelfde generator als de UK reddit-post "let’s see")')
X['TALK_stappen_NL'] = dict(
  html=steps('WEET JE NIET OF JE DATE JE ECHT LEUK VINDT?', 'In 3 stappen zie je wat jullie chat zegt.',
             [('Upload jullie chat', 'Exporteer hem uit WhatsApp. Drie maanden aan appjes.'),
              ('Ollie leest elk bericht', 'Je rapport is er binnen een paar minuten.'),
              ('Dan komt het hoofdstuk over wie er meer verliefd is', 'Ollies eerlijke antwoord is vaak niet wat je had verwacht.')],
             'De preview is gratis. Je betaalt alleen als je het top vindt.', STERREN, 'JIJ OF HIJ?'),
  hook='WEET JE NIET OF JE DATE JE ECHT LEUK VINDT? / In 3 stappen zie je wat jullie chat zegt.',
  lines=['WEET JE NIET OF JE DATE JE ECHT LEUK VINDT?', 'In 3 stappen zie je wat jullie chat zegt.', '1 Upload jullie chat', 'Exporteer hem uit WhatsApp. Drie maanden aan appjes.', '[icoon chatbestand .txt]', '2 Ollie leest elk bericht', 'Je rapport is er binnen een paar minuten.', '[Ollie]', '3 Dan komt het hoofdstuk over wie er meer verliefd is', 'Ollies eerlijke antwoord is vaak niet wat je had verwacht.', '[🔒 JIJ OF HIJ?]', 'De preview is gratis. Je betaalt alleen als je het top vindt.', 'What Ollie Thinks [met Ollie]', STERREN],
  look='drie stappen (uitleg-static, lichtblauw, genummerde kaarten)')
X['TALK_rapportpagina_NL'] = dict(
  html=reportpage('JIJ EN JE DATE · DRIE MAANDEN AAN APPJES', 'HOOFDSTUK 1', 'Wie is er meer verliefd?', 'Jij of hij',
                  ['Je uploadde de chat om te bewijzen dat hij je aan het lijntje houdt. <b>Ollie las elk bericht.</b>'],
                  'Ollies eerlijke antwoord was niet wat je had verwacht.',
                  'Het begint in de tweede maand, op de avond dat jij ophield.',
                  '🔒 De preview is gratis', STERREN, meter=('LOVE METER', 'Jij', 'Hij')),
  hook='JIJ EN JE DATE · DRIE MAANDEN AAN APPJES / WIE IS ER MEER VERLIEFD?',
  lines=['JIJ EN JE DATE · DRIE MAANDEN AAN APPJES', 'HOOFDSTUK 1', 'WIE IS ER MEER VERLIEFD?', 'Jij of hij', 'Je uploadde de chat om te bewijzen dat hij je aan het lijntje houdt. Ollie las elk bericht.', 'Ollies eerlijke antwoord was niet wat je had verwacht. [geel gemarkeerd]', 'LOVE METER', 'Jij [percentage vervaagd] · Hij [percentage vervaagd]', '[twee regels onleesbaar vervaagd]', '🔒 De preview is gratis', 'What Ollie Thinks [met Ollie]', STERREN],
  look='rapportpagina (crème papier, schreefkop, love meter met vervaagde percentages)')

async def main():
    text = {}
    async with async_playwright() as pw:
        br = await pw.chromium.launch()
        for dirn, ads, cc in ((DIR_Y, Y, 'UK'), (DIR_X, X, 'NL')):
            dest = os.path.join(REPO, dirn); os.makedirs(dest, exist_ok=True)
            for nm, v in ads.items():
                p = await br.new_page(viewport=dict(width=1080, height=1350), device_scale_factor=1)
                f = f'{OUT}/{nm}.html'; open(f, 'w').write(v['html'])
                await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
                ov = await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth]")
                # onderkant van de laatste inhoud t.o.v. de voetregel (overlap = fout)
                ft = await p.evaluate("(()=>{const f=document.querySelector('.ft');if(!f)return null;const t=f.getBoundingClientRect().top;let m=0;document.querySelectorAll('body *').forEach(e=>{if(f.contains(e)||e.contains(f))return;const r=e.getBoundingClientRect();if(r.height&&r.bottom>m)m=r.bottom});return [Math.round(m),Math.round(t)]})()")
                png = await p.screenshot(type='png'); await p.close()
                Image.open(io.BytesIO(png)).convert('RGB').save(os.path.join(dest, nm + '.jpg'), quality=93)
                print(cc, nm, ov, 'inhoud/voet', ft, 'OVERLAP' if ft and ft[0] > ft[1] - 8 else '')
                text[nm] = dict(country=cc, dir=dirn, hook=v['hook'], lines=v['lines'], look=v['look'])
        await br.close()
    json.dump(text, open(os.path.join(HERE, 'tekst.json'), 'w'), ensure_ascii=False, indent=1)
asyncio.run(main())

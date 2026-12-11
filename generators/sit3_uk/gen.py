# UK 12-12 SIT3 statics (11-12 avond): situationship, UK, alleen voor vrouwen.
# Regel van 10-12: vondst tonen met het getal, conclusie achterhouden, slotvraag "Want to see what's in your chat?"; elke ad een eigen kleurwereld.
# Vormen die in de UK voor situationship nog niet draaien:
#  1 fadechat     lichte WhatsApp-chat, zwarte tekststroken, rapportkaart die vervaagt (Brandon EN beeld-ads rang 20/21/30, familie sinds 14-11); inhoud = eigen winner chat "sweetest"
#  2 carB1-5      carrousel met één chat waarin ze hem het rapport laat zien (eigen, uit DE SIT3), 74% / 26%
#  3 confession   bekentenis-post anonieme pagina (Brandon EN 28346632785011713, sinds 18-11)  -> uitleg-static
#  4 revealed     roddelblad-kaart (Brandon EN 994541163245555, sinds 26-11)
#  5 darknotes    notitielijst (eigen winner) in donkere telefoon (Brandon 1676890553833428, 2-12)  -> uitleg-static
#  6 strip        strip in twee plaatjes (Brandon DE 2994399874226774, sinds 15-11)
#  7 editorial    redactionele portretfoto met titel "What if the problem was never him?" (Brandon EN 1653642213154194, sinds 14-11, rang 10)
#  8 score        match score-kaart uit het rapport (nieuw idee)
#  9 photo_night  donkere foto, verhaal in de tekst boven de ad (Brandon DE 1127425740162328, sinds 29-11)
# 10 lock         lockscreen (eigen winner) met foto als achtergrond
# Draaien: python3 gen.py [map voor html]  (schrijft png's naar ../../2026-12-12-sit-uk, namen SIT3_*_UK_2026-12-12.png)
import html, os, sys, asyncio, datetime
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__)); GEN = os.path.dirname(HERE); REPO = os.path.dirname(GEN)
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
DEST = os.path.join(REPO, '2026-12-12-sit-uk'); FOTO = os.path.join(DEST, 'foto')
D = '2026-12-12'; assert datetime.date(2026, 12, 12).weekday() == 5  # zaterdag
BASE = "*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden;font-family:'Inter','Noto Color Emoji',sans-serif;-webkit-font-smoothing:antialiased}body{position:relative}"
CTA = "Want to see what’s in your chat?"; FOOT = 'Free preview · ⭐ 4.7 stars'
NOTE = 'Dramatised example. Your report is based on your own chat.'
J = {}; ORDER = []
def add(k, h): J[f'SIT3_{k}_UK_{D}'] = h; ORDER.append(f'SIT3_{k}_UK_{D}')
def doc(css, body): return f'<!doctype html><html><head><meta charset="utf-8"><style>{BASE}{css}</style></head><body>{body}</body></html>'
OLLIE = '<div class="ol"></div>'
OLCSS = ".ol{width:76px;height:76px;border-radius:50%;background:#111;display:flex;align-items:center;justify-content:center;gap:12px;flex:none}.ol:before,.ol:after{content:'';width:11px;height:25px;border-radius:6px;background:#fff}"

# 1 lichte WhatsApp-chat, zwarte tekststroken, rapportkaart die vervaagt
add('fadechat', doc(f'''body{{background:#efe7dd}}
.h{{height:150px;background:#f6f6f6;border-bottom:1px solid #d9d9d9;display:flex;align-items:center;padding:0 40px;gap:26px}}
.av{{width:92px;height:92px;border-radius:50%;background:#b9c4cc;color:#fff;font-weight:700;font-size:42px;display:flex;align-items:center;justify-content:center}}
.h b{{font-size:44px;color:#111;display:block}}.h small{{font-size:30px;color:#667}}
.st{{display:flex;flex-direction:column;align-items:center;gap:10px;margin:34px 0 26px}}.st span{{background:#000;color:#fff;font-weight:800;font-size:46px;line-height:1.15;padding:12px 22px 14px;letter-spacing:-.01em}}
.c{{padding:0 40px;display:flex;flex-direction:column;gap:18px}}
.d{{align-self:center;background:#fff;color:#54656f;font-size:28px;padding:8px 22px;border-radius:14px}}
.m{{max-width:820px;padding:22px 28px 16px;border-radius:24px;font-size:44px;line-height:1.24;color:#111;box-shadow:0 2px 3px rgba(0,0,0,.14);background:#d9fdd3;align-self:flex-end}}
.m i{{display:block;text-align:right;font-style:normal;font-size:26px;color:#53a6e0;margin-top:4px}}
.card{{align-self:flex-end;width:880px;background:#d9fdd3;border-radius:24px;padding:14px;box-shadow:0 2px 3px rgba(0,0,0,.14)}}
.in{{background:#fff;border-radius:16px;padding:40px 44px 0;height:668px;overflow:hidden;position:relative}}
.lb{{display:flex;align-items:center;gap:18px;font-weight:800;font-size:28px;letter-spacing:.08em;color:#6b6b6b;margin-bottom:22px}}{OLCSS}.ol{{transform:scale(.8);margin:-8px}}
h1{{font-family:Lora,Georgia,serif;font-weight:700;font-size:60px;line-height:1.1;color:#151515;margin-bottom:22px}}
.in p{{font-size:42px;line-height:1.36;color:#222}}.in p b{{background:#ffd95e;padding:0 6px;border-radius:6px}}
.fade{{position:absolute;left:0;right:0;bottom:0;height:230px;background:linear-gradient(180deg,rgba(255,255,255,0) 0%,rgba(255,255,255,.9) 45%,#fff 70%)}}
.pill{{position:absolute;left:50%;transform:translateX(-50%);bottom:34px;background:#111;color:#fff;font-weight:700;font-size:34px;padding:16px 36px;border-radius:50px;white-space:nowrap}}''',
 f'''<div class="h"><div class="av">M</div><div><b>Mason</b><small>online</small></div></div>
<div class="st"><span>8 months in. he only gets sweet</span><span>when i go quiet 💀</span></div>
<div class="c"><div class="d">Today</div><div class="m">ok so i put our whole chat in an ai<i>23:41 ✓✓</i></div>
<div class="card"><div class="in"><div class="lb">{OLLIE}OLLIE’S REPORT · PAGE 3</div><h1>His 10 sweetest messages</h1>
<p>I pulled Mason’s 10 sweetest messages from 8 months of chat and checked the 24 hours before each one.</p><p style="margin-top:20px"><b>All 10 times</b>, you had just done the same thing. And it isn’t what you think. What it says about how he feels is on the next page, together with the one message that</p>
<div class="fade"></div><div class="pill">Tap Learn More to read the rest</div></div></div></div>'''))

# 2 carrousel met één chat waarin ze hem het rapport laat zien
def chat2(cap, rows):
    rs = ''.join(f'<div class="m {a}"><span>{E(t)}</span><i>{tm}{" ✓✓" if a == "me" else ""}</i></div>' for a, t, tm in rows)
    return doc('''body{background:#2743d6;display:flex;flex-direction:column;justify-content:center;padding:0 64px;gap:34px}
.cap{font-size:56px;line-height:1.2;font-weight:700;color:#fff;letter-spacing:-.01em}
.c{background:#efe7dd;border-radius:34px;padding:34px 30px 40px;display:flex;flex-direction:column;gap:18px;box-shadow:0 18px 50px rgba(0,0,40,.35)}
.d{align-self:center;background:#fff;color:#54656f;font-size:28px;padding:8px 22px;border-radius:14px;margin-bottom:6px}
.m{max-width:780px;padding:22px 28px 16px;border-radius:24px;font-size:44px;line-height:1.24;color:#111;box-shadow:0 2px 3px rgba(0,0,0,.14)}
.m i{display:block;text-align:right;font-style:normal;font-size:26px;color:#7a8a8f;margin-top:4px}.m.me i{color:#53a6e0}
.th{background:#fff;align-self:flex-start}.me{background:#d9fdd3;align-self:flex-end}''',
        f'<div class="cap">{E(cap)}</div><div class="c"><div class="d">Today</div>{rs}</div>')
B = [("i sent him what Ollie wrote about us 😅", [('me', 'i let an AI read our whole chat', '22:04'), ('th', 'what 😅', '22:05'), ('me', 'ollie. he read all of it. all 8 months', '22:05'), ('th', 'and', '22:06')]),
     ("then came the number", [('me', 'he says one of us is 74% in love. the other one 26%', '22:07'), ('th', 'and who’s who', '22:07'), ('me', 'guess', '22:08'), ('th', 'you’re the 74?', '22:09')]),
     ("so i sent him the page 💀", [('me', 'read it yourself', '22:10'), ('th', '...', '22:13'), ('th', 'ok', '22:14'), ('th', 'did not see that coming', '22:14')]),
     ("and then this", [('th', 'does it say more about me', '22:16'), ('me', 'yes', '22:16'), ('th', 'can we talk tomorrow', '22:19'), ('me', 'yes ❤️', '22:19')])]
for i, (cap, rows) in enumerate(B): add(f'carB{i+1}_chat', chat2(cap, rows))
add('carB5_end', doc('''body{background:#2743d6;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:0 70px;text-align:center}
h1{font-family:'Anton',sans-serif;font-size:104px;line-height:1.08;text-transform:uppercase;letter-spacing:.5px;margin-bottom:50px;font-weight:400}h1 b{color:#ffd95e;font-weight:400}
.cs{display:flex;flex-wrap:wrap;gap:18px;justify-content:center;margin-bottom:64px}.cs span{background:#fff;color:#111;font-weight:700;font-size:38px;padding:14px 28px;border-radius:40px}.cs span:nth-child(even){background:rgba(0,0,0,.45);color:#fff}
.btn{background:#18b34a;color:#fff;font-weight:800;font-size:60px;padding:30px 60px;border-radius:26px;letter-spacing:-.01em;box-shadow:0 10px 40px rgba(0,0,0,.3)}
.s{font-size:38px;font-weight:600;margin-top:28px}.u{font-size:30px;color:rgba(255,255,255,.7);margin-top:14px}''',
 '''<h1>Which one of you is<br><b>the 74%</b>?</h1><div class="cs"><span>Who’s more in love?</span><span>What are we?</span><span>Is he serious?</span><span>What did I miss?</span></div>
<div class="btn">See your free preview</div><div class="s">Only pay if you love it ❤️</div><div class="u">whatolliethinks.com</div>'''))

# 3 bekentenis-post
P = ["My situationship (29M) and I (27F) have been “seeing where it goes” for 8 months. Every time I ask what we are, I get the same answer.",
     "Am I overthinking this?",
     "My friends say yes. My sister says “he’s just not a labels guy.” So I exported our whole WhatsApp chat and let Ollie read it (the site that reads your chat and tells you straight). First line of what he wrote:",
     "“He’s said ‘let’s see where it goes’ 21 times. Every single time, you had just…"]
ghost = '<div class="g"><i style="width:70%"></i><i style="width:48%"></i></div>'
add('confession', doc('''body{background:#e9ebee}
.g{background:#fff;height:84px;padding:20px 40px;filter:blur(3px);opacity:.75}.g i{display:block;height:20px;border-radius:10px;background:#d8dade;margin-bottom:16px}
.post{background:#fff;margin:14px 0;padding:44px 52px 0}
.hd{display:flex;align-items:center;gap:24px;margin-bottom:34px}.av{width:96px;height:96px;border-radius:50%;background:#c9ccd1;color:#fff;font-weight:700;font-size:38px;display:flex;align-items:center;justify-content:center}
.hd b{font-size:40px;color:#050505;display:block}.hd small{font-size:28px;color:#65676b}.dots{margin-left:auto;font-size:44px;color:#65676b;letter-spacing:3px}
.n{font-size:48px;color:#050505;margin-bottom:26px}p{font-size:43px;line-height:1.35;color:#050505;margin-bottom:26px}.mo{color:#65676b;font-weight:600}
.ac{display:flex;justify-content:space-around;border-top:2px solid #e4e6eb;padding:26px 0;margin-top:6px;font-size:32px;font-weight:600;color:#65676b}
.x{position:absolute;left:0;right:0;bottom:14px;text-align:center;font-size:21px;color:#8a8d91}''',
 f'''{ghost}<div class="post"><div class="hd"><div class="av">AC</div><div><b>Anonymous Confessions</b><small>2h · 🌐</small></div><div class="dots">···</div></div>
<div class="n">#4127</div>{''.join(f'<p>{E(x)}</p>' for x in P[:-1])}<p>{E(P[-1])} <span class="mo">See more</span></p>
<div class="ac"><span>👍 Like</span><span>💬 Comment</span><span>↪ Share</span></div></div>{ghost}<div class="x">{E(NOTE)}</div>'''))

# 4 roddelblad-kaart
add('revealed', doc(f'''body{{background:#000}}img{{position:absolute;inset:0;width:1080px;height:1350px;object-fit:cover}}
.tag{{position:absolute;top:70px;left:50%;transform:translateX(-50%);background:#d62828;color:#fff;font-weight:900;font-size:58px;letter-spacing:.06em;padding:10px 34px}}
.hh{{position:absolute;top:186px;left:70px;right:70px;background:#fff;color:#111;font-family:'Anton','Arial Narrow',sans-serif;font-size:84px;line-height:1.1;text-transform:uppercase;text-align:center;padding:26px 30px;letter-spacing:.5px}}
{OLCSS}.ol{{position:absolute;right:60px;bottom:150px;width:190px;height:190px;border:8px solid #fff;gap:30px}}.ol:before,.ol:after{{width:27px;height:62px;border-radius:14px}}
.s{{position:absolute;left:0;right:0;bottom:0;background:rgba(0,0,0,.78);color:#fff;font-weight:700;font-size:34px;line-height:1.3;text-align:center;padding:22px 20px}}''',
 f'''<img src="file://{FOTO}/lupe.png"><div class="tag">REVEALED</div><div class="hh">The 9 hints he dropped in 8 months. She caught 1.</div>{OLLIE}<div class="s">{E(CTA)}<br>{E(FOOT)}</div>'''))

# 5 notitielijst in donkere telefoon
NI = ["he’s said “miss you” 31 times. 29 of them after 11pm",
      "according to the chat we’re in the “talking stage”. it’s month 8",
      "it found the week things changed. i would have guessed a different month",
      "it counted the other names in our chat. one of them came up 14 times since september",
      "the ai asked: “does he know you call this a relationship?”"]
add('darknotes', doc('''body{background:#000;color:#fff;padding:0 70px}
.sb{display:flex;justify-content:space-between;align-items:center;padding:34px 6px 0;font-weight:600;font-size:32px}.sb span:last-child{font-size:26px;letter-spacing:2px}
.nav{display:flex;justify-content:space-between;align-items:center;color:#e5b93c;font-size:38px;margin:30px 0 26px}.nav b{font-weight:500}
.dt{text-align:center;color:#8e8e93;font-size:27px;margin-bottom:26px}
h1{font-size:66px;line-height:1.12;font-weight:800;letter-spacing:-.02em;margin-bottom:38px}
li{list-style:none;position:relative;padding-left:48px;font-size:44px;line-height:1.3;margin-bottom:26px;color:#f2f2f7}li:before{content:'–';position:absolute;left:0;color:#8e8e93}
.e{font-size:44px;line-height:1.3;margin-top:36px;color:#f2f2f7}.e i{display:inline-block;width:4px;height:44px;background:#e5b93c;vertical-align:-8px;margin-left:4px}''',
 f'''<div class="sb"><span>00:41</span><span>●●●● 5G ▮</span></div><div class="nav"><b>‹ Notes</b><b>Done</b></div><div class="dt">29 November 2026 at 00:41</div>
<h1>things i never noticed until an ai read 8 months of chat with my situationship</h1><ul>{''.join(f'<li>{E(x)}</li>' for x in NI)}</ul><div class="e" id="end">he didn’t. i asked him on saturday<i></i></div>'''))

# 6 strip in twee plaatjes
add('strip', doc(f'''body{{background:#17181c}}img{{position:absolute;inset:0;width:1080px;height:1350px;object-fit:fill}}
.c{{position:absolute;left:0;right:0;text-align:center;color:#fff;font-weight:800;letter-spacing:.14em;text-transform:uppercase;font-size:46px}}
.f{{position:absolute;left:0;right:0;bottom:14px;text-align:center;color:#e3e5ea;font-weight:600;font-size:27px}}''',
 f'''<img src="file://{FOTO}/strip.png"><div class="c" style="top:578px">Text first.</div><div class="c" style="top:1222px">Now you’re “desperate”.</div>
<div class="f">Ollie counted what he sends after you go quiet for 3 days. Want to see it?</div>'''))

# 7 redactionele portretfoto met titel
add('editorial', doc(f'''body{{background:#000}}img{{position:absolute;inset:0;width:1080px;height:1350px;object-fit:cover;filter:brightness(1.08) contrast(1.04)}}
.g{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,0) 26%,rgba(0,0,0,0) 46%,rgba(0,0,0,.88) 78%,#000 100%)}}
.k{{position:absolute;top:56px;left:70px;right:70px;display:flex;justify-content:space-between;color:#fff;font-size:26px;font-weight:600;letter-spacing:.22em;text-transform:uppercase;border-bottom:2px solid rgba(255,255,255,.6);padding-bottom:18px}}
h1{{position:absolute;left:70px;right:70px;bottom:290px;font-family:Lora,Georgia,serif;font-weight:500;font-size:112px;line-height:1.02;color:#fff;letter-spacing:-.02em}}h1 em{{font-style:italic;color:#ffd95e}}
.s{{position:absolute;left:70px;right:70px;bottom:60px;color:#fff;font-size:36px;line-height:1.34}}.s b{{display:block;font-weight:800;margin-top:10px}}''',
 f'''<img src="file://{FOTO}/donker.png"><div class="g"></div><div class="k"><span>What Ollie Thinks</span><span>8 months · 6,412 messages</span></div>
<h1>What if the problem was <em>never him?</em></h1><div class="s">Ollie read their whole chat and split the blame in percentages.<b>{E(CTA)}<br>{E(FOOT)}</b></div>'''))

# 8 match score-kaart uit het rapport
SUB = [('Chemistry', 81), ('Humour', 77), ('Values', 63), ('Communication', 31)]
assert round(sum(v for _, v in SUB) / 4) == 63
rows = ''.join(f'<div class="r{" lo" if v < 50 else ""}"><span>{n}</span><div class="bar"><i style="width:{v}%"></i></div><b>{v}</b></div>' for n, v in SUB)
add('score', doc(f'''body{{background:#f3efe6;padding:64px 64px 0;color:#151515}}
.t{{font-family:Lora,Georgia,serif;font-weight:700;font-size:72px;line-height:1.1;letter-spacing:-.01em;margin-bottom:44px}}
.card{{background:#12603d;border-radius:44px;padding:44px 50px 46px;color:#fff;box-shadow:0 18px 50px rgba(10,60,35,.28)}}
.lb{{display:flex;align-items:center;gap:16px;font-weight:800;font-size:27px;letter-spacing:.12em;color:#bfe7cf;margin-bottom:26px}}{OLCSS}.ol{{transform:scale(.72);margin:-10px;background:#fff}}.ol:before,.ol:after{{background:#12603d}}
.top{{display:flex;align-items:center;gap:44px;margin-bottom:34px}}.ring{{width:250px;height:250px;flex:none;position:relative}}.ring div{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;font-weight:800;font-size:100px;line-height:1}}.ring small{{font-size:28px;font-weight:600;color:#bfe7cf;margin-top:4px}}
.top p{{font-size:42px;line-height:1.26;font-weight:600}}.top p em{{font-style:normal;color:#ffd95e}}
.r{{display:flex;align-items:center;gap:22px;font-size:40px;font-weight:600;margin-top:28px}}.r span{{width:310px}}.bar{{flex:1;height:22px;border-radius:11px;background:rgba(255,255,255,.18);overflow:hidden}}.bar i{{display:block;height:100%;border-radius:11px;background:#7fe3a6}}.r b{{width:64px;text-align:right;font-weight:800}}
.lo span,.lo b{{color:#ffd95e}}.lo .bar i{{background:#ffd95e}}
.u{{font-size:50px;line-height:1.24;font-weight:800;margin-top:50px;letter-spacing:-.01em}}.u mark{{background:#ffd95e;padding:0 8px;border-radius:8px}}
.f{{position:absolute;left:64px;right:64px;bottom:54px;font-size:36px;font-weight:600;color:#333}}.f b{{font-weight:800;color:#151515}}''',
 f'''<div class="t">8 months. 6,412 messages. Ollie gave them one score.</div>
<div class="card"><div class="lb">{OLLIE}MATCH SCORE</div><div class="top"><div class="ring"><svg width="250" height="250" viewBox="0 0 250 250"><circle cx="125" cy="125" r="108" fill="none" stroke="rgba(255,255,255,.18)" stroke-width="22"/><circle cx="125" cy="125" r="108" fill="none" stroke="#7fe3a6" stroke-width="22" stroke-linecap="round" stroke-dasharray="{0.63*2*3.14159*108:.1f} 999" transform="rotate(-90 125 125)"/></svg><div>63<small>out of 100</small></div></div>
<p>Most couples Ollie reads score <em>58</em>. So why isn’t it official?</p></div>{rows}</div>
<div class="u">One of these four is <mark>the reason.</mark> Ollie shows you which messages.</div>
<div class="f"><b>{E(CTA)}</b><br>{E(FOOT)}</div>'''))

# 9 donkere foto, verhaal in de tekst boven de ad
add('photo_night', doc('body{background:#000}img{width:1080px;height:1350px;object-fit:cover;display:block}', f'<img src="file://{FOTO}/nacht.png">'))

# 10 lockscreen met foto als achtergrond (start zaterdag 12 december)
add('lock', doc(f'''body{{background:#000;color:#fff}}img{{position:absolute;inset:-30px;width:1140px;height:1410px;object-fit:cover;filter:blur(7px) brightness(.62) saturate(1.1)}}
.w{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center}}
.dt{{margin-top:120px;font-size:44px;font-weight:600;opacity:.95}}.tm{{font-size:250px;font-weight:300;line-height:1;letter-spacing:-.03em;margin-top:6px}}
.ns{{position:absolute;left:44px;right:44px;top:560px;display:flex;flex-direction:column;gap:18px}}
.n{{background:rgba(245,245,245,.24);backdrop-filter:blur(30px);border-radius:40px;padding:30px 34px;display:flex;gap:26px;align-items:flex-start}}
.ic{{width:92px;height:92px;border-radius:22px;flex:none;display:flex;align-items:center;justify-content:center;font-size:50px}}.wa{{background:#25d366}}{OLCSS}.ol{{width:92px;height:92px;border-radius:22px;gap:14px}}.ol:before,.ol:after{{width:13px;height:30px}}
.n b{{font-size:38px;display:block;margin-bottom:6px}}.n p{{font-size:38px;line-height:1.28}}.n small{{margin-left:auto;font-size:30px;opacity:.75;white-space:nowrap}}.tx{{flex:1}}.hd{{display:flex}}
.bt{{position:absolute;left:0;right:0;bottom:70px;text-align:center;font-size:36px;font-weight:700}}''',
 f'''<img src="file://{FOTO}/bar.png"><div class="w"><div class="dt">Saturday 12 December</div><div class="tm">01:14</div></div>
<div class="ns"><div class="n"><div class="ic wa">💬</div><div class="tx"><div class="hd"><b>Him</b><small>2m ago</small></div><p>miss you x</p></div></div>
<div class="n">{OLLIE}<div class="tx"><div class="hd"><b>Ollie</b><small>now</small></div><p>I’ve read all 8 months. I’ve worked out the odds that you two are still together in 6 months. It’s a number. Want to see it?</p></div></div></div>
<div class="bt">{E(FOOT)} · whatolliethinks.com</div>'''))

from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        p = await b.new_page(viewport=dict(width=1080, height=1350), device_scale_factor=1)
        for k in ORDER:
            f = f'{OUT}/{k}.html'; open(f, 'w').write(J[k])
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
            ov = await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth]")
            bot = await p.evaluate("Math.max(...[...document.body.querySelectorAll('*:not(img):not(.fade):not(.g)')].map(e=>e.getBoundingClientRect().bottom))")
            if ov != [1350, 1080] or bot > 1350: print('LET OP', k, ov, bot)
            await p.screenshot(path=f'{DEST}/{k}.png')
        print('klaar', len(ORDER)); await b.close()
asyncio.run(main())

# UK RELATIE2 "lang samen" en UK EX2 "uit het niets" (13-12-2026): twee statics-sets in vormen die wij nog niet draaiden.
# Bron van de vormen: claude/vormenbank.md (inventaris What Brandon Thinks, 12-12). Per ad is alleen de opbouw (het skelet) overgenomen;
# namen, verhaal, cijfers en zinnen zijn van ons. Native vormen hebben geen logo, knop of voettekst in beeld.
#   REL 01 rapportpagina-carrousel (V02, EN 198)   02 lange chat-carrousel (V04, EN 74)   03 notitielijst (golf 4-12, EN 206)
#       04 tekstkaart kleurverloop (EN 214)         05 threads-post met oordeel (V08, EN 254) 06 sfeerfoto met een zin (V07, EN 195)
#       07 papieren document: MOT (V10, EN 166)     08 cartoon (V11, EN 161)               09 illustratie met zin (EN 148)
#       10 getekend tweeluik toen / nu (V01)
#   EX  01 rapportpagina-carrousel (EN 125)         02 zwarte brief-carrousel (V03, EN 95) 03 notitielijst donker (EN 164)
#       04 tekstkaart kleurverloop (EN 123)         05 threads-post met oordeel (EN 213)   06 sfeerfoto met een zin (EN 204)
#       07 getekend tweeluik (V01, EN 141)          08 gemarkeerde zin in chat (V14, EN 145) 09 zoek in je chat (V16, EN 173)
#       10 papieren document: exit interview (V10)
# Draaien: python3 gen.py   (png's naar ../../2026-12-13-rel-ex-uk/<SET>/, html naar ./out)
import html, os, base64, asyncio
from PIL import Image
from playwright.async_api import async_playwright
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
DEST = os.path.join(REPO, '2026-12-13-rel-ex-uk'); FOTO = os.path.join(DEST, 'foto')
SETS = {'REL': 'UK-RELATIE2_lang-samen', 'EX': 'UK-EX2_uit-het-niets'}
for s in SETS.values(): os.makedirs(os.path.join(DEST, s), exist_ok=True)

def f64(name): return base64.b64encode(open(os.path.join(HERE, 'fonts', name), 'rb').read()).decode()
def face(fam, w, st, name): return f"@font-face{{font-family:{fam};font-weight:{w};font-style:{st};src:url(data:font/woff2;base64,{f64(name)})}}"
FONTS = ''.join([
 face('Inter', 400, 'normal', 'inter-latin-400-normal.woff2'), face('Inter', 500, 'normal', 'inter-latin-500-normal.woff2'),
 face('Inter', 600, 'normal', 'inter-latin-600-normal.woff2'), face('Inter', 700, 'normal', 'inter-latin-700-normal.woff2'),
 face('Inter', 800, 'normal', 'inter-latin-800-normal.woff2'),
 face('Gara', 400, 'normal', 'eb-garamond-latin-400-normal.woff2'), face('Gara', 400, 'italic', 'eb-garamond-latin-400-italic.woff2'),
 face('Gara', 500, 'normal', 'eb-garamond-latin-500-normal.woff2'),
 face('Hand', 500, 'normal', 'caveat-latin-500-normal.woff2'), face('Hand', 700, 'normal', 'caveat-latin-700-normal.woff2'),
 face('Bebas', 400, 'normal', 'bebas-neue-latin-400-normal.woff2'),
 face('Type', 400, 'normal', 'courier-prime-latin-400-normal.woff2'), face('Type', 700, 'normal', 'courier-prime-latin-700-normal.woff2'),
])
BASE = FONTS + "*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;font-family:'Inter','Noto Color Emoji',sans-serif;-webkit-font-smoothing:antialiased}body{position:relative;overflow:hidden}"
def img(name): return 'file://' + os.path.join(FOTO, name)
JOBS = []   # (set, filename zonder extensie, html, hoogte of None=1350, slices)
def add(s, name, css, body, h=1350, slices=0):
    JOBS.append((s, name, f'<!doctype html><html><head><meta charset="utf-8"><style>{BASE}body{{height:{h}px}}{css}</style></head><body>{body}</body></html>', h, slices))

# Ollie zoals op de site: witte bal, twee donkere ovale ogen, roze wangen
OL = lambda d: f'<span class="ol" style="width:{d}px;height:{d}px"><i></i><i></i></span>'
OLCSS = ".ol{display:inline-flex;flex:none;border-radius:50%;background:#fff;border:2px solid #d9d2c6;align-items:center;justify-content:center;gap:16%;position:relative;vertical-align:middle}.ol i{width:13%;height:30%;border-radius:50%;background:#1d1a17;display:block;margin-top:-6%}.ol:before,.ol:after{content:'';position:absolute;bottom:26%;width:16%;height:10%;border-radius:50%;background:#f6a9b4}.ol:before{left:14%}.ol:after{right:14%}"
HL = lambda t: t.replace('[', '<mark>').replace(']', '</mark>')
TICK = '<svg width="34" height="22" viewBox="0 0 34 22"><path d="M2 12l6 6L20 4M14 18l1 1L28 4" fill="none" stroke="#53bdeb" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'

# ---------- vorm: rapportpagina-carrousel (7 kaarten) ----------
def report(s, nn, th, cover, sub, title, intro, pages, share):
    bg, ink, soft, rule, hl, mebub, hebub = th
    css = OLCSS + f'''body{{background:{bg};color:{ink}}}
.top{{position:absolute;left:96px;right:96px;top:84px;display:flex;align-items:center;gap:20px;font-weight:700;font-size:30px}}.top em{{margin-left:auto;font-style:normal;font-weight:500;color:{soft};font-size:28px;letter-spacing:.04em}}
.w{{position:absolute;left:96px;right:96px;top:170px;bottom:90px;display:flex;flex-direction:column;justify-content:center}}
.sub{{font-family:Gara,serif;font-style:italic;font-size:40px;color:{soft};margin-bottom:22px}}
h1{{font-family:Gara,serif;font-weight:500;font-size:112px;line-height:1.02;letter-spacing:-.015em}}
.num{{font-family:Gara,serif;font-style:italic;font-size:40px;color:{soft};margin-bottom:6px}}
h2{{font-family:Gara,serif;font-weight:500;font-size:84px;line-height:1.05;letter-spacing:-.01em}}
.r{{width:110px;height:3px;background:{rule};margin:40px 0 44px}}
p{{font-size:42px;line-height:1.46;margin-bottom:34px}}p.s{{font-size:38px}}
mark{{background:{hl};color:#1d1a17;padding:2px 4px;box-decoration-break:clone;-webkit-box-decoration-break:clone}}
.b{{max-width:700px;border-radius:26px;padding:22px 28px 26px;font-size:38px;line-height:1.36;margin-bottom:30px;color:#1d1a17}}.b small{{display:block;font-size:26px;font-weight:600;opacity:.6;margin-bottom:6px}}
.me{{background:{mebub};align-self:flex-end}}.he{{background:{hebub};align-self:flex-start;box-shadow:0 1px 2px rgba(0,0,0,.12)}}'''
    head = lambda i: f'<div class="top">{OL(56)}Ollie’s report<em>{i}/5</em></div>'
    pre = f'{s}_{SETS[s]}_{nn}_rapportpagina'
    # kaart 1: omslagfoto
    add(s, pre + '_k1', '''body{background:#000}img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.c{position:absolute;left:0;right:0;top:92px;display:flex;flex-direction:column;align-items:center;gap:0}
.c span{background:#fff;color:#111;font-weight:700;font-size:58px;line-height:1.18;padding:10px 26px 14px;border-radius:18px;margin-top:-6px}''',
        f'<img src="{img(cover[0])}"><div class="c">' + ''.join(f'<span>{E(l)}</span>' for l in cover[1]) + '</div>')
    add(s, pre + '_k2', css, head(1) + f'<div class="w"><div class="sub">{E(sub)}</div><h1>{title}</h1><div class="r"></div>' + ''.join(f'<p class="s">{HL(E(x))}</p>' for x in intro) + '</div>')
    for i, (num, h2, blocks) in enumerate(pages):
        inner = ''
        for b in blocks:
            if isinstance(b, tuple): inner += f'<div class="b {b[0]}"><small>{E(b[1])}</small>{E(b[2])}</div>'
            else: inner += f'<p>{HL(E(b))}</p>'
        add(s, f'{pre}_k{i + 3}', css + ('p{font-size:39px;margin-bottom:26px}.r{margin:30px 0 34px}.b{margin-bottom:24px}' if any(isinstance(b, tuple) for b in blocks) else ''), head(i + 2) + f'<div class="w"><div class="num">{num}</div><h2>{E(h2)}</h2><div class="r"></div>{inner}</div>')
    # kaart 7: ze stuurt het rapport door
    who, av, clock, t0, replies = share
    rep = ''.join(f'<div class="m in">{E(t)}<i>{tm}</i></div>' for t, tm in replies)
    add(s, pre + '_k7', WA + f'''.card{{align-self:flex-end;width:760px;border-radius:26px;overflow:hidden;background:#d9fdd3;padding:10px;box-shadow:0 2px 3px rgba(0,0,0,.14)}}
.card .pg{{background:{bg};color:{ink};border-radius:18px 18px 0 0;padding:44px 40px 40px}}.card .pg em{{font-family:Gara,serif;font-size:28px;color:{soft};display:block;margin-bottom:10px}}.card .pg b{{font-family:Gara,serif;font-weight:500;font-size:54px;line-height:1.05;display:block}}
.card .ft{{background:#15110d;color:#fff;border-radius:0 0 18px 18px;padding:22px 28px;display:flex;align-items:center;gap:18px;font-weight:700;font-size:30px;position:relative}}.card .ft small{{display:block;font-weight:400;font-size:24px;color:#bdb6aa}}.card .ft i{{position:absolute;right:22px;bottom:14px;font-style:normal;font-size:24px;color:#bdb6aa;display:flex;gap:6px;align-items:center}}''' + OLCSS,
        wa_head(who, av, clock) + f'<div class="c"><div class="m out">I’m sending you Ollie’s report.<i>{t0} {TICK}</i></div><div class="card"><div class="pg"><em>{E(sub)}</em><b>{title}</b></div><div class="ft">{OL(54)}<span>Ollie’s report<small>whatolliethinks.com</small></span><i>{t0} {TICK}</i></div></div>{rep}</div>')

# ---------- WhatsApp licht ----------
WA = '''body{background:#efe7dd}
.sb{height:96px;background:#f6f6f6;display:flex;align-items:flex-end;justify-content:space-between;padding:0 64px 6px;font-weight:700;font-size:38px;color:#111}.sb span{font-size:30px;letter-spacing:6px}
.h{height:150px;background:#f6f6f6;border-bottom:1px solid #d9d9d9;display:flex;align-items:center;padding:0 36px;gap:24px}
.bk{font-size:64px;color:#111;font-weight:400;margin-right:6px;line-height:1}
.av{width:96px;height:96px;border-radius:50%;object-fit:cover;background:#b9c4cc}
.h b{font-size:44px;color:#111;display:block}.h small{font-size:30px;color:#667}
.c{padding:34px 36px;display:flex;flex-direction:column;gap:20px}
.d{align-self:center;background:#fff;color:#54656f;font-size:28px;padding:8px 22px;border-radius:14px;margin-bottom:6px}
.m{max-width:800px;padding:20px 26px 16px;border-radius:24px;font-size:44px;line-height:1.24;color:#111;box-shadow:0 2px 3px rgba(0,0,0,.14)}
.m i{font-style:normal;font-size:26px;color:#667781;float:right;margin:18px 0 0 22px;display:flex;gap:6px;align-items:center}
.out{background:#d9fdd3;align-self:flex-end}.in{background:#fff;align-self:flex-start}
.q{max-width:820px;background:#111;color:#fff;border-radius:26px;padding:30px 34px 24px;font-size:42px;line-height:1.3;align-self:flex-end;box-shadow:0 2px 3px rgba(0,0,0,.2)}.q p{margin-bottom:22px}.q mark{background:#ffd23f;color:#111;padding:2px 4px;box-decoration-break:clone;-webkit-box-decoration-break:clone}.q i{font-style:normal;font-size:26px;color:#aaa;display:flex;justify-content:flex-end;gap:6px;align-items:center}
.lk{align-self:flex-end;width:760px;background:#d9fdd3;border-radius:24px;padding:10px;box-shadow:0 2px 3px rgba(0,0,0,.14)}.lk .t{background:#111;color:#fff;border-radius:16px 16px 0 0;padding:44px 40px 50px}.lk .t small{display:flex;align-items:center;gap:14px;font-size:26px;font-weight:600;margin-bottom:22px}.lk .t b{font-size:40px;line-height:1.18;display:block}
.lk .u{background:#c8efc0;border-radius:0 0 16px 16px;padding:20px 26px;font-size:34px;font-weight:700;line-height:1.2}.lk .u small{display:block;font-weight:400;font-size:28px;color:#5b6b5a;margin-top:6px}.lk .x{font-size:40px;padding:16px 16px 6px}.lk i{font-style:normal;font-size:26px;color:#667781;float:right;display:flex;gap:6px;align-items:center}'''
def wa_head(who, av, clock=None):
    sb = f'<div class="sb">{clock}<span>●●● ▮</span></div>' if clock else ''
    return f'{sb}<div class="h"><span class="bk">‹</span><img class="av" src="{img(av)}"><div><b>{who}</b><small>online</small></div></div>'
def chat_rows(rows):
    o = ''
    for r in rows:
        k = r[0]
        if k == 'd': o += f'<div class="d">{E(r[1])}</div>'
        elif k in ('in', 'out'): o += f'<div class="m {k}">{E(r[1])}<i>{r[2]}{" " + TICK if k == "out" else ""}</i></div>'
        elif k == 'q': o += '<div class="q">' + ''.join(f'<p>{HL(E(p))}</p>' for p in r[1]) + f'<i>{r[2]} {TICK}</i></div>'
        elif k == 'lk': o += f'<div class="lk"><div class="t"><small>{OL(44)}Ollie’s report</small><b>{E(r[1])}</b></div><div class="u">{E(r[1])}<small>🔗 whatolliethinks.com</small></div><div class="x">whatolliethinks.com<i>{r[2]} {TICK}</i></div></div>'
    return o

# ---------- overige vormen ----------
def notes(s, nn, date, title, lines, close, dark=False):
    bg, ink, soft = ('#1c1c1e', '#fff', '#8e8e93') if dark else ('#fff', '#1c1c1e', '#8a8a8e')
    add(s, f'{s}_{SETS[s]}_{nn}_notitielijst', f'''body{{background:{bg};color:{ink}}}.w{{position:absolute;left:84px;right:84px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center}}
.dt{{text-align:center;color:{soft};font-size:34px;margin-bottom:34px}}h1{{font-size:74px;line-height:1.14;font-weight:700;letter-spacing:-.015em;margin-bottom:52px}}
p{{font-size:44px;line-height:1.36;margin-bottom:14px}}p.z{{margin-top:44px}}.cu{{display:inline-block;width:4px;height:50px;background:#e6a700;vertical-align:-8px;margin-left:4px}}''',
        f'<div class="w"><div class="dt">{E(date)}</div><h1>{E(title)}</h1>' + ''.join(f'<p>- {E(l)}</p>' for l in lines) + f'<p class="z">{E(close)}<span class="cu"></span></p></div>')
def gradient(s, nn, grad, top, punch):
    add(s, f'{s}_{SETS[s]}_{nn}_tekstkaart', f'''body{{background:{grad};color:#fff;text-align:center;font-weight:700}}.w{{position:absolute;left:110px;right:110px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;gap:90px;text-shadow:0 2px 14px rgba(0,0,0,.12)}}
.a{{font-size:64px;line-height:1.24}}.b{{font-size:84px;line-height:1.14;font-weight:800}}''', f'<div class="w"><div class="a">{top}</div><div class="b">{punch}</div></div>')
def threads(s, nn, clock, user, av, post, kicker, big, small, lines, bold, counts, replies):
    ic = lambda p: f'<svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="#111" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'
    HEART = ic('<path d="M12 20s-7-4.4-7-9.6A4 4 0 0 1 12 8a4 4 0 0 1 7 2.4C19 15.6 12 20 12 20z"/>'); COM = ic('<path d="M20 11.5a8 8 0 0 1-11.6 7.1L4 20l1.4-4.2A8 8 0 1 1 20 11.5z"/>')
    REP = ic('<path d="M17 2l3 3-3 3M4 11V9a4 4 0 0 1 4-4h12M7 22l-3-3 3-3M20 13v2a4 4 0 0 1-4 4H4"/>'); SEND = ic('<path d="M21 3L10 14M21 3l-7 18-4-7-7-4z"/>')
    rp = ''.join(f'<div class="rp"><img src="{img(a)}"><div><b>{u} <span>{t}</span></b><p>{E(x)}</p><div class="ac">{HEART}<em>{n}</em>{COM}{REP}{SEND}</div></div></div>' for u, a, t, x, n in replies)
    add(s, f'{s}_{SETS[s]}_{nn}_threads-post', f'''body{{background:#fff;color:#111}}
.sb{{height:84px;display:flex;align-items:flex-end;justify-content:space-between;padding:0 64px 6px;font-weight:700;font-size:38px}}.sb span{{font-size:30px;letter-spacing:6px}}
.hd{{height:96px;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:40px;position:relative}}.hd:before{{content:'‹';position:absolute;left:48px;font-size:70px;font-weight:400;top:8px}}.hd:after{{content:'···';position:absolute;right:48px;font-size:44px;letter-spacing:2px}}
.p{{padding:14px 56px 0;zoom:.84}}.rp{{zoom:.84}}.u{{display:flex;align-items:center;gap:22px;font-weight:700;font-size:36px}}.u img{{width:84px;height:84px;border-radius:50%;object-fit:cover}}.u span{{font-weight:400;color:#999}}
.tx{{font-size:36px;line-height:1.36;margin:16px 0 20px}}
.cd{{border:2px solid #e6e6e6;border-radius:28px;padding:26px 32px 30px}}.cd .s{{display:flex;align-items:center;gap:14px;font-weight:700;font-size:28px;margin-bottom:22px}}.cd .k{{font-size:28px;color:#666;margin-bottom:8px}}
.cd .big{{font-weight:800;font-size:112px;line-height:1.02;letter-spacing:-.02em}}.cd .big mark,.cd .sm mark{{background:#ffe066;color:#111;padding:0 10px}}.cd .sm{{font-weight:800;font-size:60px;margin:10px 0 24px}}
.cd p{{font-size:32px;line-height:1.36}}.cd .bd{{font-weight:800;font-size:34px;margin-top:22px;padding-top:20px;border-top:2px solid #eee}}
.ac{{display:flex;align-items:center;gap:14px;margin:22px 0 4px;font-size:30px;color:#444}}.ac em{{font-style:normal;margin-right:26px}}.ac svg{{flex:none}}
.rp{{display:flex;gap:22px;padding:18px 66px 0;border-top:2px solid #f0f0f0;margin-top:16px}}.rp img{{width:72px;height:72px;border-radius:50%;object-fit:cover}}.rp b{{font-size:32px}}.rp b span{{font-weight:400;color:#999}}.rp p{{font-size:34px;line-height:1.3;margin-top:4px}}.rp .ac{{margin:12px 0 0}}
.in{{position:absolute;left:44px;right:44px;bottom:44px;height:96px;border-radius:48px;background:#f3f3f3;display:flex;align-items:center;padding:0 36px;font-size:34px;color:#999}}''' + OLCSS,
        f'<div class="sb">{clock}<span>●●● ▮</span></div><div class="hd">Thread</div><div class="p"><div class="u"><img src="{img(av)}">{user} <span>3h</span></div><div class="tx">{post}</div>'
        f'<div class="cd"><div class="s">{OL(44)}WhatOllieThinks.com</div><div class="k">{E(kicker)}</div><div class="big"><mark>{E(big)}</mark></div><div class="sm"><mark>{E(small)}</mark></div>' + ''.join(f'<p>{E(l)}</p>' for l in lines) + f'<div class="bd">{E(bold)}</div></div>'
        f'<div class="ac">{HEART}<em>{counts[0]}</em>{COM}<em>{counts[1]}</em>{REP}<em>{counts[2]}</em>{SEND}</div></div>{rp}')
def mood(s, nn, photo, lines, top=880):
    add(s, f'{s}_{SETS[s]}_{nn}_sfeerfoto', f'''body{{background:#000}}img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.c{{position:absolute;left:120px;right:120px;top:{top}px;background:rgba(0,0,0,.82);border-radius:26px;padding:34px 40px 40px;color:#fff;font-weight:600;font-size:60px;line-height:1.22;text-align:center}}''',
        f'<img src="{img(photo)}"><div class="c">{"<br>".join(E(l) for l in lines)}</div>')
def twopanel(s, nn, a, b):
    add(s, f'{s}_{SETS[s]}_{nn}_getekend-tweeluik', '''body{background:#111}.p{position:absolute;left:0;width:1080px;height:672px;overflow:hidden}.p img{width:100%;height:100%;object-fit:cover}
.p:after{content:'';position:absolute;left:0;right:0;bottom:0;height:300px;background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.72))}
.p span{position:absolute;left:40px;right:40px;bottom:44px;z-index:2;text-align:center;color:#fff;font-weight:700;font-size:54px;letter-spacing:.12em;line-height:1.24;text-shadow:0 2px 10px rgba(0,0,0,.8)}''',
        f'<div class="p" style="top:0"><img src="{img(a[0])}"><span>{a[1]}</span></div><div class="p" style="top:678px"><img src="{img(b[0])}"><span>{b[1]}</span></div>')
PAPER = '''body{background:#6b4a2f}.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.pp{position:absolute;left:120px;top:74px;width:840px;height:1200px;background:#fbfaf6;transform:rotate(-1.6deg);box-shadow:0 30px 60px rgba(0,0,0,.45),0 2px 6px rgba(0,0,0,.3);padding:52px 56px;font-family:Type,monospace;color:#1b1b1b}
.pp h1{font-family:Inter,sans-serif;font-weight:800;font-size:68px;letter-spacing:.06em;border-bottom:5px solid #1b1b1b;padding-bottom:10px;margin-bottom:18px}
.g{display:grid;grid-template-columns:1.3fr 1fr;border:2px solid #1b1b1b;margin-bottom:24px}.g div{padding:10px 14px 12px;border:1px solid #1b1b1b;font-size:27px;font-weight:700;line-height:1.2}.g small{display:block;font-size:16px;letter-spacing:.14em;font-weight:400;margin-bottom:4px}
.st{background:#1b1b1b;color:#fff;text-align:center;font-family:Inter,sans-serif;font-weight:800;font-size:var(--st,92px);letter-spacing:.06em;line-height:1;padding:20px 0 6px;width:var(--sw,520px);margin:0 auto 22px}.st small{display:block;font-family:Gara,serif;font-style:italic;font-weight:400;font-size:36px;letter-spacing:0;padding:4px 0 10px}
.hh{font-family:Inter,sans-serif;font-weight:700;font-size:30px;margin:0 0 12px}
ol{list-style:none}li{display:flex;gap:18px;font-size:24px;line-height:1.28;margin-bottom:11px;padding-bottom:10px;border-bottom:1px solid #cfcabf}li b{font-size:28px}
.dd{font-family:Inter,sans-serif;font-weight:700;font-size:30px;border-top:3px solid #1b1b1b;padding-top:14px;margin-top:6px}.dd span{font-weight:400}
.nt{border:2px solid #1b1b1b;margin-top:22px;padding:12px 18px 16px}.nt small{font-size:16px;letter-spacing:.14em;display:block;margin-bottom:6px}
.nt p{font-family:Hand,cursive;font-weight:500;font-size:37px;line-height:1.04;color:#1f3fa8}.nt mark{background:#ffe566;color:#1f3fa8;padding:0 4px}'''
def paper(s, nn, slug, title, grid, stamp, sub, head, items, dd, note, var=''):
    add(s, f'{s}_{SETS[s]}_{nn}_{slug}', PAPER + var,
        f'<img class="bg" src="{img("hout.jpg")}"><div class="pp"><h1>{E(title)}</h1><div class="g">' + ''.join(f'<div><small>{E(k)}</small>{E(v)}</div>' for k, v in grid) + '</div>'
        f'<div class="st">{E(stamp)}<small>{E(sub)}</small></div><div class="hh">{E(head)}</div><ol>' + ''.join(f'<li><b>{i + 1}.</b><span>{E(t)}</span></li>' for i, t in enumerate(items)) + '</ol>'
        f'<div class="dd">{dd}</div><div class="nt"><small>{E(note[0])}</small><p>{HL(E(note[1]))}</p></div></div>')

GOLD = ('#f7f2ea', '#1d1a17', '#8c8377', '#1d1a17', '#ffd48a', '#d9fdd3', '#fff')
ROSE = ('#f6e9e7', '#231a1a', '#9a7f7d', '#231a1a', '#ffd48a', '#d9fdd3', '#fff')

# =====================================================================================
# SET 1  UK RELATIE2 "lang samen": getrouwd of lang samen, zij regelt alles, "zijn we huisgenoten geworden?"
# =====================================================================================
report('REL', '01', GOLD, ('cover_rel.jpg', ['i had an AI read 14 years of', 'messages with my husband']),
    'Hannah & Rob · fourteen years of messages', 'Fourteen Years of “Leave It With Me”',
    ['Hi Hannah, it’s Ollie. I’ve read all 41,206 messages between you and Rob. Fourteen years, two girls, and one loft conversion that outlasted three builders.',
     'You asked me if he still notices you, or if you’ve just become the person who keeps the house running. I’ll be honest with you. But first, look at what I found.'],
    [('I.', 'What I read', ['Swimming bags. Parents’ evening. His dad’s birthday, which you remember every year and he remembers that morning. “Bins are out.” “Did you ring the plumber?”',
        'And under nearly every one, his reply: “leave it with me”. It’s the most dependable sentence in this chat. He has never once failed to send it. Now and then, he has failed to do it.']),
     ('II.', 'The text that stopped me', ['9 February, 10:52 pm, after a night up with Maisie:',
        ('me', 'Hannah', 'I don’t want a spa day. I want one day where I’m not the only one who knows what’s happening.'),
        ('he', 'Rob', 'Sorry love. I didn’t see it. Saturday’s mine, you stay in bed x'),
        'Saturday, 7:10 am: a photo of the girls at the table. Pancakes. One burnt, one raw. You sent back: “who are you”.']),
     ('III.', 'What you two really are', ['You’re not the housekeeper, Hannah. [You’re the one he has never had to worry about, and he has mistaken that for you not needing anything.]',
        'Every time you’ve asked him plainly, he has shown up. Burnt pancakes and all. He hasn’t switched off. He’s waiting for instructions, because you’ve always been the one with the list.']),
     ('IV.', 'What I’d do if I were you', ['Stop hinting with the calendar. Hand him one evening a week that is his from start to finish: tea, bath, bed, the lot.',
        '[He’s been saying “leave it with me” for fourteen years. Leave something with him.] I think he’ll surprise you. He already did once, with pancakes.'])],
    ('Rob ❤️', 'av_rob.jpg', '22:47', '22:41', [('Han.', '22:44'), ('I’ve read it twice. The pancakes. I’m sat in the van', '22:45'), ('I see you. I’m sorry love x', '22:46')]))

LONG = [('d', 'Today'), ('in', 'What’s the wifi password', '15:02'), ('out', 'We’ve had the same one for six years', '15:03'), ('in', 'I know it starts with a B', '15:03'), ('out', 'Biscuit2019', '15:04'), ('in', 'capital B?', '15:04'),
 ('out', 'I’m going to tell you something and you’re going to say I’m overreacting', '15:06'), ('out', 'I put our whole chat into Ollie last night', '15:06'), ('in', 'Who’s Ollie', '15:07'),
 ('out', 'It’s an AI. Jess did it with Tom. You upload the whole WhatsApp chat, it reads every message and writes a report about the two of you', '15:08'), ('in', 'Why would you do that', '15:08'), ('out', 'I wanted a second opinion', '15:09'),
 ('lk', 'Twelve Years, One Wifi Password and the Woman Who Remembers Everything', '15:09'), ('in', 'I’m at work', '15:10'),
 ('q', ['For twelve years she has not only been his wife. [She has been his memory.]', 'On 3 May he texted her from the pharmacy, pleased that he knew her date of birth. His next message: “what’s the wifi password?”'], '15:11'),
 ('in', 'That was one time', '15:13'), ('out', 'It was eleven minutes ago. Scroll up', '15:13'),
 ('q', ['Every Sunday she sends the week: who’s where, who needs picking up, what’s for tea. He replies with a thumbs up.', 'On 14 September she left Thursday’s tea blank on purpose. [He sent the thumbs up anyway.] You all had toast.'], '15:15'),
 ('in', 'In fairness the toast was good', '15:16'),
 ('q', ['She booked his MOT, his dentist and his mum’s 70th. [When the restaurant got the date wrong, she apologised to him.]'], '15:18'),
 ('in', 'That was their fault not yours', '15:24'), ('in', 'ok I’ve read some of it in the van', '15:31'),
 ('q', ['He is not lazy. He works ten hours and comes home with nothing left.', '[But when she carries everything, he becomes one more person she looks after.] Then she is hurt that he treats her like the organiser.'], '15:32'),
 ('in', 'Is that what it feels like', '15:33'), ('out', 'Some days', '15:34'), ('in', 'Why are you texting like a solicitor', '15:35'), ('out', 'Because I’m tired Mark', '15:35'),
 ('in', 'I’ll do tea tonight', '15:41'), ('out', 'Thank you', '15:42'), ('in', 'What do the kids eat', '15:44'), ('out', 'They’re your kids', '15:44'), ('in', 'I know that. which nuggets', '15:45')]
add('REL', f'REL_{SETS["REL"]}_02_lange-chat', WA + OLCSS + 'body{overflow:visible}', wa_head('Mark', 'av_rob2.jpg') + f'<div class="c">{chat_rows(LONG)}</div>', h=None, slices=7)

notes('REL', '03', '9 December 2026 at 23:17', 'things i found out when i let an ai read 12 years of texts with my husband',
    ['we used to text all day. now it’s 11 messages a day, and 8 are about the kids', 'the last “i love you” that wasn’t a reply to mine: april', 'he still sends me a photo of every cat he meets',
     'i’ve typed “never mind” 64 times. i minded every time', 'the ai asked me: “when did you two stop talking and start coordinating?”'], 'i know exactly when. i’ve booked a table for friday')
gradient('REL', '04', 'radial-gradient(120% 90% at 90% 70%,#ffc93c 0%,#ff7a3d 42%,#ff3d6e 100%)',
    'my husband said<br>“we’re fine” so I gave<br>an AI all 28,000 of<br>our messages for<br>a second opinion.', 'the AI said:<br>oh, hun.')
threads('REL', '05', '9:07', 'beth.wrn', 'av_beth.jpg', 'married 9 years. our chat is school runs and “home by 6”.<br>i asked ollie to read all of it and tell me what we are now.<br>this is what came back 👇',
    'What you two are', 'HOUSEMATES', '(still in love)', ['You think the spark went out.', 'It moved into “text me when you’re home safe”.', 'He has never once forgotten to ask.'], 'It didn’t end. It got busy.', (912, 104, 61),
    [('beth.wrn', 'av_beth.jpg', '3h', 'read it out to him over the washing up. he says it’s the steam', 166), ('jo_dav', 'av_liv.jpg', '2h', '“text me when you’re home safe” has finished me', 40)])
mood('REL', '06', 'mood_rel.jpg', ['We sleep a foot apart', 'and say goodnight', 'on WhatsApp.'])
paper('REL', '07', 'papier-mot', 'MARRIAGE MOT', [('COUPLE', 'Sarah & Dave'), ('FIRST REGISTERED', '2012'), ('MILEAGE', '14 years of WhatsApp, read in full'), ('TESTER', 'Ollie')],
    'PASS', 'with advisories', 'Advisories (monitor, repair if necessary)',
    ['“Love you” now only sent as a reply. Still working. Only just.', 'Compliments: last one issued June 2025. Recommend replacing.', '“Fine” in use as a complete answer by both drivers. Nothing is fine at that mileage.',
     'All conversation now routed via the dog. Direct route still open, slightly overgrown.'], 'Dangerous defects: <span>none.</span>',
    ('TESTER’S NOTE', 'Nothing here fails you. All of it gets worse if left. [You still make each other laugh when you forget to be tired.] Book a night out before the next test.  O.'))
add('REL', f'REL_{SETS["REL"]}_08_cartoon', 'body{background:#f4f1ea}img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}', f'<img src="{img("cartoon_rel.jpg")}">')
add('REL', f'REL_{SETS["REL"]}_09_illustratie-zin', '''body{background:#f3ecdf}img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.t{position:absolute;left:70px;right:70px;top:74px;text-align:center;font-family:Gara,serif;font-weight:500;font-size:78px;line-height:1.08;color:#2a2420;letter-spacing:-.01em}''',
    f'<img src="{img("huis_rel.jpg")}"><div class="t">I’ve carried this family in my head for 12 years. Now I have it in writing.</div>')
twopanel('REL', '10', ('paneel_rel_a.jpg', '2013: “I CAN’T SLEEP,<br>TALK TO ME.”'), ('paneel_rel_b.jpg', '2026: “DID YOU PUT<br>THE BINS OUT?”'))

# =====================================================================================
# SET 2  UK EX2 "uit het niets": hij maakte het uit en zij snapt niet waarom
# =====================================================================================
report('EX', '01', ROSE, ('cover_ex.jpg', ['i had an AI read 3 years of', 'messages with my ex']),
    'Megan & Callum · three years of messages', 'He Still Likes Every Photo, and Never Says a Word',
    ['Hi Megan, it’s Ollie. I’ve read all 36,480 messages between you and Callum. Three years. From “you’re the girl who stole my seat” to 2 September, and the message you’ve reread every night since.',
     'You asked me one thing: should you text him? He’s liked every photo you’ve posted since. You’ve got a draft saved right now. Put the phone down for a minute.'],
    [('I.', 'What I read', ['I read a lot of love. Sunday roasts at his mum’s. Five days in Lisbon told in fifty photos. “night gorgeous x”, every night, for nearly two years.',
        'And I read the arguments. They all end the same way. Not with him. With you. “sorry, I’m overthinking x”. “sorry, ignore me x”. Even the ones he started.']),
     ('II.', 'The text that stopped me', ['2 September, 11:46 pm:', ('he', 'Callum', 'I don’t think I can give you what you want. I’m sorry Meg'), 'You replied at 11:47:', ('me', 'Megan', 'no I’m sorry. I know I ask for a lot x'),
        'He ended it. And you said sorry. I read it twice.']),
     ('III.', 'What you two really are', ['Callum isn’t liking your photos because he’s coming back. [He’s checking the door is still open.] It costs him one tap, and it keeps you waiting.',
        'And you don’t “ask for a lot”, Megan. You spent three years apologising for wanting to be loved properly.']),
     ('IV.', 'What I’d do if I were you', ['Delete the draft. Not because he doesn’t deserve to hear it. Because the next message you send should go to someone who won’t make you say sorry for it.',
        '[You didn’t ask for too much. You asked the wrong person.] Say it out loud once. Then say it again.'])],
    ('Liv 🌸', 'av_liv.jpg', '00:52', '00:47', [('MEGAN', '00:49'), ('I’ve got actual chills. Every word', '00:50'), ('Proud of you. Delete the draft x', '00:51')]))

# zwarte brief-carrousel (9 kaarten)
BL = FONTS and '''body{background:#0b0b0d;color:#f2f2f2}.w{position:absolute;left:84px;right:84px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center}
h1{font-weight:800;font-size:72px;line-height:1.08;letter-spacing:-.02em;margin-bottom:40px}p{font-size:39px;line-height:1.42;margin-bottom:30px;color:#e9e9ea}
.bb{align-self:flex-start;background:#26262a;border-radius:30px;padding:16px 28px 18px;font-size:36px;margin:-6px 0 22px}.bm{align-self:flex-end;background:#005c4b;border-radius:30px;padding:16px 28px 18px;font-size:36px;margin:-6px 0 22px}'''
def bl(k, title, blocks):
    inner = ''.join(f'<div class="{b[0]}">{E(b[1])}</div>' if isinstance(b, tuple) else f'<p>{E(b)}</p>' for b in blocks)
    add('EX', f'EX_{SETS["EX"]}_02_zwarte-brief_k{k:02d}', BL, f'<div class="w"><h1>{title}</h1>{inner}</div>')
add('EX', f'EX_{SETS["EX"]}_02_zwarte-brief_k01', '''body{background:#000}img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.g{position:absolute;left:0;right:0;bottom:0;height:820px;background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.88) 55%,#000)}
.t{position:absolute;left:60px;right:60px;bottom:120px;text-align:center;font-family:Bebas,sans-serif;font-size:118px;line-height:.98;color:#fff;letter-spacing:.01em}.t b{color:#5aa8ff;font-weight:400}
.s{position:absolute;left:0;right:0;bottom:58px;text-align:center;font-weight:700;font-size:26px;letter-spacing:.16em;color:#fff}''',
    f'<img src="{img("cover_ex2.jpg")}"><div class="g"></div><div class="t">He ended it out of nowhere. Then Ollie read <b>3 years of their texts</b></div><div class="s">SWIPE FOR MORE</div>')
bl(2, 'Three Years, a Shared Netflix, and the Week He Stopped Asking', ['Hi Ellie, it’s Ollie. I read all 22,914 messages between you and Jake. Three years, starting with two strangers arguing in a group chat about whether Greggs counts as a restaurant.',
    'You two were easy. In-jokes within a week. He had a key within a year.', 'You asked me why it ended “out of nowhere”. To answer that, I have to take you back to one week in February. You won’t remember it. He will.'])
bl(3, 'The week it changed', ['10 February. You got the job in Leeds. You sent him the offer letter with fourteen exclamation marks. He replied:', ('bb', 'amazing!! proud of you'),
    'Then nothing for six hours. That had never happened before. I checked.', 'Up to that week he asked you something in nearly every message. “How was it?” “What did she say?” “What time are you home?” After it, almost nothing.', 'Remember that week. I’m coming back to it.'])
bl(4, 'Five months of being fine', ['Nothing looked wrong. That’s why you missed it.', 'He still said goodnight. He still sent you the dog. He came to your leaving drinks and paid for the taxi.',
    'But he stopped making plans more than a fortnight away. The Greece trip you’d half booked just stopped being mentioned. By him first, then by you.', 'You felt it. You wrote “are we ok?” four times between March and June. He said “course we are” four times.'])
bl(5, 'The text that stopped me', ['8 July, 23:12. You’d been in Leeds five weeks. Jake sent you:', ('bb', 'i don’t think i can do this anymore'), ('bb', 'it’s not you'), 'And you wrote back:', ('bm', 'what did i do'),
    'I had to scroll all the way back to February. You didn’t do anything, Ellie. You got a job. That week he decided you were leaving him, and he spent five months waiting for you to say it first.'])
bl(6, 'Why it felt like nowhere', ['Because he never told you where he was.', 'He’s not a liar. He grieved the relationship while he was still in it, quietly, and by July he was finished and you were only starting.',
    'That’s why your messages since then read like you’re arguing with someone who has already left the room. You are.', 'What would prove me wrong: one message from him between February and July asking you to stay. I looked. There isn’t one.'])
bl(7, 'What was real,<br>and what I’d do', ['Jake isn’t a villain. He asked if you’d got home safe every night for three years. He once drove two hours to bring you a charger.',
    'But he let you spend five months thinking you were fine, and five more thinking it was your fault. That’s the part to put down.', 'You don’t need his reason any more. You have it. And it was never “what did I do”.'])
DCH = '''body{background:#0b141a}.c{position:absolute;left:44px;right:44px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;gap:22px}
.m{max-width:780px;padding:20px 28px 22px;border-radius:26px;font-size:46px;line-height:1.24;color:#e9edef}.out{background:#005c4b;align-self:flex-end}.in{background:#202c33;align-self:flex-start}
.lk{align-self:flex-end;width:720px;background:#005c4b;border-radius:26px;padding:10px}.lk .t{background:#0b0b0d;border-radius:18px 18px 0 0;padding:40px 36px 46px;color:#fff}.lk .t small{display:flex;align-items:center;gap:14px;font-size:26px;font-weight:600;margin-bottom:20px}.lk .t b{font-size:38px;line-height:1.2;display:block}
.lk .u{background:#025144;border-radius:0 0 18px 18px;padding:20px 26px;color:#e9edef;font-weight:700;font-size:32px;line-height:1.2}.lk .u small{display:block;font-weight:400;font-size:27px;color:#9fc2bb;margin-top:6px}''' + OLCSS
add('EX', f'EX_{SETS["EX"]}_02_zwarte-brief_k08', DCH, '<div class="c"><div class="m out">hey jake</div><div class="m out">i had an AI read our whole chat. all three years</div>'
    f'<div class="lk"><div class="t"><small>{OL(44)}Ollie’s report</small><b>Three Years, a Shared Netflix, and the Week He Stopped Asking</b></div><div class="u">Three Years, a Shared Netflix, and the Week He Stopped Asking<small>whatolliethinks.com</small></div></div></div>')
add('EX', f'EX_{SETS["EX"]}_02_zwarte-brief_k09', DCH, '<div class="c"><div class="m in">ellie</div><div class="m in">wow</div><div class="m in">i’ve read it three times</div><div class="m in">february. yeah.</div><div class="m in">can i ring you</div></div>')
PILLS = [('Your ex', 1), ('Your situationship', 0), ('Your relationship', 1), ('Your best friend', 0), ('The talking stage', 0), ('Long-distance', 1), ('Married', 0), ('Your crush', 1)]
add('EX', f'EX_{SETS["EX"]}_02_zwarte-brief_k10', '''body{background:#0b0b0d;color:#fff;text-align:center}.t{position:absolute;left:60px;right:60px;top:150px;font-family:Bebas,sans-serif;font-size:126px;line-height:.98}.t b{color:#5aa8ff;font-weight:400}
.ps{position:absolute;left:70px;right:70px;top:470px;display:flex;flex-wrap:wrap;gap:22px;justify-content:center}.ps span{padding:20px 38px;border-radius:60px;font-weight:700;font-size:44px;background:#fff;color:#111}.ps span.b{background:#3d8bff;color:#fff}.ps span:nth-child(odd){transform:rotate(-2deg)}.ps span:nth-child(even){transform:rotate(2deg)}
.bt{position:absolute;left:150px;right:150px;top:1010px;height:124px;border-radius:62px;background:#18a34a;font-weight:700;font-size:52px;display:flex;align-items:center;justify-content:center}.u{position:absolute;left:0;right:0;top:1170px;font-weight:700;font-size:40px}''',
    '<div class="t">What would Ollie think of <b>your chat?</b></div><div class="ps">' + ''.join(f'<span class="{"b" if b else ""}">{E(p)}</span>' for p, b in PILLS) + '</div><div class="bt">Get your free preview</div><div class="u">whatolliethinks.com</div>')

notes('EX', '03', '8 December 2026 at 01:09', 'things i found out when i let an ai read 2 years of texts with my ex',
    ['his 10 sweetest messages all came within a day of me pulling away', 'he typed “i miss you” 23 times. 19 were after midnight', 'i gave 9 hints that i wasn’t ok. he caught 1',
     'who was more in love, in percent. it’s not who i told my friends', 'the ai asked me: “do you miss him, or do you miss being chosen?”'], 'i know the answer. i’ve deleted the draft', dark=True)
gradient('EX', '04', 'radial-gradient(120% 90% at 85% 75%,#ff8a5c 0%,#e0457b 45%,#6a2bd9 100%)',
    'my ex said “it came<br>out of nowhere” so I<br>gave an AI all 3 years<br>of our messages for<br>a second opinion.', 'the AI said:<br>10 February, 16:02.')
threads('EX', '05', '10:36', 'soph.kemp', 'av_soph.jpg', '8 months since we broke up.<br>before deleting the chat i let ollie read all 2 years.<br>this is what came back 👇',
    'What this is', 'A WAITING ROOM', '(he’s not coming)', ['He doesn’t come back and he doesn’t let go.', 'Every few weeks he likes an old photo.', 'He has never once sent a message with it.'],
    'That isn’t him reaching out. That’s him looking in the window.', (357, 40, 26),
    [('soph.kemp', 'av_soph.jpg', '3h', 'muted him. framed this', 71), ('ria.j', 'av_liv.jpg', '2h', 'mine does it every time i post a night out', 17)])
mood('EX', '06', 'mood_ex.jpg', ['3am. Scrolling up', 'two years to find the', 'day he changed his mind.'], top=860)
twopanel('EX', '07', ('paneel_ex_a.jpg', 'DAY 12. TYPED “HEY”.<br>DELETED IT.'), ('paneel_ex_b.jpg', 'HIM: LIKED A PHOTO<br>FROM 2024.'))
add('EX', f'EX_{SETS["EX"]}_08_gemarkeerde-zin', WA + OLCSS + '''.cd{align-self:flex-end;width:800px;background:#d9fdd3;border-radius:26px;padding:10px;box-shadow:0 2px 3px rgba(0,0,0,.14)}
.cd .pg{background:#f7f2ea;border-radius:18px;padding:34px 36px 30px;color:#1d1a17}.cd small{display:flex;align-items:center;gap:12px;font-size:24px;font-weight:700;letter-spacing:.08em;color:#8c8377;margin-bottom:18px}
.cd p{font-size:30px;line-height:1.3;margin-bottom:10px}.cd .big{font-weight:800;font-size:46px;line-height:1.14;margin-bottom:16px}.m{font-size:40px}.c{gap:16px;padding-top:24px}.cd .big mark{background:#ffe066;color:#111;padding:2px 6px;box-decoration-break:clone;-webkit-box-decoration-break:clone}.cd i{font-style:normal;font-size:26px;color:#667781;display:flex;justify-content:flex-end;gap:6px;align-items:center;padding:8px 10px 2px}''',
    wa_head('Liv 🌸', 'av_liv.jpg', '9:47') + '<div class="c"><div class="m out">he says it came out of nowhere. so I had Ollie read the whole chat<i>9:41 ' + TICK + '</i></div>'
    f'<div class="cd"><div class="pg"><small>{OL(40)}OLLIE’S REPORT · PAGE 3</small><p>You keep asking what you did in July. I went back further.</p><div class="big"><mark>He didn’t leave out of nowhere. He left in February. He told you in July.</mark></div><p>You spent five months being kind to someone who had already packed.</p></div><i>9:42 {TICK}</i></div>'
    '<div class="m in">babe. you were dating a NOTICE PERIOD<i>9:44</i></div><div class="m out">three years and I was a notice period 😭<i>9:45 ' + TICK + '</i></div></div>')
ROWS = [('21/06/26', 'are we ok', ' x'), ('11/05/26', 'are we ok', '? you seem off'), ('19/04/26', 'are we ok', '', 'random but '), ('03/03/26', 'are we ok', '?')]
add('EX', f'EX_{SETS["EX"]}_09_zoek-in-je-chat', '''body{background:#fff;color:#111}.sb{height:96px;display:flex;align-items:flex-end;justify-content:space-between;padding:0 64px 6px;font-weight:700;font-size:38px}.sb span{font-size:30px;letter-spacing:6px}
.se{margin:26px 44px 0;display:flex;align-items:center;gap:24px}.se div{flex:1;height:92px;border-radius:46px;border:2px solid #d5d5d5;display:flex;align-items:center;padding:0 34px;font-size:40px}.se div:before{content:'⌕';font-size:54px;color:#777;margin-right:16px}.se b{font-size:52px;font-weight:400}
.st{display:flex;flex-direction:column;align-items:center;margin:26px 0 10px}.st span{background:#000;color:#fff;font-weight:800;font-size:46px;line-height:1.15;padding:10px 22px 14px;border-radius:8px;margin-top:-4px}
.r{margin:0 44px;padding:14px 0 16px;border-bottom:2px solid #e9e9e9}.r b{font-size:36px;display:flex;justify-content:space-between}.r b em{font-style:normal;font-weight:400;color:#888;font-size:30px}.r p{font-size:35px;color:#777;margin-top:2px}.r p strong{color:#111}
.cd{position:absolute;left:44px;right:44px;bottom:44px;background:#f7f2ea;border-radius:26px;padding:30px 36px 32px;box-shadow:0 10px 34px rgba(0,0,0,.22)}.cd small{display:flex;align-items:center;gap:14px;font-size:28px;font-weight:700;margin-bottom:16px}.cd small div span{font-weight:400;color:#8c8377;display:block;font-size:24px}
.cd p{font-family:Gara,serif;font-size:52px;line-height:1.16;color:#1d1a17}.cd mark{background:#ffe066;padding:0 4px;box-decoration-break:clone;-webkit-box-decoration-break:clone}.cd .f{font-family:Inter,sans-serif;font-weight:700;font-size:30px;margin-top:18px}''' + OLCSS,
    '<div class="sb">22:41<span>●●● ▮</span></div><div class="se"><div>are we ok</div><b>✕</b></div><div class="st"><span>Open your chat with your ex.</span><span>Search “are we ok”.</span></div>'
    + ''.join(f'<div class="r"><b>You<em>{r[0]}</em></b><p>{r[3] if len(r) > 3 else ""}<strong>{r[1]}</strong>{r[2]}</p></div>' for r in ROWS)
    + f'<div class="cd"><small>{OL(52)}<div>Ollie<span>read 3 years of their WhatsApp</span></div></small><p>“Are we ok?” once is a question. <mark>Four times in four months is an answer you already had.</mark></p><div class="f">Tap Learn more. Ollie reads your whole chat.</div></div>')
paper('EX', '10', 'papier-exit-interview', 'EXIT INTERVIEW', [('RELATIONSHIP', 'Ellie & Jake'), ('LENGTH OF SERVICE', '3 years'), ('EVIDENCE', '22,914 messages, read in full'), ('CONDUCTED BY', 'Ollie')],
    'OUT OF NOWHERE', 'reason for leaving, as stated', 'Reason for leaving, per the chat',
    ['Began 10 February, the day of the Leeds offer. Not July.', 'Questions asked per day fell from 9 to 1 in a single week.', 'Plans made more than two weeks ahead after February: none.', '“Are we ok?” asked 4 times. Answered “course we are” 4 times.'],
    'Notice period served: <span>5 months. Partner not informed.</span>', ('INTERVIEWER’S NOTE', 'Ellie, you didn’t miss the signs. [He hid them politely.] No further action required from you.  O.'), var='.st{--st:60px;--sw:700px}')

async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        for s, name, h, hh, slices in JOBS:
            hp = os.path.join(OUT, name + '.html'); open(hp, 'w').write(h)
            p = await b.new_page(viewport=dict(width=1080, height=1350), device_scale_factor=1)
            await p.goto('file://' + hp); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(250)
            d = os.path.join(DEST, SETS[s])
            if slices:
                tmp = os.path.join(OUT, name + '_lang.png'); await p.screenshot(path=tmp, full_page=True)
                im = Image.open(tmp); H = im.size[1]; slices = -(-(H - 150) // 1200); step = (H - 1350) / (slices - 1)
                for i in range(slices):
                    y = round(i * step); im.crop((0, y, 1080, y + 1350)).save(os.path.join(d, f'{name}_k{i + 1}.png'))
                print(name, 'hoogte', H, 'stap', round(step))
            else:
                await p.screenshot(path=os.path.join(d, name + '.png'), clip=dict(x=0, y=0, width=1080, height=1350))
                over = await p.evaluate('Math.max(document.body.scrollHeight, ...[...document.querySelectorAll("body *")].map(e=>e.getBoundingClientRect().bottom))')
                if over > 1352: print('LET OP te hoog:', name, round(over))
            await p.close()
        await b.close(); print(len(JOBS), 'pagina’s')
asyncio.run(main())

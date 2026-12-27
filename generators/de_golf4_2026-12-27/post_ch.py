# Zwitserse versie: ss in plaats van scherpe s
# Oordeelkaart als Threads-post van Ollie zelf (Ivar 27-12 01:37). Alleen ons eigen account, geen verzonnen gebruiker, likes of aantallen.
import os, asyncio
from playwright.async_api import async_playwright
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def ol(s): return f'<svg width="{s}" height="{s}" viewBox="0 0 100 100" style="flex:none;display:block"><circle cx="50" cy="50" r="48.500" fill="#fff" stroke="#DDD6CC" stroke-width="2.500"/><ellipse cx="38" cy="43" rx="6" ry="12" fill="#2B2622"/><ellipse cx="62" cy="43" rx="6" ry="12" fill="#2B2622"/><ellipse cx="24" cy="61" rx="8" ry="5" fill="#F7B6C2"/><ellipse cx="76" cy="61" rx="8" ry="5" fill="#F7B6C2"/></svg>'
def ic(s):
    a=f'width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="#1b1b1b" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"'
    return f'''<div class="ic"><svg {a}><path d="M12 20.500S3 15.200 3 9.200A4.900 4.900 0 0 1 7.900 4.200c1.800 0 3.200.9 4.100 2.400.9-1.500 2.300-2.400 4.100-2.400A4.900 4.900 0 0 1 21 9.200c0 6-9 11.300-9 11.300z"/></svg><svg {a}><path d="M20.200 16.800A9 9 0 1 0 17 20l3.700 1z"/></svg><svg {a}><path d="M17 2.500 20.500 6 17 9.500M20.500 6H7a3.500 3.500 0 0 0-3.500 3.500V12M7 21.500 3.500 18 7 14.500M3.500 18H17a3.500 3.500 0 0 0 3.500-3.500V12"/></svg><svg {a}><path d="M21.500 3 2.800 9.200l7.700 4.300zM21.500 3l-6.300 18.300-4.700-7.800z"/></svg></div>'''
dots='<svg width="44" height="12" viewBox="0 0 44 12" fill="#1b1b1b"><circle cx="6" cy="6" r="4"/><circle cx="22" cy="6" r="4"/><circle cx="38" cy="6" r="4"/></svg>'
N='whatolliethinks.ai'
def rep(t): return f'<div class="r">{ol(70)}<div><div class="nm">{N}<i>1 Std.</i><em>· Autor</em></div><div class="rt">{t}</div>{ic(38)}</div></div>'
H=f'''<!doctype html><html><head><meta charset="utf-8"><style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1350px;overflow:hidden;background:#fff;color:#0f0f10;font-family:Inter,'Noto Color Emoji',sans-serif}}
.sb{{height:76px;padding:20px 62px 0 82px;display:flex;justify-content:space-between;align-items:center;font-size:35px;font-weight:600;letter-spacing:-.01em}}.sb div{{display:flex;gap:13px;align-items:center}}
.nav{{height:80px;display:flex;align-items:center;justify-content:center;position:relative;font-size:35px;font-weight:700}}.nav .bk{{position:absolute;left:36px}}.nav .dt{{position:absolute;right:48px}}
.p{{padding:14px 66px 0}}.h{{display:flex;align-items:center;gap:20px}}.nm{{font-size:34px;font-weight:600;letter-spacing:-.01em;white-space:nowrap}}.nm i{{font-style:normal;font-weight:400;color:#9b9ba0;margin-left:14px}}.nm em{{font-style:normal;font-weight:400;color:#9b9ba0;margin-left:10px}}.h>svg:last-child{{margin-left:auto}}
.tx{{font-size:34px;line-height:1.35;margin-top:14px;letter-spacing:-.008em}}
.c{{margin-top:16px;border:2px solid #EFEFF1;border-radius:18px;padding:20px 34px 22px}}.w{{display:flex;align-items:center;gap:14px;font-size:27px;font-weight:600}}.s{{font-size:27px;color:#77777d;margin:14px 0 8px}}
mark{{background:#FFE75A;color:#0c0c0d;display:table;padding:0 10px}}.v{{font-size:89px;font-weight:800;letter-spacing:-.035em;line-height:1.14}}.u{{font-size:54px;font-weight:800;letter-spacing:-.025em;line-height:1.24;margin-top:3px}}
.t{{font-size:33px;line-height:1.38;margin-top:18px;letter-spacing:-.005em}}.z{{font-size:33px;line-height:1.35;font-weight:700;margin-top:18px;letter-spacing:-.01em}}
.ic{{display:flex;gap:42px;align-items:center;margin-top:16px}}hr{{border:0;border-top:2px solid #EDEDEF;margin:18px 0 0}}
.r{{display:flex;gap:20px;padding:16px 66px 0}}.r .nm{{font-size:32px}}.rt{{font-size:33px;line-height:1.3;margin-top:2px}}.r .ic{{margin-top:10px;gap:38px}}
.y{{position:absolute;left:24px;right:24px;bottom:18px;height:82px;border-radius:41px;background:#F4F4F5;display:flex;align-items:center;gap:20px;padding:0 24px;color:#A0A0A5;font-size:31px}}</style></head><body>
<div class="sb"><span>9:07</span><div><svg width="48" height="30" viewBox="0 0 24 15" fill="#0f0f10"><rect x="0" y="10" width="4" height="5" rx="1"/><rect x="6.300" y="7" width="4" height="8" rx="1"/><rect x="12.600" y="3.500" width="4" height="11.500" rx="1"/><rect x="19" y="0" width="4" height="15" rx="1"/></svg><svg width="42" height="31" viewBox="0 0 21 15.500" fill="none" stroke="#0f0f10" stroke-width="2.300" stroke-linecap="round"><path d="M1.500 5.300a13 13 0 0 1 18 0M4.800 8.900a8.200 8.200 0 0 1 11.400 0"/><path d="M8.400 12.300a3.200 3.200 0 0 1 4.200 0l-2.100 2.100z" fill="#0f0f10" stroke-width="1"/></svg><svg width="62" height="30" viewBox="0 0 31 15"><rect x=".8" y=".8" width="26" height="13.400" rx="4" fill="none" stroke="#a5a5a8" stroke-width="1.300"/><rect x="2.800" y="2.800" width="13" height="9.400" rx="2.200" fill="#0f0f10"/><path d="M28.600 5v5c1-.4 1.700-1.400 1.700-2.500S29.600 5.400 28.600 5z" fill="#a5a5a8"/></svg></div></div>
<div class="nav"><svg class="bk" width="28" height="44" viewBox="0 0 14 22" fill="none" stroke="#0f0f10" stroke-width="2.300" stroke-linecap="round" stroke-linejoin="round"><path d="M11.500 2 2.500 11l9 9"/></svg>Thread<span class="dt">{dots}</span></div>
<div class="p"><div class="h">{ol(78)}<div class="nm">{N}<i>2 Std.</i></div>{dots}</div>
<div class="tx">nicht zusammen. aber seit 8 monaten jeden tag am texten.<br>sie wollte einen namen dafür, also hab ich alles gelesen.<br>das kam dabei raus 👇</div>
<div class="c"><div class="w">{ol(38)}WhatOllieThinks.com</div><div class="s">Was ihr zwei seid</div><mark class="v">FESTER FREUND</mark><mark class="u">(unbezahlter Praktikant)</mark>
<div class="t">Er schreibt dir, sobald er gelandet ist.<br>Er weiss, wie deine Chefin heisst.<br>Er macht den ganzen Job.<br>Nur den Titel hat er nie bekommen.</div><div class="z">Praktikanten werden übernommen, wenn jemand fragt.</div></div>{ic(44)}</div><hr>
{rep('„unbezahlter praktikant“ 💀 sorry, musste sein')}
<div class="y"><svg width="52" height="52" viewBox="0 0 52 52"><circle cx="26" cy="26" r="26" fill="#D5D5DA"/><circle cx="26" cy="20" r="9" fill="#fff"/><path d="M9 44c2-10 9-14 17-14s15 4 17 14a26 26 0 0 1-34 0z" fill="#fff"/></svg>{N} antworten …</div></body></html>'''
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(); p=await b.new_page(viewport=dict(width=1080,height=1350)); await p.set_content(H); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
        print(await p.evaluate("[document.querySelector('.r').getBoundingClientRect().bottom,document.querySelector('.y').getBoundingClientRect().top,document.querySelector('.z').getBoundingClientRect().height]"))
        await p.screenshot(path=f'{R}/2026-12-27-ch-golf4/SIT_olliepost_praktikant_CH_2026-12-27.png'); await b.close()
asyncio.run(main())

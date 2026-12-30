from playwright.sync_api import sync_playwright
import base64
b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
P=[("0,0 – 4,3 s","Tekstkaart, stil. Muziek bouwt op, valt weg op 2,4 s","card"),
("4,3 – 5,3 s","DROP. Chat erin, teller naar 187,412","q0"),("5,3 – 7,0 s","Ollie leest de chat, heel snel","q1"),
("7,0 – 8,5 s","412 keer gezegd, 2 keer waar","q2"),("8,5 – 10,1 s","De drie testjes","q3"),("10,1 – 11,7 s","Zijn excuus voor haar droom","q4"),
("11,7 – 13,2 s","De clou: “It’s you, Lauren.”","q5"),("13,2 – 17,4 s","Zij stuurt het naar Ben: “I’m fine.”","q6"),("17,4 – 21,6 s","Eindscherm; icoontjes worden de echte logo’s","q7")]
h=""
for i,(t,d,k) in enumerate(P):
    if k=="card": m='<div class=c><div class=o>asked myself<br>if i was the<br>problem and<br>we said no</div></div>'
    else:
        ov='<div class=hk>so I gave the<br>whole chat to an AI</div>' if k in("q0","q1") else ''
        m=f'<div class=c><img src="data:image/jpeg;base64,{b(k+".jpg")}">{ov}</div>'
    h+=f'<div class=p>{m}<b>{i+1}. {t}</b><span>{d}</span></div>'
html=f'''<style>@font-face{{font-family:H;src:url(data:font/woff2;base64,{b("hook.woff2")});font-weight:100 900}}*{{box-sizing:border-box}}body{{margin:0;padding:36px;background:#d9dce1;font-family:Inter,sans-serif;width:1500px;color:#191919}}h1{{font-size:32px;margin:0 0 6px}}h2{{font-size:19px;font-weight:500;margin:0 0 26px;color:#555}}.g{{display:grid;grid-template-columns:repeat(5,1fr);gap:26px 22px}}.c{{position:relative;height:474px;background:#000;border-radius:14px;overflow:hidden}}img{{width:100%;height:100%;object-fit:cover}}.o{{position:absolute;top:22%;left:0;right:0;height:56%;background:#ff5200;color:#000;font-weight:700;font-size:33px;line-height:1.22;display:flex;align-items:center;justify-content:center;text-align:center}}.hk{{position:absolute;top:0;left:0;right:0;height:32.5%;background:#000;color:#fff;font-weight:700;font-size:19px;line-height:1.3;display:flex;align-items:flex-end;justify-content:center;text-align:center;padding-bottom:14px}}b{{display:block;margin-top:10px;font-size:17px}}span{{font-size:15px;color:#444;line-height:1.35;display:block}}</style><h1>Schets M-3: “asked myself if i was the problem and we said no”</h1><h2>21,6 s · 9:16 · VS, vanuit een vrouw · tekst van TikTok, daarna onze bestaande schermen van “im fine” · 0 credits</h2><div class=g>{h}</div>'''
open("sb.html","w").write(html)
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={"width":1500,"height":900},device_scale_factor=2); pg.set_content(html); pg.wait_for_timeout(600); pg.screenshot(path="schets.png",full_page=True); br.close()

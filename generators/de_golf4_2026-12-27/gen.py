# DE 27-12-2026: vier statics uit Brandons variantengolven (golf-agent, claude/brandon-golven-statics.md), Duits, per vorm een pijnpunt.
#  S1 oordeelkaart  "BOYFRIEND (unpaid intern)"      -> situationship. Zonder verzonnen Threads-account, likes en reacties: alleen verhaalregel + Ollie-kaart
#  S2 goed nieuws   "You're taking attendance"        -> relatie. WhatsApp i.p.v. iMessage (regel DE)
#  S3 notitielijst  "5 years of texts with guy friend"-> beste vriend
#  S4 tekstkaart    "my ex said i never said that"    -> ex
import os, asyncio, html, base64
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(H)); DEST=f'{R}/2026-12-27-de-golf4'; D='2026-12-27'
E=lambda s: html.escape(s,quote=False)
ns={'__file__':f'{R}/generators/sit_nlde/gen.py'}
import sys; sys.argv=['x','/tmp/_u']
exec(open(ns['__file__']).read().split('\nL = {')[0],ns)
OL='<span class="ol"><b></b><b></b></span>'
OLC='''.ol{width:58px;height:58px;border-radius:50%;background:#fff;border:3px solid #E4DDD3;position:relative;flex:none;display:inline-block}
.ol:before,.ol:after{content:"";position:absolute;top:15px;width:8px;height:16px;border-radius:50%;background:#2B2622}.ol:before{left:17px}.ol:after{right:17px}
.ol b{position:absolute;top:32px;width:11px;height:7px;border-radius:50%;background:#F7B6C2}.ol b:first-child{left:7px}.ol b:last-child{right:7px}'''
B="*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden;font-family:Inter,'Noto Color Emoji',sans-serif}"
J={}
lead=['nicht zusammen. aber wir schreiben seit 8 monaten jeden tag.','ich wollte endlich einen namen dafür, also hat ollie den ganzen chat gelesen.','das kam dabei raus 👇']
J['SIT_oordeelkaart_praktikant']=f'''<!doctype html><html><head><meta charset="utf-8"><style>{B}{OLC}
body{{background:#fff;color:#0f0f10;padding:74px 70px 0}}
.l{{font-size:43px;line-height:1.34;margin-bottom:44px}}.l p+p{{margin-top:6px}}
.c{{border:2px solid #E6E6E8;border-radius:30px;padding:40px 46px 46px;box-shadow:0 6px 26px rgba(0,0,0,.05)}}
.w{{display:flex;align-items:center;gap:18px;font-size:32px;font-weight:600;margin-bottom:26px}}.s{{font-size:32px;color:#77777d;margin-bottom:16px}}
mark{{background:#FFE24A;color:#0f0f10;padding:0 14px;display:table}}
.v{{font-size:106px;font-weight:900;letter-spacing:-.035em;line-height:1.12}}.u{{font-size:62px;font-weight:800;letter-spacing:-.025em;line-height:1.24;margin-top:4px}}
.t{{font-size:41px;line-height:1.42;margin-top:36px}}.z{{font-size:41px;line-height:1.36;font-weight:700;margin-top:32px}}</style></head><body>
<div class="l">{''.join(f'<p>{E(x)}</p>' for x in lead)}</div><div class="c"><div class="w">{OL}WhatOllieThinks.com</div><div class="s">Was ihr zwei seid</div>
<mark class="v">FESTER FREUND</mark><mark class="u">(unbezahlter Praktikant)</mark>
<div class="t">Er schreibt dir, sobald er gelandet ist.<br>Er weiß, wie deine Chefin heißt.<br>Er macht den ganzen Job.<br>Nur den Titel hat er nie bekommen.</div>
<div class="z">Praktikanten werden übernommen, sobald mal jemand fragt.</div></div></body></html>'''
av=base64.b64encode(open(f'{R}/2026-12-13-rel-ex-uk/foto/av_liv.jpg','rb').read()).decode()
tile='''<svg xmlns="http://www.w3.org/2000/svg" width="360" height="360" fill="none" stroke="#1C2A32" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M40 52c-14-16-34 2-20 18l20 20 20-20c14-16-6-34-20-18z"/><circle cx="150" cy="48" r="24"/><path d="M140 54c5 8 15 8 20 0M142 42v2M158 42v2"/><path d="M228 34h52v36h-30l-12 12v-12h-10z"/><path d="M330 30l6 14 15 1-11 10 4 15-14-8-13 8 4-15-12-10 15-1z"/><path d="M30 150h44v30a22 22 0 0 1-44 0zM74 156h8a9 9 0 0 1 0 20h-9M42 140v-10M58 140v-10"/><rect x="130" y="134" width="56" height="42" rx="8"/><circle cx="158" cy="156" r="12"/><path d="M144 134l6-10h16l6 10"/><path d="M250 180v-46l36-8v46"/><circle cx="241" cy="180" r="9"/><circle cx="277" cy="172" r="9"/><path d="M322 130c20 6 24 34 4 48-20-14-18-40-4-48zM326 178v20"/><path d="M26 262l54-22-20 54-10-22z"/><path d="M130 280a22 22 0 1 1 40-14 16 16 0 0 1 8 30h-44a14 14 0 0 1-4-16z"/><rect x="238" y="238" width="34" height="58" rx="7"/><path d="M250 288h10"/><path d="M308 258h50v36h-50zM308 270h50M333 258v36M333 258c-20-2-18-20-6-16 6 2 6 16 6 16s2-16 10-16c10 0 8 16-10 16"/><path d="M100 90l8 8M108 90l-8 8M204 110l8 8M212 110l-8 8M96 210h12M102 204v12M206 214h12M212 208v12M300 220l8 8M308 220l-8 8M110 326c10-10 20 10 30 0s20 10 30 0M220 332h12M226 326v12M30 330a8 8 0 1 0 .1 0"/></svg>'''
bg='data:image/svg+xml;base64,'+base64.b64encode(tile.encode()).decode()
tick='<svg width="34" height="20" viewBox="0 0 34 20" fill="none" stroke="#53BDEB" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M2 11l6 6L21 3M14 16l1.500 1.500L29 3"/></svg>'
J['REL_goednieuws_anwesenheit']=f'''<!doctype html><html><head><meta charset="utf-8"><style>{B}
body{{background:#0B141A url({bg})}}
.h{{height:166px;background:#1F2C34;display:flex;align-items:center;padding:0 38px;gap:24px;color:#E9EDEF;position:relative;z-index:3}}
.h img{{width:104px;height:104px;border-radius:50%;object-fit:cover}}.n{{font-size:43px;font-weight:600;line-height:1.15}}.n small{{display:block;font-size:30px;font-weight:400;color:#21C063;margin-top:4px}}
.i{{margin-left:auto;display:flex;gap:46px}}
.k{{position:relative;margin:-26px 36px 0 auto;width:784px;background:#005C4B;border-radius:0 0 26px 26px;padding:0 12px 10px}}
.p{{background:#fff;border-radius:0 0 20px 20px;color:#1b1b1b;padding:52px 38px 34px;font-size:43px;line-height:1.36;position:relative}}
.p:before{{content:"";position:absolute;left:0;right:0;top:0;height:64px;background:linear-gradient(rgba(11,20,26,.55),rgba(11,20,26,0))}}
.p mark{{background:#FFD166;color:#1b1b1b;padding:3px 6px;-webkit-box-decoration-break:clone;box-decoration-break:clone}}.p .q{{margin-top:22px;line-height:1.46}}
.x{{font-size:26px;color:#9FC5BC;text-align:right;padding:8px 10px 0;display:flex;justify-content:flex-end;gap:8px;align-items:center}}
.m{{display:flex;flex-direction:column;gap:12px;padding:30px 36px 0}}
.b{{font-size:45px;line-height:1.28;color:#E9EDEF;padding:17px 26px;border-radius:24px;display:flex;align-items:flex-end;gap:22px;width:max-content;max-width:850px}}
.b i{{font-style:normal;font-size:26px;color:#8696A0;display:flex;gap:8px;align-items:center;white-space:nowrap}}
.a{{background:#202C33;align-self:flex-start}}.a.f{{border-top-left-radius:4px}}.e{{background:#005C4B;align-self:flex-end;border-top-right-radius:4px;margin-top:12px}}.e i{{color:#9FC5BC}}
.y{{position:absolute;left:24px;right:24px;bottom:30px;display:flex;gap:16px;align-items:center}}.y div{{flex:1;height:96px;border-radius:48px;background:#1F2C34;color:#8696A0;font-size:40px;display:flex;align-items:center;padding:0 34px;gap:24px}}
.y span{{width:96px;height:96px;border-radius:50%;background:#21C063;display:grid;place-items:center}}</style></head><body>
<div class="h"><svg width="30" height="44" viewBox="0 0 15 22" fill="none" stroke="#E9EDEF" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2 3 11l9 9"/></svg><img src="data:image/jpeg;base64,{av}"><div class="n">Lea 💅<small>schreibt …</small></div>
<div class="i"><svg width="56" height="50" viewBox="0 0 28 25" fill="none" stroke="#E9EDEF" stroke-width="2.200" stroke-linejoin="round"><rect x="2" y="5" width="16" height="15" rx="3.500"/><path d="M18 11l7-4.500v12L18 14z"/></svg><svg width="46" height="50" viewBox="0 0 24 26"><path d="M7 3.500 9.500 3l2 5-2.300 1.900c1 2.200 2.700 3.900 4.900 4.900L16 12.500l5 2-.5 2.500c-.4 1.900-1.900 3-3.700 2.800C10 19 5 14 4.200 7.200 4 5.400 5.100 3.900 7 3.500z" fill="none" stroke="#E9EDEF" stroke-width="2" stroke-linejoin="round" transform="translate(0,2)"/></svg></div></div>
<div class="k"><div class="p">Du hast Tom seit Juni 41-mal gefragt: <em>„Alles gut bei uns?“</em> Er hat jedes einzelne Mal geantwortet, meistens innerhalb von drei Minuten.<div class="q"><mark>Er ist nicht distanziert. Du machst Anwesenheitskontrolle.</mark></div></div><div class="x">21:32 {tick}</div></div>
<div class="m"><div class="b a f">HILFE<i>21:33</i></div><div class="b a">„Anwesenheitskontrolle“ 😭<i>21:33</i></div><div class="b a">stimmt aber halt schon<i>21:33</i></div><div class="b e">auf wessen seite bist du<i>21:34 {tick}</i></div></div>
<div class="y"><div><svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="#8696A0" stroke-width="1.900" stroke-linecap="round"><circle cx="12" cy="12" r="9.500"/><path d="M8 14.500c2 2.600 6 2.600 8 0M9 9.300v.4M15 9.300v.4"/></svg>Nachricht</div><span><svg width="42" height="50" viewBox="0 0 20 24" fill="none" stroke="#0B141A" stroke-width="2.200" stroke-linecap="round"><rect x="6.500" y="2" width="7" height="12" rx="3.500" fill="#0B141A"/><path d="M3 11.500a7 7 0 0 0 14 0M10 18.500V22"/></svg></span></div></body></html>'''
J['BF_notizen_guterfreund']=ns['notes']('3. Dezember 2026 um 00:52','dinge, die ich rausgefunden hab, als eine KI 5 jahre chat mit meinem besten freund gelesen hat',
 ['er schreibt „gut heimgekommen?“, jedes mal, wenn ich feiern bin','bei jedem, den ich gedatet hab, hatte er „ein komisches gefühl“','er nennt mich „chaotin“. 187-mal','in der woche, in der ich mit jemandem zusammenkam, war er 9 tage lang still','die KI hat mich gefragt: „wer von euch beiden sagt es zuerst?“'],'ich, anscheinend. wir sehen uns am freitag')
J['EX_tekstkaart_detektiv']=ns['card']('mein ex meinte „das hab ich nie gesagt“, also hab ich einem KI-detektiv 4 jahre chat gegeben, für eine zweite meinung.','der detektiv meinte: 3. märz, 23:42 uhr.').replace('.t p+p{','.t p{text-wrap:balance}.t p+p{')
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(); p=await b.new_page(viewport=dict(width=1080,height=1350))
        for k,h in J.items():
            await p.set_content(h); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
            if 'notizen' in k:
                kk=1;pp=1
                for i in range(40):
                    bot=await p.evaluate("document.getElementById('end').getBoundingClientRect().bottom")
                    if bot<=1262: break
                    if pp>.62: pp-=.08
                    else: kk-=.02
                    await p.evaluate("([k,p])=>{document.documentElement.style.setProperty('--k',k);document.documentElement.style.setProperty('--p',p)}",[kk,pp])
            print(k,await p.evaluate("Math.round(Math.max(...[...document.body.querySelectorAll('div,p,mark')].map(e=>e.getBoundingClientRect().bottom)))"),await p.evaluate("Math.round(Math.max(...[...document.body.querySelectorAll('div,p,mark')].map(e=>e.getBoundingClientRect().right)))"))
            await p.screenshot(path=f'{DEST}/{k}_DE_{D}.png')
        await b.close()
asyncio.run(main())

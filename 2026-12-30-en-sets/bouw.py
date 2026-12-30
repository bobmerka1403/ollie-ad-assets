import html,json,base64
from teksten import A
from PIL import Image
e=html.escape
def img(k,cls=''):
    p=f'th/{k}.jpg'; w,h=Image.open(p).size
    return f'<img {cls} width={w} height={h} alt="Beeld van {e(k)}" src="data:image/jpeg;base64,{base64.b64encode(open(p,"rb").read()).decode()}">'
key={'V07 kopie':'V07k'}
def kaart(a,n):
    k=key.get(a['code'],a['code']); wide=k in('S07','S46')
    bron=f'<a href="{a["link"]}">{"Bekijk de Brandon-ad die als voorbeeld diende" if a["code"][0] in "O0" or a["code"].startswith("Video") else "Bekijk het origineel van Brandon"}</a>'
    us=' '.join(f'“{e(x)}” wordt “{e(y)}”.' for x,y in a['us'])
    return f'''<article class="{'breed' if wide else ''}" id="{k.lower()}">
<div class="beeld">{img(k)}</div>
<div class="tekst"><h3>{n}. {e(a['code'])}<small>{e(a['naam'])}</small></h3>
<p class="idee"><b>Idee:</b> {e(a['idee'])} {bron}.</p>
<details><summary><span class="uk">{e(a['uk'].split(chr(10))[0])}</span><span class="us">{e(a['ustekst'].split(chr(10))[0])}</span><em></em></summary>
<div class="vol uk">{e(a['uk'])}</div><div class="vol us">{e(a['ustekst'])}</div></details>
<div class="onder"><b>{e(a['kop'])}</b>{e(a['besch'])}</div>
{f'<p class="nota">{e(a["nota"])}</p>' if a['nota'] else ''}{f'<p class="nota">Verschil Amerika: {us}</p>' if us else ''}</div></article>'''
S=[a for a in A if a['soort']=='S'];Vv=[a for a in A if a['soort']=='V']
P=f'''<!DOCTYPE html><html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Ads voor Engeland en Amerika</title>
<meta name="claude:search" content="Controlepagina met alle 17 advertenties voor de nieuwe sets in Engeland en Amerika: 5 statics en 12 video's, elk met beeld, tekst boven de ad, kop en link naar het origineel. Wisselknop tussen Engelse en Amerikaanse tekst.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;600;700;800&display=swap">
<style>:root{{color-scheme:light dark;--bg:light-dark(#fff,#101418);--ink:light-dark(#101418,#f2f4f5);--zacht:light-dark(#56616b,#a9b4bd);--lijn:light-dark(#dfe3e6,#2c343b);--vlak:light-dark(#f3f4f5,#1a2026)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Manrope,system-ui,sans-serif;overflow-x:clip}}
main,.kop>div{{max-width:1040px;margin:auto;padding-inline:18px}}h1{{font-size:clamp(32px,6vw,50px);line-height:1.05;margin:0 0 14px;text-wrap:balance}}h2{{font-size:28px;line-height:1.1;margin:48px 0 6px}}a{{color:inherit;font-weight:600}}
.kop{{background:#ffd84a;color:#101418;padding-block:34px}}.kop p{{max-width:62ch;margin:0 0 18px}}.sets{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:2px;background:#101418;border:2px solid #101418}}.sets div{{background:#ffd84a;padding:12px 14px}}.sets b{{display:block;font-size:19px}}
.wissel{{position:sticky;top:0;z-index:2;background:var(--bg);border-bottom:1px solid var(--lijn);padding:10px 18px;display:flex;gap:8px;justify-content:center}}button{{min-height:44px;padding:0 18px;border:2px solid var(--ink);background:none;color:inherit;font:700 16px Manrope,sans-serif;cursor:pointer}}button[aria-pressed=true]{{background:var(--ink);color:var(--bg)}}button:focus-visible,summary:focus-visible,a:focus-visible{{outline:3px solid #2f7bff;outline-offset:2px}}
article{{display:grid;grid-template-columns:190px minmax(0,1fr);gap:22px;padding-block:26px;border-bottom:1px solid var(--lijn)}}.breed{{grid-template-columns:minmax(0,1fr)}}.beeld{{overflow-x:auto}}.beeld img{{display:block;width:100%;height:auto;border:1px solid var(--lijn)}}.breed img{{width:auto;max-width:none;height:270px}}
h3{{font-size:21px;line-height:1.2;margin:0 0 8px}}h3 small{{display:block;font-size:16px;font-weight:600;color:var(--zacht)}}.idee{{margin:0 0 12px}}
details{{background:var(--vlak);padding:12px 14px}}summary{{cursor:pointer;list-style:none;min-height:32px}}summary::-webkit-details-marker{{display:none}}summary em{{display:block;font-style:normal;font-weight:700;text-decoration:underline;padding-top:4px}}summary em::before{{content:"Hele tekst lezen"}}details[open] summary em::before{{content:"Inklappen"}}details[open] summary span{{display:none!important}}.vol{{white-space:pre-line;padding-top:8px;max-width:64ch;overflow-wrap:anywhere}}
.onder{{border:1px solid var(--lijn);border-top:0;padding:10px 14px;color:var(--zacht);font-size:15px}}.onder b{{display:block;color:var(--ink);font-size:17px}}.nota{{font-size:15px;color:var(--zacht);margin:10px 0 0}}
body:not(.amerika) .us,body.amerika .uk{{display:none}}@media(max-width:560px){{article{{grid-template-columns:minmax(0,1fr);gap:14px}}article:not(.breed) .beeld{{width:62%}}}}
@media(prefers-reduced-motion:reduce){{*{{transition:none!important}}}}</style></head><body>
<header class="kop"><div><h1>17 ads voor Engeland en Amerika</h1><p>Alles uit de map Engels: 5 statics en 12 video's. Elke ad gaat naar beide landen. De teksten volgen het verhaal van Brandons originele ad, met Ollie en met de namen en aantallen die bij ons in beeld staan.</p>
<div class="sets"><div><b>Engeland, statics</b>5 ads, €50 per dag</div><div><b>Engeland, video's</b>12 ads, €50 per dag</div><div><b>Amerika, statics</b>5 ads, €50 per dag</div><div><b>Amerika, video's</b>12 ads, €50 per dag</div></div></div></header>
<div class="wissel"><button id="b-uk" aria-pressed="true">Tekst Engeland</button><button id="b-us" aria-pressed="false">Tekst Amerika</button></div>
<main><h2>Statics</h2>{''.join(kaart(a,i) for i,a in enumerate(S,1))}<h2>Video's</h2>{''.join(kaart(a,i) for i,a in enumerate(Vv,6))}<p class="nota" style="padding-block:20px 50px">Nog niets hiervan staat in Meta.</p></main>
<script>{{const u=document.getElementById('b-uk'),s=document.getElementById('b-us');const z=a=>{{document.body.classList.toggle('amerika',a);u.setAttribute('aria-pressed',!a);s.setAttribute('aria-pressed',a)}};u.onclick=()=>z(false);s.onclick=()=>z(true)}}</script></body></html>'''
open('index.html','w').write(P); print(len(P)//1024,'kB')
json.dump(A,open('teksten.json','w'),ensure_ascii=False,indent=1)

# UK/IE 27-12-2026: Brandons beste 4 Engels nagemaakt voor Ollie (claude/brandon-beste4-en-de-es-2026-12-27.md)
import os, re, asyncio, html, base64
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(H)); DEST=f'{R}/2026-12-27-en-beste4'; D='2026-12-27'
E=lambda s: html.escape(s,quote=False); b64=lambda p: base64.b64encode(open(p,'rb').read()).decode()
src=open(f'{R}/generators/de_golf4_2026-12-27/gen.py').read()
tile=re.search(r"tile='''(.*?)'''",src,re.S).group(1); tick=re.search(r"tick='(.*?)'\n",src).group(1)
de=re.search(r"J\['REL_goednieuws_anwesenheit'\]=f'''(.*?)'''",src,re.S).group(1)
B="*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden;font-family:Inter,'Noto Color Emoji',sans-serif}"
bg='data:image/svg+xml;base64,'+base64.b64encode(tile.encode()).decode()
css=re.search(r'<style>\{B\}(.*?)</style>',de,re.S).group(1).replace('{{','{').replace('}}','}').replace('{bg}',bg)
ic=re.search(r'(<div class="i">.*?</div>)</div>\n<div class="k">',de,re.S).group(1)
back=re.search(r'<div class="h">(<svg.*?</svg>)',de,re.S).group(1)
foot=re.search(r'(<div class="y">.*?)</body>',de,re.S).group(1).replace('Nachricht','Message')
def wa(av,name,sub,body,extra=''):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{B}{css}
.b{{position:relative}}.r{{position:absolute;left:18px;bottom:-36px;width:62px;height:50px;border-radius:25px;background:#202C33;border:3px solid #0B141A;display:grid;place-items:center;font-size:30px}}
.d{{align-self:center;background:#1D282F;color:#8696A0;font-size:28px;font-weight:500;padding:11px 24px;border-radius:14px;margin:12px 0}}{extra}</style></head><body>
<div class="h">{back}<img src="data:image/jpeg;base64,{b64(f'{R}/2026-12-13-rel-ex-uk/foto/{av}.jpg')}"><div class="n">{name}<small>{sub}</small></div>{ic}</div>{body}{foot}</body></html>'''
me=lambda t,h,c='',x='': f'<div class="b e {c}"><span>{E(t)}</span><i>{h} {tick}</i>{x}</div>'
th=lambda t,h,c='': f'<div class="b a {c}"><span>{E(t)}</span><i>{h}</i></div>'
J={}
J['TALK_goednieuws_boredmen']=wa('av_ella','Bea','online',f'''<div class="k"><div class="p"><div class="hh">Is he actually interested?</div>Short answer: yes, and he’s bad at hiding it. He asked you a follow-up question 31 times in three weeks. Bored men do not ask follow-up questions.<div class="q"><mark>He isn’t playing it cool. He’s terrified of scaring you off.</mark></div></div><div class="x">21:32 {tick}</div></div>
<div class="m">{th('OK BUT THIS IS GOOD NEWS','21:33','f')}{th('why do you sound sad','21:33')}{me('because now i have to text him back like a normal person','21:34','',"<span class='r'>😂</span>")}</div>''',
 "@font-face{font-family:SS;src:url(data:font/woff2;base64,"+b64(H+"/ss700.woff2")+")}.h .n small{color:#8696A0}.p{background:#FBF8F1;padding-top:44px;font-size:41px}.hh{font:400 52px/1.2 SS,serif;margin-bottom:18px}.m{padding-top:24px}")
J['SIT_overthink']='''<!doctype html><meta charset=utf8><style>'''+B+'''body{background:radial-gradient(ellipse 62% 46% at 104% 66%,#ffca3a 0%,rgba(255,190,50,.85) 30%,rgba(255,160,40,0) 100%),linear-gradient(180deg,#ff2d55 0%,#ff4d3d 34%,#ff7a22 66%,#ff8a14 100%);display:flex;align-items:center;justify-content:center;text-align:center;color:#fff;font-weight:700;font-size:70px;line-height:84px;letter-spacing:-1.2px}</style><div>girls don’t<br>overthink anymore.<br>we upload the whole<br>chat and let a little<br>AI named Ollie<br>overthink it for us</div>'''
J['EX_chat_josh']=wa('av_sit','Josh','typing…',f'''<div class="m" style="padding-top:0">{me('take care josh','18:12','cut')}<div class="d">Today</div>{me('hey','23:58')}{me('i know we don’t talk anymore','23:58','g')}{me('but i put our chat in an ai','23:58','g')}{th('what','23:59','f')}{me('you said “i love you” 41 times','23:59')}{me('and “we’ll see” 63 times','23:59','g')}</div>''',
 ".cut{margin-top:-24px!important;border-radius:0 0 24px 24px!important}.e.g{border-top-right-radius:24px;margin-top:0}.b{font-size:47px;padding:23px 28px}.m{gap:17px}.a.f{margin:16px 0}")
OLH='<i style="left:31%"></i><i style="right:31%"></i><b style="left:13%"></b><b style="right:13%"></b>'
J['REL_revealed_patroon']=f'''<!doctype html><meta charset=utf8><style>{B}
.ol{{position:absolute;border-radius:50%;background:#fff}}.ol i{{position:absolute;top:32%;width:13%;height:30%;border-radius:50%;background:#17181C}}.ol b{{position:absolute;top:60%;width:17%;height:11%;border-radius:50%;background:#FFB3C7}}
.t span{{display:table;margin:0 auto;background:#fff;color:#0b0b0b;font:900 92px/104px Inter;letter-spacing:-3px;padding:0 20px;transform:scaleX(.84);text-transform:uppercase;white-space:nowrap}}</style>
<img src="data:image/jpeg;base64,{b64(H+'/desk.jpg')}" style="position:absolute;width:1080px;height:1350px">
<div style="position:absolute;top:150px;width:1080px;text-align:center"><span style="display:inline-block;background:#e0141f;color:#fff;font:900 84px/104px Inter;letter-spacing:-1px;padding:0 30px;border-radius:10px">REVEALED</span></div>
<div class="t" style="position:absolute;top:270px;width:1080px"><span>The pattern Ollie</span><span>spots in a chat</span><span>before a breakup</span></div>
<div style="position:absolute;right:44px;bottom:70px;width:330px;height:330px;border-radius:50%;background:#7FB2E5;border:9px solid #fff;box-shadow:0 10px 40px rgba(0,0,0,.5);overflow:hidden"><div class="ol" style="left:36px;top:36px;width:240px;height:240px;box-shadow:0 8px 24px rgba(20,50,90,.3)">{OLH}</div></div>'''
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(); p=await b.new_page(viewport=dict(width=1080,height=1350))
        for k,h in J.items():
            await p.set_content(h); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
            print(k,await p.evaluate("[...document.querySelectorAll('.m')].map(e=>Math.round(e.getBoundingClientRect().bottom))"))
            await p.screenshot(path=f'{DEST}/{k}_EN_{D}.png')
        await b.close()
asyncio.run(main())

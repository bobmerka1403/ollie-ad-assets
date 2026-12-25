import asyncio,html,base64,os,sys
from playwright.async_api import async_playwright
E=lambda s:html.escape(s,quote=False)
b64=lambda p:base64.b64encode(open(p,'rb').read()).decode()
SER=b64('node_modules/@fontsource/source-serif-4/files/source-serif-4-latin-900-normal.woff2')
SEM=b64('node_modules/@fontsource/source-serif-4/files/source-serif-4-latin-600-normal.woff2')
ANT=b64('node_modules/@fontsource/anton/files/anton-latin-400-normal.woff2')
FF=f"@font-face{{font-family:SS;font-weight:900;src:url(data:font/woff2;base64,{SER})}}@font-face{{font-family:SS;font-weight:600;src:url(data:font/woff2;base64,{SEM})}}@font-face{{font-family:AN;src:url(data:font/woff2;base64,{ANT})}}"
OL=".ol{position:absolute;border-radius:50%;background:#fff;box-shadow:0 0 0 1px #d9d9de}.ol i{position:absolute;top:32%;width:13%;height:30%;border-radius:50%;background:#17181C}.ol b{position:absolute;top:60%;width:17%;height:11%;border-radius:50%;background:#FFB3C7}"
OLH='<i style="left:31%"></i><i style="right:31%"></i><b style="left:13%"></b><b style="right:13%"></b>'
P=[('likes-more',['Who likes who more?','It was closer than they think'],'Ollie read all 26,118 texts between Ava and Ethan.',['It’s almost a tie.','Ava likes him more.'],'51',['They both say good morning. They both say sorry. The','difference is this: when they’re apart, Ava is the one','who counts the days out loud.'],'Ethan','miss you','4 more days. I’m counting.'),
('hiding-something',['Is he hiding something?','His texts say yes'],'Ollie read all 19,540 texts between Olivia and Tom.',['Tom is hiding something.','It’s a ring.'],'97',['In March Tom asked her ring size, “just curious”. In','May, “gold or silver, no reason”. He goes quiet every','Thursday at 6. He is a terrible liar.'],'Tom','what’s your ring size? just curious','why are you being weird'),
('not-serious',['“We’re not serious.”','His texts disagree'],'Ollie read all 6,318 texts between Zoe and Liam.',['Liam says it’s casual.','He texts like a boyfriend.'],'87',['Liam wrote “let’s keep it chill” twice. He also said good','morning 143 days in a row, and asked “did you eat?”','every day she was sick.'],'Liam','did you eat today?','we’re “casual”, remember?'),
('carrying',['Who’s carrying this relationship?','The texts kept score'],'Ollie read all 21,630 texts between Laura and Dan.',['Dan loves her.','Laura runs everything.'],'91',['312 plans were made in this chat: dinners, birthdays,','his mother’s gift. Laura started 284 of them. Dan’s','most sent text is “whatever you want babe”.'],'Dan','whatever you want babe','I want you to pick. just once.')]
def play(p):
    n,h,sub,v,pc,body,nm,m1,m2=p
    css=FF+OL+"""*{margin:0;padding:0;box-sizing:border-box}body{width:360px;height:640px;background:#ede9e1;font-family:Inter;position:relative;overflow:hidden;color:#0d0c0b}
.a{position:absolute}.bar{position:absolute;left:0;width:360px;text-align:center;height:25px}.bar span{display:inline-block;height:25px;line-height:25px;background:#000;color:#fff;border-radius:3px;padding:0 6.5px;font-weight:600;font-size:16.2px;letter-spacing:-.25px}
.card{left:27px;top:185px;width:306px;height:334px;background:#fff;border-radius:13px;box-shadow:0 3px 14px rgba(90,75,50,.09)}"""
    b=''.join(f'<div class="bar" style="top:{100+i*25}px"><span>{E(x)}</span></div>' for i,x in enumerate(h))
    b+=f'<div class="a" style="left:0;width:360px;top:160px;line-height:16px;text-align:center;font-weight:700;font-size:11.4px;letter-spacing:-.12px;white-space:nowrap">{E(sub)}</div><div class="a card"></div>'
    b+='<div class="a" style="left:0;width:360px;top:197px;text-align:center;font:600 10.6px/14px SS;letter-spacing:.7px;color:#33302c;text-indent:.7px">Verdict</div><div class="a" style="left:160px;top:215.2px;width:40px;height:.7px;background:#33302c"></div><div class="a" style="left:178.5px;top:214px;width:3px;height:3px;background:#33302c;transform:rotate(45deg)"></div>'
    b+=''.join(f'<div class="a" style="left:46px;top:{226+i*26}px;font:900 19.4px/26px SS;letter-spacing:-.32px;white-space:nowrap">{E(x)}</div>' for i,x in enumerate(v))
    b+=f'<div class="a" style="left:46px;top:295px;height:55px;background:#fde25c;padding:0 4px;white-space:nowrap;font:900 61px/54px SS;letter-spacing:-2.2px">{pc}<span style="font-size:31px;letter-spacing:0">%</span></div>'
    b+=f'<div class="ol" style="left:46px;top:364px;width:18px;height:18px">{OLH}</div><div class="a" style="left:69px;top:365px;font-weight:700;font-size:11.2px;line-height:16px">Ollie</div>'
    b+=''.join(f'<div class="a" style="left:46px;top:{387.5+i*16.5}px;font-size:10.7px;line-height:16.5px;letter-spacing:-.15px;color:#262421;white-space:nowrap">{E(x)}</div>' for i,x in enumerate(body))
    b+=f'<div class="a" style="left:47.5px;top:443px;font-size:7.2px;line-height:10px;color:#77736d">{nm}</div><div class="a" style="left:46px;top:455px;height:23px;line-height:23px;border-radius:2px 6px 6px 6px;background:#e8e8ea;padding:0 8px;font-size:10.9px;letter-spacing:-.1px;white-space:nowrap">{E(m1)}</div><div class="a" style="right:46px;top:482px;height:23.5px;line-height:23.5px;border-radius:6px 2px 6px 6px;background:#0a84ff;color:#fff;padding:0 8px;font-size:10.9px;letter-spacing:-.1px;white-space:nowrap">{E(m2)}</div>'
    return f'<!doctype html><meta charset=utf8><style>{css}</style><body>{b}'
def grad():
    t=['girls don’t','overthink anymore.','we upload the whole','chat and let a little','AI named Ollie','overthink it for us']
    css=FF+OL+"*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Inter;background:radial-gradient(ellipse 62% 46% at 104% 66%,#ffca3a 0%,rgba(255,190,50,.85) 30%,rgba(255,160,40,0) 100%),linear-gradient(180deg,#ff2d55 0%,#ff4d3d 34%,#ff7a22 66%,#ff8a14 100%)}"
    return f'<!doctype html><meta charset=utf8><style>{css}</style><body><div style="position:absolute;left:0;top:0;width:1080px;height:1350px;display:flex;align-items:center;justify-content:center;text-align:center;color:#fff;font-weight:700;font-size:70px;line-height:84px;letter-spacing:-1.2px"><div>{"<br>".join(E(x) for x in t)}</div></div>'
def rev():
    css=FF+OL+"*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Inter}"
    im=b64('desk.jpg')
    return f'''<!doctype html><meta charset=utf8><style>{css}</style><body><img src="data:image/jpeg;base64,{im}" style="position:absolute;width:1080px;height:1350px;object-fit:cover">
<div style="position:absolute;top:92px;left:0;width:1080px;text-align:center"><span style="display:inline-block;background:#d9202b;color:#fff;font-weight:900;font-size:58px;letter-spacing:2px;line-height:88px;padding:0 36px;border-radius:6px">REVEALED</span></div>
<div style="position:absolute;top:192px;left:60px;width:960px;background:#fff;text-align:center;font:400 78px/94px AN;color:#0b0b0b;padding:16px 10px 20px;text-transform:uppercase;letter-spacing:.5px">The pattern Ollie<br>spots in a chat<br>before a breakup</div>
<div class="ol" style="right:70px;bottom:80px;width:240px;height:240px;box-shadow:0 0 0 8px #fff,0 10px 40px rgba(0,0,0,.5);background:#fff;border:0">{OLH}</div>'''
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(); 
        async def shot(h,w,hh,s,out):
            pg=await br.new_page(viewport={'width':w,'height':hh},device_scale_factor=s);await pg.set_content(h);await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(250);await pg.screenshot(path=out);await pg.close()
        for x in P: await shot(play(x),360,640,3,f'play_{x[0]}.png')
        await shot(grad(),1080,1350,1,'grad.png')
        if os.path.exists('desk.jpg'): await shot(rev(),1080,1350,1,'rev.png')
        await br.close()
asyncio.run(main())

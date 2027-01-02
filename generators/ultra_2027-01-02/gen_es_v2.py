"""Spanje v2: 5 pm / 9 pm (bron Brandon 2338060337111205) en bruidstaart (bron 1969105274465391).
Foto's uit generators/14dagen_2026-12-30/img, lokaal zachter gemaakt (telefoonvervaging), geen nieuwe AI-beelden.
Gebruik: python3 gen_es_v2.py <uitvoermap>"""
import base64,io,os,sys
import numpy as np
from PIL import Image,ImageFilter,ImageChops
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));G=H+'/../14dagen_2026-12-30/';out=sys.argv[1];os.makedirs(out,exist_ok=True)
def zacht(n,blur,bloom,ruis,mb):
    im=Image.open(f'{G}img/{n}.jpg').convert('RGB');W,Hh=im.size
    im=im.resize((int(W*.62),int(Hh*.62)),Image.LANCZOS).filter(ImageFilter.GaussianBlur(blur))
    a=np.asarray(im).astype(float);a=sum(np.roll(a,k,1)*1. for k in range(-mb,mb+1))/(2*mb+1);im=Image.fromarray(a.astype('uint8'))
    im=ImageChops.screen(im,im.filter(ImageFilter.GaussianBlur(22)).point(lambda v:int(v*bloom)))
    a=np.asarray(im).astype(float);r=np.random.default_rng(3)
    a=14+a*.93+r.normal(0,ruis,a.shape[:2])[...,None]+r.normal(0,ruis*.5,a.shape)
    im=Image.fromarray(a.clip(0,255).astype('uint8')).resize((W*3//2,Hh*3//2),Image.BICUBIC)
    b=io.BytesIO();im.save(b,'JPEG',quality=70);return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
A,B=zacht('s12a',.8,.14,2.4,1),zacht('s12b',.7,.16,3.2,1)
WA='data:image/svg+xml;base64,'+base64.b64encode(open(G+'wa.svg','rb').read()).decode()
TK='<svg width="40" height="24" viewBox="0 0 15 9" style="vertical-align:-3px;margin-left:6px"><path d="M1 5l2.6 2.8L9 1.3M6.3 7.5l.6.5L12.8 1.3" fill="none" stroke="#53a4eb" stroke-width="1.3" stroke-linecap="round"/></svg>'
tail=lambda me:f'<svg width="26" height="30" viewBox="0 0 26 30" style="position:absolute;bottom:0;{"right:-17px" if me else "left:-17px;transform:scaleX(-1)"}"><path d="M0 0 C4 16 12 25 26 30 L0 30 Z" fill="{"#d9fdd3" if me else "#fff"}"/></svg>'
CSS='<meta charset=utf8><style>*{margin:0;box-sizing:border-box}body{width:1080px;position:relative;overflow:hidden;font-family:Inter,"Noto Color Emoji",Arial,sans-serif;color:#111}.p{position:absolute;left:0;width:1080px}.h{position:absolute;left:48px;color:#fff;font-weight:800;font-size:92px;line-height:110px;letter-spacing:-3px;text-shadow:0 3px 16px rgba(0,0,0,.6)}.w{position:absolute;border-radius:24px;padding:12px 26px 14px;font-size:40px;line-height:54px;letter-spacing:-.4px;white-space:nowrap;filter:drop-shadow(0 2px 3px rgba(0,0,0,.2))}.w i{font-style:normal;font-size:24px;color:#6f7973;margin-left:20px;position:relative;top:9px}.q{position:absolute;left:0;right:0;text-align:center}.q b{display:inline-block;background:#fff;font-weight:800;font-size:76px;line-height:100px;letter-spacing:-2px;border-radius:24px;padding:6px 36px 14px}.r{display:flex;margin-bottom:30px}.b{position:relative;max-width:760px;border-radius:26px;padding:20px 32px 16px;font-size:45px;line-height:60px;letter-spacing:-.6px;filter:drop-shadow(0 2px 2px rgba(0,0,0,.1))}.b i{font-style:normal;float:right;margin:14px 0 0 26px;font-size:28px;line-height:44px;color:#6f7973}</style>'
def wb(me,t,tm,top):return f'<div class=w style="{"right:46px" if me else "left:42px"};top:{top}px;border-bottom-{"right" if me else "left"}-radius:5px;background:{"#d9fdd3" if me else "#fff"}">{tail(me)}<span style="position:relative">{t}<i>{tm}{TK if me else ""}</i></span></div>'
def cita(h):
    k=h==1920;y=560 if k else 450;o=(600,690,800) if k else (458,548,656)
    return CSS+f'<body style="height:{h}px;background:#111"><div class=p style="top:0;height:{y-6}px;background:url({A}) center {"20%" if k else "6%"}/cover"></div><div class=p style="top:{y}px;bottom:0;background:url({B}) center {"10%" if k else "52%"}/cover"></div><div class=p style="top:{y}px;height:230px;background:linear-gradient(rgba(0,0,0,.5),transparent)"></div><div class=h style="top:{150 if k else 40}px">17:00</div>{wb(1,"¿esto es una cita?","17:00",y-196)}{wb(0,"¡¡no!! son solo tacos","17:00",y-106)}<div class=h style="top:{y+30}px">21:00</div>{wb(1,"¿esto es una cita?","21:00",y+o[0])}{wb(0,"he planchado una camisa para comer tacos","21:00",y+o[1])}<div class=q style="top:{y+o[2]}px"><b>¿Es tímido o solo majo?</b></div>'
def taart(h):
    k=h==1920;y=740 if k else 560
    b=lambda me,t,tm:f'<div class=r style="justify-content:{"flex-end" if me else "flex-start"}"><div class=b style="border-bottom-{"right" if me else "left"}-radius:5px;background:{"#d9fdd3" if me else "#fff"}">{tail(me)}{t}<i>{tm}{TK if me else ""}</i></div></div>'
    return CSS+f'<body style="height:{h}px;background:#efe9df url({WA}) 0 0/1080px auto"><div class=p style="top:0;height:{y}px;background:#f8b9c8"></div><div style="position:absolute;left:70px;bottom:{h-y+26}px;color:#5d0c2c;font-weight:800;font-size:{86 if k else 80}px;line-height:1em;letter-spacing:-3px">Mi mejor<br>amiga se casa.<br>No soy dama de honor.<br>Yo hago la tarta.<br>¿Le digo algo?</div><div style="position:absolute;left:58px;right:58px;top:{y+44}px">{b(0,"al final me haces la tarta para el sábado, ¿no? de 3 pisos 💕","21:14")}{b(1,"¡claro! oye, ¿y quiénes son las damas de honor?","21:15")}{b(0,"solo Marta, Nuria, Paula y la hermana de Paula","21:18")}</div>'
with sync_playwright() as pw:
    br=pw.chromium.launch()
    for nr,n,f in(('01','bruidstaart',taart),('03','5pm-9pm',cita)):
        for h,s in((1350,'4x5'),(1920,'9x16')):
            p=br.new_page(viewport={'width':1080,'height':h});p.set_content(f(h));p.evaluate('document.fonts.ready')
            bad=p.evaluate("[...document.querySelectorAll('.w,.b,.q b,.h')].filter(e=>{let r=e.getBoundingClientRect();return r.left<20||r.right>1060||r.bottom>innerHeight-10}).length")
            q=f'{out}/ES_2027-01-02_{nr}_{n}_{s}.jpg';p.screenshot(path=q,type='jpeg',quality=93);print(q,'buiten beeld:',bad)

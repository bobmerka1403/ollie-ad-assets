"""Look 8 pm / 8 am, v2 (FR en IT). Bron-look: Brandon 2282322305647266 (FR), 1176555145112600 (IT).
Gebruik: python3 gen_s11_v2.py <uitvoermap>"""
import base64,os,sys
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));out=sys.argv[1];os.makedirs(out,exist_ok=True)
u=lambda n:'data:image/jpeg;base64,'+base64.b64encode(open(f'{H}/img/{n}.jpg','rb').read()).decode()
A,B=u('s11a_v2'),u('s11b_v2')
TK='<svg width="40" height="24" viewBox="0 0 15 9" style="vertical-align:-3px;margin-left:6px"><path d="M1 5l2.6 2.8L9 1.3M6.3 7.5l.6.5L12.8 1.3" fill="none" stroke="#53a4eb" stroke-width="1.3" stroke-linecap="round"/></svg>'
L={'FR':dict(t1='20 h',t2='8 h du mat',a='je te supporte pas',b1='arrête de me fixer alors',b2='rends-moi mon t-shirt alors',q='On est quoi maintenant\u00a0?'),
'IT':dict(s=72,t1='Le 8 di sera',t2='Le 8 di mattina',a='non ti sopporto',b1='e allora smettila di guardarmi',b2='e allora ridammi la maglietta',q='E adesso cosa siamo?')}
def wb(me,t,tm,top):
    c='#d9fdd3' if me else '#fff'
    tail=(f'<svg width="26" height="30" viewBox="0 0 26 30" style="position:absolute;bottom:0;{"right:-17px" if me else "left:-17px;transform:scaleX(-1)"}"><path d="M0 0 C4 16 12 25 26 30 L0 30 Z" fill="{c}"/></svg>')
    return f'<div class=w style="{"right:46px" if me else "left:42px"};top:{top}px;background:{c}">{tail}<span style="position:relative">{t}<i>{tm}{TK if me else ""}</i></span></div>'
def page(d,h):
    k=h==1920
    y,t1,a1,b1,a2,b2,q,pa=(560,160,366,454,578,666,776,'50% 30%') if k else (510,36,318,406,478,564,668,'50% 0')
    hd=lambda t,top,s=92:f'<div class=h style="top:{top}px;font-size:{s}px">{t}</div>'
    return f'''<meta charset=utf8><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:{h}px;position:relative;overflow:hidden;background:#111;font-family:Inter,Arial,sans-serif}}
.p{{position:absolute;left:0;width:1080px}}.h{{position:absolute;left:48px;color:#fff;font-weight:800;font-size:92px;line-height:110px;letter-spacing:-3px;text-shadow:0 3px 16px rgba(0,0,0,.6)}}
.w{{position:absolute;border-radius:24px;padding:12px 26px 14px;font-size:40px;line-height:54px;letter-spacing:-.4px;color:#111;white-space:nowrap;filter:drop-shadow(0 2px 3px rgba(0,0,0,.2))}}.w i{{font-style:normal;font-size:24px;color:#6f7973;margin-left:20px;position:relative;top:9px}}
.q{{position:absolute;left:0;right:0;text-align:center}}.q b{{display:inline-block;background:#fff;color:#000;font-weight:800;font-size:76px;line-height:100px;letter-spacing:-2px;border-radius:24px;padding:6px 36px 14px;white-space:nowrap}}</style>
<div class=p style="top:0;height:{y-6}px;background:url({A}) {pa}/cover"></div><div class=p style="top:{y}px;bottom:0;background:url({B}) 50% 0/cover"></div>
<div class=p style="top:{y}px;height:260px;background:linear-gradient(rgba(0,0,0,.55),transparent)"></div>
{hd(d['t1'],t1,d.get('s',92))}{wb(1,d['a'],'20:04',a1)}{wb(0,d['b1'],'20:04',b1)}{hd(d['t2'],y+26)}{wb(1,d['a'],'08:06',y+a2)}{wb(0,d['b2'],'08:06',y+b2)}<div class=q style="top:{y+q}px"><b>{d['q']}</b></div>'''
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for l,d in L.items():
        for h,s in((1350,'4x5'),(1920,'9x16')):
            p=b.new_page(viewport={'width':1080,'height':h});p.set_content(page(d,h));p.evaluate('document.fonts.ready')
            bad=p.evaluate("[...document.querySelectorAll('.w,.q b,.h')].filter(e=>{let r=e.getBoundingClientRect();return r.left<20||r.right>1060||r.bottom>innerHeight-10}).length")
            f=f'{out}/{l}_8pm-8am_v2_{s}.jpg';p.screenshot(path=f,type='jpeg',quality=93);print(f,'buiten beeld:',bad)

# Maakt de acht TH-versies (Thais) uit de Koreaanse bron KR_4 (afgeleid van TW/tools/bouw_tw.py). Elke vervanging moet precies raak zijn.
# gebruik: python3 bouw_th.py [nr ..]
import re,os,shutil,sys,json
L='/home/claude/ollie-ad-assets/video/namaak/landen';TH=L+'/TH';BRON=L+'/KR/KR_4_im-fine/src';LJ=L+'/_line'
J=lambda x:json.dumps(x,ensure_ascii=False)
F=[313,341,345,349,353,357,361,365,368,372,376,380,384,388,392,396,400]
FR=[0,2126,36495,44489,80935,111620,136721,156438,171010,180728,185982,187231,187376,187412]
FF=[197,200,204,205,210,215,220,225,230,235,240,243,244,245]
NAAM={1:'hope-ur-good',2:'over-him',3:'toxic-man',4:'im-fine',5:'fridge-space',6:'soon',7:'fights-man',8:'fights-woman'}
# ---------- bouwstenen van de rapportpagina's
G='#e9e4da';GR='#78f47c'
# maten: Y() rekent de coordinaten van de leestegel P<nr>.png (schaal .85 HD, uitsnede vanaf y 40, kolombreedte 612) om naar 360-maat
Y=lambda t:40+t/1.7
LUS="font-family:NSQ,Inter,NSL,'Noto Color Emoji'"
# vette aanhalingstekens in koppen en gele vlakken (Brandons tekens zijn zwaarder dan onze letter)
q=lambda t:t.replace('“','<span class="q">“</span>').replace('”','<span class="q">”</span>')
def h(t,top=93.4,x=24,fs=30.1,lh=40,extra=''):return f'<div class="h" style="top:{top}px;left:{x}px;font-size:{fs}px;line-height:{lh}px;{extra}">{q(t)}</div>'
def lab(t,ty,x=24,right=False,fs=15.5,extra=''):return f'<div class="lab" style="{"right" if right else "left"}:{x}px;top:{Y(ty)-11:.1f}px;font-size:{fs}px;line-height:22px;{extra}">{t}</div>'
def p(t,ty,extra=''):return f'<div class="p" style="top:{Y(ty)-11.75:.1f}px;{extra}">{t}</div>'
# ballon in tegelmaten: x0,y0,x1,y1 binnen de kolom; eerste regelmidden c1, regelafstand pit (tegelmaten)
def bub(i,t,x0,y0,x1,y1,fs,pl,c1=None,pit=None,r=14,rechts=False,extra=''):
    o='100% 50%' if rechts else '0 50%';rad=f'{r}px {r}px 3px {r}px' if rechts else f'{r}px {r}px {r}px 3px'
    c1=(y0+y1)/2 if c1 is None else c1;lh=(pit or 60)/1.7;pt=(c1-y0)/1.7-lh/2
    return f'<div class="a" id="{i}" style="left:{x0/1.7:.1f}px;top:{Y(y0):.1f}px;width:{(x1-x0)/1.7:.1f}px;height:{(y1-y0)/1.7:.1f}px;border-radius:{rad};background:{GR if rechts else G};color:#111;transform-origin:{o};white-space:nowrap;{extra}"><div class="a" style="{LUS};left:{pl}px;top:{pt:.2f}px;font-size:{fs}px;line-height:{lh:.2f}px">{t}</div></div>'
# geel: w,hh in 360-maat, cy = middelpunt in tegelmaten
def geel(i,t,w,cy,hh,fs,pl):return f'<div class="a y" id="{i}" style="left:24px;top:{Y(cy)-hh/2:.1f}px;width:{w}px;height:{hh}px;transform-origin:50% 50%"><div class="h" style="left:{pl}px;top:0;font-size:{fs}px;line-height:{hh}px;letter-spacing:0">{q(t)}</div></div>'
def paar(i,a,b,ty,hh=33.6,fs=16,pa=9.5,fb=18.6,lh=None,w=None):
    n=a.count('<br>')+1;lh=lh or hh
    return f'<div id="{i}"><div class="chip" style="{LUS};top:{Y(ty):.1f}px;height:{hh}px;line-height:{lh}px;font-size:{fs}px;padding:{(hh-n*lh)/2:.1f}px {pa}px 0;letter-spacing:0;border-radius:8px 8px 8px 2px;color:#111;{f"width:{w}px" if w else ""}">{a}</div><div class="yc y" style="top:{Y(ty)+(hh-31.4)/2:.1f}px;height:31.4px;line-height:31.4px;font-size:{fb}px;padding:0 4.7px;letter-spacing:0">{q(b)}</div></div>'
def stempel(t,x,y,w,hh,fs):return f'<div class="a" id="sm" style="left:{x-w/2:.1f}px;top:{y-hh/2:.1f}px;width:{w}px;height:{hh}px;border:3.6px solid #d5123a;border-radius:7px;color:#d5123a;font-size:{fs}px;font-weight:900;line-height:{hh-7.2:.1f}px;text-align:center;background:rgba(255,255,255,.75);white-space:nowrap">{t}</div>'
def teller(kop,a,b,n2,tekst,bw=5):
    N='font-size:67px;line-height:72px;font-weight:900;letter-spacing:-.6px;font-variant-numeric:tabular-nums;color:#111'
    return h(kop)+lab(a,196)+f'<div class="a" id="n61" style="left:24.300px;top:167.500px;{N}">0</div><div class="a" id="bb" style="left:24px;top:238.500px;height:20px;border-radius:4px;background:#111"></div><div id="yn">'+lab(b,414)+f'<div class="a" id="n2" style="left:24.300px;top:295.500px;{N}">{n2}</div><div class="a" style="left:24px;top:366.300px;width:{bw}px;height:20px;border-radius:2px;background:#f5d90a"></div></div>'+p(tekst,652)
def foto(cirkel,kop,tekst):
    c=''
    if cirkel:cx,cy,rx,ry,rot=cirkel;c=f'<path id="tc" d="M{cx} {cy-ry}a{rx} {ry} 0 1 1 -.1 0" stroke-linecap="round" stroke="#e2162f" stroke-width="4.200" fill="none" transform="rotate({rot} {cx} {cy})"/>'
    r=kop.split('<br>')
    if len(r)==1:k=f'<div class="a y" id="y1" style="left:24px;top:391.700px;height:46px;border-radius:2px"></div><div class="h" style="top:391.700px;left:29.500px;font-size:39.100px;line-height:46px;letter-spacing:0"><span id="h1">{r[0]}</span></div>'
    else:k=f'<div class="a y" id="y1" style="left:24px;top:384.200px;height:33px;border-radius:2px"></div><div class="a y" id="y2" style="left:24px;top:425.200px;height:33px;border-radius:2px"></div><div class="h" style="top:380.200px;left:27.500px;font-size:28.500px;line-height:41px;letter-spacing:0"><span id="h1">{r[0]}</span><br><span id="h2">{r[1]}</span></div>'
    return f'<div class="a" style="left:20.500px;top:90px;width:319px;height:274px;background:#fff;box-shadow:0 3px 12px rgba(0,0,0,.28);transform:rotate(-1.400deg)"><div class="a" style="left:7.500px;top:7.500px;right:7.500px;bottom:7.500px;overflow:hidden"><img src="couple.jpg" style="position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover"></div><svg class="a" style="left:0;top:0;overflow:visible" width="319" height="274">{c}</svg></div>'+k+p(tekst,768,'color:#9b9388')
# standaard-animaties
pop=lambda i,a,s=.66,r=0:f"{{const e=$('{i}');e.style.display=f>={a}?'block':'none';e.style.transform=`rotate({r}deg) scale(${{kf(f,[[{a},{s}],[{a}+1,.86],[{a}+2,.97],[{a}+3,1.02],[{a}+5,1]])}})`}}"
gl=lambda i,a,r:f"{{const e=$('{i}');e.style.display=f>={a}?'block':'none';e.style.transform=`rotate({r}deg) scale(${{kf(f,[[{a},1.4],[{a}+1,1.17],[{a}+2,1.05],[{a}+3,1]])}})`}}"
fade=lambda i,a:f"$('{i}').style.opacity=kf(f,[[{a}-1,0],[{a},.35],[{a}+1,.85],[{a}+2,1]]);"
stamp=lambda a,r:f"{{const e=$('sm');e.style.display=f>={a}?'block':'none';e.style.transform=`rotate({r}deg) scale(${{kf(f,[[{a},2],[{a}+1,1.35],[{a}+2,1.1],[{a}+3,.98],[{a}+5,1]])}})`}}"
tel=lambda N,f0,f1,x='':f"{{const t=ez((f-{f0})/17);$('n61').innerHTML=fmt({N}*t).replace(',','<span style=font-size:.8em>,</span>');$('bb').style.width=312*t+'px';$('yn').style.display=f>={f1}?'block':'none';{x}}}"
def slot(c=True):return "{const u=(a,d)=>{const t=cl((f-a)/d,0,1);return 1-(1-t)*(1-t)};"+("dash($('tc'),(f-563.3)/10.5);" if c else '')+"$('y1').style.width=W1*u(575.4,6)+'px';if($('y2'))$('y2').style.width=W2*u(588.7,7)+'px'}"
FIT='''let W1=0,W2=0;function fit(){document.querySelectorAll('#rp .yc').forEach(e=>{const c=e.previousElementSibling;if(c&&!e.dataset.vast)e.style.left=(c.offsetLeft+c.offsetWidth+9)+'px'});const g=(i,z)=>$(i)?$(i).getBoundingClientRect().width+z:0;W1=g('h1',$('h2')?8:11);W2=g('h2',8)}
'''
def bouw(nr,V):
    naam=f'TH_{nr}_{NAAM[nr]}';d=f'{TH}/{naam}';os.makedirs(d+'/src/fonts',exist_ok=True);os.makedirs(d+'/out',exist_ok=True)
    for x in os.listdir(TH+'/fonts'):shutil.copy(f'{TH}/fonts/{x}',d+'/src/fonts/'+x)
    for x in os.listdir(BRON+'/fonts'):shutil.copy(f'{BRON}/fonts/{x}',d+'/src/fonts/'+x)
    for a,b in V['foto'].items():shutil.copy(f'{L}/{a}',f'{d}/src/{b}')
    s=open(BRON+'/ad.html',encoding='utf8').read()
    def R(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(nr,a[:80],s.count(a));s=s.replace(a,b)
    def X(pat,new):
        nonlocal s
        s,k=re.subn(pat,lambda m:new,s,flags=re.S);assert k==1,(nr,pat[:60],k)
    R('lang="ko"','lang="th"');s=s.replace("'Noto Sans CJK KR'",'NST');R('</style>',''.join(f'@font-face{{font-family:{n};font-weight:{w};src:url(fonts/{f}-{w}.woff2)}}' for n,f,ww in (('NST','nst',(400,500,600,700,800,900)),('NSL','nsl',(400,500,600,700))) for w in ww)+'@font-face{font-family:NSQ;font-weight:400 500;src:url(fonts/lib-400.ttf);unicode-range:U+201C-201D}@font-face{font-family:NSQ;font-weight:600 900;src:url(fonts/lib-700.ttf);unicode-range:U+201C-201D}'+'.q{-webkit-text-stroke:.05em currentColor;margin:0 .035em}*{word-break:keep-all;line-break:strict}</style>')
    s,k=re.subn(r"(#hook\{[^}]*?|#end\{[^}]*?)'Inter',NST",r"\1'Inter',NSL",s);assert k==2,k;s=s.replace("font-family:'Inter'","font-family:NSQ,'Inter'")
    # css: maten van het origineel
    R('font-weight:700;font-size:21px;letter-spacing:-.95px;line-height:26.4px','font-weight:700;font-size:20.5px;letter-spacing:0;line-height:26.3px')
    R('top:13px;text-align:center;font-size:23.4px;font-weight:700;letter-spacing:-1px','top:13px;text-align:center;font-size:22.6px;line-height:33px;font-weight:700;letter-spacing:0')
    R('font-size:13.2px;line-height:15px;letter-spacing:-.3px;white-space:nowrap;padding:4.5px 9px 5px}','font-size:13.25px;line-height:19px;letter-spacing:0;white-space:nowrap;padding:6.1px 10.7px 6.2px}')
    R('.m small{display:block;font-size:8.6px;line-height:11px;font-weight:700;color:#6ea4ee}','.m small{display:block;font-size:9.6px;line-height:14px;font-weight:600;color:'+V['kleur']+'}')
    R('.m.r{right:37px;border-radius:11px}.m.l{left:30px}','.m.r{right:33.5px;border-radius:11px}.m.l{left:33.5px}')
    R('top:213px;text-align:center;color:#fff;font-size:15.6px;line-height:22px;font-weight:700;letter-spacing:-.6px','top:213.6px;text-align:center;color:#fff;font-size:16.35px;line-height:22px;font-weight:700;letter-spacing:0')
    R('.p{position:absolute;left:24px;font-size:15px;line-height:23.4px;letter-spacing:.15px','.p{position:absolute;left:24px;font-size:15.55px;line-height:23.5px;letter-spacing:0')
    R('font-weight:900;white-space:nowrap;letter-spacing:.4px;font-size:30px','font-weight:900;white-space:nowrap;letter-spacing:0;font-size:30px')
    R('border-radius:3px 6px 4px 7px','border-radius:4px')
    R('</style>',open(LJ+'/lijn.css',encoding='utf8').read()+'</style>')
    R('#win{left:0;top:0;width:360px;height:186px','#win{left:0;top:0;width:360px;height:199px');R('#000 12%,#000 86%,transparent 100%','#000 11%,#000 87%,transparent 100%')
    # hook, upload, lader
    X(r'(?<=<div id="hook">).*?(?=</div>)',V['hook'])
    R('여기에 카톡을 올려 주세요','ลากแชทมาวางตรงนี้');R('또는 눌러서 올리기','หรือเลือกไฟล์');R("'올리는 중...':'메시지 확인 중...'","'กำลังอัปโหลด…':'กำลังเช็กข้อความ…'");R('신호 강함','เนื้อหาแน่น');R('계속 →','ต่อไป →')
    R('Kakaotalk_Chat_민석 🐻.txt',V['bestand']);R('text-align:center;border-radius:3px;white-space:nowrap;transform:translateX(-50%) rotate(-3deg)','border-radius:3px;white-space:nowrap;transform:rotate(1deg);transform-origin:0 0')
    R('left:79px;top:80px;padding:0 7px;background:#2f6fdc;color:#fff;font-size:10.5px;line-height:17px;font-weight:600','left:18px;top:81px;padding:0 6px;background:#2f6fdc;color:#fff;font-size:10.5px;line-height:18.7px;font-weight:600')
    R('리포트가 완성됐어요','รายงานเสร็จแล้ว');R('left:0;right:0;top:112px;text-align:center;color:#fff;font-size:28px;font-weight:700;letter-spacing:-1.1px','left:0;right:0;top:112px;line-height:40px;text-align:center;color:#fff;font-size:27.7px;font-weight:700')
    R('left:108px;top:164px;width:144px','left:108px;top:164px;width:144px');R('리포트 읽기 →','อ่านรายงาน →')
    X(r'const L=\[.*?\]\];','const L='+J(V['chat'])+';');X(r'const HI=\[.*?\];','const HI='+J(V['hi'])+';')
    R('<small>민석</small>',f"<small>{V['wie']}</small>")
    X(r'const ST=\[.*?\]\];','const ST='+J([[a,b+'…'] for a,b in zip(F,V['st'])])+';');assert len(V['st'])==17,(nr,len(V['st']))
    R('MS.push([d,Y,n?35.5:24.5,HI.includes(t)]);Y+=n?46:35','MS.push([d,Y,n?45.3:31.3,HI.includes(t)]);Y+=n?52:38');R('a+(n?46:35)','a+(n?52:38)')
    R('-5+(f-313)*3.67:101.5+(f-341)*16.556','-3+(f-313)*3.65:104.05+(f-341)*16.675');R('-5+(F-313)*3.67:101.5+(F-341)*16.556','-3+(F-313)*3.65:104.05+(F-341)*16.675');R('Math.abs(s-c)<h/2+15','s-c>(kf(F+1,SC)>kf(F,SC)?-h/2-MARGE:-27.3)&&s-c<h/2+MARGE');R('const MS=[]','const MARGE=12,MS=[]')
    N=V['n'];X(r'\[\[197,0\],\[200,2126\].*?\[245,187412\]\]',J([[a,-int(-N*b//187412)] for a,b in zip(FF,FR)]))
    R('font-weight:800;letter-spacing:-1.5px;white-space:nowrap','font-weight:800;letter-spacing:.2px;white-space:nowrap');R('const NUMF=60;','const NUMF=61;');R('<svg width="41" height="41"','<svg width="47" height="47"');R("vertical-align:-5px\"><path d=\"M12 3.500","vertical-align:-7px;margin-left:-7px\"><path d=\"M12 3.500")
    R("F.style.left=(fx-80)+'px'","F.style.left=(fx-95)+'px'")
    R("F.style.transform=`scale(${fs})`","F.style.transform=`rotate(${kf(f,[[134,3],[138,1.5],[142,-.5],[146,-2.5],[150,-4],[156,-5]])}deg) scale(${fs})`");R("const cx=dr?fx+13:","const cx=dr?fx-4:");R("cy=dr?fy+8:","cy=dr?fy+4:")
    R('[[134,346],[138,313],','[[134,366],[138,322],');R('[[134,446],[138,417],','[[134,455],[138,420],');R('[[168,1],[169,.9],[170,.73],[171,.3]]','[[168,1],[169,.92],[170,.8],[171,.6],[173,.3]]');R('[[169,1],[170,.8],[171,0]]','[[169,1],[170,.85],[172,.35],[174,0]]');R('const dr=f<171','const dr=f<174');R('$(\'bx2\').style.display=f>=172','$(\'bx2\').style.display=f>=173')
    R("$('bx2').style.display=f>=173&&f<197","$('bx2').style.display=f>=173&&f<200");R("$('bx3').style.display=f>=197","$('bx3').style.display=f>=200");R("f<183?","f<185?")
    R("$('num').style.top='35px';$('sig').style.display=big?'block':'none'","$('num').style.top='35px';$('num').style.transform=`scale(${kf(f,[[200,.82],[201,.9],[204,1]])})`;$('sig').style.display=f>=244?'block':'none';$('sig').style.opacity=kf(f,[[243,.2],[249,1]])")
    # rapport
    i=s.index('const PG=[');j=s.index('/* KakaoTalk-achtig slot */')
    s=s[:i]+'const PG=['+',\n'.join(f'[{fr},HD({pn})+`{html}`]' for fr,(pn,html) in zip((419,466,513,560),V['pag']))+'];\nlet CUR=-1;\n'+FIT+"function dash(el,t){const n=el.getTotalLength();el.style.strokeDasharray=n;el.style.strokeDashoffset=n*(1-cl(t,0,1));el.style.opacity=t>0?1:0}\nconst ez=t=>1-Math.pow(1-cl(t,0,1),2.8);\nfunction rp(f){let k=0;PG.forEach((p,i)=>{if(f>=p[0])k=i});if(k!=CUR){$('rp').innerHTML=PG[k][1];CUR=k;fit()}\n const d=f-PG[k][0];$('rp').style.top=([18,8,3,1][d]??0)+'px';\n"+'\n'.join(f' if(k=={i}){{{x}}}' for i,x in enumerate(V['rp']))+'}\n'+s[j:]
    R('<em>${n} / 6</em>','<em>หน้า ${n} จาก 6</em>');R('.hd em{position:absolute;right:0;top:6px;font-size:11px','.hd em{position:absolute;right:0;top:3.2px;font-size:11.8px')
    # alle lettertypen vooraf laden, anders meet fit() op een vervangletter
    R('<div id="hook">','<div style="position:absolute;left:0;top:0;visibility:hidden;white-space:nowrap">'+''.join(f'<span style="font-family:NSQ,Inter,{n};font-weight:{w}">“กั้”1</span>' for n,ww in (('NST',(400,500,600,700,800,900)),('NSL',(400,500,600,700))) for w in ww)+'</div><div id="hook">')
    # berichtenscherm: KakaoTalk eruit, LINE-achtig blok erin
    i=s.index('<div class="sc" id="sI"');j=s.index('<div class="sc" id="sE">');s=s[:i]+'<div class="sc" id="sI"></div>\n'+s[j:]
    i=s.index('/* KakaoTalk-achtig slot */');j=s.index('function place(')
    if 'lijn' in V:
        c=V['lijn'];lj=open(LJ+'/lijn.js',encoding='utf8').read();assert lj.count('10:14')==1;lj=lj.replace('10:14','22:14')
        s=s[:i]+lj+open(TH+'/tools/toetsen-th.js',encoding='utf8').read()+"const im=Lijn_TH($('sI'),Object.assign("+J(c)+",{foto:'couple.jpg',onder:'รายงานของ Ollie',tijd:'22:14',gelezen:'อ่านแล้ว'}));\n"+s[j:]
    else:
        s=s[:i]+s[j:];X(r" else if\(f<732\)\{show\('sI'\);im\(f\)\}\n",'');R('[[777,0],[781,1]]','[[653,0],[657,1]]');R('[[808,0],[812,1]]','[[684,0],[688,1]]')
    # eindscherm
    R('사연 없는<br>카톡방은 없다.','ทุกแชท<br>มีเรื่องซ่อนอยู่');R('내 카톡 수사 의뢰하기','แล้วแชทของคุณล่ะ');R('top:201px;font-size:33.5px;line-height:39px;letter-spacing:-1.2px','top:204.500px;font-size:33px;line-height:48.4px');R('top:298px;font-size:33.5px;line-height:39px;color:#ffe033;letter-spacing:-1.1px','top:299.500px;font-size:33px;line-height:48.4px;color:#ffe033')
    R('fill="#fbe300"/>','fill="#22c65b"/>');R('fill="#3a2a25"/>','fill="#fff"/>')
    R('top:411px;font-weight:400;font-size:15.6px','top:416px;font-weight:400;font-size:15.2px')
    k=s.index('const L=[');s=s[:k].replace('…','<span class="el">...</span>')+s[k:].replace('…','<span class=el>...</span>') # smalle puntjes zoals het origineel
    R("$('um').textContent=","$('um').innerHTML=");R('</style>','.el{letter-spacing:-.085em;margin-right:.085em}</style>')
    r=re.findall(r'[\uac00-\ud7a3\u3131-\u318e]+',re.sub(r'/\*.*?\*/','',s,flags=re.S));assert not r,(nr,'Koreaans over',r[:5])
    assert 'Brandon' not in s and 'brandon' not in s
    open(d+'/src/ad.html','w',encoding='utf8').write(s);print(naam,'ok')
sys.path.insert(0,os.path.dirname(__file__))
exec(open(os.path.dirname(os.path.abspath(__file__))+'/inhoud_th.py',encoding='utf8').read())
for n in ([int(x) for x in sys.argv[1:]] or VID):bouw(n,VID[n]())

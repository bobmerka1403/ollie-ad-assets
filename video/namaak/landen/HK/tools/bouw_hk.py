# Maakt de acht HK-versies (Kantonees, Hongkong) uit de Koreaanse bron KR_4; afgeleid van TW/tools/bouw_tw.py, WhatsApp-blok uit FR_3. Elke vervanging moet precies raak zijn.
# gebruik: python3 bouw_hk.py [nr ..]
import re,os,shutil,sys,json
L='/home/claude/ollie-ad-assets/video/namaak/landen';TW=L+'/HK';BRON=L+'/KR/KR_4_im-fine/src'
J=lambda x:json.dumps(x,ensure_ascii=False)
F=[313,341,345,349,353,357,361,365,368,372,376,380,384,388,392,396,400]
FR=[0,2126,36495,44489,80935,111620,136721,156438,171010,180728,185982,187231,187376,187412]
FF=[197,200,204,205,210,215,220,225,230,235,240,243,244,245]
NAAM={1:'hope-ur-good',2:'over-him',3:'toxic-man',4:'im-fine',5:'fridge-space',6:'soon',7:'fights-man',8:'fights-woman'}
# ---------- bouwstenen van de rapportpagina's
G='#e9e4da';GR='#d9fdd3'
def h(t,top=91.3,x=24,fs=30.3,lh=32.6,extra=''):return f'<div class="h" style="top:{top}px;left:{x}px;font-size:{fs}px;line-height:{lh}px;{extra}">{t}</div>'
def lab(t,c,x=24,right=False,fs=15.1,extra=''):return f'<div class="lab" style="{"right" if right else "left"}:{x}px;top:{c-10:.1f}px;font-size:{fs}px;line-height:20px;{extra}">{t}</div>'
def p(t,c,extra=''):return f'<div class="p" style="top:{c-11.9:.1f}px;{extra}">{t}</div>'
# ballon: x,y,w,h (360-maat), rechts=groen aan de rechterkant
def bub(i,t,x,y,w,hh,fs,lh=None,pl=0,r=14,rechts=False,extra=''):
    o='100% 50%' if rechts else '0 50%';rad=f'{r}px {r}px 3px {r}px' if rechts else f'{r}px {r}px {r}px 3px'
    n=t.count('<br>')+1;lh=lh or hh;pt=(hh-n*lh)/2
    return f'<div class="a" id="{i}" style="left:{x}px;top:{y}px;width:{w}px;height:{hh}px;border-radius:{rad};background:{GR if rechts else G};font-size:{fs}px;line-height:{lh}px;padding:{pt:.2f}px 0 0 {pl}px;color:#111;transform-origin:{o};white-space:nowrap;{extra}">{t}</div>'
def geel(i,t,x,y,w,hh,fs,pl):return f'<div class="a y" id="{i}" style="left:{x}px;top:{y}px;width:{w}px;height:{hh}px;transform-origin:36% 50%"><div class="h" style="left:{pl}px;top:0;font-size:{fs}px;line-height:{hh}px;letter-spacing:0">{t}</div></div>'
def paar(i,a,b,y,hh=30,fs=15.4,pa=9.5,fb=19.2):return f'<div id="{i}"><div class="chip" style="top:{y}px;height:{hh}px;line-height:{hh}px;font-size:{fs}px;padding:0 {pa}px;letter-spacing:0;border-radius:6px 6px 6px 2px">{a}</div><div class="yc y" style="top:{y+1}px;height:27px;line-height:27px;font-size:{fb}px;letter-spacing:0">{b}</div></div>'
def stempel(t,x,y,w,hh,fs):return f'<div class="a" id="sm" style="left:{x-w/2:.1f}px;top:{y-hh/2:.1f}px;width:{w}px;height:{hh}px;border:3.6px solid #d5123a;border-radius:7px;color:#d5123a;font-size:{fs}px;font-weight:900;line-height:{hh-8.4:.1f}px;text-align:center;background:rgba(255,255,255,.75);white-space:nowrap">{t}</div>'
def teller(kop,a,b,n2,tekst,bw=5):
    N='font-size:66px;line-height:72px;font-weight:900;letter-spacing:-.6px;font-variant-numeric:tabular-nums;color:#111'
    return h(kop)+lab(a,148.6)+f'<div class="a" id="n61" style="left:24px;top:157px;{N}">0</div><div class="a" id="bb" style="left:24px;top:229px;height:20px;border-radius:4px;background:#111"></div><div id="yn">'+lab(b,275.5)+f'<div class="a" id="n2" style="left:24px;top:284px;{N}">{n2}</div><div class="a" style="left:24px;top:356px;width:{bw}px;height:20px;border-radius:2px;background:#f5d90a"></div></div>'+p(tekst,413.2)
def foto(cirkel,kop,tekst,pos='50% 50%'):
    c=''
    if cirkel:cx,cy,rx,ry,rot=cirkel;c=f'<path id="tc" d="M{cx} {cy-ry}a{rx} {ry} 0 1 1 -.1 0" stroke-linecap="round" stroke="#e2162f" stroke-width="4.200" fill="none" transform="rotate({rot} {cx} {cy})"/>'
    r=kop.split('<br>')
    if len(r)==1:k=f'<div class="a y" id="y1" style="left:24px;top:387px;height:45px;border-radius:2px"></div><div class="h" style="top:387px;left:28px;font-size:39px;line-height:45px;letter-spacing:0"><span id="h1">{r[0]}</span></div>'
    else:k=f'<div class="a y" id="y1" style="left:24px;top:380.700px;height:33px;border-radius:2px"></div><div class="a y" id="y2" style="left:24px;top:414.700px;height:33px;border-radius:2px"></div><div class="h" style="top:380.200px;left:26.500px;font-size:29px;line-height:34px;letter-spacing:0"><span id="h1">{r[0]}</span><br><span id="h2">{r[1]}</span></div>'
    return f'<div class="a" style="left:20.500px;top:90px;width:319px;height:274px;background:#fff;box-shadow:0 3px 12px rgba(0,0,0,.28);transform:rotate(-1.400deg)"><div class="a" style="left:7.500px;top:7.500px;right:7.500px;bottom:7.500px;overflow:hidden"><img src="couple.jpg" style="position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;object-position:{pos}"></div><svg class="a" style="left:0;top:0;overflow:visible" width="319" height="274">{c}</svg></div>'+k+p(tekst,490.7,'color:#9b9388')
# standaard-animaties
pop=lambda i,a,s=.66,r=0:f"{{const e=$('{i}');e.style.display=f>={a}?'block':'none';e.style.transform=`rotate({r}deg) scale(${{kf(f,[[{a},{s}],[{a}+1,.86],[{a}+2,.97],[{a}+3,1.02],[{a}+5,1]])}})`}}"
gl=lambda i,a,r:f"{{const e=$('{i}');e.style.display=f>={a}?'block':'none';e.style.transform=`rotate({r}deg) scale(${{kf(f,[[{a},1.4],[{a}+1,1.17],[{a}+2,1.05],[{a}+3,1]])}})`}}"
fade=lambda i,a:f"$('{i}').style.opacity=kf(f,[[{a}-1,0],[{a},.35],[{a}+1,.85],[{a}+2,1]]);"
stamp=lambda a,r:f"{{const e=$('sm');e.style.display=f>={a}?'block':'none';e.style.transform=`rotate({r}deg) scale(${{kf(f,[[{a},2],[{a}+1,1.35],[{a}+2,1.1],[{a}+3,.98],[{a}+5,1]])}})`}}"
tel=lambda N,f0,f1,x='':f"{{const t=ez((f-{f0})/17);$('n61').textContent=fmt({N}*t);$('bb').style.width=312*t+'px';$('yn').style.display=f>={f1}?'block':'none';{x}}}"
def slot(c=True):return "{const u=(a,d)=>{const t=cl((f-a)/d,0,1);return 1-(1-t)*(1-t)};"+("dash($('tc'),(f-563.3)/10.5);" if c else '')+"$('y1').style.width=W1*u(575.4,6)+'px';if($('y2'))$('y2').style.width=W2*u(588.7,7)+'px'}"
FIT='''let W1=0,W2=0;function fit(){document.querySelectorAll('#rp .yc').forEach(e=>{const c=e.previousElementSibling;if(c&&!e.dataset.vast)e.style.left=(c.offsetLeft+c.offsetWidth+9)+'px'});const g=(i,z)=>$(i)?$(i).getBoundingClientRect().width+z:0;W1=g('h1',$('h2')?5:10);W2=g('h2',5)}
'''
# WhatsApp-blok (css, html, js) uit FR_3, met het Cangjie-toetsenbord van Brandons HK-versie
_b=open(L+'/FR/FR_3_toxic-man/src/ad.html',encoding='utf8').read()
def _uit(a,b):i=_b.index(a);return _b[i:_b.index(b,i)]
def _r(t,*p):
    for a,b in p:
        assert t.count(a)==1,(a[:80],t.count(a));t=t.replace(a,b)
    return t
WA_CSS=_uit('/* WA-BEGIN css','/* WA-END css')
WA_HTML=_r(_uit('<div class="sc" id="sI">','<!-- WA-END html'),('en ligne','在線'))
WA_JS=re.sub(r'const WA=\{.*?\};\n',lambda m:'const WA=@@WA@@;\n',_uit('/* WA-BEGIN js','/* WA-END js'),count=1,flags=re.S)
WA_JS=re.sub(r'const WKR=.*?;\n',lambda m:"const WKR=[['手田水口廿卜山戈人心',5.7,35.35,30.3,48],['日尸木火土竹十大中',18.6,36.6,30.3,98],['重難金女月弓一',65.4,33.5,27.6,148]];\n",WA_JS,count=1,flags=re.S)
_streep=lambda x:f'<div class="a" style="left:{x}px;top:13px;width:1px;height:20px;background:#c3c5cb"></div>'
WA_HTML=WA_HTML.replace('id="wst" style="left:11px;top:6px;font-size:15px','id="wst" style="left:11px;top:6px;font-size:15.7px').replace('font-size:15px;line-height:20px;white-space:pre','font-size:15.7px;line-height:20px;white-space:pre')
WA_JS=_r(WA_JS,("wctx.font='15px Inter'","wctx.font=\"15.7px Inter,'Noto Sans CJK HK'\""),('<div class="wk${up?\'\':\' g\'}"','<div class="wk g"'),
 ("'"+_streep(119)+_streep(239)+"'","(sg[1]?'"+_streep(119)+"':'')+(sg[2]?'"+_streep(239)+"':'')"),
 ("b.style.display=f>WA.sent","{const w=WA.bw-(f<WA.tick2?3.5:0);b.style.width=w+'px';b.style.left=(346-w)+'px'}b.style.display=f>WA.sent"))
def bouw(nr,V):
    naam=f'HK_{nr}_{NAAM[nr]}';d=f'{TW}/{naam}';os.makedirs(d+'/src/fonts',exist_ok=True);os.makedirs(d+'/out',exist_ok=True)
    for x in os.listdir(BRON+'/fonts'):shutil.copy(f'{BRON}/fonts/{x}',d+'/src/fonts/'+x)
    for a,b in V['foto'].items():shutil.copy(f'{L}/{a}',f'{d}/src/{b}')
    s=open(BRON+'/ad.html',encoding='utf8').read()
    def R(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(nr,a[:80],s.count(a));s=s.replace(a,b)
    def X(pat,new):
        nonlocal s
        s,k=re.subn(pat,lambda m:new,s,flags=re.S);assert k==1,(nr,pat[:60],k)
    R('lang="ko"','lang="zh-Hant-HK"');s=s.replace('Noto Sans CJK KR','Noto Sans CJK HK')
    # css: maten van het origineel
    R('font-weight:700;font-size:21px;letter-spacing:-.95px;line-height:26.4px','font-weight:700;font-size:21.3px;letter-spacing:0;line-height:26.4px')
    R('top:13px;text-align:center;font-size:23.4px;font-weight:700;letter-spacing:-1px','top:16px;text-align:center;font-size:22.4px;line-height:33px;font-weight:700;letter-spacing:0')
    R('font-size:13.2px;line-height:15px;letter-spacing:-.3px;white-space:nowrap;padding:4.5px 9px 5px}','font-size:13.2px;line-height:16px;letter-spacing:0;white-space:nowrap;padding:5.8px 10.7px 5.8px}')
    R('.m small{display:block;font-size:8.6px;line-height:11px;font-weight:700;color:#6ea4ee}','.m small{display:block;font-size:9.1px;line-height:12px;font-weight:700;color:'+V['kleur']+'}')
    R('.m.r{right:37px;border-radius:11px}.m.l{left:30px}','.m.r{right:33.5px;border-radius:11px}.m.l{left:33.5px}')
    R('top:213px;text-align:center;color:#fff;font-size:15.6px;line-height:22px;font-weight:700;letter-spacing:-.6px','top:215.6px;text-align:center;color:#fff;font-size:16px;line-height:22px;font-weight:700;letter-spacing:0')
    R('.p{position:absolute;left:24px;font-size:15px;line-height:23.4px;letter-spacing:.15px','.p{position:absolute;left:24px;font-size:15.5px;line-height:23.4px;letter-spacing:0')
    R('font-weight:900;white-space:nowrap;letter-spacing:.4px;font-size:30px','font-weight:900;white-space:nowrap;letter-spacing:0;font-size:30px')
    R('border-radius:3px 6px 4px 7px','border-radius:4px')
    R('</style>',WA_CSS+'</style>')
    R('#win{left:0;top:0;width:360px;height:186px','#win{left:0;top:0;width:360px;height:199px');R('#000 12%,#000 86%,transparent 100%','#000 11%,#000 87%,transparent 100%')
    # hook, upload, lader
    X(r'(?<=<div id="hook">).*?(?=</div>)',V['hook'])
    R('여기에 카톡을 올려 주세요','上載你嘅 WhatsApp 對話');R('또는 눌러서 올리기','或者拖個檔案入嚟');R("'올리는 중...':'메시지 확인 중...'","'上載緊…':'檢查緊訊息…'");R('신호 강함','夠晒料');R('계속 →','繼續 →')
    R('Kakaotalk_Chat_민석 🐻.txt',V['bestand']);R('text-align:center;border-radius:3px;white-space:nowrap;transform:translateX(-50%) rotate(-3deg)','border-radius:3px;white-space:nowrap;transform:rotate(1deg);transform-origin:0 0')
    R('left:79px;top:80px;padding:0 7px;background:#2f6fdc;color:#fff;font-size:10.5px;line-height:17px;font-weight:600','left:18px;top:81px;padding:0 6px;background:#2f6fdc;color:#fff;font-size:10.9px;line-height:18.5px;font-weight:600')
    R('리포트가 완성됐어요','你份報告準備好喇');R('left:0;right:0;top:112px;text-align:center;color:#fff;font-size:28px;font-weight:700;letter-spacing:-1.1px','left:0;right:0;top:115px;line-height:40px;text-align:center;color:#fff;font-size:27.4px;font-weight:700')
    R('left:108px;top:164px;width:144px','left:123.4px;top:164px;width:113.2px');R('리포트 읽기 →','睇報告 →')
    X(r'const L=\[.*?\]\];','const L='+J(V['chat'])+';');X(r'const HI=\[.*?\];','const HI='+J(V['hi'])+';')
    R('<small>민석</small>',f"<small>{V['wie']}</small>")
    X(r'const ST=\[.*?\]\];','const ST='+J([[a,b+'…'] for a,b in zip(F,V['st'])])+';');assert len(V['st'])==17,(nr,len(V['st']))
    R('MS.push([d,Y,n?35.5:24.5,HI.includes(t)]);Y+=n?46:35','MS.push([d,Y,n?39.6:27.6,HI.includes(t)]);Y+=n?46.5:35');R('a+(n?46:35)','a+(n?46.5:35)')
    R('-5+(f-313)*3.67:101.5+(f-341)*16.556','-3+(f-313)*3.65:104.05+(f-341)*16.675');R('-5+(F-313)*3.67:101.5+(F-341)*16.556','-3+(F-313)*3.65:104.05+(F-341)*16.675');R('<h/2+15','<h/2+MARGE');R('const MS=[]','const MARGE=9.7,MS=[]')
    N=V['n'];X(r'\[\[197,0\],\[200,2126\].*?\[245,187412\]\]',J([[a,-int(-N*b//187412)] for a,b in zip(FF,FR)]))
    R('font-weight:800;letter-spacing:-1.5px;white-space:nowrap','font-weight:800;letter-spacing:.2px;white-space:nowrap');R('const NUMF=60;','const NUMF=61;');R('<svg width="41" height="41"','<svg width="47" height="47"');R("vertical-align:-5px\"><path d=\"M12 3.500","vertical-align:-7px;margin-left:-7px\"><path d=\"M12 3.500")
    R("F.style.left=(fx-80)+'px'","F.style.left=(fx-95)+'px'")
    R("F.style.transform=`scale(${fs})`","F.style.transform=`rotate(${kf(f,[[134,3],[138,1.5],[142,-.5],[146,-2.5],[150,-4],[156,-5]])}deg) scale(${fs})`");R("const cx=dr?fx+13:","const cx=dr?fx-4:");R("cy=dr?fy+8:","cy=dr?fy+4:")
    R('[[134,346],[138,313],','[[134,366],[138,322],');R('[[134,446],[138,417],','[[134,455],[138,420],');R('[[168,1],[169,.9],[170,.73],[171,.3]]','[[168,1],[169,.92],[170,.8],[171,.6],[173,.3]]');R('[[169,1],[170,.8],[171,0]]','[[169,1],[170,.85],[172,.35],[174,0]]');R('const dr=f<171','const dr=f<174');R('$(\'bx2\').style.display=f>=172','$(\'bx2\').style.display=f>=173')
    R("$('bx2').style.display=f>=173&&f<197","$('bx2').style.display=f>=173&&f<200");R("$('bx3').style.display=f>=197","$('bx3').style.display=f>=200");R("f<183?","f<185?")
    R("$('num').style.top='35px';$('sig').style.display=big?'block':'none'","$('num').style.top='35px';$('num').style.transform=`scale(${kf(f,[[200,.82],[201,.9],[204,1]])})`;$('sig').style.display=f>=244?'block':'none';$('sig').style.opacity=kf(f,[[243,.2],[249,1]])")
    # bijstelling op Brandons HK-versie: bestandje, muis, teller
    R('#file .pg{position:absolute;left:48px;top:0','#file .pg{position:absolute;left:44px;top:-6px');R('font-size:10.9px;line-height:18.5px','font-size:10.15px;line-height:18.5px');R('.cur{width:17px;height:24px','.cur{width:20px;height:28px')
    X(r"const cx=dr\?.*?-216;","const cx=dr?fx-11:kf(f,[[171,204],[175,203],[185,293],[200,295],[242,298],[246,287],[249,274],[252,255],[258,230],[264,231]]),cy=dr?fy-3:kf(f,[[171,342],[175,354],[185,390],[200,391],[242,393],[246,402],[249,415],[252,429],[258,451],[264,453]])-216;")
    s=s.replace("f>=250?'#fff':'#111'","'#111'").replace("f>=250?'#111':'#fff'","'#fff'")
    R('const NUMF=61;',f'const NUMF={61.5 if N==118340 else 63 if N>99999 else 60.5};');R('kf(f,[[200,.82],[201,.9],[204,1]])','kf(f,[[200,.86],[201,.92],[204,1],[242,1],[244.5,1.08],[249,1]])')
    # rapport
    i=s.index('const PG=[');j=s.index('/* KakaoTalk-achtig slot */')
    s=s[:i]+'const PG=['+',\n'.join(f'[{fr},HD({pn})+`{html}`]' for fr,(pn,html) in zip((419,466,513,560),V['pag']))+'];\nlet CUR=-1;\n'+FIT+"function dash(el,t){const n=el.getTotalLength();el.style.strokeDasharray=n;el.style.strokeDashoffset=n*(1-cl(t,0,1));el.style.opacity=t>0?1:0}\nconst ez=t=>1-Math.pow(1-cl(t,0,1),2.8);\nfunction rp(f){let k=0;PG.forEach((p,i)=>{if(f>=p[0])k=i});if(k!=CUR){$('rp').innerHTML=PG[k][1];CUR=k;fit()}\n const d=f-PG[k][0];$('rp').style.top=([18,8,3,1][d]??0)+'px';\n"+'\n'.join(f' if(k=={i}){{{x}}}' for i,x in enumerate(V['rp']))+'}\n'+s[j:]
    R('<em>${n} / 6</em>','<em>第 ${n} 頁，共 6 頁</em>');R('.hd em{position:absolute;right:0;top:6px;font-size:11px','.hd em{position:absolute;right:0;top:3.2px;font-size:11.7px')
    # berichtenscherm: KakaoTalk eruit, LINE-achtig blok erin
    i=s.index('<div class="sc" id="sI"');j=s.index('<div class="sc" id="sE">');s=s[:i]+'<div class="sc" id="sI"></div>\n'+s[j:]
    i=s.index('/* KakaoTalk-achtig slot */');j=s.index('function place(')
    if 'wa' in V:
        s=s[:i]+WA_JS.replace('@@WA@@',J(V['wa']))+s[j:]
        R('<div class="sc" id="sI"></div>',WA_HTML)
    else:
        s=s[:i]+s[j:];X(r" else if\(f<732\)\{show\('sI'\);im\(f\)\}\n",'');R('[[777,0],[781,1]]','[[653,0],[657,1]]');R('[[808,0],[812,1]]','[[684,0],[688,1]]')
    # eindscherm
    R('사연 없는<br>카톡방은 없다.','每個對話，<br>都藏住一個故事。');R('내 카톡 수사 의뢰하기','查吓你嗰個。');R('top:201px;font-size:33.5px;line-height:39px;letter-spacing:-1.2px','top:203.5px;font-size:33.6px;line-height:38.6px');R('top:298px;font-size:33.5px;line-height:39px;color:#ffe033;letter-spacing:-1.1px','top:299.3px;font-size:33.8px;line-height:39px;color:#ffe033')
    R('fill="#fbe300"/>','fill="#22c65b"/>');R('fill="#3a2a25"/>','fill="#fff"/>')
    k=s.index('const L=[');s=s[:k].replace('…','<span class="el">...</span>')+s[k:].replace('…','<span class=el>...</span>') # smalle puntjes zoals het origineel
    R("$('um').textContent=","$('um').innerHTML=");R('</style>','.el{letter-spacing:-.085em;margin-right:.085em}</style>')
    r=re.findall(r'[\uac00-\ud7a3\u3131-\u318e]+',re.sub(r'/\*.*?\*/','',s,flags=re.S));assert not r,(nr,'Koreaans over',r[:5])
    assert 'Brandon' not in s and 'brandon' not in s
    open(d+'/src/ad.html','w',encoding='utf8').write(s);print(naam,'ok')
sys.path.insert(0,os.path.dirname(__file__))
exec(open(os.path.dirname(os.path.abspath(__file__))+'/inhoud_hk.py',encoding='utf8').read())
for n in ([int(x) for x in sys.argv[1:]] or VID):bouw(n,VID[n]())

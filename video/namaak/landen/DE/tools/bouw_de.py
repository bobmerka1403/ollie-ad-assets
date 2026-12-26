# Bouwt de acht Duitse versies. Basis: IT_7 (upload, WhatsApp-scherm) + de per frame gemeten lader van IT_3. Alle tekst komt uit Brandons DE-originelen.
import re,os,shutil,sys,json
N='/home/claude/ollie-ad-assets/video/namaak';IT=N+'/landen/IT';DE=N+'/landen/DE'
rd=lambda p:open(p).read()
J=lambda x:json.dumps(x,ensure_ascii=False)
B7=rd(IT+'/IT_7_fights-man/src/ad.html');B3=rd(IT+'/IT_3_toxic-man/src/ad.html')
def blok(s,a,b):
    i=s.index(a);j=s.index(b,i);return s[i:j]
LD=blok(B3,'const SC=[[312','/* upload */')
F=[313,341,345,349,353,357,361,365,368,372,376,380,384,388,392,396,400]
R4=[[197,0],[200,2126],[201,11079],[202,19791],[204,36495],[206,52247],[208,67057],[210,80935],[212,93891],[215,111620],[220,136700],[230,171010],[235,180728],[240,185980],[244,187376],[245,187412]]
# ---- bouwstenen voor de rapportpagina's
HD=lambda n:'${HD(%d)}'%n
H=lambda t,top=90,x='':f'<div class="h" style="top:{top}px;{x}">{t}</div>'
P=lambda top,t:f'<div class="p" style="top:{top}px">{t}</div><div class="fade"></div>'
LAB=lambda top,t,x='left:24px':f'<div class="lab" style="{x};top:{top}px">{t}</div>'
def BUB(i,top,h,w,fs,lh,t,groen=False,px=18,ls=-.4,x=None):
    pos=x or ('left:24px' if not groen else 'right:24px')
    k='background:#d9fdd3;color:#111;transform-origin:100% 0' if groen else 'background:#e9e4da;color:#2a2621;transform-origin:0 0'
    n=t.count('<br>')+1;w_=f'width:{w}px;' if w else ''
    return f'<div class="a" id="{i}" style="{pos};top:{top}px;{w_}height:{h}px;border-radius:14px;{k};font-size:{fs}px;line-height:{lh}px;padding:{max(0,(h-n*lh)/2-1):.1f}px {px}px;letter-spacing:{ls}px;white-space:nowrap">{t}</div>'
NOTE=lambda i,top,h,w,t:f'<div class="a y nt" id="{i}" data-w="{w}" style="left:24px;top:{top}px;height:{h}px;transform-origin:30% 50%"><div class="h" style="left:9px;top:0;line-height:{h-2}px;-webkit-text-stroke:1px #1d1a17">{t}</div></div>'
def CHIP(i,top,a,b,h=30,x2=None,r=7):
    s=f'left:{x2}px' if x2 else ''
    return f'<div id="{i}"><div class="chip" style="top:{top}px;height:{h}px;line-height:{h}px;border-radius:{r}px;padding:0 {10 if r<9 else 12}px">{a}</div><div class="yc y{"" if x2 else " na"}" style="{s};top:{top+1}px;height:{h-3}px;line-height:{h-3}px">{b}</div></div>'
def GROOT(top,l1,l2,v2):  # label, groot getal, balk, label, klein getal, geel streepje
    n='font-size:66px;line-height:72px;font-weight:900;letter-spacing:-3px;color:#111'
    return LAB(top,l1)+f'<div class="a" id="n61" style="left:22px;top:{top+15}px;{n}">0</div><div class="a" id="bb" style="left:24px;top:{top+91}px;height:19px;border-radius:3px;background:#111"></div><div id="yn">'+LAB(top+125,l2)+f'<div class="a" id="n2" style="left:22px;top:{top+140}px;{n}">{v2}</div><div class="a" id="yt" style="left:24px;top:{top+215}px;width:{6 if v2 else 5}px;height:20px;border-radius:2px;background:#f5d90a"></div></div>'
def FOTO(ell,rot=-1.6,pos='50% 50%'):
    cx,cy,rx,ry,r=ell
    return f'<div class="a" style="left:21px;top:91px;width:318px;height:272px;background:#fff;box-shadow:0 3px 12px rgba(0,0,0,.28);transform:rotate({rot}deg)"><div class="a" style="left:7px;top:7px;right:7px;bottom:7px;overflow:hidden"><img src="couple.jpg" style="position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;object-position:{pos}"></div><svg class="a" style="left:0;top:0;overflow:visible" width="318" height="272"><ellipse id="tc" cx="{cx}" cy="{cy}" rx="{ry}" ry="{rx}" stroke="#e2162f" stroke-width="4.6" fill="none" transform="rotate({r-90} {cx} {cy})"/></svg></div>'
def SLOT(a,b=None,fs=None):
    if b is None:
        return f'<div class="a y" id="y1" style="left:24px;top:387px;height:45px"></div><div class="h" style="top:388px;left:29px;font-size:{fs or 47}px;line-height:42px;-webkit-text-stroke:1.1px #1d1a17"><span id="h1">{a}</span></div>'
    fs=fs or 35
    return f'<div class="a y" id="y1" style="left:24px;top:381px;height:33px"></div><div class="a y" id="y2" style="left:24px;top:415px;height:33px"></div><div class="h" style="top:381px;left:28px;font-size:{fs}px;line-height:33.7px;-webkit-text-stroke:.9px #1d1a17"><span id="h1">{a}</span><br><span id="h2">{b}</span></div>'
STEMPEL=lambda i,st,t:f'<div class="a st" id="{i}" style="{st}">{t}</div>'
CSS='''.m{padding:6px 10.5px 6px;margin-top:-1.5px;font-size:13.25px}.m:has(br){padding-bottom:8.5px}.m.l{left:33px}.m.r{right:33px}
.fade{position:absolute;left:0;right:0;top:425px;height:140px;background:linear-gradient(rgba(247,242,234,0) 0,rgba(247,242,234,.42) 45%,rgba(247,242,234,.68) 78%,rgba(247,242,234,.75) 100%);pointer-events:none}
.st{border:3.5px solid #d8232f;border-radius:7px;color:#d8232f;font-weight:900;text-align:center;white-space:nowrap;letter-spacing:.2px;box-shadow:0 2px 6px rgba(0,0,0,.14)}
.chip{font-size:14.1px}#y1,#y2,#y1~.h{z-index:2}.ek{position:absolute;left:24px;width:312px;height:65px;border-radius:10px;background:#fff;border:1.3px solid #ddd5c8}.ek b{position:absolute;left:15px;font-size:18.6px;font-weight:700;letter-spacing:-.3px;white-space:nowrap}.ek i{position:absolute;right:19px;top:1px;font-style:normal;font-size:56px;line-height:62px;font-weight:900;color:#e2162f;letter-spacing:-3px}
'''
FIT='''let W1=0,W2=0;function fit(){document.querySelectorAll('#rp .yc.na').forEach(e=>{const c=e.previousElementSibling;e.style.left=(c.offsetLeft+c.offsetWidth+9)+'px'});
 document.querySelectorAll('.nt').forEach(n=>{const h=n.firstElementChild,w=+n.dataset.w-18,mx=n.offsetHeight*.98;let s=20;h.style.fontSize=s+'px';s=Math.min(mx,s*w/h.offsetWidth);h.style.fontSize=s+'px';n.style.width=(h.offsetWidth+18)+'px'});
 W1=$('h1')?$('h1').offsetWidth+9:0;W2=$('h2')?$('h2').offsetWidth+9:0}
'''
ALG='const pop=(e,f,a,z=.6,r="")=>{e.style.display=f>=a?"block":"none";e.style.transform=r+` scale(${kf(f,[[a,z],[a+3,1.03],[a+6,1]])})`};const slam=(e,f,a,r,z=1.32)=>{const u=[1,.62,.32,.1,0][Math.min(4,Math.max(0,f-a))];e.style.display=f>=a?"block":"none";e.style.transform=`rotate(${r}deg) scale(${1+(z-1)*u})`};const aan=(e,f,a)=>{e.style.display=f>=a?"block":"none";e.style.opacity=kf(f,[[a,.2],[a+4,1]])};const SW=t=>[0,.15,.5,.73,.88,.955,.99,1][Math.min(7,Math.max(0,t+1))];const slot=f=>{$("y1").style.width=W1*SW(f-576)+"px";if($("y2"))$("y2").style.width=W2*SW(f-589)+"px"};\n'
RP0='''function rp(f){let k=0;PG.forEach((p,i)=>{if(f>=p[0])k=i});if(k!=CUR){$('rp').innerHTML=PG[k][1];CUR=k;fit()}
 const d=f-PG[k][0];$('rp').style.top=([14,7,3][d]??0)+'px';
'''
def build(nr,naam,groep,kleur,totaal,hook,chat,hi,st,pg,rp,foto,wa=None,extra='',land='DE'):
    dst=f'{land}_{nr}_{naam}';d=f'{DE}/{dst}';shutil.rmtree(d+'/src',ignore_errors=True);os.makedirs(d+'/out',exist_ok=True);os.makedirs(d+'/src')
    shutil.copytree(IT+'/IT_7_fights-man/src/fonts',d+'/src/fonts')
    for a,b in foto.items():shutil.copy(a,f'{d}/src/{b}')
    s=B7
    def R(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(dst,a[:80],s.count(a));s=s.replace(a,b)
    def X(p,new,fl=0):
        nonlocal s
        s,k=re.subn(p,lambda m:new,s,flags=fl);assert k==1,(dst,p[:60],k)
    R('<html lang="it">','<html lang="de">')
    X(r'<div id="hook">.*?</div>','<div id="hook">'+hook+'</div>',re.S)
    R('#hook{position:absolute;left:0;right:0;top:99.8px','#hook{position:absolute;left:0;right:0;top:73.6px')
    R('font-size:20.15px;letter-spacing:-.55px','font-size:20.15px;letter-spacing:-.55px')
    R('Molla qui la chat','Zieh deinen Chat hier rein');R('o clicca per sceglierla','oder klick, um ihn auszuwählen');R('Segnale forte','Starkes Signal');R('Continua →','Weiter →')
    X(r'(?<=<div class="lb">).*?(?=</div>)',f'WhatsApp-Chat mit {groep}.txt')
    R('Il tuo report è pronto','Dein Report ist fertig');R('Leggi il report →','Report lesen →')
    R('Ogni chat nasconde<br>una storia.','In jedem Chat<br>steckt eine Story.');R('Indaga sulla tua.','Ermittle in deinem.')
    R('Invio in corso…','Wird gesendet…');R('Controllo dei messaggi…','Nachrichten werden geprüft …');R('Pagina ${n} di 6','Seite ${n} von 6')
    R('font-weight:700;color:#ee6fae}',f'font-weight:700;color:{kleur}'+'}')
    R('</style>',CSS+extra+'</style>')
    # lader
    X(r'(?m)^const L=.*$','const L='+J(chat)+';');assert len(st)==17
    X(r'(?m)^const HI=.*$','const HI='+J(hi)+";const XL=15.8,xl=t=>(t.split('<br>').length-1)*XL;")
    X(r'(?m)^const MS=.*$',"const MS=[];let Y=0;for(let r=0;r<40;r++)for(const[n,t]of L){const d=document.createElement('div');d.className='m '+(n?'l':'r');d.style.top=Y+'px';d.innerHTML=(n?'<small>"+groep+"</small>':'')+t;$('ch').appendChild(d);MS.push([d,Y,(n?35.5:24.5)+xl(t),HI.includes(t)]);Y+=(n?46:35)+xl(t)}")
    X(r'(?m)^const LB?=?.*PER=.*$|^const PER=.*$',"const LB=-6;const PER=L.reduce((a,[n,t])=>a+(n?46:35)+xl(t),0);")
    X(r'(?m)^const ST=.*$','const ST='+J([[f,t+'…'] for f,t in zip(F,st)])+';')
    a=s.index('const SC=[[312');b=s.index('/* upload */',a);s=s[:a]+LD+s[b:]
    R('(f-341)*16.667','(f-341)*16.58');R('Math.abs(sy-c)<h/2+7','sy>y-o-1.5-9.4&&sy<y-o-1.5+(d._h||(d._h=d.offsetHeight))+12.2')
    R('height:186px;overflow:hidden;-webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 12%,#000 86%,transparent 100%)','height:196px;overflow:hidden;-webkit-mask-image:linear-gradient(to bottom,transparent 4px,#000 34px,#000 172px,transparent 195px)')
    X(r"fmt\(kf\(f,\[\[197,0\].*?\]\]\)\)",'fmt(kf(f,'+J([[f,min(totaal,round(v*totaal/187412+.3)) if v else 0] for f,v in R4])+'))')
    # teller: groot getal vanaf beeld 200, met sprongetje op 245 (gemeten op het origineel)
    R("f<197?'block'","f<200?'block'");R("$('bx3').style.display=f>=197","$('bx3').style.display=f>=200")
    R("$('num').style.fontSize=(big?50:40)+'px';$('num').style.top=(big?38:48)+'px';$('sig').style.display=big?'block':'none';","$('num').style.cssText+=';font-size:61px;line-height:62px;top:43px;letter-spacing:-2.6px;transform:scale('+kf(f,[[200,.86],[201,.93],[204,1],[241,1],[244,1.1],[245,1.11],[247,1.06],[250,1]])+')';$('sig').style.display=f>=243?'block':'none';$('sig').style.opacity=kf(f,[[243,.25],[245,.55],[250,1]]);")
    X(r"<svg width=\"\$\{big\?38:31\}\" height=\"\$\{big\?38:31\}\" viewBox=\"0 0 24 24\" style=\"vertical-align:\$\{big\?-5:-4\}px\">",'<svg width="45" height="45" viewBox="0 0 24 24" style="vertical-align:-3px;margin-left:-4px">')
    # rapport
    a=s.index('const PG=[');b=s.index('/* WA-BEGIN js')
    s=s[:a]+'const PG=[\n'+',\n'.join(f'[{t},`{h}`]' for t,h in zip((419,466,513,560),pg))+'];\nlet CUR=-1;\nfunction dash(el,t){const n=el.getTotalLength();el.style.strokeDasharray=n;el.style.strokeDashoffset=n*(1-cl(t,0,1))}\nconst ez=t=>1-Math.pow(1-cl(t,0,1),2.8);\n'+FIT+ALG+RP0+rp+'}\n'+s[b:]
    if wa:R('class="wgl" id="win"','class="wgl" id="wiv"');R("$('win').style.width","$('wiv').style.width")
    if wa:R('.wgl{position:absolute;background:rgba(250,247,243,.82);box-shadow:0 1px 6px rgba(0,0,0,.10)}','.wgl{position:absolute;background:rgba(253,250,247,.96);box-shadow:0 1px 5px rgba(0,0,0,.16)}');R('height:60px;background:linear-gradient(rgba(240,235,230,.92),rgba(240,235,230,0))','height:92px;background:linear-gradient(rgba(240,235,230,.94) 0,rgba(240,235,230,.62) 60%,rgba(240,235,230,.4) 82%,rgba(240,235,230,0))')
    # berichtenscherm: Duits QWERTZ, woorden, tijden
    if wa:
        m=wa['msg'];ty=[[f,m[:i+1],'' if m[i]=='.' else m[i],f+wa['los']] for i,f in enumerate(wa['t'])];assert len(ty)==len(m)
        sg={'':['Ich','Das','Ja']}
        for t,p in zip([t[1] for t in ty],wa['sg']):
            x,y=p or ('','')
            w=t.split(' ')[-1];sg[t]=['ich','nicht','und'] if w=='' else ['“'+w+'”',x,y]
        z=wa['sent']
        cfg={'name':wa['name'],'title':wa['title'],'sub':'Ollies Report','phpos':wa['phpos'],'msg':m,'bw':0,'cur':609,'ty':ty,'sg':sg,'press':z-4,'sent':z,'scroll':[[z+a,b] for a,b in ([0,0],[1,4],[2,12],[3,20],[4,26],[5,30],[6,34],[7,36],[8,38],[9,40],[12,41])],'tick1':z+6,'tick2':z+27,'curoff':wa['uit'],'keys':{'space':'Leerzeichen','ret':'Return'}}
        a=s.index('const WA={');b=s.index("$('wnm').innerHTML");s=s[:a]+'const WA='+J(cfg)+';\n'+s[b:]
        R("$('wsn').style.width=WA.bw","$('sI').style.display='block';WA.bw=$('wst').offsetWidth+82;$('wsn').style.width=WA.bw")
        X(r"\$\('wav'\)\.style\.backgroundSize=.*?;\$\('wav'\)\.style\.backgroundPosition=WA\.av\.pos;",f"$('wav').style.background='url({wa['av']}) center/cover';")
        X(r'(?m)^const WKR=.*$',"const WKR=[['qwertzuiopü',5.8,32.1,27.2,48],['asdfghjklöä',5.8,32.1,27.2,98],['yxcvbnm',65.7,33.95,27.5,148]];")
        R("!(f>=WA.curoff[0]&&f<WA.curoff[1])","!(f>=WA.curoff[0]&&f<WA.curoff[1])&&!(WA.curoff[2]&&f>=WA.curoff[2])")
        R("const wctx=","document.fonts.ready.then(()=>{$('sI').style.display='block';WA.bw=$('wst').offsetWidth+82;$('wsn').style.width=WA.bw+'px';$('wsn').style.left=(346-WA.bw)+'px'});const wctx=")
    else:
        i=s.index("$('wnm').innerHTML");s=s  # scherm wordt niet getoond
        X(r" else if\(f<732\)\{show\('sI'\);im\(f\)\}\n",'')
        X(r" else\{show\('sE'\);.*?\n"," else{show('sE');$('e2').style.opacity=kf(f,[[653,0],[654,1]]);$('e3').style.opacity=kf(f,[[684,0],[685,1]])}\n")
        for a,b in(('<!-- WA-BEGIN html','<!-- WA-END html -->'),('/* WA-BEGIN js','/* WA-END js */'),('/* WA-BEGIN css','/* WA-END css */')):
            i=s.index(a);j=s.index(b)+len(b);s=s[:i]+s[j:]
        R("'sR','sI','sE'","'sR','sE'")
    if land=='CH':s=s.replace('ß','ss')  # Zwitserland schrijft ss
    open(d+'/src/ad.html','w').write(s);print(dst,'ok')
exec(rd(DE+'/tools/teksten_de.py'))

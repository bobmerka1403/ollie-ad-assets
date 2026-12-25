# Gedeelde BR-aanpassingen voor de generaal-reeks (land-agent Brazilië).
# Gebruik vanuit een build.py in de videomap:  from br_common import *  ;  s=load(); ... ; save(s)
# Alle teksten komen letterlijk uit Brandons Braziliaanse versie; lader-maten zijn gemeten op de BR-originelen.
import re, json

SC = [[312,393],[313,382],[314,369],[315,354],[316,338],[317,321],[318,304],[319,288],[320,272],[321,259],[323,238],[324,232],[325,230],[326,232],[327,238],[328,247],[329,259],[330,273],[331,288],[332,305],[333,321],[334,338],[335,354],[336,369],[337,382],[338,393],[339,401],[340,406],[341,228],[342,244],[343,269],[344,300],[345,334],[346,365],[347,390],[348,405],[349,404],[350,389],[351,363],[352,331],[353,297],[354,266],[355,243],[356,231],[357,234],[358,252],[359,279],[360,312],[361,345],[362,375],[363,397],[364,407],[365,400],[366,381],[367,352],[368,319],[369,286],[370,257],[371,237],[372,230],[374,260],[375,290],[376,323],[377,356],[378,384],[379,402],[380,406],[381,395],[382,371],[383,341],[384,308],[385,275],[386,249],[387,233],[388,231],[389,245],[390,270],[391,301],[392,335],[393,366],[395,405],[396,404],[397,388],[398,362],[399,330],[400,296],[402,242],[403,231]]

def load(p='src/ad.html'): return open(p, encoding='utf8').read()
def save(s, p='src/ad.html'): open(p, 'w', encoding='utf8').write(s)

def rep(s, a, b):
    assert a in s, 'niet gevonden: ' + a[:70]
    return s.replace(a, b)

def resub(s, pat, b, flags=re.S):
    assert re.search(pat, s, flags), 'patroon niet gevonden: ' + pat[:70]
    return re.sub(pat, lambda m: b, s, count=1, flags=flags)

def js(x): return json.dumps(x, ensure_ascii=False)

def common(s, hook, hook_top, bandA, bandB, filelabel, name, L, HI, ST, total='41.206'):
    """hook: lijst regels; bandA/bandB: (top,hoogte); L: [[ 'B' of '', tekst ], ...]; ST: [[frame,tekst],...]"""
    # hook
    s = resub(s, r'<div id="hook">.*?</div>', '<div id="hook">' + '<br>'.join(hook) + '</div>')
    s = resub(s, r'#hook\{position:absolute;left:0;right:0;top:[\d.]+px', '#hook{position:absolute;left:0;right:0;top:%spx' % hook_top)
    s = resub(s, r'font-size:19\.3px;letter-spacing:-\.55px;line-height:26\.3px', 'font-size:20.2px;letter-spacing:-.6px;line-height:26.4px')
    s = resub(s, r'(<div class="sc" id="sA"><div class="band" style=")top:\d+px;height:\d+px', '<div class="sc" id="sA"><div class="band" style="top:%dpx;height:%dpx' % bandA)
    s = resub(s, r'(<div class="sc" id="sB"><div class="band" style=")top:\d+px;height:\d+px', '<div class="sc" id="sB"><div class="band" style="top:%dpx;height:%dpx' % bandB)
    # upload
    s = resub(s, r'<h3>.*?</h3>', '<h3>Solta a conversa aqui</h3>')
    s = rep(s, 'or click to upload', 'ou clique pra escolher')
    s = rep(s, ' Strong signal', ' Sinal forte')
    s = rep(s, '>Continue →<', '>Continuar →<')
    s = resub(s, r'<div class="lb">.*?</div>', '<div class="lb">' + filelabel + '</div>')
    old = '#file .lb{position:absolute;left:0;top:80px;width:160px'
    if old in s: s = s.replace(old, '#file .lb{position:absolute;left:23px;top:80px;width:206px')  # nieuwere sjablonen centreren het label zelf
    s = rep(s, "f<183?'Uploading…':'Checking messages…'", "f<183?'Enviando…':'Conferindo as mensagens…'")
    s = rep(s, "toLocaleString('en-US')", "toLocaleString('en-US').replace(/,/g,'.')")
    # ready
    s = rep(s, 'Your report is ready', 'Seu relatório está pronto')
    s = rep(s, 'Read the report →', 'Ler o relatório →')
    # loader
    s = resub(s, r'const L=\[.*?\];\n', 'const L=' + js(L) + ';\n')
    s = resub(s, r'const HI=\[.*?\];\n', 'const HI=' + js(HI) + ';\n')
    s = resub(s, r"<small>[^<]*</small>", '<small>' + name + '</small>')
    s = resub(s, r'Y\+=n\?\d+:\d+\}', 'Y+=n?47.5:35.5}')
    s = resub(s, r'const PER=[^;]*;', 'const PER=L.reduce((a,[n])=>a+(n?47.5:35.5),0);')
    s = resub(s, r'const o=PER[^;]*;', 'const o=PER-4+(f<=340?(f-313)*3.67:27*3.67+8+(f-341)*17);')
    s = resub(s, r'const ST=\[.*?\];\n', 'const ST=' + js(ST) + ';\n')
    s = resub(s, r'const SC=\[.*?\];\n', 'const SC=' + js(SC) + ';\n')
    s = rep(s, 'Math.abs(sy-c)<h/2+7', 'Math.abs(sy-c)<h/2+20')
    # report header
    s = rep(s, '<em>Page ${n} of 6</em>', '<em>Página ${n} de 6</em>')
    # end screen
    s = rep(s, 'Every chat<br>hides a story.', 'Toda conversa<br>guarda um segredo.')
    s = rep(s, 'Investigate yours.', 'Vai investigar a sua.')
    s = resub(s, r'top:204px;font-size:29\.5px;line-height:38\.5px;letter-spacing:-1px', 'top:202px;font-size:32.7px;line-height:38.5px;letter-spacing:-1.1px')
    s = resub(s, r'top:299px;font-size:27\.5px;line-height:38px;color:#ffe033;letter-spacing:-\.9px', 'top:299px;font-size:33.7px;line-height:38px;color:#ffe033;letter-spacing:-1.1px')
    return s

def set_pages(s, PG):
    a = s.index('const PG=['); b = s.index('let CUR=-1;')
    return s[:a] + PG + '\n' + s[b:]


# ---------------------------------------------------------------------------
# WhatsApp-berichtenscherm (BR): vervangt het iMessage-slot van sjabloon v27/v28.
# Maten gemeten op Brandons BR-origineel nr 4 (360x640). Neutrale iconen, geen merklogo's.
WA_CSS = r"""#sI{background:#efeae2}
#wkbw{position:absolute;left:0;right:0;top:331px;bottom:0;background:#d1d3d9;border-radius:22px 22px 0 0}
.ky{position:absolute;height:40.5px;border-radius:5.5px;background:#fff;box-shadow:0 1px 0 #898a8d;font-size:22px;line-height:38px;text-align:center;color:#111}.ky.g{background:#abb0bc;font-size:15px;line-height:40px}
.wpill{position:absolute;border-radius:21px;background:rgba(255,255,255,.93);box-shadow:0 1px 5px rgba(0,0,0,.10)}
#wpop{position:absolute;width:41px;height:54px;border-radius:9px;background:#fff;box-shadow:0 2px 8px rgba(0,0,0,.28);font-size:31px;line-height:46px;text-align:center;color:#111;z-index:9}
.wtm{font-size:10.2px;color:#667781;white-space:nowrap}
"""

WA_TICK2 = '<svg width="15" height="9" viewBox="0 0 15 9" style="vertical-align:-1px;margin-left:2px"><path d="M1 5l2.6 2.8L9.2 1M6.4 6.6l1.1 1.2L13.4 1" fill="none" stroke="#53bdeb" stroke-width="1.15" stroke-linecap="round" stroke-linejoin="round"/></svg>'
WA_TICK1 = '<svg width="11" height="9" viewBox="0 0 11 9" style="vertical-align:-1px;margin-left:2px"><path d="M1 5l2.6 2.8L9.2 1" fill="none" stroke="#8696a0" stroke-width="1.15" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def whatsapp(s, contact, title_lines, sub, sent_text, TY, time='22:14', send=666, tick=693, end=732, shift=41, photo_pos='-5px 57px/300px auto', avatar='him.jpg'):
    """TY: [[frame, tekst, [s1,s2,s3], popup-toets of '', aantal frames popup], ...]"""
    s = resub(s, r'#sI\{background:#fff\}.*?\n\.ipill\{[^\n]*\n', WA_CSS)
    html = r'''<div class="sc" id="sI">
 <div class="a" id="wall" style="left:0;top:0;width:360px;height:640px;opacity:.085"></div>
 <div class="a" id="ith" style="left:0;right:0;top:0">
  <div class="a" style="left:82px;top:-40px;width:263px;height:304px;border-radius:14px;background:#d9fdd3;box-shadow:0 1px 1px rgba(0,0,0,.10)">
   <div class="a" style="left:3px;top:3px;width:257px;height:210px;border-radius:11px 11px 0 0;background:#4a4a4a url(couple.jpg) __POS__ no-repeat"></div>
   <div class="a" style="left:3px;top:213px;width:257px;height:64px;background:#c8ecc2;border-radius:0 0 11px 11px"><div class="a" style="left:8px;top:6px;font-size:13.2px;font-weight:700;line-height:17.5px;letter-spacing:-.1px;white-space:nowrap;color:#111">__TITLE__</div><div class="a" style="left:8px;top:44px;font-size:10.5px;color:#6b7c72;white-space:nowrap">__SUB__</div></div>
   <div class="a wtm" style="right:11px;bottom:5px">__TIME__''' + WA_TICK2 + r'''</div>
  </div>
  <div class="a" id="isn" style="right:15px;top:269px;height:32px;border-radius:13px;background:#d9fdd3;box-shadow:0 1px 1px rgba(0,0,0,.10);color:#111;font-size:14.6px;line-height:31px;padding:0 10px 0 11px;white-space:nowrap;transform-origin:100% 100%">__SENT__<span class="wtm" id="wtk" style="margin-left:17px;position:relative;top:3px"></span></div>
 </div>
 <div class="a" style="left:0;right:0;top:0;height:104px;background:rgba(239,234,226,.62);backdrop-filter:blur(7px);-webkit-backdrop-filter:blur(7px);-webkit-mask-image:linear-gradient(#000 62%,transparent)"></div>
 <div class="a" style="left:30px;top:15px;font-size:15.5px;font-weight:600;color:#111">__TIME__</div>
 <svg class="a" style="left:278px;top:18px" width="66" height="13" viewBox="0 0 66 13"><rect x="0" y="8" width="3" height="4" rx="1" fill="#111"/><rect x="4.6" y="6" width="3" height="6" rx="1" fill="#111"/><rect x="9.2" y="3.500" width="3" height="8.500" rx="1" fill="#111"/><rect x="13.8" y="1" width="3" height="11" rx="1" fill="#b9b9b9"/><path d="M22 4.600a9 9 0 0 1 12 0M24.400 7.400a5.400 5.400 0 0 1 7.200 0" fill="none" stroke="#111" stroke-width="1.800" stroke-linecap="round"/><circle cx="28" cy="10.300" r="1.400" fill="#111"/><rect x="41" y="1.500" width="21" height="10.500" rx="3.400" fill="none" stroke="#9a9a9a" stroke-width="1"/><rect x="42.600" y="3" width="13" height="7.500" rx="2.200" fill="#111"/><rect x="63" y="5" width="1.600" height="3.500" rx=".8" fill="#9a9a9a"/></svg>
 <div class="wpill" style="left:15px;top:43px;width:42px;height:41px"><svg width="42" height="41"><path d="M17.500 13l-7 7.500 7 7.500" fill="none" stroke="#111" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><div class="a" style="left:23px;top:11px;font-size:14.5px;color:#111">2</div></div>
 <div class="a" style="left:65px;top:46px;width:37px;height:37px;border-radius:50%;background:url(__AV__) center/cover"></div>
 <div class="a" style="left:110px;top:47px;font-size:15px;font-weight:600;color:#111;white-space:nowrap">__CONTACT__</div><div class="a" style="left:110px;top:65px;font-size:10.5px;color:#8a8a8a">online</div>
 <div class="wpill" style="left:251px;top:43px;width:94px;height:41px"><svg width="94" height="41"><rect x="14" y="13.500" width="15" height="13.500" rx="3.200" fill="none" stroke="#111" stroke-width="1.700"/><path d="M29 18.500l7-3.800v11.600l-7-3.800z" fill="none" stroke="#111" stroke-width="1.700" stroke-linejoin="round"/><path d="M64.500 13.200c1.200-.4 2.300.2 2.800 1.300l1 2.300c.4.900.1 1.900-.6 2.500l-1.200 1c1 2 2.500 3.500 4.500 4.500l1-1.200c.6-.7 1.600-1 2.500-.6l2.300 1c1.100.5 1.700 1.600 1.300 2.800-.5 1.600-2 2.500-3.600 2.400-6.300-.5-11.400-5.600-11.900-11.900-.2-1.800.4-3.400 1.900-4.100z" fill="none" stroke="#111" stroke-width="1.600" stroke-linejoin="round"/></svg></div>
 <div class="wpill" style="left:15px;top:285px;width:36px;height:36px;border-radius:50%"><svg width="36" height="36"><path d="M18 10.500v15M10.500 18h15" stroke="#111" stroke-width="1.800" stroke-linecap="round"/></svg></div>
 <div class="wpill" id="wfld" style="left:60px;top:285.500px;width:195px;height:35.500px;border-radius:18px;background:#fff"></div>
 <div class="a" id="itx" style="left:71px;top:293px;font-size:14.6px;line-height:20px;white-space:pre;color:#111"></div><div class="a" id="wcar" style="top:294px;width:1.600px;height:18px;background:#1daa61;border-radius:1px"></div>
 <svg class="a" id="wstk" style="top:294px" width="19" height="19" viewBox="0 0 19 19"><path d="M5.500 2h8A3.500 3.500 0 0 1 17 5.500v5.200L10.700 17H5.500A3.500 3.500 0 0 1 2 13.500v-8A3.500 3.500 0 0 1 5.500 2z" fill="none" stroke="#111" stroke-width="1.600" stroke-linejoin="round"/><path d="M17 10.500h-3a3.500 3.500 0 0 0-3.500 3.500v3" fill="none" stroke="#111" stroke-width="1.600"/></svg>
 <svg class="a" id="wcam" style="left:271px;top:293px" width="24" height="21" viewBox="0 0 24 21"><path d="M3.500 5.500h3.200l1.600-2.500h7.400l1.600 2.500h3.200a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2h-17a2 2 0 0 1-2-2v-9a2 2 0 0 1 2-2z" fill="none" stroke="#111" stroke-width="1.500" stroke-linejoin="round"/><circle cx="12" cy="11.800" r="3.700" fill="none" stroke="#111" stroke-width="1.500"/></svg>
 <div class="a" id="wbtn" style="left:309px;top:285px;width:36px;height:36px;border-radius:50%;background:#1daa61"><svg id="wmic" width="36" height="36" style="position:absolute;left:0;top:0"><rect x="15" y="9.500" width="6" height="11" rx="3" fill="#fff"/><path d="M12 17.500a6 6 0 0 0 12 0M18 23.500v3" fill="none" stroke="#fff" stroke-width="1.500" stroke-linecap="round"/></svg><svg id="wsnd" width="36" height="36" style="position:absolute;left:0;top:0"><path d="M9.500 17.300L26 10.500 19.200 27l-2.400-7.300z" fill="#fff"/><path d="M16.800 19.700L26 10.500" stroke="#1daa61" stroke-width="1.300"/></svg></div>
 <div id="wkbw"><div id="wsug" style="position:absolute;left:0;right:0;top:0;height:46px;display:flex;font-size:15.2px;color:#111"></div><div id="wkb" style="position:absolute;inset:0"></div><div id="wpop"></div>
  <svg class="a" style="left:25px;top:259px" width="25" height="25" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9.500" fill="none" stroke="#50535a" stroke-width="1.500"/><circle cx="8.700" cy="10" r="1.200" fill="#50535a"/><circle cx="15.300" cy="10" r="1.200" fill="#50535a"/><path d="M7.800 14.300a5 5 0 0 0 8.400 0" fill="none" stroke="#50535a" stroke-width="1.500" stroke-linecap="round"/></svg>
  <svg class="a" style="left:313px;top:256px" width="20" height="29" viewBox="0 0 14 20"><rect x="4" y="1" width="6" height="11" rx="3" fill="none" stroke="#50535a" stroke-width="1.200"/><path d="M1 9a6 6 0 0 0 12 0M7 15v4M4 19h6" fill="none" stroke="#50535a" stroke-width="1.200"/></svg></div>
</div>
'''
    html = (html.replace('__POS__', photo_pos).replace('__TITLE__', '<br>'.join(title_lines)).replace('__SUB__', sub)
            .replace('__TIME__', time).replace('__SENT__', sent_text).replace('__AV__', avatar).replace('__CONTACT__', contact))
    a = s.index('<div class="sc" id="sI">'); b = s.index('<div class="sc" id="sE">')
    s = s[:a] + html + s[b:]
    code = r'''/* WhatsApp-slot (BR) */
{let r=11;const rnd=()=>{r=(r*1103515245+12345)%2147483648;return r/2147483648};let w='<svg width="360" height="640" xmlns="http://www.w3.org/2000/svg"><g fill="none" stroke="#8a6f4a" stroke-width="1.400" stroke-linecap="round" stroke-linejoin="round">';const SH=['M0 6a6 6 0 1 0 12 0a6 6 0 1 0-12 0','M6 0l1.800 4 4.200.500-3 3 .800 4.500L6 10l-3.800 2 .800-4.500-3-3 4.200-.500z','M0 3c2-4 5-4 6 0c1-4 4-4 6 0c0 4-4 7-6 9c-2-2-6-5-6-9','M0 10c3-9 6 4 9-5s5 4 7-3','M1 1h10v8H6l-3 3V9H1z','M0 8l5-8 5 8zM2 8v5h6V8','M2 0v12M0 3l2-3 2 3M8 2a4 4 0 1 0 0 8','M0 2h12M2 2v9h8V2M4 5v4M8 5v4','M6 0v12M0 6h12M2 2l8 8M10 2l-8 8','M0 9a6 6 0 0 1 12 0zM6 3V0'];for(let y=0;y<17;y++)for(let x=0;x<9;x++){const p=SH[Math.floor(rnd()*SH.length)],rot=Math.round(rnd()*70-35);w+=`<path transform="translate(${x*41+(y%2?20:1)+rnd()*8} ${y*39+4+rnd()*8}) rotate(${rot} 6 6) scale(${1.15+rnd()*.35})" d="${p}"/>`}w+='</g></svg>';$('wall').innerHTML=w}
const WKR=['qwertyuiop','asdfghjkl','zxcvbnm'],WK={};
{let h='';WKR.forEach((r,ri)=>{const n=r.length,w=30.500,g=5.300,x0=(360-(n*w+(n-1)*g))/2,y=46+ri*50.700;[...r].forEach((c,i)=>{WK[c]=[x0+i*(w+g),y];h+=`<div class="ky" style="left:${x0+i*(w+g)}px;top:${y}px;width:${w}px">${c}</div>`})});
 h+=`<div class="ky g" style="left:6px;top:147.400px;width:41px"><svg width="41" height="40"><path d="M20.500 11l8 9h-4.300v7h-7.400v-7h-4.300z" fill="none" stroke="#111" stroke-width="1.500" stroke-linejoin="round"/></svg></div><div class="ky g" style="left:313px;top:147.400px;width:41px"><svg width="41" height="40"><path d="M15.500 12h12a2.500 2.500 0 0 1 2.500 2.500v11a2.500 2.500 0 0 1-2.500 2.500h-12l-6.500-8z" fill="none" stroke="#111" stroke-width="1.500" stroke-linejoin="round"/><path d="M18 17l6 6M24 17l-6 6" stroke="#111" stroke-width="1.500" stroke-linecap="round"/></svg></div><div class="ky g" style="left:6px;top:198px;width:85px">123</div><div class="ky" style="left:97px;top:198px;width:166px;font-size:15px;line-height:40px">espaço</div><div class="ky g" style="left:269px;top:198px;width:85px">retorno</div>`;$('wkb').innerHTML=h}
const TY=__TY__;
function im(f){let s='',sg=['Eu','Não','Oi'],pk='';for(const[a,t,g,k,n]of TY)if(f>=a){s=t;sg=g;pk=(k&&f<a+n)?k:''}
 const sent=f>=__SEND__;if(sent){s='';sg=['Eu','Não','Oi'];pk=''}
 $('itx').textContent=s;const tw=$('itx').offsetWidth;$('wcar').style.left=(72+tw)+'px';$('wcar').style.display=sent?'none':'block';
 $('wfld').style.width=(s?238:195)+'px';$('wstk').style.left=(s?271:227)+'px';$('wcam').style.display=s?'none':'block';$('wmic').style.display=s?'none':'block';$('wsnd').style.display=s?'block':'none';
 $('wbtn').style.opacity=(s&&f>=__SEND__-3)?.7:1;
 $('wsug').innerHTML=sg.map((w,i)=>`<div style="flex:1;text-align:center;line-height:46px;${i?'border-left:1px solid #b9bcc4;':''}margin:0;height:46px"><span>${w}</span></div>`).join('');
 const p=$('wpop');if(pk&&WK[pk]){p.style.display='block';p.textContent=pk;p.style.left=(WK[pk][0]-5.2)+'px';p.style.top=(WK[pk][1]-50)+'px'}else p.style.display='none';
 $('ith').style.transform=`translateY(${sent?-__SHIFT__*ez((f-__SEND__)/13):0}px)`;
 const b=$('isn');b.style.display=sent?'block':'none';b.style.transform=`scale(${kf(f,[[__SEND__,.5],[__SEND__+5,1.03],[__SEND__+8,1]])})`;
 $('wtk').innerHTML='__TIME__'+(f>=__TICK__?__T2__:__T1__)}
'''
    code = (code.replace('__TY__', js(TY)).replace('__SEND__', str(send)).replace('__TICK__', str(tick)).replace('__SHIFT__', str(shift))
            .replace('__TIME__', time).replace('__T2__', js(WA_TICK2)).replace('__T1__', js(WA_TICK1)))
    a = s.index('/* iMessage-slot */'); b = s.index('function place(')
    s = s[:a] + code + s[b:]
    s = rep(s, 'kf(f,[[777,0],[781,1]])', 'kf(f,[[778,0],[779,1]])')
    s = rep(s, 'kf(f,[[808,0],[812,1]])', 'kf(f,[[809,0],[810,1]])')
    return s

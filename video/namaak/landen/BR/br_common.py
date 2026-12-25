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
    s = rep(s, '#file .lb{position:absolute;left:0;top:80px;width:160px', '#file .lb{position:absolute;left:23px;top:80px;width:206px')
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

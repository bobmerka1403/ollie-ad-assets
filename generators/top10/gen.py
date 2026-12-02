import json, html, os
OUT='/home/claude/top10/out/'
BASE='''<!doctype html><meta charset=utf8><style>
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:'Inter','Noto Color Emoji',sans-serif;color:#111}
.serif{font-family:'Caladea','DejaVu Serif',serif}
.wm{display:flex;align-items:center;gap:12px;font-weight:700;font-size:30px}
.wm i{width:40px;height:40px;border-radius:50%;background:#111;display:inline-flex;align-items:center;justify-content:center;gap:6px}
.wm i:before,.wm i:after{content:"";width:6px;height:13px;border-radius:3px;background:#fff}
.wm b{color:#18b34a}
@@CSS@@</style>@@BODY@@'''
def page(css,body): return BASE.replace('@@CSS@@',css).replace('@@BODY@@',body)
WM='<div class="wm"><i></i><span>What <b>Ollie</b> Thinks</span></div>'
C={}

# 1 native photo
C[1]=page('img{width:1080px;height:1350px;object-fit:cover}','<img src="../img/floor.png">')

# 2 tweet
C[2]=page('''body{background:#fff;padding:70px 64px}
.h{display:flex;gap:22px;align-items:center}.av{width:104px;height:104px;border-radius:50%;background:linear-gradient(135deg,#f6b8c8,#b9a2f5);display:flex;align-items:center;justify-content:center;font-size:46px;font-weight:700;color:#fff}
.n{font-size:38px;font-weight:700}.u{font-size:32px;color:#5b6b7a}
.t{font-size:42px;line-height:1.28;margin-top:30px}
.r{margin-top:22px;font-size:36px;line-height:1.26}
.r div{padding:15px 0;border-top:2px solid #eef1f4}.r b{font-weight:600}.r span{color:#5b6b7a;display:block;margin-top:4px}
.e{margin-top:14px;font-size:42px;line-height:1.26}
.f{position:absolute;left:64px;right:64px;bottom:52px;font-size:30px;color:#5b6b7a;border-top:2px solid #eef1f4;padding-top:22px}''',
'''<div class="h"><div class="av">j</div><div><div class="n">jess</div><div class="u">@jessgetsit</div></div></div>
<div class="t">let an ai read all 5 months of chat with my situationship. here's what his texting actually means 💀</div>
<div class="r">
<div><b>replies in 40 sec at 11pm, 6 hours at 2pm</b><span>→ he wants you at night, not in his day</span></div>
<div><b>"let's see where it goes" 21 times</b><span>→ he isn't unsure. he's comfortable</span></div>
<div><b>sweetest texts right after i pull away</b><span>→ he's afraid of losing the option</span></div>
<div><b>plans: i suggested 34 dates. he planned 3</b><span>→ he doesn't take me out. he lets me come over</span></div>
<div><b>"we": me 96 times, him 7</b><span>→ i talk about us. he talks about tonight</span></div>
</div>
<div class="e">what we are, according to the chat: nobody ever said a label.</div>
<div class="f">11:42 PM · Nov 21, 2026</div>''')

# 3 advertorial
C[3]=page('''body{background:#faf7f2}
.top{height:96px;border-bottom:2px solid #111;display:flex;align-items:center;justify-content:space-between;padding:0 56px}
.top span{font-size:24px;letter-spacing:.14em;text-transform:uppercase;color:#555}
.ph{width:1080px;height:520px;object-fit:cover;object-position:50% 30%;display:block}
.b{padding:44px 56px 0}
.k{font-size:25px;letter-spacing:.16em;text-transform:uppercase;color:#b3261e;font-weight:700}
h1{font-family:'Caladea',serif;font-size:98px;line-height:1.02;margin-top:18px;font-weight:700}
.d{font-family:'Caladea',serif;font-size:44px;line-height:1.3;color:#333;margin-top:28px}
.by{position:absolute;left:56px;bottom:46px;font-size:27px;color:#666}''',
'<div class="top">'+WM+'''<span>Stories</span></div><img class="ph" src="../img/sofa.png">
<div class="b"><div class="k">Relationships</div>
<h1>“I asked an AI who starts our fights. It said 60% me.”</h1>
<div class="d">She uploaded four years of texts expecting proof he was the problem. Chapter 5 of the report had other ideas.</div></div>
<div class="by">6 min read · Advertorial by What Ollie Thinks</div>''')

# 4 clarity talking stage
C[4]=page('''body{background:#fff7ee;padding:64px 60px}
.pill{display:inline-block;background:#111;color:#fff;font-weight:700;font-size:34px;letter-spacing:.06em;padding:14px 28px;border-radius:99px}
h1{font-size:96px;line-height:1.0;letter-spacing:-.02em;margin-top:34px;font-weight:800}
h1 u{text-decoration:none;background:linear-gradient(transparent 62%,#ffd84d 62%)}
.card{margin-top:48px;background:#1f3fbf;color:#fff;border-radius:34px;padding:44px 44px}
.lab{font-size:23px;letter-spacing:.14em;text-transform:uppercase;color:#ffd84d;font-weight:700}
.ct{font-family:'Caladea',serif;font-size:52px;margin-top:8px}
.bar{display:flex;align-items:center;gap:18px;margin-top:22px;font-size:32px;font-weight:600}
.bar i{height:34px;border-radius:17px;display:block}.bar span{width:86px}
.cn{font-size:34px;margin-top:26px;color:#dfe6ff}
.ul{margin-top:44px;font-size:43px;font-weight:600;line-height:1.62}
.ul div:before{content:"✓";color:#18b34a;font-weight:800;margin-right:18px}
.ft{position:absolute;left:60px;right:60px;bottom:54px;display:flex;justify-content:space-between;align-items:center}
.st{font-size:30px;font-weight:600}''',
'''<div class="pill">3 WEEKS OF TALKING?</div>
<h1>Find out if he's <u>actually into you</u>. Without asking him.</h1>
<div class="card"><div class="lab">From Ollie's report</div><div class="ct">How into each other are you?</div>
<div class="bar"><span>You</span><i style="width:480px;background:#f2c38a"></i>71</div>
<div class="bar"><span>Him</span><i style="width:580px;background:#ffd84d"></i>84</div>
<div class="cn">He replies in a median of 3 minutes. You take 9.</div></div>
<div class="ul"><div>Ollie reads every message in your chat</div><div>Free preview in minutes</div><div>Only pay if you want the full report</div></div>
<div class="ft">'''+WM+'<div class="st">⭐ 4.7 stars</div></div>')

# 5 before/after group chat
def bub(t,me=False,img=False):
    c='me' if me else 'th'
    if img: return f'<div class="bb {c} im"><div class="shot">{t}</div></div>'
    return f'<div class="bb {c}">{t}</div>'
C[5]=page('''body{background:#111;color:#fff}
.hd{height:150px;display:flex;align-items:center;justify-content:center;font-size:56px;font-weight:800;letter-spacing:-.01em}
.cols{display:flex;gap:8px;padding:0 8px}
.col{flex:1;background:#000;border-radius:26px;height:1168px;padding:0 20px 20px;position:relative;overflow:hidden}
.tg{margin:20px auto 6px;width:max-content;font-size:27px;font-weight:800;letter-spacing:.12em;padding:9px 24px;border-radius:99px}
.b1{background:#ff5b4d}.a1{background:#18b34a}
.gn{text-align:center;font-size:29px;font-weight:600;color:#ddd;padding:10px 0 12px;border-bottom:1px solid #2a2a2a;margin-bottom:12px}
.gn small{display:block;font-size:22px;color:#888;font-weight:400}
.bb{max-width:86%;padding:13px 19px;border-radius:26px;font-size:28px;line-height:1.24;margin:9px 0;width:max-content}
.me{background:#1f8bff;margin-left:auto}.th{background:#2a2a2c}
.who{font-size:21px;color:#999;margin:10px 0 -5px 14px}
.im{padding:7px}.shot{width:300px;height:112px;border-radius:19px;background:#f2f2f4;color:#222;font-size:22px;padding:13px 15px;line-height:1.3}
.shot b{display:block;background:#e3e3e8;border-radius:13px;padding:6px 11px;width:max-content;margin-top:7px;font-weight:500}
.cnt{position:absolute;left:20px;right:20px;bottom:22px;background:#1c1c1e;border-radius:19px;padding:17px;text-align:center;font-size:27px;color:#ff8a80;font-weight:600}
.oc{background:#6c4bd8;border-radius:23px;padding:22px 24px;width:100%;margin:10px 0}
.oc .l{font-size:19px;letter-spacing:.14em;color:#ffd84d;font-weight:700}.oc .t{font-family:'Caladea',serif;font-size:40px;margin-top:4px}
.sl{height:15px;background:#4a31a8;border-radius:8px;margin-top:20px;position:relative}.sl i{position:absolute;left:0;top:0;height:15px;width:54%;background:#ffd84d;border-radius:8px}
.pc{display:flex;justify-content:space-between;font-size:27px;font-weight:700;margin-top:12px}
.ol{font-size:24px;color:#e6dcff;margin-top:11px;line-height:1.3}
.cnt.g{color:#7fe3a0}''',
'<div class="hd">the group chat, before and after</div><div class="cols"><div class="col"><div class="tg b1">BEFORE</div><div class="gn">girls 💅<small>4 people</small></div>'
+bub('he said <b>haha ok</b>',True,True)+bub('what does "haha ok" MEAN',True)+bub('is he mad',True)
+'<div class="who">Priya</div>'+bub("babe it's just haha ok")+bub('seen 2h ago <b>typing…</b>',True,True)+bub('he was typing and then STOPPED',True)
+'<div class="who">Dani</div>'+bub('we did this yesterday')+bub('should i double text',True)
+'<div class="cnt">47 screenshots sent this month</div></div>'
+'<div class="col"><div class="tg a1">AFTER</div><div class="gn">girls 💅<small>4 people</small></div>'
+bub('ok never mind',True)+bub('i let an ai read the whole chat',True)
+'<div class="bb me" style="max-width:100%;width:100%;background:none;padding:0"><div class="oc"><div class="l">LOVE METER</div><div class="t">Who\'s more in love?</div><div class="sl"><i></i></div><div class="pc"><span>Me 54%</span><span>Him 46%</span></div><div class="ol">He replies in 3 minutes. You take 9. He isn\'t playing it cool.</div></div></div>'
+'<div class="who">Priya</div>'+bub('WAIT')+bub('it read ALL of it??')
+'<div class="who">Dani</div>'+bub('so we get our evenings back')+bub('send me the link',False)
+'<div class="cnt g">0 screenshots since</div></div></div>')

# 6 negative hook
C[6]=page('''body{background:#ffe14d;padding:66px 60px}
.w{font-size:31px;font-weight:800;letter-spacing:.14em}
h1{font-size:120px;line-height:.95;letter-spacing:-.03em;font-weight:900;margin-top:22px}
h1 s{text-decoration:none;background:#111;color:#ffe14d;padding:0 16px;border-radius:10px}
.if{font-size:44px;font-weight:700;margin-top:38px}
.li{margin-top:16px;font-size:46px;line-height:1.22;font-weight:500}
.li div{padding:22px 0 22px 74px;border-top:3px solid #111;position:relative}
.li div:before{content:"✕";position:absolute;left:4px;top:17px;font-weight:900;font-size:50px;color:#d1281c}
.ft{position:absolute;left:60px;right:60px;bottom:52px;font-size:36px;font-weight:700;border-top:3px solid #111;padding-top:24px}''',
'''<div class="w">⚠ READ THIS FIRST</div>
<h1>Do <s>NOT</s> upload your chat with your ex</h1>
<div class="if">if you:</div>
<div class="li"><div>still want to believe it was 100% his fault</div><div>aren't ready to see who said sorry first, and how often</div><div>don't want to know the week it really ended</div><div>would rather keep guessing</div></div>
<div class="ft">Everyone else: Ollie reads all of it. The preview is free.</div>''')

# 7 founder photo
C[7]=page('img{width:1080px;height:1350px;object-fit:cover}','<img src="../img/founder.png">')

# 8 comparison best friend
C[8]=page('''body{background:#f4f1ea}
.hd{padding:60px 56px 36px;font-size:80px;font-weight:800;line-height:1.04;letter-spacing:-.02em}
.cols{display:flex;gap:20px;padding:0 40px}
.col{flex:1;border-radius:30px;padding:32px 30px;height:900px;display:flex;flex-direction:column}
.l{background:#fff;border:3px solid #ddd6c8}.r{background:#111;color:#fff}
.ct{font-size:27px;font-weight:800;letter-spacing:.12em}.l .ct{color:#8a8172}.r .ct{color:#ffd84d}
.q{font-family:'Caladea',serif;font-size:50px;line-height:1.14;flex:1;display:flex;align-items:center;border-bottom:2px solid #e6e0d4}
.q:last-child{border:none}
.s{flex:1;display:flex;flex-direction:column;justify-content:center;border-bottom:2px solid #2c2c2c}.s:last-child{border:none}
.s b{font-size:64px;font-weight:800;color:#ffd84d;display:block;line-height:1}.s span{font-size:32px;line-height:1.24;display:block;margin-top:9px}
.ft{position:absolute;left:56px;right:56px;bottom:46px;display:flex;justify-content:space-between;align-items:center;font-size:31px;font-weight:600}''',
'''<div class="hd">He says “just friends”. Six years of chat disagree.</div>
<div class="cols"><div class="col l"><div class="ct">WHAT HE SAYS</div>
<div class="q">“we're just friends”</div><div class="q">“i text everyone like this”</div><div class="q">“you're like a sister to me”</div><div class="q">“i'm happy for you two”</div></div>
<div class="col r"><div class="ct">WHAT THE CHAT SAYS</div>
<div class="s"><b>3 min</b><span>his median reply time. for six years</span></div>
<div class="s"><b>41×</b><span>he called you “my person”</span></div>
<div class="s"><b>½</b><span>his messages dropped by half every time you dated someone</span></div>
<div class="s"><b>9 of 10</b><span>hints he dropped that you never noticed</span></div></div></div>
<div class="ft">'''+WM+'<span>Free preview · ⭐ 4.7 stars</span></div>')

# 9 listicle
C[9]=page('''body{background:#0f1b2d;color:#fff;padding:58px 56px}
.k{font-size:27px;letter-spacing:.16em;font-weight:700;color:#ffd84d}
h1{font-family:'Caladea',serif;font-size:78px;line-height:1.03;margin-top:14px}
h1 em{font-style:italic;color:#ffd84d}
.li{margin-top:30px}
.li div{display:flex;gap:26px;align-items:baseline;padding:17px 0;border-top:2px solid #26364f;font-size:40px;line-height:1.2}
.li b{font-family:'Caladea',serif;font-size:50px;color:#ffd84d;width:44px;flex:none}
.ft{position:absolute;left:56px;right:56px;bottom:46px;display:flex;justify-content:space-between;align-items:center;font-size:30px;font-weight:600}
.ft .wm i{background:#fff}.ft .wm i:before,.ft .wm i:after{background:#111}''',
'''<div class="k">FELT HIM PULL AWAY?</div>
<h1>7 things your chat knows about your relationship <em>that you don't</em></h1>
<div class="li">
<div><b>1</b><span>The exact week things started to change</span></div>
<div><b>2</b><span>Who goes dry, and when it started</span></div>
<div><b>3</b><span>What he tried to tell you: hints given vs. hints you saw</span></div>
<div><b>4</b><span>The other names that keep coming up</span></div>
<div><b>5</b><span>Who's more in love, as a percentage</span></div>
<div><b>6</b><span>What you're really fighting about</span></div>
<div><b>7</b><span>Where you two will be in 6 months</span></div></div>
<div class="ft">'''+WM+'<span>Free preview · ⭐ 4.7 stars</span></div>')

# 10 offer
C[10]=page('''body{background:#18b34a;color:#fff;padding:70px 60px}
.k{font-size:40px;font-weight:600;opacity:.95}
h1{font-size:132px;line-height:.94;letter-spacing:-.03em;font-weight:900;margin-top:18px}
.st{margin-top:46px;background:#fff;color:#111;border-radius:34px;padding:14px 40px}
.st div{display:flex;align-items:center;gap:28px;font-size:42px;font-weight:600;padding:25px 0;border-top:2px solid #eee}
.st div:first-child{border:none}
.st b{width:68px;height:68px;border-radius:50%;background:#111;color:#fff;display:flex;align-items:center;justify-content:center;font-size:36px;flex:none}
.p{margin-top:40px;font-size:45px;font-weight:700;line-height:1.24}
.ft{position:absolute;left:60px;right:60px;bottom:54px;display:flex;justify-content:space-between;align-items:center;font-size:33px;font-weight:700}
.ft .wm b{color:#fff}.ft .wm i{background:#fff}.ft .wm i:before,.ft .wm i:after{background:#111}''',
'''<div class="k">Still wondering what your chat says?</div>
<h1>Your preview is free.</h1>
<div class="st"><div><b>1</b>Export your WhatsApp or iMessage chat</div><div><b>2</b>Upload it to Ollie</div><div><b>3</b>See your preview in minutes</div></div>
<div class="p">Only pay if you want the full report.<br>One payment. No subscription.</div>
<div class="ft">'''+WM+'<span>⭐ 4.7 stars</span></div>')

for k,v in C.items(): open(OUT+f'c{k}.html','w').write(v)

# ---------- mockups ----------
A=json.load(open('/home/claude/top10/copy.json'))
MCSS='''*{box-sizing:border-box;margin:0;padding:0}body{width:2000px;background:#eef0f3;font-family:'Inter','Noto Color Emoji',sans-serif;color:#16202b;padding:36px}
.wrap{display:flex;gap:36px;align-items:flex-start}
.post{width:620px;background:#fff;border-radius:14px;box-shadow:0 1px 3px rgba(0,0,0,.18);overflow:hidden;flex:none}
.ph{display:flex;gap:12px;padding:16px 18px 10px;align-items:center}
.pa{width:48px;height:48px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:700;color:#fff;font-size:20px}
.pn{font-weight:600;font-size:18px}.ps{font-size:14.5px;color:#65676b}
.pt{padding:2px 18px 14px;font-size:18px;line-height:1.36;white-space:pre-wrap}
.pt a{color:#65676b;font-weight:600}
.pi{width:620px;height:775px;display:block}
.lb{background:#f0f2f5;padding:14px 18px;display:flex;gap:14px;align-items:center}
.ld{font-size:13.5px;color:#65676b;text-transform:uppercase}.lh{font-weight:700;font-size:19px;margin-top:2px}.lx{font-size:15px;color:#65676b;margin-top:2px}
.lbn{margin-left:auto;background:#e4e6eb;border-radius:8px;padding:10px 16px;font-weight:600;font-size:16px;white-space:nowrap}
.info{flex:1;min-width:0}
.num{font-size:17px;font-weight:700;letter-spacing:.12em;color:#2b5fd9}
h1{font-size:44px;line-height:1.08;margin:6px 0 20px;letter-spacing:-.01em}
table{border-collapse:collapse;width:100%;background:#fff;border-radius:12px;overflow:hidden;font-size:19px}
td{padding:12px 18px;border-bottom:1px solid #e6e9ee;vertical-align:top;line-height:1.36}
td:first-child{width:230px;font-weight:600;color:#5d6b7a}
tr:last-child td{border:none}
h2{font-size:16px;letter-spacing:.1em;text-transform:uppercase;color:#5d6b7a;margin:24px 0 10px}
.full{background:#fff;border-radius:12px;padding:20px 22px;font-size:18.5px;line-height:1.46;white-space:pre-wrap}
.why{background:#fff;border-radius:12px;padding:8px 22px}.why div{padding:11px 0;border-bottom:1px solid #e6e9ee;font-size:19px;line-height:1.36}.why div:last-child{border:none}
.warn{background:#fff4d6;border-radius:12px;padding:15px 20px;font-size:18.5px;line-height:1.38;margin-top:18px}
.cols2{display:flex;gap:28px}.cols2>div{flex:1;min-width:0}'''
def esc(s): return html.escape(s)
for k,a in A.items():
    txt=a['primary']; short=txt
    if len(txt)>230:
        cut=txt[:200]; cut=cut[:cut.rfind(' ')]
        short=esc(cut)+'… <a>See more</a>'
    else: short=esc(txt)
    rows=''.join(f'<tr><td>{esc(l)}</td><td>{esc(v)}</td></tr>' for l,v in a['rows'])
    why=''.join(f'<div>{esc(w)}</div>' for w in a['why'])
    warn=f'<div class="warn"><b>Nodig om dit echt te maken:</b> {esc(a["need"])}</div>' if a.get('need') else ''
    full=f'<h2>Volledige tekst boven de ad</h2><div class="full">{esc(txt)}</div>' if len(txt)>230 else ''
    m=f'''<!doctype html><meta charset=utf8><style>{MCSS}</style><div class="wrap">
<div class="post"><div class="ph"><div class="pa" style="background:{a['avc']}">{esc(a['av'])}</div><div><div class="pn">{esc(a['page'])}</div><div class="ps">Sponsored · 🌐</div></div></div>
<div class="pt">{short}</div><img class="pi" src="c{k}.png">
<div class="lb"><div><div class="ld">{esc(a['domain'])}</div><div class="lh">{esc(a['headline'])}</div><div class="lx">{esc(a['desc'])}</div></div><div class="lbn">Learn more</div></div></div>
<div class="info"><div class="num">CONCEPT {k} VAN 10</div><h1>{esc(a['title'])}</h1>
<div class="cols2"><div><table>{rows}</table>{warn}</div><div><h2 style="margin-top:0">Waarom dit volgens de regels</h2><div class="why">{why}</div>{full}</div></div></div></div>'''
    open(OUT+f'm{k}.html','w').write(m)
print('ok')

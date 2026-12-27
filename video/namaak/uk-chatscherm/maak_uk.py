# Past video 6 en 9 aan voor het VK: Britse woorden, WhatsApp-achtergrond, echte logo's. Lengte, cuts en geluid blijven gelijk.
import re,shutil,os
B='/home/claude/ollie-ad-assets/video/namaak/'
v13=open(B+'v13-no-reply/src/ad.html').read()
WALL='<div id="wall" style="position:absolute;left:0;top:0;width:360px;height:640px;opacity:.1"></div>'
WJS=re.search(r"\{let r=11;const rnd=.*?getElementById\('wall'\)\.innerHTML=w\}",v13,re.S).group(0)
def patch(src,out,P):
    s=open(B+src).read()
    for a,b in P:
        assert a in s,('niet gevonden',a[:70]); s=s.replace(a,b)
    open(B+out,'w').write(s)
IC='''<svg width="9" height="11" viewBox="0 0 9 11" style="vertical-align:-1px;margin-right:3px"><path d="M1 1h4.500L8 3.500V10H1z M5.300 1v2.700H8" fill="none" stroke="#444" stroke-width="1" stroke-linejoin="round"/></svg>'''
base=[('▯ ',IC),('<div id="chatwrap">','<div id="chatwrap">'+WALL),('window.render=f=>{',WJS+'\nwindow.render=f=>{')]
patch('v6-ok-can/src/ad.html','uk-chatscherm/UK_c6/src/ad.html',base+[
 ('WhatsApp Chat - Zhi Hao.zip','WhatsApp Chat - Callum.zip'),('16,2 MB','16.2 MB'),
 ('Zhi Hao, we met at Ming’s','Callum, we met at Meg’s'),('pineapple tarts','sausage rolls'),
 ('Zhi Hao','Callum'),('from Zhi<','from Callum<'),
 ('i fetch you?','shall i pick you up?'),('no need, i grab','no need, i’ll get an uber'),('sleeping first','going to sleep'),
 ('reaching late tonight','home late tonight'),('reached?','home yet?'),('just reached, tired','just got in, tired'),
 ('we only talk about who’s fetching who and what time you’re reaching home','we only talk about who’s picking who up and what time you’re getting home'),
 ('we only talk about who’s fetching<br>who and what time you’re<br>reaching home. i','we only talk about who’s picking<br>who up and what time you’re<br>getting home. i'),
 ('ok can <small>','ok sure <small>'),("['like',1],['a',1],['leave',1],['application.',1]","['like',1],['a',1],['holiday',1],['request.',1]"),
 ("['“ok',0],['can”',0]","['“ok',0],['sure”',0]"),('Nov 2022 – Nov 2026','Nov 2022 – Dec 2026'),
 ('<div class="bl" style="top:222px;left:245px;width:60px">from the</div><div class="bl" style="top:246px;height:72px;white-space:normal">bored one and the tired one. They both','<div class="bl" style="top:194px;left:286px;width:50px">the one</div><div class="bl" style="top:218px;height:96px;white-space:normal">he sends when he is tired and does not know where to start. They both'),
 ('top:438px;height:48px','top:438px;height:26px'),
 ('what the two letters mean','what the two words mean'),
 ('<div class="a" id="tap" style="left:28px;top:481px;font-size:12px;font-weight:600">Tap Learn More to read the rest.</div>',
  '<div class="a" id="tap" style="left:28px;top:481px;width:304px;font-size:12px;font-weight:600">Tap Learn More to read the rest.<div style="display:flex;align-items:center;gap:9px;margin-top:17px"><img src="WhatsApp.png" style="width:30px;height:30px"><img src="Instagram.png" style="width:30px;height:30px"><span style="font-weight:500;font-size:12.5px;margin-left:3px">whatolliethinks.com</span></div></div>'),
])
s9=open(B+'v9-day-5/src/ad.html').read()
ico=re.search(r'<div class="a" style="left:12px;top:14px;width:36px;height:36px;border-radius:9px;background:#2fce5c">.*?</svg></div>',s9).group(0)
b3=re.search(r'<div class="bl" style="top:1105px">.*?</div>',s9).group(0)
patch('v9-day-5/src/ad.html','uk-chatscherm/UK_c9/src/ad.html',base+[
 (ico,'<img src="WhatsApp.png" class="a" style="left:12px;top:14px;width:36px;height:36px">'),
 ('10,0 MB','10.0 MB'),
 ('So for five days he’s been opening this<br>chat and closing it again. Just like<br>you.','So for five days he’s been waiting for<br>you to start this one too. Like you<br>always do.'),
 (b3,'<div class="a" style="left:24px;top:1096px;width:312px;height:54px;border-radius:13px;border:1px solid #e3e0da;background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.08);display:flex;align-items:center;justify-content:center;gap:9px;font-size:13.6px;font-weight:600"><span style="margin-right:3px">Works with</span><img src="WhatsApp.png" style="width:30px;height:30px"><img src="Instagram.png" style="width:30px;height:30px"></div>'),
])

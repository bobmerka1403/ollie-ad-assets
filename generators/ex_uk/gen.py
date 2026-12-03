import html
E=html.escape
exec(open('/home/claude/ex_final/data.py').read())
src=open('/home/claude/de_mix/gen.py').read().split("\nADS = {")[0]
w={}; exec(src,w)
keep={'2_sorry':'sorry','4_lastmonth':'lastmonth','6_distant':'distant'}
for k,name,ini,op,head,body,hl,q,a,t in EN['V']:
    if k not in keep: continue
    h=w['wa'](name,ini,[('me',op,t),('card',head,body,hl),('me',q,t),('them',a,t)],caption=EN['cap']).replace('<div>Nachricht</div>','<div>Message</div>')
    open(f'out/EX_chat_{keep[k]}_UK_2026-12-04.html','w').write(h)
src=open('/home/claude/imsg_mix/gen.py').read().split("\nADS = {")[0]
g={}; exec(src,g)
open('out/EX_card_notyou_UK_2026-12-04.html','w').write(g['card']('he said "it\'s not you, it\'s me" so i gave an AI all 3 years of our messages for a second opinion.',"the AI said: he's right."))
c=open('/home/claude/ollie-ad-assets/generators/top10/out/c8.html').read()
head,rest=c.split('<div class="hd">')
body='''<div class="hd">He said “it just fizzled out”. Three years of chat disagree.</div>
<div class="cols"><div class="col l"><div class="ct">WHAT HE SAID</div>
<div class="q">“it just fizzled out”</div><div class="q">“i've just been busy”</div><div class="q">“i never stopped trying”</div><div class="q">“nothing changed”</div></div>
<div class="col r"><div class="ct">WHAT THE CHAT SAYS</div>
<div class="s"><b>4 months</b><span>before he ended it, his messages dropped by half</span></div>
<div class="s"><b>5 hrs</b><span>his reply time in the last 3 months. it used to be 4 minutes</span></div>
<div class="s"><b>3 of 37</b><span>plans in your last year that he made</span></div>
<div class="s"><b>0×</b><span>he said “i love you” first in the last 6 months</span></div></div></div>
<div class="ft"><div class="wm"><i></i><span>What <b>Ollie</b> Thinks</span></div><span>Free preview · ⭐ 4.7 stars</span></div>'''
open('out/EX_compare_ex_UK_2026-12-04.html','w').write(head+body)

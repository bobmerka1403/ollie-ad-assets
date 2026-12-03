import json,html
OUT='/home/claude/tof1203/out'
s=open('/home/claude/pools1124/I/genI.py').read()
ns={}; exec(s.split('\nV = [')[0]+'\n'+ 'def page'+s.split('\ndef page')[1].split('\njobs = []')[0], ns)
page=ns['page']
src=open('/home/claude/batch1109/v2/gen.py').read().split('V = {}')[0]
n2={}; exec(src.replace("OUT = '/home/claude/batch1109/v2'","OUT = '/tmp/_unused'"),n2)
apology=n2['apology']
J={}
J['BF_reddit_guybestfriend_UK_2026-12-04']=page("I uploaded 6 years of chat with my guy best friend to this website called whatolliethinks.com because everyone says he likes me. I was sure they were wrong.",
 ["Who texts first: him, 7 times out of 10. He replies in a median of 3 minutes. I take 26.",
  "The hints he dropped: 11. The hints I caught: 2. He calls me “my person”. 41 times.",
  "Every time I started seeing someone, his messages dropped by half. When it ended, they came straight back.",
  "The role I thought I played: his best friend. The role I actually play: the one he tells everything first.",
  "Who’s more in love: 64% him, 36% me. Then “How to make this work”: 3 steps."])
J['BF_apology_bestfriend_UK_2026-12-04']=apology("We owe your best friend a formal apology",
 ["Ollie read the whole chat.","Every “you’re like a sister to me”. Every 1am “you still up?”. Every “he’s not good enough for you”.",
  "Ollie counted the hints he dropped, who texts first, and what happened to his replies when you started seeing someone.",
  "We’re not going to keep his secret."],
 "To make it up to you: the preview is free. You only pay if you want the full report.","Sorry (not sorry),",1350)
c=open('/home/claude/ollie-ad-assets/generators/top10/out/c8.html').read()
head=c.split('<div class="hd">')[0]
J['SIT_compare_situationship_UK_2026-12-04']=head+'''<div class="hd">He says “let’s see where it goes”. Eight months of chat disagree.</div>
<div class="cols"><div class="col l"><div class="ct">WHAT HE SAYS</div>
<div class="q">“let’s see where it goes”</div><div class="q">“why do we need a label”</div><div class="q">“i’m just bad at planning”</div><div class="q">“you know i like you”</div></div>
<div class="col r"><div class="ct">WHAT THE CHAT SAYS</div>
<div class="s"><b>23×</b><span>he said “let’s see where it goes”</span></div>
<div class="s"><b>14 vs 2</b><span>dates you planned vs dates he planned</span></div>
<div class="s"><b>4×</b><span>he used “we”. all about trips he never booked</span></div>
<div class="s"><b>0×</b><span>either of you said what you are</span></div></div></div>
<div class="ft"><div class="wm"><i></i><span>What <b>Ollie</b> Thinks</span></div><span>Free preview · ⭐ 4.7 stars</span></div>'''
jobs=[]
for k,h in J.items():
    open(f'{OUT}/{k}.html','w').write(h); jobs.append(dict(html=f'{OUT}/{k}.html',png=f'{OUT}/{k}.png',w=1080,h=1350))
json.dump(jobs,open('jobs.json','w'))

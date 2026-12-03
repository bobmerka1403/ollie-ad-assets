import json
s=open('/home/claude/pools1124/I/genI.py').read()
ns={}; exec(s.split('\nV = [')[0]+'\n'+'def page'+s.split('\ndef page')[1].split('\njobs = []')[0], ns)
h=ns['page']("My boyfriend of 2 years ended it out of nowhere. I uploaded our whole chat to this website called whatolliethinks.com to find out what went wrong. It wasn’t out of nowhere.",
 ["What he tried to tell me: he brought up moving in together 6 times. I answered with a joke every time. After the 6th he never mentioned it again.",
  "The sentence he used when he’d given up asking: “it’s fine, don’t worry”. 3 times in our first year. 41 times in our last 4 months.",
  "He said “we” 212 times in our first year. In our last 3\u00a0months:\u00a09.",
  "Ollie’s #1 finding: he thought I’d stopped needing him. I thought he’d stopped caring. We were both waiting for the other one to say it.",
  "Are you the problem? Ollie’s honest answer: 70% me."])
h=h.replace('font-size:46px','font-size:44px').replace('gap:28px;font-size:33px','gap:22px;font-size:31px').replace('margin-top:26px','margin-top:22px')
k='EX_reddit_outofnowhere_UK_2026-12-04'
open(f'out/{k}.html','w').write(h)
json.dump([dict(html=f'/home/claude/tof1203/out/{k}.html',png=f'/home/claude/tof1203/out/{k}.png',w=1080,h=1350)],open('jobs2.json','w'))

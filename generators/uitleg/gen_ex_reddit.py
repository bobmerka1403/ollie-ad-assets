import json
s=open('/home/claude/pools1124/I/genI.py').read()
ns={}; exec(s.split('\nV = [')[0]+'\n'+'def page'+s.split('\ndef page')[1].split('\njobs = []')[0], ns)
h=ns['page']("My boyfriend of 2 years ended it out of nowhere. I uploaded our whole chat to this website called whatolliethinks.com to find out what went wrong. It wasn’t out of nowhere.",
 ["When it started: 4 months before he ended it. His messages dropped by half and I read it as “he’s just busy at work”.",
  "Who starts the conversations: 50/50 in our first year. In the last 3 months: me, 81% of the time.",
  "His reply time went from 4 minutes to 5 hours. Mine never changed.",
  "The hints I missed: he said “can we talk about us” 3 times. I changed the subject every time.",
  "Who was more in love at the end: me 78%, him 41%. It showed me the exact week it tipped."])
k='EX_reddit_outofnowhere_UK_2026-12-04'
open(f'out/{k}.html','w').write(h)
json.dump([dict(html=f'/home/claude/tof1203/out/{k}.html',png=f'/home/claude/tof1203/out/{k}.png',w=1080,h=1350)],open('jobs2.json','w'))

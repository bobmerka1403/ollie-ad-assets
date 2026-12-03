# UK EX statics v3 (3-12 avond): zelfde punten als de Nederlandse versies na review van Ivar
import json
O='/home/claude/exfix3/out/'
J={}
s=open('/home/claude/pools1124/I/genI.py').read()
ns={}; exec(s.split('\nV = [')[0]+'\n'+'def page'+s.split('\ndef page')[1].split('\njobs = []')[0], ns)
h=ns['page']("My boyfriend of 2 years ended it out of nowhere. I uploaded our whole chat to this website called whatolliethinks.com to find out what went wrong. It wasn’t out of nowhere.",
 ["The week it changed: Ollie found it, 5 months before he ended it. He still texted me every day after that, which is why I never noticed.",
  "Of his 40 sweetest messages in our last year, I changed the subject within two messages on 31 of them.",
  "He said “we” 160 times in our first year. In our last 3 months: 9.",
  "Ollie’s #1 finding: he thought I’d stopped needing him. I thought he’d stopped caring. We were both waiting for the other one to say it.",
  "Are you the problem? Ollie’s honest answer: 70% me."])
J['EX_reddit_outofnowhere_v3_UK_2026-12-04']=h.replace('font-size:46px','font-size:44px').replace('gap:28px;font-size:33px','gap:22px;font-size:31px').replace('margin-top:26px','margin-top:22px')
h=ns['page']("Wow. I uploaded my chat with my ex to this website called whatolliethinks.com and finally understood why I couldn’t let go. 14 months together and I never saw this.",
 ["Who was more in love: me 78%, him 41%. I always thought I was the one who cared less. The chat says the opposite.",
  "The role I thought I played: the calm one. The role I actually played: the one who chased.",
  "Red flag: I said sorry for things that weren’t mine (me 41 times, him 7). Green flag: I always came back to fix it.",
  "The hints I missed: he dropped 9 before the end, I caught 2. And when he was sweet: 8 of his 10 sweetest messages came after 11pm.",
  "It also showed what I was really holding on to: the version of him from the first 6 weeks."])
J['EX_reddit_14months_v3_UK_2026-12-04']=h.replace('gap:28px;font-size:33px','gap:22px;font-size:32px')
exec(open('/home/claude/ex_final/data.py').read())
w={}; exec(open('/home/claude/de_mix/gen.py').read().split("\nADS = {")[0],w)
for k,name,ini,op,head_,body,hl,q,a,t in EN['V']:
    if k=='6_distant':
        body2="He asked about your day 41 times in your last 2 months. You asked about his 4 times. You said “busy” 23 times."
        J['EX_chat_distant_v3_UK_2026-12-04']=w['wa'](name,ini,[('me',op,t),('card',head_,body2,hl),('me',q,t),('them',a,t)],caption=EN['cap']).replace('<div>Nachricht</div>','<div>Message</div>')
jobs=[]
for k,hh in J.items():
    open(O+k+'.html','w').write(hh); jobs.append(dict(html=O+k+'.html',png=O+k+'.png',w=1080,h=1350))
json.dump(jobs,open('jobs.json','w'))

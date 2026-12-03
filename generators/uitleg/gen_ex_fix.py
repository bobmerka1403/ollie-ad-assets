import json,html
E=html.escape
O='/home/claude/exfix/out/'
J={}
# 1 compare
c=open('/home/claude/ollie-ad-assets/generators/top10/out/c8.html').read()
head=c.split('<div class="hd">')[0]
J['EX_compare_ex_UK_2026-12-04']=head+'''<div class="hd">He said “it just fizzled out”. Three years of chat disagree.</div>
<div class="cols"><div class="col l"><div class="ct">WHAT HE SAID</div>
<div class="q">“it just fizzled out”</div><div class="q">“nothing happened”</div><div class="q">“i just need space”</div><div class="q">“it’s not you”</div></div>
<div class="col r"><div class="ct">WHAT THE CHAT SAYS</div>
<div class="s"><b>9×</b><span>he asked “are we okay?”. you said “yeah why” every time</span></div>
<div class="s"><b>10 of 10</b><span>his sweetest messages came within a day of you being upset</span></div>
<div class="s"><b>19</b><span>messages he deleted in your last month. all after midnight</span></div>
<div class="s"><b>70%</b><span>who’s the problem, according to the chat: you</span></div></div></div>
<div class="ft"><div class="wm"><i></i><span>What <b>Ollie</b> Thinks</span></div><span>Free preview · ⭐ 4.7 stars</span></div>'''
# 2 warning
src=open('/home/claude/batch1109/v2/gen.py').read().split('V = {}')[0]
n2={}; exec(src.replace("OUT = '/home/claude/batch1109/v2'","OUT = '/tmp/_unused'"),n2)
J['EX_warning_UK_2026-12-04']=n2['warning']("WARNING","Side effects of letting Ollie read the chat with your ex:",
 ["Seeing the pattern you kept missing","No more rereading at 3am","Finding out it wasn’t out of nowhere","Actually closing the chat","Sleeping through the night again"],"Ollie reads every message. He does not do “it’s complicated”.",1350)
# 3 reddit 14 months
s=open('/home/claude/pools1124/I/genI.py').read()
ns={}; exec(s.split('\nV = [')[0]+'\n'+'def page'+s.split('\ndef page')[1].split('\njobs = []')[0], ns)
h=ns['page']("Wow. I uploaded my chat with my ex to this website called whatolliethinks.com and finally understood why I couldn’t let go. 14 months together and I never saw this.",
 ["Who was more in love: me 78%, him 41%. I always thought I was the one who cared less. The chat says the opposite.",
  "The role I thought I played: the calm one. The role I actually played: the one who chased.",
  "Red flag: I said sorry for things that weren’t mine (me 41 times, him 3). Green flag: I always came back to fix it.",
  "The hints I missed: he dropped 9 before the end, I caught 2. Deleted messages in our last month: him 19, me 2. All of his after midnight.",
  "It also showed what I was really holding on to: the version of him from the first 6 weeks."])
J['EX_reddit_14months_UK_2026-12-04']=h.replace('gap:28px;font-size:33px','gap:22px;font-size:32px')
# 4 chat distant
exec(open('/home/claude/ex_final/data.py').read())
w={}; exec(open('/home/claude/de_mix/gen.py').read().split("\nADS = {")[0],w)
for k,name,ini,op,head_,body,hl,q,a,t in EN['V']:
    if k=='6_distant':
        print('OLD BODY:',body,'|',hl,'|',op,'|',q,'|',a)
        body2="He asked about your day 58 times in your last 2 months. You asked about his 4 times. You said “busy” 62 times."
        J['EX_chat_distant_UK_2026-12-04']=w['wa'](name,ini,[('me',op,t),('card',head_,body2,hl),('me',q,t),('them',a,t)],caption=EN['cap']).replace('<div>Nachricht</div>','<div>Message</div>')
# 5 notes problem
n=open('/home/claude/notes2/out/6_ex_problem.html').read()
old="he replied to me in 4 minutes. i took 52"
assert old in n, 'notes line'
J['EX_notes_problem_UK_2026-12-04']=n.replace(old,"he asked about my day 58 times. me: 4")
jobs=[]
for k,hh in J.items():
    open(O+k+'.html','w').write(hh); jobs.append(dict(html=O+k+'.html',png=O+k+'.png',w=1080,h=1350))
json.dump(jobs,open('jobs.json','w'))

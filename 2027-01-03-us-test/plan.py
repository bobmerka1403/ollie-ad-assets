import json
FP=' Free preview, only pay if you love it. ❤️'
R=' Ollie reads your iMessage, WhatsApp or Instagram chat.'
D="⭐ 4.7 stars. The honest answer you've been looking for"
# file, set, niveau, K, punt, doelgroep, look, eerste zin, kop, ai
P=[
('24-Just-a-Friend','A','B2','K04','S3','SIT','24-baby-chat','Still asking "what are we"?','Finally Get Clarity',0),
('24-Just-a-Friend-Fast','A','B2','K04','S3','SIT','24F-still-his-friend','Still asking "what are we"?','Finally Get Clarity',0),
('30-Just-a-Friend-B-Fast','A','B2','K04','S3','SIT','30-baby-284','Still asking "what are we"?','Finally Get Clarity',0),
('32-The-Numbers','A','B2','K04','S3','SIT','32-numbers-voice','Still asking "what are we"?','Finally Get Clarity',1),
('34-Baby','A','B2','K04','C6','SIT','34-baby-zonder-geluid','Still asking "what are we"?','Finally Get Clarity',0),
('21-Next-Friday','B','B2','Knieuw','beloftes','SIT','21-next-friday','Does he mean what he says?','Finally Know If He Means It',0),
('25-Midnight-Fast','B','B2','K03','S6','SIT','25-says-he-misses-me','Does he mean what he says?','Finally Know If He Means It',0),
('31-Midnight-B-Fast','B','B2','K03','S6','SIT','31-misses-me-1am','Does he mean what he says?','Finally Know If He Means It',0),
('33-Office-Hours','B','B2','K03','S6','SIT','33-office-hours-voice','Does he mean what he says?','Finally Know If He Means It',1),
('29-Someday-Fast','B','B2','K03','S5','SIT','29-kids-names','Does he mean what he says?','Finally Know If He Means It',0),
('19-No-Contact','C','B1','K06','E2','EX','19-no-contact','Does your ex keep coming back?','Finally Get Closure',0),
('26-Last-Goodnight-Fast','C','B1','K07','AFF','EX','26-last-goodnight','Still wondering what went wrong?','Finally Get Closure',0),
('27-Sorry-Fast','C','B1','K07','E5','EX','27-searched-sorry','Still wondering what went wrong?','Finally Get Closure',0),
('15-First-Text','D','B1','Knieuw','eerst','REL','15-stopped-texting-first','Always the one trying?','Finally Know The Truth',0),
('16-The-Funny-One','D','B1','Knieuw','haha','REL','16-funny-one','Who\'s the funny one, you or him?','Finally Settle It',1),
('17-Im-Fine','D','B1','Knieuw','fine','REL','17-never-say-im-fine','What do you text without noticing?','Finally See It Yourself',0),
('20-The-Draft','D','B1','Knieuw','droog','REL','20-handling-conflict','Are you the dry texter?','Finally Know The Truth',0),
('22-Birthday','D','B1','Knieuw','datums','REL','22-birthday-text','Does he remember what matters?','Finally Know The Truth',0),
('23-We','D','B2','Knieuw','wij','REL','23-we-3-times','Together, but never a "we"?','Finally Know The Truth',0),
('28-The-Plus-One-Fast','D','B1','K08','B2hints','BF','28-plus-one','Is he really just a friend?','Finally Know How He Feels',0),
('18-Group-Trip','E','B1','Knieuw','groep','GRP','18-girls-trip','Who carries your group chat?','Who Is It In Your Group?',0),
]
out=[]
for f,s,n,k,p,d,l,z,kop,ai in P:
    t=z+R+FP
    out.append(dict(file=f,set=s,name=f'{n}_{k}_{p}_{d}_video_{l}_US_2027-01-03',text=t,title=kop,desc=D,ai='OPT_IN' if ai else 'OPT_OUT',len=len(t)))
T={x['code']:x for x in json.load(open('2026-12-30-en-sets/teksten.json'))}
for c,nm,old,new in [('Video1-1','B1_K07_C6_EX_video_V1-1-7-years-blaming_US_2027-01-03','He reads every message in a chat, from the first "hi" to the last "ok", and writes','He reads a whole chat, from the first "hi" to the last "ok", and writes'),
 ('Video1-2','B1_K01_C6_EX_video_V1-2-on-my-side_US_2027-01-03','an AI that reads every single message and says','an AI that reads the whole chat and says')]:
    t=T[c]['ustekst']; assert old in t
    t=t.replace(old,new); a='The start of your report is free.'; assert a in t
    t=t.replace(a,a+' Works with iMessage and Instagram too.')
    out.append(dict(file=c,set='C',name=nm,text=t,title=T[c]['kop'],desc=T[c]['besch'],ai='OPT_OUT',len=len(t)))
json.dump(out,open('2027-01-03-us-test/plan.json','w'),ensure_ascii=False,indent=1)
for o in out: print(o['set'],o['len'],len(o['title']),o['name'],'|',o['text'][:135].replace('\n',' '))

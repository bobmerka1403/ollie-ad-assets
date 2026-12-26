# Maakt IN 1 t/m 8 (Indiaas Engels). 1/2/3/7/8 uit de Engelse sjablonen v28-v32, 4/5/6 uit de SG-versies; WhatsApp-scherm uit SG_4.
# Elke vervanging moet precies raak zijn. Gebruik: bouw_in.py [nummers]
import re,os,shutil,sys,json
N='/home/claude/ollie-ad-assets/video/namaak';IN=N+'/landen/IN';SG=N+'/landen/SG';T=IN+'/tools'
W=open(SG+'/SG_4_im-fine/src/ad.html').read()
def cut(a,b,s=W):i=s.index(a);return s[i:s.index(b,i)]
CSS=cut('.wk{position','</style>');SLOT=cut('<div class="sc" id="sI"','<div class="sc" id="sE">');JS=cut('/* WhatsApp-scherm (SG) */','function place(im')
SCB='const SCB=[177,166,153,138,122,105,88,72,56,43,31,22,16,14,16,22,31,43,57,72,89,105,122,138,153,166,177,185,189,15,28,53,84,118,149,174,187,188,173,147,115,81,50,27,15,18,36,63,96,129,159,181,190,184,165,136,103,70,41,21,14,23,44,74,107,140,168,186,187,179,156,125,92,59,33,17,15,29,54,85,119,150,175,186,188,172,146,114,80,49,26,15];'
FIT='''function fit(){document.querySelectorAll('#rp .yc').forEach(e=>{const c=e.previousElementSibling;if(!FIXYC)e.style.left=(c.offsetLeft+c.offsetWidth+9)+'px'});for(const i of['co','nw']){const c=$(i);if(c&&c.firstElementChild){const h=c.firstElementChild;c.style.width=(h.offsetLeft*2+h.offsetWidth)+'px'}}W1=$('h1')?$('h1').offsetWidth+9:0;W2=$('h2')?$('h2').offsetWidth+9:0}let W1=0,W2=0;
'''
arr=lambda L:json.dumps(L,ensure_ascii=False)
H=lambda a,b=None:f'<span id="h1">{a}</span>'+(f'<br><span id="h2">{b}</span>' if b else '')
F=[313,341,345,349,353,357,361,365,368,372,376,380,384,388,392,396,400]
FR=[(200,2126),(202,19791),(205,44489),(210,80935),(215,111620),(220,136721),(225,156438),(230,171010),(235,180728),(240,185982),(244,187376),(245,187412)]   # teller, afgelezen op Brandons IN 3
ell=lambda cx,cy,rx,ry,r=4:f'<ellipse id="tc" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" stroke="#e2162f" stroke-width="4.200" fill="none" transform="rotate({r} {cx} {cy})"/>'
GR='background:#d5f8cb'
def build(src,dst,photo,circ,hook,num,label,chat,hi,small,col,st,rep,wa=None,fix=0,pos='50% 50%'):
    d=f'{IN}/{dst}';shutil.rmtree(d+'/src',ignore_errors=True);os.makedirs(d+'/out',exist_ok=True);shutil.copytree(src+'/src',d+'/src')
    for f in os.listdir(d+'/src'):
        if f.endswith('.jpg'):os.remove(f'{d}/src/{f}')
    for a,b in photo.items():shutil.copy(f'{T}/{a}.jpg',f'{d}/src/{b}')
    s=open(d+'/src/ad.html').read()
    def R(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(dst,a,s.count(a));s=s.replace(a,b)
    def X(p,new,fl=0):
        nonlocal s
        s,k=re.subn(p,lambda m:new,s,flags=fl);assert k==1,(dst,p,k)
    X(r'(?<=id="hook">).*?(?=</div>)',hook,re.S)
    X(r'(?<=#hook\{position:absolute;left:0;right:0;top:)[\d.]+','73.3' if hook.count('<br>')==4 else '99.8')
    X(r'(?<=class="lb">).*?(?=</div>)',label)
    X(r'(?m)^const L=.*$','const L='+arr(chat)+';');X(r'(?m)^const HI=.*$','const HI='+arr(hi)+';')
    X(r'<small>\w+</small>',f'<small>{small}</small>');X(r'(?<=font-weight:700;color:)#\w{6}(?=\}\n\.m\.r)',col)
    if any(len(c)>2 for c in chat):assert 'l==2' in s,dst
    X(r'(?<=,)n&&HI\.includes\(t\)|(?<=,)!?n?&?&?HI\.includes\(t\)','HI.includes(t)')
    if any(len(c)>2 for c in chat):R("const x=l==2?15:0;","const x=l==2?15:0;if(x)d.style.minWidth='254px';")
    assert len(st)==17;X(r'(?m)^const ST=.*$','const ST='+arr([[f,t+'…'] for f,t in zip(F,st)])+';')
    # lader: loop en gele scanlijn gemeten op Brandon
    X(r'const o=PER-6\+\(f<=340.*?;','const o=PER-6+(f<=340?(f-313)*3.61:106+(f-341)*16.58);')
    s=re.sub(r'const SCB=\[.*?\];\n?','',s);X(r'const sy=.*?;','const sy=SCB[cl(f,312,403)-312]-.5;');R('function ld(f)',SCB+'\nfunction ld(f)');X(r'Math\.abs\(sy-c\)<h/2\+[\d.]+','Math.abs(sy-c+1.5)<h/2+11.5')
    # gele markeringen even breed als de tekst
    R("$('rp').innerHTML=PG[k][1];CUR=k}","$('rp').innerHTML=PG[k][1];CUR=k;fit()}");R('let CUR=-1;',f'const FIXYC={fix};'+FIT+'let CUR=-1;')
    s,k1=re.subn(r"(\$\('y1'\)\.style\.width=)[\d.]+\*",r'\1W1*',s);s,k2=re.subn(r"(\$\('y2'\)\.style\.width=)[\d.]+\*",r'\1W2*',s);assert k1==1
    # maten van Brandons Engelse WhatsApp-versie (kop, uploadvak, bestandslabel, eindscherm)
    X(r'(?<=font-family:Inter;font-weight:700;font-size:)19\.3(?=px;letter-spacing:-\.55px)','20.7' if '_3_' in dst or '_4_' in dst else '19.85')
    R('transparent 0,#000 12%,#000 86%,transparent 100%','transparent 0,#000 17%,#000 92%,transparent 100%')
    R('font-size:19.6px;font-weight:700;letter-spacing:-.45px','font-size:22.4px;font-weight:700;letter-spacing:-.5px')
    X(r'(?<=#file \.lb\{)position:absolute;left:79px;top:80px;','position:absolute;left:28px;top:92px;transform-origin:0 50%;');R('transform:translateX(-50%) rotate(-3deg)','transform:rotate(-4deg)')
    R('left:0;right:0;top:204px;font-size:29.5px;line-height:38.5px','left:0;right:0;top:203px;font-size:33.1px;line-height:39.5px');R('top:299px;font-size:27.5px','top:298px;font-size:32.6px')
    X(r"\$\('num'\)\.style\.fontSize=.*?;\$\('num'\)\.style\.top=.*?;","$('num').style.fontSize=(f<202?51.5:57)+'px';$('num').style.fontVariantNumeric='tabular-nums';$('num').style.letterSpacing='-2.3px';$('num').style.top=(f<202?41:38)+'px';$('num').style.transform=`scale(${kf(f,[[243,1],[245,1.1],[249,1]])})`;")
    R('width="${big?38:31}" height="${big?38:31}"','width="44" height="44"');R('vertical-align:${big?-5:-4}px','vertical-align:-6px')
    # teller in Indiase notatie, vanaf 200 zoals Brandon
    R("const fmt=n=>Math.round(n).toLocaleString('en-US')","const fmt=n=>Math.round(n).toLocaleString('en-IN')")
    X(r'fmt\(kf\(f,\[\[197.*?\]\]\)\)','fmt(kf(f,'+arr([[f,{(200,96214):1092,(200,41206):468}.get((f,num),round(v*num/187412))] for f,v in FR])+'))')
    R("f>=176&&f<197","f>=176&&f<200");R("$('bx3').style.display=f>=197","$('bx3').style.display=f>=200");R('const big=f>=245','const big=f>=244')
    R('color:#e9e5de;font-size:12.8px','color:#e9e5de;font-size:13.1px');R('.m.r{right:37px','.m.r{right:33.5px');R('.m.l{left:30px','.m.l{left:33.5px');R('padding:4.5px 9px 5px','padding:6px 10.5px 6.5px;margin-top:-1.5px')
    R('color:#fff;font-size:15.3px;line-height:22px','color:#fff;font-size:15.95px;line-height:22px')
    R('top:115px;text-align:center;color:#fff;font-size:25px','top:115px;text-align:center;color:#fff;font-size:27.8px');R('border-radius:21px;background:#ffe033;font-size:15px','border-radius:21px;background:#ffe033;font-size:16.2px')
    # foto: bij Brandon IN staat hij linksom gekanteld
    X(r'transform:rotate\(-?1\.[58]00deg\)"><div class="a" style="left:7px','transform:rotate(-1.500deg)"><div class="a" style="left:7px')
    X(r'height:100%;object-fit:cover[^"]*"',f'height:100%;object-fit:cover;object-position:{pos}"')
    if 'id="tc"' in s:X(r'<ellipse id="tc".*?/>',circ)
    else:
        R('<svg class="a" style="left:0;top:0" width="318" height="272"></svg>','<svg class="a" style="left:0;top:0" width="318" height="272">'+circ+'</svg>');R("if(k==3){","if(k==3){dash($('tc'),(f-565)/8);")
    for r in rep:R(*r)
    if wa:
        sl=SLOT;j=JS
        if 'WhatsApp-scherm' not in s:R('</style>',CSS+'</style>')
        def S(a,b,n=1):
            nonlocal sl
            assert sl.count(a)==n,(a,sl.count(a));sl=sl.replace(a,b)
        S('Joanne &amp; Bryan: 187,412 Messages<br>And One Toxic Person',wa['title']);S('url(him.jpg)',f"url({wa['av']})");S('>Bryan 🐻<','>'+wa['name']+'<');S('I’m fine.<span',wa['msg']+'<span')
        S('rgba(236,231,224,.58)','rgba(238,233,227,.74)');S('line-height:13px;color:#857e79">online','line-height:13px;color:#6f6863">online')
        def J(a,b):
            nonlocal j
            assert j.count(a)==1,(a,j.count(a));j=j.replace(a,b)
        i=j.index('const TY=');j=j[:i]+'const TY='+arr(wa['ty'])+j[j.index(';\n',i):]
        J('const PD={i:2,m:3,f:3,n:2,e:2};','const PD={};');J("f<kf0+(PD[k]||2)","f<kf0+3")
        J('<div class="wk g" style="left:5.700px;top:478px','<div class="wk g sh" style="left:5.700px;top:478px')
        if 'left' in wa:S('left:-12px;top:0;width:290px',wa['left'])
        if not wa.get('kort'):
            J('const SENT=666','const SENT=683')
            J('(f>=683&&f<698)||(f>=714&&f<729)','(f>=700&&f<715)||(f>=731)');J('f>=662&&f<SENT','f>=678&&f<688')
            J('f<678?','f<698?');J('f>=678&&f<693','f>=698&&f<710');J("$('tk2').style.display=f>=693","$('tk2').style.display=f>=710")
        R('#wkeys.up .lt{','#wkeys.up .sh{background:#fff}#wkeys.up .lt{')
        i=s.index('<div class="sc" id="sI"');s=s[:i]+sl+s[s.index('<div class="sc" id="sE">'):]
        i=s.index('/* iMessage-slot */') if '/* iMessage-slot */' in s else s.index('/* WhatsApp-scherm (SG) */');s=s[:i]+j+s[s.index('function place(im'):]
    ids=re.findall(r' id="(\w+)"',s[:s.index('<script>')]);assert len(ids)==len(set(ids)),(dst,[i for i in ids if ids.count(i)>1])
    open(d+'/src/ad.html','w').write(s)
def typ(fr,txt,sug):return [[f,txt[:i+1],txt[i].lower() if txt[i].isalpha() or txt[i]==' ' else '',g] for i,(f,g) in enumerate(zip(fr,sug))]
q=lambda t:'“'+t+'”'
u=['u','the','and']
SIT='Me trading my privacy,<br>my dignity, and my<br>situationship’s trust for a<br>translation of 8 months<br>of mixed signals.'
def f12(dst):
 build(N+'/v31-hope-ur-good',dst,{'zonsondergang':'couple.jpg'},ell(242,146,39,49),
 'Me trading my privacy,<br>my dignity, and 2 years of<br>pretending I’m over him<br>for a 6-page breakdown<br>of why it ended',96214,'WhatsApp Chat - Kabir 🚫.zip',
 [['K','this reminded me of u'],['','we broke up kabir'],['K','haha true'],['','why did it end'],['K','i just need to work on myself'],['','ok'],['K','u deserve better'],['','than what'],['K','haha'],['','i’m fine btw'],['K','happy birthday 🎂'],['','my birthday was on tuesday'],['K','haha my bad yaar'],['','i’m over it']],
 ['this reminded me of u','i just need to work on myself','u deserve better','haha','happy birthday 🎂','haha my bad yaar'],'Kabir','#7fd0ea',
 ['Catching up on 96,214 messages','Getting to know Kabir','Finding the day it ended','Rereading March','It wasn’t March','Checking November','It was November','Translating “haha”','Counting the “haha”s','Getting to know Ananya','Looking for closure','Still looking for closure','Reading the 3 am drafts','Opening the birthday text','Counting who left who on read','Double-checking the receipts','Sorry, Ananya'],
 [('Maya, you think it ended in March, in his<br>car. It ended in November, the night he<br>started answering your paragraphs with<br>“haha”. He just forgot to tell you.','Ananya, you think it ended in March, at<br>Marine Drive. It ended in November, the<br>night he started answering your paragraphs<br>with “haha”. He just forgot to tell you.'),
 ('Words per text from Ryan','Words per text from Kabir'),('He did. By February you were having a<br>relationship with a man’s thumb.','He did. By February you were in a<br>relationship with a man’s thumb.'),
 ('Ryan, translated','Kabir, translated'),('you deserve better</div>','u deserve better</div>'),
 ('He has sent you “this made me think of<br>you” nine times since the breakup. He is<br>not working on himself, Maya.','He has sent you “this reminded me of u”<br>nine times since the breakup. He is not<br>working on himself, Ananya.'),
 ('Days you’ve been<br>over him: 0.',H('Days you’ve been','over him: 0.')),('You typed “I’m over it” 41 times. Then you<br>uploaded him to me at 1 AM to be sure.','You typed “i’m over it” 41 times. Then you<br>uploaded him to me at 1 am to be sure.')])
def f1():f12('IN_1_hope-ur-good')
def f2():f12('IN_2_over-him')
def f3():
 a='u don’t have to talk just tell me u<br>reached home'
 build(N+'/v30-toxic-man','IN_3_toxic-man',{'aap':'couple.jpg','av_riya':'her.jpg'},ell(159,112,37,50),
 'Me exporting 1,87,412<br>private messages with<br>my girlfriend just to hear<br>an AI say I’m the toxic one.',187412,'WhatsApp Chat - Riya ❤️.zip',
 [['R','are you angry with me?'],['','no'],['R','sure?'],['','yes'],['R',a,2],['','look at this monkey lol'],['R','a monkey, arjun.'],['R','gave a tiffin to ur watchman. pls eat'],['','k thx'],['R','good night ❤️'],['R','good night ❤️'],['R','are you angry with me?']],
 ['sure?',a,'a monkey, arjun.','good night ❤️','are you angry with me?'],'Riya','#46d3a0',
 ['Catching up on 1,87,412 messages','Getting to know Riya','Counting “are you angry?”','Still counting','Getting to know Arjun','Reading the 2 am paragraph','Reading Arjun’s reply','That was the whole reply','Looking at the monkey','Finding the tiffin','Counting the good nights','Counting Arjun’s good nights','Finding the toxic one','Noticing who left Riya on read','Double-checking','Triple-checking','Sorry, Arjun'],
 [('“are you mad at me?”</div><div class="lab" style="left:24px;top:137px">Times Emma asked','“are you angry<br>with me?”</div><div class="lab" style="left:24px;top:170px">Times Riya asked'),
 ('left:22px;top:152px;font-size:66px','left:22px;top:185px;font-size:66px'),('left:24px;top:228px;height:18px','left:24px;top:260px;height:18px'),('left:24px;top:262px">Times you','left:24px;top:295px">Times you'),('left:22px;top:277px','left:22px;top:310px'),('left:24px;top:352px;width:5px','left:24px;top:385px;width:5px'),
 ('<div class="p" style="top:398px">She asked at the dentist, Jake. She asked<br>','<div class="p" style="top:430px">She asked at the dentist, Arjun. She asked<br>'),
 ('You stopped<br>saying goodnight.<br>She didn’t.','You stopped<br>saying good<br>night. She didn’t.'),('>goodnight ❤️<','>good night ❤️<',3),
 ('words at 2 AM.','words at 2 am.'),('about sunday and you sent me a raccoon. i love<br>the raccoon. but i wanted to talk about sunday,<br>and i don’t need you to fix it, i just need to know<br>you’re in this with me…','about sunday and you sent me a monkey. i love<br>the monkey yaar. but i wanted to talk about<br>sunday, and i don’t need you to fix it, i just need<br>to know you’re in this with me…'),
 ('You, 11:40 AM','You, 11:40 am'),('background:#1f8bf3;font-size:24.500px;line-height:54px;padding:0 17px;letter-spacing:-.3px;color:#fff',GR+';font-size:24.500px;line-height:54px;padding:0 17px;letter-spacing:-.3px;color:#1f2a22'),
 ('You were not asleep. You sent the raccoon<br>to four other people.','You were not asleep. You forwarded the<br>monkey to four groups.'),('It’s you, Jake.',H('It’s you, Arjun.'))],
 dict(title='Arjun &amp; Riya: 1,87,412 Messages And<br>One Toxic Person',av='her.jpg',name='Riya ❤️',msg='You were right',
 ty=typ([616,619,621,626,632,636,639,643,646,651,655,658,661,665],'You were right',[[q('Y'),'You','your'],[q('Yo'),'You','your'],[q('You'),'You','your'],u,[q('w'),'were','we'],[q('we'),'were','went'],[q('wer'),'were',''],[q('were'),'were',''],u,[q('r'),'right','really'],[q('ri'),'right',''],[q('rig'),'right',''],[q('righ'),'right',''],[q('right'),'right','']])))
def f4():
 build(SG+'/SG_4_im-fine','IN_4_im-fine',{'rozen':'couple.jpg','av_adi':'him.jpg'},ell(104,92,33,44),
 'Me exporting 1,87,412<br>private messages with<br>my boyfriend just to hear<br>an AI say I’m the toxic one.',187412,'WhatsApp Chat - Adi 🐻.zip',
 [['B','are we ok?'],['','i’m fine'],['B','ok good!'],['','ok good???'],['B','can i go out with the boys on friday'],['','do whatever u want'],['B','thanks baby!!'],['','wow'],['B','what did i do'],['','if u don’t know i’m not telling u'],['B','sorry 😭'],['','who is priya'],['B','my cousin sister']],
 ['i’m fine','ok good???','do whatever u want','wow','if u don’t know i’m not telling u','who is priya'],'Adi','#6ea4ee',
 ['Catching up on 1,87,412 messages','Getting to know Adi','Decoding “i’m fine”','She wasn’t fine','Decoding “do whatever”','Adi, don’t do whatever','Grading the secret tests','Finding Priya','It’s his cousin sister','Getting to know Sneha','Reading Adi’s apologies','All 91 of them','Finding what he did','He didn’t do it','Finding the toxic one','Double-checking','Sorry, Sneha'],
 [('One of the two was under anaesthesia,<br>Joanne. I’m counting it because you<br>seemed happy.','One of the two was under anaesthesia,<br>Sneha. I’m counting it because you seemed<br>happy.'),
 ('Tests Bryan didn’t','Tests Adi didn’t'),('letter-spacing:-2px;transform-origin:50% 50%">F9</div>','transform-origin:50% 50%">0</div>',3),('left:245px;top:','left:277px;top:',3),('since December.','since your birthday.'),
 ('Bryan’s latest<br>apology','Adi’s latest apology'),('left:24px;top:169px;width:300px;height:160px','left:24px;top:137px;width:300px;height:160px'),('left:24px;top:333px;width:310px','left:24px;top:301px;width:310px'),('<div class="p" style="top:398px">He asked','<div class="p" style="top:366px">He asked'),
 ('It’s you, Joanne.',H('It’s you, Sneha.'))],
 dict(kort=1,title='Sneha &amp; Adi: 1,87,412 Messages And<br>One Toxic Person',av='him.jpg',name='Adi 🐻',msg="I'm fine.",
 ty=typ([616,619,621,626,632,636,639,643,646],"I'm fine.",[[q('I'),"I'm","i'll"],[q("I'"),"I'm",''],[q("I'm"),"I'm",''],u,[q('f'),'fine','fine'],[q('fi'),'fine','fine'],[q('fin'),'fine','fine'],[q('fine'),'fine',''],[q('fine.'),'fine','']])))
def f5():
 build(SG+'/SG_5_fridge-space','IN_5_fridge-space',{'duim':'couple.jpg'},ell(222,206,42,56),SIT,41206,'WhatsApp Chat - Tara 🎸.zip',
 [['T','my parents are in pune all weekend 👀'],['','nice, whole fridge to yourself 😂'],['T','…ok'],['T','i had a dream about you'],['','was i a dog again'],['T','no kunal'],['T','it’s so cold in my room'],['','put the AC on 24'],['T','you’d make a great boyfriend'],['','haha thanks, for who?'],['T','good night kunal.']],
 ['i had a dream about you','it’s so cold in my room','you’d make a great boyfriend','good night kunal.','my parents are in pune all weekend 👀'],'Tara','#ee6fae',
 ['Catching up on 41,206 messages','Getting to know Tara','Flagging the 11 pm messages','Decoding the 👀','It means come over','Reading Kunal’s reply','The whole fridge?','Getting to know Kunal','Oh no, Kunal','Decoding “it’s so cold”','He sent the AC setting','Counting the signals','Counting the ones he saw','Still zero','Checking if Kunal is ok','Double-checking, it’s bad','Sorry, Kunal'],
 [('Rachel, translated','Tara, translated'),('top:166px;width:299px;height:123px;border-radius:13px;background:#e9e4da;font-size:27px;line-height:34px;padding:10px 18px','top:164px;width:299px;height:92px;border-radius:13px;background:#e9e4da;font-size:28px;line-height:35px;padding:11px 18px'),('my parents going<br>JB the whole<br>weekend 👀','my parents are in<br>pune all weekend 👀'),
 ('left:24px;top:298px;width:308px','left:24px;top:261px;width:308px'),('“Come over, Jun.”','“Come over, Kunal.”'),('top:357px">my room damn cold','top:317px">it’s so cold in my room'),('left:183px;top:358px','left:183px;top:318px'),('top:396px">had','top:356px">had'),('left:189px;top:397px','left:189px;top:357px'),
 ('<div class="p" style="top:446px">Jun, nobody has ever sent 👀 about a JB<br>trip. She was not telling you about her<br>parents.','<div class="p" style="top:405px">Kunal, nobody has ever sent 👀 about their<br>parents’ travel plans. She was not telling<br>you about Pune.'),
 ('Your reply, Jun','Your reply, Kunal'),('height:120px;border-radius:15px;background:#d5f8cb;font-size:33px;line-height:45px;padding:14px 24px;letter-spacing:-.5px','height:104px;border-radius:15px;background:#d5f8cb;font-size:29.5px;line-height:39px;padding:13px 21px;letter-spacing:-.45px'),('nice, more<br>fridge space 😂','nice, whole fridge<br>to yourself 😂'),('Rachel is typing','Tara is typing'),('Rachel stopped','Tara stopped'),('Rachel sent','Tara sent'),
 ('She’s not confusing.<br>You’re just slow.',H('She’s not confusing.','You’re just slow.')),('She made this her wallpaper. You gave it a<br>thumbs up.','She made this her DP. You gave it a thumbs<br>up.')])
def f6():
 build(SG+'/SG_6_soon','IN_6_soon',{'telefoon':'couple.jpg','av_isha':'her.jpg','av_rehan':'him.jpg'},ell(281,150,30,42),SIT,41206,'WhatsApp Chat - Rehan 🙃.zip',
 [['L','i miss u'],['','it’s 2:14 am rehan'],['L','i know'],['','so are we doing goa?'],['L','we should totally do goa 😍'],['','when'],['L','soon!!'],['','i think i need some space'],['L','wait can i see u tonight'],['','ok'],['L','actually crazy week, next week?'],['','sure'],['L','you’re different you know'],['','different how'],['L','haha']],
 ['i miss u','we should totally do goa 😍','soon!!','actually crazy week, next week?','haha','you’re different you know','wait can i see u tonight'],'Rehan','#9d96e0',
 ['Catching up on 41,206 messages','Getting to know Rehan','Flagging the 2 am messages','Decoding “we should”','Counting the maybes','Getting to know Isha','Reading between the lines','Looking for Goa','Still looking for Goa','Spotting the pattern','Following the plot twists','Noticing who left who on read','Judging the emojis','Translating “haha”','Translating “soon”','Double-checking the receipts','Sorry, Isha'],
 [('Shawn, translated','Rehan, translated'),('Amy, I read','Isha, I read'),('go Japan” 63','do Goa” 63'),('<div class="a" style="left:20px;top:50px;font-size:54px;line-height:60px;font-weight:900;letter-spacing:-1px;color:#111;white-space:nowrap">YOU <span style="color:#2f6fdc;font-weight:700;font-size:40px;vertical-align:5px;padding:0 6px">→</span> NRT</div>','<div class="a" style="left:20px;right:17px;top:46px;font-size:50px;line-height:60px;font-weight:900;letter-spacing:-1px;color:#111;white-space:nowrap;display:flex;justify-content:space-between">YOU<span style="color:#2f6fdc;font-weight:700;font-size:38px;line-height:56px">→</span>GOI</div>'),
 ('left:34px;top:105px;width:250px;height:50px;border:3.5px solid #e2162f;border-radius:7px;color:#e2162f;font-size:27px;font-weight:800;line-height:43px','left:34px;top:112px;width:208px;height:44px;border:3.5px solid #e2162f;border-radius:7px;color:#e2162f;font-size:22.5px;font-weight:800;line-height:37px'),
 ('top:150px;border-top','top:156px;border-top'),('top:160px;font-size:8.500px','top:164px;font-size:8.500px',3),('top:173px;font-size:15px','top:177px;font-size:15px',3),('width:320px;height:222px','width:320px;height:226px'),('rotate(-2deg) scale(${kf(f,[[466','rotate(-3deg) scale(${kf(f,[[466'),
 ('[[483,1.5],[486,.96],[489,1]]','[[483,1.3],[486,.97],[489,1]]'),
 ('cl((f-516)/44,0,1)','cl((f-513.5)/40.6,0,1)'),('x=24+294*u','x=24+306*u'),('<path id="w1"','<path d="M24 9.500H336M24 53H336M24 97H336M24 140.500H336" stroke="#e6dfd3" stroke-width="1" fill="none"/><path id="w1"'),('Amy + Shawn','Isha + Rehan'),('see how','we’ll see'),('about Kyoto','about Goa'),('He likes you at<br>exactly this distance.',H('He likes you at','exactly this distance.')),('Amy. He’s','Isha. He’s')],fix=1)
def f78(n):
 m=n==7;me,he=('','N') if m else ('J','');c=lambda t:[me,t];h=lambda t:[he,t]   # c = Karan, h = Naina
 build(N+('/v29-fights-man' if m else '/v28-fights-woman'),'IN_7_fights-man' if m else 'IN_8_fights-woman',{'rajma':'couple.jpg','av_naina' if m else 'av_karan':'her.jpg' if m else 'him.jpg'},ell(51,96,43,62),
 f'Me trading my privacy,<br>my dignity, and my {"girl" if m else "boy"}friend’s<br>trust for a 6-page breakdown<br>of our relationship',118340,f'WhatsApp Chat - {"Naina" if m else "Karan"} ❤️.zip',
 [h('you said 5 minutes'),c('it’s been 4'),h('i can FEEL it’s been 5'),c('ok'),h('k.'),c('is that a full stop'),h('you know what it is'),c('i did the dishes'),h('you washed ONE plate'),c('thinking about u in that saree 🔥'),h('…'),c('did u soak the rajma')],
 ['k.','you know what it is','thinking about u in that saree 🔥','it’s been 4','did u soak the rajma'],'Naina' if m else 'Karan','#ee6fae' if m else '#6ea4ee',
 ['Catching up on 1,18,340 messages','Getting to know Naina','Getting to know Karan','Opening case 1 of 1,581','Case 2, the dishes','Case 3, also the dishes','Interviewing the sink','Reading the sexting','Why is there rajma?','Reading about the rajma','Looking for a winner','Nobody won','Calling the first witness','Reviewing “k”','Reviewing “k.”','Reaching a verdict','All rise'],
 [('⚖️ Eli vs. Sloane','⚖️ Karan vs. Naina'),('about a fork ran for nine days and ended in<br>a tie.','about the AC temperature ran for nine days<br>and ended in a tie.'),('Sloane, on Sloane','Naina, on Naina'),('Filed 3 AM','Filed 3 am'),
 ('Eli, Saturday 11:02 PM','Karan, Saturday 11:02 pm'),('>Sloane</div>','>Naina</div>'),('in that dress 🔥</div>','in that saree 🔥</div>'),('did u defrost the chicken</div>','did u soak the rajma</div>'),
 ('you can NOT<br>sext me and then<br>ask if i defrosted<br>the chicken','you can NOT sext<br>me and then ask if<br>i soaked the rajma'),('width:300px;height:168px','width:300px;height:132px'),('top:375px;width:132px;height:44px;border:3.500px solid #d8232f;border-radius:6px;background:#fff;color:#d8232f;font-size:27px;font-weight:900;line-height:44px','top:384px;width:134px;height:49px;border:3.500px solid #d8232f;border-radius:6px;background:#fff;color:#d8232f;font-size:28px;font-weight:900;line-height:43px'),
 ('<div class="p" style="top:437px">The chicken was not defrosted. The dress<br>stayed in the closet. There were no<br>survivors.','<div class="p" style="top:451px">The rajma was not soaked. The saree<br>stayed in the cupboard. There were no<br>survivors.'),
 ('Nobody else would<br>take either of you.',H('Nobody else would','take either of you.'))]
 +([('background:#e9e4da;font-size:30.500px','background:#e9e4da;font-size:28.700px'),('background:#1f8bf3;font-size:18.500px;line-height:38px;padding:0 12px;color:#fff',GR+';font-size:17.500px;line-height:38px;padding:0 12px;color:#1f2a22',2)] if m else [('background:#e9e4da;font-size:18.500px;line-height:38px','background:#e9e4da;font-size:17.500px;line-height:38px',2),('background:#1f8bf3;font-size:30.500px;line-height:36px;padding:12px 19px;letter-spacing:-.5px;color:#fff',GR+';font-size:28.700px;line-height:36px;padding:12px 19px;letter-spacing:-.5px;color:#1f2a22')]),
 dict(title='Karan &amp; Naina: The Most Heavily<br>Litigated Relationship In Recorded…',av='her.jpg' if m else 'him.jpg',name='Naina ❤️' if m else 'Karan ❤️',msg="Don't be angry",left='left:0;top:0;width:257px',
 ty=typ([616,619,621,626,631,635,639,643,646,650,655,658,661,665],"Don't be angry",[[q('D'),"Don't",'do'],[q('Do'),"Don't",'done'],[q('Don'),"Don't",'done'],[q("Don'"),"Don't",''],[q("Don't"),"Don't",''],u,[q('b'),'be','because'],[q('be'),'be','because'],u,[q('a'),'angry','and'],[q('an'),'angry','and'],[q('ang'),'angry',''],[q('angr'),'angry',''],[q('angry'),'angry','']])),pos='0% 50%')
def f7():f78(7)
def f8():f78(8)
for f in(f3,f5,f1,f2,f4,f6,f7,f8):
    if len(sys.argv)<2 or f.__name__[1] in sys.argv[1:]:f();print(f.__name__,'ok')

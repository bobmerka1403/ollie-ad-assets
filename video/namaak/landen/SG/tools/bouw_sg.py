# Maakt SG 1, 2, 3, 7 en 8 uit de Engelse sjablonen v28-v32 plus het WhatsApp-scherm van SG_4. Elke vervanging moet precies raak zijn.
import re,os,shutil,sys,json
N='/home/claude/ollie-ad-assets/video/namaak';SG=N+'/landen/SG';T=SG+'/tools'
W=open(SG+'/SG_4_im-fine/src/ad.html').read()
def cut(a,b,s=W):i=s.index(a);return s[i:s.index(b,i)]
CSS=cut('.wk{position','</style>');SLOT=cut('<div class="sc" id="sI"','<div class="sc" id="sE">');JS=cut('/* WhatsApp-scherm (SG) */','function place(im');SCB='const SCB=[177,166,153,138,122,105,88,72,56,43,31,22,16,14,16,22,31,43,57,72,89,105,122,138,153,166,177,185,189,15,28,53,84,118,149,174,187,188,173,147,115,81,50,27,15,18,36,63,96,129,159,181,190,184,165,136,103,70,41,21,14,23,44,74,107,140,168,186,187,179,156,125,92,59,33,17,15,29,54,85,119,150,175,186,188,172,146,114,80,49,26,15];'  # gele scanlijn, gemeten op Brandons SG 1, 2, 3, 7 en 8 (overal gelijk)
FIT='''function fit(){document.querySelectorAll('#rp .yc').forEach(e=>{const c=e.previousElementSibling;e.style.left=(c.offsetLeft+c.offsetWidth+9)+'px'});for(const i of['co','nw']){const c=$(i);if(c&&c.firstElementChild){const h=c.firstElementChild;c.style.width=(h.offsetLeft*2+h.offsetWidth)+'px'}}W1=$('h1')?$('h1').offsetWidth+9:0;W2=$('h2')?$('h2').offsetWidth+9:0}let W1=0,W2=0;
'''
arr=lambda L:json.dumps(L,ensure_ascii=False)
H=lambda a,b=None:f'<span id="h1">{a}</span>'+(f'<br><span id="h2">{b}</span>' if b else '')
F=[313,341,345,349,353,357,361,365,368,372,376,380,384,388,392,396,400]
def build(src,dst,photo,hook,label,chat,hi,small,col,st,rep,wa=None):
    d=f'{SG}/{dst}';shutil.rmtree(d+'/src',ignore_errors=True);os.makedirs(d+'/out',exist_ok=True);shutil.copytree(f'{N}/{src}/src',d+'/src')
    for f in os.listdir(d+'/src'):
        if f.endswith('.jpg'):os.remove(f'{d}/src/{f}')
    for a,b in photo.items():shutil.copy(a,f'{d}/src/{b}')
    s=open(d+'/src/ad.html').read()
    def R(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(dst,a,s.count(a));s=s.replace(a,b)
    def X(p,new,fl=0):
        nonlocal s
        s,k=re.subn(p,lambda m:new,s,flags=fl);assert k==1,(dst,p,k)
    X(r'(?<=id="hook">).*?(?=</div>)',hook,re.S)
    if hook.count('<br>')==4:R('right:0;top:99.8px;text-align:center','right:0;top:73.3px;text-align:center')
    X(r'(?<=class="lb">).*?(?=</div>)',label)
    X(r'(?m)^const L=.*$','const L='+arr(chat)+';');X(r'(?m)^const HI=.*$','const HI='+arr(hi)+';')
    X(r'<small>\w+</small>',f'<small>{small}</small>');X(r'(?<=font-weight:700;color:)#\w{6}(?=\}\n\.m\.r)',col)
    assert len(st)==17;X(r'(?m)^const ST=.*$','const ST='+arr([[f,t+'…'] for f,t in zip(F,st)])+';')
    R('const o=PER-6+(f<=340?(f-313)*4:27*4-32+(f-340)*17)','const o=PER-6+(f<=340?(f-313)*3.61:106+(f-341)*16.58)')
    R('const sy=kf(f,SC)-216;','const sy=SCB[cl(f,312,403)-312]-.5;');R('function ld(f)',SCB+'\nfunction ld(f)');R('Math.abs(sy-c)<h/2+7','Math.abs(sy-c)<h/2+11.5')
    R("$('rp').innerHTML=PG[k][1];CUR=k}","$('rp').innerHTML=PG[k][1];CUR=k;fit()}");R('let CUR=-1;',FIT+'let CUR=-1;')
    s=re.sub(r"(\$\('y1'\)\.style\.width=)[\d.]+\*",r'\1W1*',s);s=re.sub(r"(\$\('y2'\)\.style\.width=)[\d.]+\*",r'\1W2*',s)
    # maten van Brandons SG-versie (kop, uploadvak, bestandslabel, eindscherm)
    R('font-weight:700;font-size:19.3px;letter-spacing:-.55px',f'font-weight:700;font-size:{20.7 if "_3_" in dst else 19.85}px;letter-spacing:-.55px')
    R('transparent 0,#000 12%,#000 86%,transparent 100%','transparent 0,#000 17%,#000 92%,transparent 100%')
    R('font-size:19.6px;font-weight:700;letter-spacing:-.45px','font-size:22.4px;font-weight:700;letter-spacing:-.5px')
    X(r'(?<=#file \.lb\{)position:absolute;left:79px;top:80px;','position:absolute;left:28px;top:92px;transform-origin:0 50%;');R('transform:translateX(-50%) rotate(-3deg)','transform:rotate(-4deg)')
    R('left:0;right:0;top:204px;font-size:29.5px;line-height:38.5px','left:0;right:0;top:203px;font-size:33.1px;line-height:39.5px');R('top:299px;font-size:27.5px','top:298px;font-size:32.6px')
    s,k=re.subn(r"\$\('num'\)\.style\.fontSize=.*?;\$\('num'\)\.style\.top=.*?;",lambda m:"$('num').style.fontSize='57px';$('num').style.letterSpacing='-2.3px';$('num').style.top='38px';$('num').style.transform=`scale(${kf(f,[[243,1],[245,1.1],[249,1]])})`;",s);assert k==1,(dst,'num',k)
    R('width="${big?38:31}" height="${big?38:31}"','width="44" height="44"');R('vertical-align:${big?-5:-4}px','vertical-align:-6px')
    for r in rep:R(*r)
    if wa:
        R('</style>',CSS+'</style>');sl=SLOT;j=JS
        def S(a,b,n=1):
            nonlocal sl
            assert sl.count(a)==n,(a,sl.count(a));sl=sl.replace(a,b)
        S('Joanne &amp; Bryan: 187,412 Messages<br>And One Toxic Person',wa['title']);S('url(him.jpg)',f"url({wa['av']})");S('>Bryan 🐻<','>'+wa['name']+'<');S('I’m fine.<span',wa['msg']+'<span')
        def J(a,b):
            nonlocal j
            assert j.count(a)==1,(a,j.count(a));j=j.replace(a,b)
        i=j.index('const TY=');j=j[:i]+'const TY='+arr(wa['ty'])+j[j.index(';\n',i):]
        J('const PD={i:2,m:3,f:3,n:2,e:2};','const PD={};');J('const SENT=666','const SENT=683');J("f<kf0+(PD[k]||2)","f<kf0+3")
        J('(f>=683&&f<698)||(f>=714&&f<729)','(f>=700&&f<715)||(f>=731)');J('f>=662&&f<SENT','f>=678&&f<688')
        J('f<678?','f<698?');J('f>=678&&f<693','f>=698&&f<710');J("$('tk2').style.display=f>=693","$('tk2').style.display=f>=710")
        i=s.index('<div class="sc" id="sI">');s=s[:i]+sl+s[s.index('<div class="sc" id="sE">'):]
        i=s.index('/* iMessage-slot */');s=s[:i]+j+s[s.index('function place(im'):]
    open(d+'/src/ad.html','w').write(s)
ell=lambda cx,cy,rx,ry,r:f'<ellipse id="tc" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" stroke="#e2162f" stroke-width="4.200" fill="none" transform="rotate({r} {cx} {cy})"/>'
GR='background:#d5f8cb'
def typ(fr,txt,sug):return [[f,txt[:i+1],txt[i].lower() if txt[i].isalpha() or txt[i]==' ' else '',g] for i,(f,g) in enumerate(zip(fr,sug))]
def f12(dst):
 build('v31-hope-ur-good',dst,{N+'/landen/KR/KR_1_hope-ur-good/src/couple.jpg':'couple.jpg'},
 'Me trading my privacy,<br>my dignity, and 2 years of<br>pretending I’m over him<br>for a 6-page breakdown<br>of why it ended','WhatsApp Chat - Marcus 🚫.zip',
 [['M','saw this and thought of u'],['','we broke up marcus'],['M','haha true'],['','why did it end'],['M','i just need to work on myself'],['','ok'],['M','u deserve better'],['','than what'],['M','haha'],['','i’m fine btw'],['M','happy birthday 🎂'],['','my birthday was tuesday leh'],['M','haha sorry'],['','i’m over it']],
 ['saw this and thought of u','u deserve better','haha','happy birthday 🎂','haha sorry'],'Marcus','#7fd0ea',
 ['Catching up on 96,214 messages','Getting to know Marcus','Finding the day it ended','Rereading March','It wasn’t March','Checking November','It was November','Translating “haha”','Counting the “haha”s','Getting to know Cheryl','Looking for closure','Still looking for closure','Reading the 3 am drafts','Opening the birthday text','Counting who left who on read','Double-checking the receipts','Sorry, Cheryl'],
 [('Maya, you think it ended in March, in his<br>car. It ended in November, the night he<br>started answering your paragraphs with<br>“haha”. He just forgot to tell you.','Cheryl, you think it ended in March, at your<br>void deck. It ended in November, the night<br>he started answering your paragraphs with<br>“haha”. He just forgot to tell you.'),
 ('Words per text from Ryan','Words per text from Marcus'),('He did. By February you were having a<br>relationship with a man’s thumb.','He did. By February you were in a<br>relationship with a man’s thumb.'),
 ('Ryan, translated','Marcus, translated'),('you deserve better</div>','u deserve better</div>'),
 ('He has sent you “this made me think of<br>you” nine times since the breakup. He is<br>not working on himself, Maya.','He has sent you “saw this and thought of u”<br>nine times since the breakup. He is not<br>working on himself, Cheryl.'),
 ('Days you’ve been<br>over him: 0.',H('Days you’ve been','over him: 0.')),('You typed “I’m over it” 41 times. Then you<br>uploaded him to me at 1 AM to be sure.','You typed “i’m over it” 41 times. Then you<br>uploaded him to me at 1 am to be sure.')])
def f1():f12('SG_1_hope-ur-good')
def f2():f12('SG_2_over-him')
FR=[616,619,621,626]
def f3():
 a='u don’t need to talk, just reach home<br>tell me';u=['u','the','and']
 build('v30-toxic-man','SG_3_toxic-man',{T+'/otter.jpg':'couple.jpg',T+'/av_jolene.jpg':'her.jpg'},
 'Me exporting 187,412<br>private messages with<br>my girlfriend just to hear<br>an AI say I’m the toxic one.','WhatsApp Chat - Jolene ❤️.zip',
 [['J','you angry with me ah?'],['','no'],['J','sure?'],['','yes'],['J',a,2],['','look at this otter lol'],['J','an otter, darren.'],['J','hung soup on ur gate. it’s still hot'],['','k thx'],['J','good night ❤️'],['J','good night ❤️'],['J','you angry with me ah?']],
 ['sure?',a,'an otter, darren.','good night ❤️','you angry with me ah?'],'Jolene','#46d3a0',
 ['Catching up on 187,412 messages','Getting to know Jolene','Counting “you angry ah?”','Still counting','Getting to know Darren','Reading the 2 am paragraph','Reading Darren’s reply','That was the whole reply','Looking at the otter','Finding the soup','Counting the good nights','Counting Darren’s good nights','Finding the toxic one','Noticing who left Jolene on read','Double-checking','Triple-checking','Sorry, Darren'],
 [('“are you mad at me?”</div><div class="lab" style="left:24px;top:137px">Times Emma asked','“you angry<br>with me ah?”</div><div class="lab" style="left:24px;top:170px">Times Jolene asked'),
 ('left:22px;top:152px;font-size:66px','left:22px;top:185px;font-size:66px'),('left:24px;top:228px;height:18px','left:24px;top:260px;height:18px'),('left:24px;top:262px">Times you','left:24px;top:295px">Times you'),('left:22px;top:277px','left:22px;top:310px'),('left:24px;top:352px;width:5px','left:24px;top:385px;width:5px'),
 ('<div class="p" style="top:398px">She asked at the dentist, Jake. She asked<br>','<div class="p" style="top:430px">She asked at the dentist, Darren. She asked<br>'),
 ('You stopped<br>saying goodnight.<br>She didn’t.','You stopped<br>saying good<br>night. She didn’t.'),('>goodnight ❤️<','>good night ❤️<',3),
 ('words at 2 AM.','words at 2 am.'),('about sunday and you sent me a raccoon. i love<br>the raccoon. but i wanted to talk about sunday,<br>and i don’t need you to fix it, i just need to know<br>you’re in this with me…','about sunday and you sent me an otter. i love the<br>otter. but i wanted to talk about sunday, and i<br>don’t need you to fix it, i just need to know you’re<br>in this with me…'),
 ('You, 11:40 AM','You, 11:40 am'),('background:#1f8bf3;font-size:24.500px;line-height:54px;padding:0 17px;letter-spacing:-.3px;color:#fff',GR+';font-size:24.500px;line-height:54px;padding:0 17px;letter-spacing:-.3px;color:#1f2a22'),
 ('You sent the raccoon<br>to four other people.','You sent the otter to<br>four other people.'),('It’s you, Jake.',H('It’s you, Darren.')),(TC30,ell(171,98,46,62,4))],
 dict(title='Darren &amp; Jolene: 187,412 Messages<br>And One Toxic Person',av='her.jpg',name='Jolene ❤️',msg='You were right',
 ty=typ(FR+[632,636,639,643,646,651,655,658,661,665],'You were right',[['“Y”','You','your'],['“Yo”','You','your'],['“You”','You','your'],u,['“w”','were','we'],['“we”','were','went'],['“wer”','were',''],['“were”','were',''],u,['“r”','right','really'],['“ri”','right',''],['“rig”','right',''],['“righ”','right',''],['“right”','right','']])))
TC30='<ellipse id="tc" cx="123" cy="103" rx="55" ry="70" stroke="#e2162f" stroke-width="4.200" fill="none" transform="rotate(6 123 103)"/>'
TC28='<ellipse id="tc" cx="58" cy="61" rx="38" ry="52" stroke="#e2162f" stroke-width="4.200" fill="none" transform="rotate(10 58 61)"/>'
def f78(n):
 m=n==7;me,he=('','N') if m else ('J','');c=lambda t:[me,t];h=lambda t:[he,t];u=['u','the','and']   # c = Jeremy, h = Nicole
 build('v29-fights-man' if m else 'v28-fights-woman','SG_7_fights-man' if m else 'SG_8_fights-woman',{T+'/kip.jpg':'couple.jpg',T+('/av_nicole.jpg' if m else '/av_jeremy.jpg'):'her.jpg' if m else 'him.jpg'},
 f'Me trading my privacy,<br>my dignity, and my {"girl" if m else "boy"}friend’s<br>trust for a 6-page breakdown<br>of our relationship',f'WhatsApp Chat - {"Nicole" if m else "Jeremy"} ❤️.zip',
 [h('you said 5 minutes'),c('it’s been 4'),h('i can FEEL it’s been 5'),c('ok'),h('k.'),c('is that a full stop'),h('you know what it is'),c('i did the dishes'),h('you washed ONE plate'),c('thinking about u in that dress 🔥'),h('…'),c('did u defrost the chicken')],
 ['it’s been 4','k.','you know what it is','thinking about u in that dress 🔥','did u defrost the chicken'],'Nicole' if m else 'Jeremy','#ee6fae' if m else '#6ea4ee',
 ['Catching up on 118,340 messages','Getting to know Nicole','Getting to know Jeremy','Opening case 1 of 1,581','Case 2, the dishes','Case 3, also the dishes','Interviewing the sink','Reading the sexting','Why is there a chicken?','Reading about the chicken','Looking for a winner','Nobody won','Calling the first witness','Reviewing “k”','Reviewing “k.”','Reaching a verdict','All rise'],
 [('⚖️ Eli vs. Sloane','⚖️ Jeremy vs. Nicole'),('about a fork ran for nine days and ended in<br>a tie.','about the aircon ran for nine days and<br>ended in a tie.'),('Sloane, on Sloane','Nicole, on Nicole'),('Filed 3 AM','Filed 3 am'),
 ('Eli, Saturday 11:02 PM','Jeremy, Saturday 11:02 pm'),('>Sloane</div>','>Nicole</div>'),('stayed in the closet. There were no<br>survivors.','stayed in the wardrobe. There were no<br>survivors.'),
 ('Nobody else would<br>take either of you.',H('Nobody else would','take either of you.')),(TC28,ell(73,152,62,98,4))]
 +([('background:#1f8bf3;font-size:18.500px;line-height:38px;padding:0 12px;color:#fff',GR+';font-size:18.500px;line-height:38px;padding:0 12px;color:#1f2a22',2)] if m else [('background:#1f8bf3;font-size:30.500px;line-height:36px;padding:12px 19px;letter-spacing:-.5px;color:#fff',GR+';font-size:30.500px;line-height:36px;padding:12px 19px;letter-spacing:-.5px;color:#1f2a22')]),
 dict(title='Jeremy &amp; Nicole: The Most Heavily<br>Litigated Relationship In Recorded…',av='her.jpg' if m else 'him.jpg',name='Nicole ❤️' if m else 'Jeremy ❤️',msg='Don\'t be angry',
 ty=typ([616,619,621,626,631,635,639,643,646,650,655,658,661,665],"Don't be angry",[['“D”',"Don't",'do'],['“Do”',"Don't",'done'],['“Don”',"Don't",'done'],["“Don'”","Don't",''],["“Don't”","Don't",''],u,['“b”','be','because'],['“be”','be','because'],u,['“a”','angry','and'],['“an”','angry','and'],['“ang”','angry',''],['“angr”','angry',''],['“angry”','angry','']])))
def f7():f78(7)
def f8():f78(8)
for f in(f3,f1,f2,f7,f8):
    if len(sys.argv)<2 or f.__name__[1] in sys.argv[1:]:f();print(f.__name__,'ok')

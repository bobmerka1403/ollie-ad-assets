# Maakt NL 4, 1 en 8 (26-12-2026). Gebruikt build() en de goedgekeurde teksten uit bouw_html.py; dat script blijft ongewijzigd.
import re,sys,json,shutil,os,cv2
want=sys.argv[1:];sys.argv=['x','geen'];sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bouw_html as B
N,NL,arr,H,ell=B.N,B.NL,B.arr,B.H,B.ell
SCAN=[177,166,153,138,122,105,88,72,56,43,31,22,16,14,16,22,31,43,57,72,89,105,122,138,153,166,177,185,189,15,28,53,84,118,149,174,187,188,173,147,115,81,50,27,15,18,36,63,96,129,159,181,190,184,165,136,103,70,41,21,14,23,44,74,107,140,168,186,187,179,156,125,92,59,33,17,15,29,54,85,119,150,175,186,188,172,146,114,80,49,26,15]
def sub(s,p,new,fl=0):
    s,k=re.subn(p,lambda m:new,s,flags=fl);assert k==1,(p,k);return s
def lader(s,kleur='#6ea4ee'):   # lader op Brandons maat: gele lijn, scrolltempo en naamkleur
    s=sub(s,r'(?m)^ const sy=.*?;',' const sy=SCN[cl(f,312,403)-312]-.5;');s=sub(s,r'function ld\(f\)\{','const SCN='+json.dumps(SCAN)+';\nfunction ld(f){')
    s=sub(s,r'(?<=const o=PER-6\+)\(f<=340\?.*?\)(?=;\$\()','(f<=340?(f-313)*3.63:106.5+(f-341)*16.58)')
    s=sub(s,r'(?<=Math\.abs\(sy-c\)<h/2\+)[\d.]+','11.5');return sub(s,r'(?<=font-weight:700;color:)#\w{6}(?=\}\n\.m\.r)',kleur)
def banden(s,yB=244,hB=151):
    s=sub(s,r'(?<=id="sA"><div class="band" style=")[^"]*','top:218px;height:203px');return sub(s,r'(?<=id="sB"><div class="band" style=")[^"]*',f'top:{yB}px;height:{hB}px')
# ---------- 4
FO=N+'/landen/BR/BR_4_im-fine/src/couple.jpg'
def f4():
 a='als je het niet weet ga ik het niet zeggen'
 def fn(s):
  s=lader(banden(s));m='er is niks.';fr=[616,619,621,625,628,632,636,639,643,646,650]
  sg=[['“e”','er','en'],['“er”','er',''],['is','zijn','was'],['“i”','is','ik'],['“is”','is',''],['niks','een','iets'],['“n”','niks','niet'],['“ni”','niks','niet'],['“nik”','niks',''],['“niks”','niks',''],['“niks.”','niks','']]
  s=sub(s,r'(?m)^const TY=.*$','const TY='+arr([[f,m[:i+1],m[i] if m[i]!='.' else '',g] for i,(f,g) in enumerate(zip(fr,sg))])+';')
  s=sub(s,r'(?m)^const PD=.*$','const PD={e:3,r:2,i:3,s:3,n:3,k:3};');s=sub(s,r'const SENT=\d+','const SENT=666')
  for x,y,n in[("['Io','Non','Ciao']","['Ik','Hoi','Ja']",2),('f>=702&&f<717','(f>=683&&f<698)||f>=715&&f<730',1),('f>=681&&f<SENT','f>=661&&f<SENT',1),("$('tk0').style.display=f<690","$('tk0').style.display=f<679",1),('f>=690&&f<712','f>=679&&f<693',1),("$('tk2').style.display=f>=712","$('tk2').style.display=f>=693",1)]:
   assert s.count(x)==n,(x,s.count(x));s=s.replace(x,y)
  assert s.count(g)==3;s=s.replace(g,g.replace('>4<','>1<'))
  return B.tc(ell(83,126,42,56,4))(s)
 g='font-weight:900;color:#e2162f;transform-origin:50% 50%">4</div>'
 B.build('IT_4_im-fine','NL_4_im-fine',{FO:'couple.jpg'},
 [['E','is er iets?'],['','er is niks'],['E','oke top!'],['','oke top???'],['E','mag ik vrijdag met de jongens weg'],['','moet je zelf weten'],['E','thanks schat!!'],['','wow'],['E','wat heb ik gedaan'],['',a],['E','sorry 😔'],['','wie is sarah'],['E','m’n zus']],
 ['er is niks','oke top???','moet je zelf weten','wow',a,'wie is sarah'],'Bas',
 ['187.412 berichten lezen','Bas leren kennen','“er is niks” ontcijferen','Er was wel iets','“moet je zelf weten” ontcijferen','Niet doen, Bas','De geheime toetsen nakijken','Sarah zoeken','Het is z’n zus','Lisa leren kennen','Elke sorry van Bas lezen','Alle 91','Zoeken wat hij gedaan heeft','Hij heeft niks gedaan','Zoeken wie er toxic is','Nog een keer checken','Sorry, Lisa'],
 'WhatsApp-chat met Bas 🐻.txt','Ik die 187.412 privéberichten<br>met m’n vriend exporteer om<br>van een AI te horen dat ik<br>degene ben die toxic is',
 [('“non ho niente”</div>','“er is niks”</div>'),('Volte che l’hai scritto','Zo vaak zei je het'),('Volte che era vero','Zo vaak was er echt niks'),
 ('Una delle due eri sotto anestesia, Marti. La<br>conto lo stesso perché sembravi felice.','Eén van die twee keer lag je onder narcose,<br>Lisa. Ik tel hem mee, want je leek blij.'),
 ('Gli esami che Lollo<br>non sapeva di dare','Toetsen waar Bas<br>niks van wist'),('“fai come vuoi”</div>','“moet je zelf weten”</div>'),('“non ho fame”','“ik heb geen honger”'),('“niente regali”','“dit jaar geen cadeaus”'),
 ('Non ti ha fatto il regalo. Glielo avevi detto<br>tu, per iscritto, con lo smile. Quello smile lo<br>sta pagando da dicembre.','Je kreeg geen cadeau. Dat wilde je ook niet,<br>had je zelf geappt, met een smiley. Voor die<br>smiley boet hij al sinds december.'),
 ('Le ultime<br>scuse di Lollo','De laatste<br>sorry van Bas'),('scusa per quello<br>che ho fatto<br>nel tuo sogno','sorry voor<br>wat ik deed<br>in je droom'),('font-size:33.5px;line-height:41px','font-size:34px;line-height:41px'),
 ('left:8px;top:3px;font-size:41px','left:8px;top:4px;font-size:36px'),('2 giorni di muso.','Je was 2 dagen boos.'),
 ('Ti ha chiesto cos’aveva fatto e tu: “lo sai<br>benissimo”. Non lo sapeva. Era un sogno, e<br>ti ha portato i fiori lo stesso.','Hij vroeg wat hij had gedaan. Jij zei: “dat<br>weet je zelf wel”. Hij wist het niet. Het was<br>een droom, en hij kwam toch met bloemen.'),
 ('font-size:45px;line-height:42px;-webkit-text-stroke:1px #1d1a17">Sei tu, Marti.','font-size:35px;line-height:40px;-webkit-text-stroke:.9px #1d1a17">'+H('Het ligt aan jou, Lisa.')),
 ('Ho letto tutto come fossi il tuo avvocato.<br>Vorrei passare dall’altra parte.','Ik las alles als jouw advocaat. Ik wil graag<br>overstappen naar de tegenpartij.'),
 ('Martina e Lollo: 187.412 messaggi e<br>una persona tossica','Lisa &amp; Bas: 187.412 berichten<br>en één toxic persoon'),('Il report di Ollie','Ollies rapport'),('>non ho niente.<span','>er is niks.<span'),('>Lollo 🐻<','>Bas 🐻<'),('>spazio<','>spatie<'),('>invio<','>return<')],fn)
 i=cv2.imread(FO);h,w=i.shape[:2];s=w/640;cx,cy,r=[int(v*s) for v in(383,118,92)]
 cv2.imwrite(f'{NL}/NL_4_im-fine/src/him.jpg',cv2.resize(i[max(cy-r,0):cy+r,cx-r:cx+r],(240,240),interpolation=cv2.INTER_AREA),[1,93])
# ---------- 1 : zelfde video als nr 2, andere officier
def f1():
 d=NL+'/NL_1_hope-ur-good/src';shutil.rmtree(d,ignore_errors=True);shutil.copytree(NL+'/NL_2_over-him/src',d)
 s=banden(open(d+'/ad.html').read());open(d+'/ad.html','w').write(s)
# ---------- 8 : rapport van nr 7, gespiegeld
def f8():
 keep=B.build;box=[]
 B.build=lambda *a:box.append(a)
 try:B.f7()
 finally:B.build=keep
 _,_,_,chat,hi,_,st,_,_,rep,_=box[0]
 chat=[['' if n else 'B',t] for n,t in chat]
 def r8(a,b):
  if 'transform-origin:100% 50%">' in a:return a.replace('100% 50%','0 50%'),b.replace('100% 50%','0 50%')
  if a.startswith("name:'Camilla"):return "name:'Tommi ❤️'","name:'Max ❤️'"
  return a,b
 V=N+'/v28-fights-woman/src/'
 def fn(s):
  s=lader(banden(s));m='niet boos worden';fr=[616,619,621,626,631,636,639,643,646,650,655,658,661,665,669,672]
  s=sub(s,r'(?m)^ ty:\[\[.*$',' ty:'+arr([[f,m[:i+1],m[i],f+3] for i,f in enumerate(fr)])+',')
  sg={'':['Ik','Hoi','Ja'],'n':['“n”','niet','nee'],'ni':['“ni”','niet','niks'],'nie':['“nie”','niet','niets'],'niet':['“niet”','niet',''],'niet ':['boos','zo','meer'],'niet b':['“b”','boos','ben'],'niet bo':['“bo”','boos','boven'],'niet boo':['“boo”','boos',''],'niet boos':['“boos”','boos',''],'niet boos ':['worden','op','zijn'],
   'niet boos w':['“w”','worden','word'],'niet boos wo':['“wo”','worden','word'],'niet boos wor':['“wor”','worden','word'],'niet boos word':['“word”','worden','wordt'],'niet boos worde':['“worde”','worden',''],'niet boos worden':['“worden”','worden','']}
  s=sub(s,r'(?ms)^ sg:\{.*?\]\},\n',' sg:'+json.dumps(sg,ensure_ascii=False)+',\n')
  s=sub(s,r"\$\('wav'\)\.style\.backgroundSize=.*?;\$\('wav'\)\.style\.backgroundPosition=WA\.av\.pos;","$('wav').style.background='url(him.jpg) center/cover';")
  s=sub(s,r'press:\d+, sent:\d+','press:684, sent:689');s=sub(s,r'tick1:\d+, tick2:\d+','tick1:704, tick2:716');s=sub(s,r'curoff:\[\d+,\d+\]','curoff:[706,721]')
  s=sub(s,r'(?<=text-align:center;font-size:)19\.6px(?=;font-weight:700;letter-spacing:-\.45px)','22.8px')
  s=sub(s,r"\$\('num'\)\.style\.fontSize=.*?;\$\('num'\)\.style\.top=.*?;","$('num').style.fontSize='57px';$('num').style.letterSpacing='-2.3px';$('num').style.top='38px';$('num').style.transform=`scale(${kf(f,[[243,1],[245,1.1],[249,1]])})`;")
  s=sub(s,r'width="\$\{big\?38:31\}" height="\$\{big\?38:31\}"','width="44" height="44"');s=sub(s,r'vertical-align:\$\{big\?-5:-4\}px','vertical-align:-6px')
  s=re.sub(r'scroll:\[\[.*?\]\],',lambda m:re.sub(r'\[(\d{3}),',lambda k:f'[{int(k[1])-3},',m[0]),s,count=1)
  return B.tc(ell(58,61,38,52,10))(s)
 B.build('IT_8_fights-woman','NL_8_fights-woman',{V+'couple.jpg':'couple.jpg',V+'him.jpg':'him.jpg'},chat,hi,'Max',st,'WhatsApp-chat met Max.txt','Ik die m’n privacy,<br>m’n waardigheid en het vertrouwen<br>van m’n vriend inlever voor<br>6 pagina’s over onze relatie',[r8(*r) for r in rep],fn)
for f in(f4,f1,f8):
    if not want or f.__name__[1] in want:f();print(f.__name__,'ok')

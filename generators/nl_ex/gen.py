# Nederlandse EX-statics (NL 05-12 EX statics). Vertaling van UK 04-12 EX statics (12).
import json,html,re
E=html.escape
O='/home/claude/nl_ex/out/'
D='NL_2026-12-05'
J={}
# 1 compare
c=open('/home/claude/ollie-ad-assets/generators/top10/out/c8.html').read()
head=c.split('<div class="hd">')[0]
J['EX_compare_ex']=head+'''<div class="hd">Hij zei “het is gewoon doodgebloed”. Drie jaar chat zegt iets anders.</div>
<div class="cols"><div class="col l"><div class="ct">WAT HIJ ZEI</div>
<div class="q">“het is gewoon doodgebloed”</div><div class="q">“er is niks gebeurd”</div><div class="q">“ik heb gewoon ruimte nodig”</div><div class="q">“het ligt niet aan jou”</div></div>
<div class="col r"><div class="ct">WAT DE CHAT ZEGT</div>
<div class="s"><b>9×</b><span>hij vroeg “is alles oké tussen ons?”. jij zei elke keer “ja hoezo”</span></div>
<div class="s"><b>10 van 10</b><span>zijn liefste berichten kwamen binnen een dag nadat jij ergens mee zat</span></div>
<div class="s"><b>19</b><span>berichten die hij verwijderde in jullie laatste maand. allemaal na middernacht</span></div>
<div class="s"><b>70%</b><span>wie het probleem is volgens de chat: jij</span></div></div></div>
<div class="ft"><div class="wm"><i></i><span>What <b>Ollie</b> Thinks</span></div><span>Gratis preview · ⭐ 4,7 sterren</span></div>'''
# 2 warning + 9 apology
src=open('/home/claude/batch1109/v2/gen.py').read().split('V = {}')[0]
n2={}; exec(src.replace("OUT = '/home/claude/batch1109/v2'","OUT = '/tmp/_unused'"),n2)
J['EX_warning']=n2['warning']("WAARSCHUWING","Bijwerkingen als je Ollie de chat met je ex laat lezen:",
 ["Het patroon zien dat je steeds miste","Niet meer teruglezen om 3 uur ’s nachts","Erachter komen dat het niet uit het niets kwam","De chat echt dichtdoen","Weer een nacht doorslapen"],"Ollie leest elk bericht. Aan “het is ingewikkeld” doet hij niet.",1350).replace('.t{font-size:110px','.t{font-size:74px')
J['EX_apology']=n2['apology']("We zijn je ex een officieel excuus verschuldigd",
 ["Ollie heeft de hele chat gelezen.","Elke “hoop dat het goed met je gaat”. Elke “ben je wakker?” om 2 uur ’s nachts. Elke “ik ben veranderd”.",
  "Klanten vertellen ons achteraf steeds hetzelfde: ze zijn eindelijk gestopt met wachten op een antwoord dat nooit kwam.",
  "We gaan hem niet aardiger maken."],
 "Om het goed te maken: de preview is gratis. Je betaalt alleen als je het volledige rapport wilt.","Sorry (not sorry),",1350)
# 3+4 reddit
s=open('/home/claude/pools1124/I/genI.py').read()
ns={}; exec(s.split('\nV = [')[0]+'\n'+'def page'+s.split('\ndef page')[1].split('\njobs = []')[0], ns)
ns['END']="Ik wist niet dat dit allemaal in onze chat stond. De preview is gratis, kijk er alsjeblieft naar als je echt de waarheid wilt weten."
ns['NOTE']="Gedramatiseerd voorbeeld. Jouw rapport is gebaseerd op je eigen chat."
h=ns['page']("Wow. Ik heb mijn chat met mijn ex geüpload op een website die whatolliethinks.com heet en snapte eindelijk waarom ik hem niet kon loslaten. 14 maanden samen en dit heb ik nooit gezien.",
 ["Wie was er verliefder: ik 78%, hij 41%. Ik dacht altijd dat ik degene was die er minder om gaf. De chat zegt het tegenovergestelde.",
  "De rol die ik dacht te spelen: de rustige. De rol die ik echt speelde: degene die achter hem aan liep.",
  "Red flag: ik zei sorry voor dingen die niet aan mij lagen (ik 41 keer, hij 3). Green flag: ik kwam altijd terug om het goed te maken.",
  "De hints die ik miste: hij gaf er 9 voor het einde, ik zag er 2. Verwijderde berichten in onze laatste maand: hij 19, ik 2. Die van hem allemaal na middernacht.",
  "Het liet ook zien waar ik me echt aan vasthield: de versie van hem uit de eerste 6 weken."])
J['EX_reddit_14maanden']=h.replace('gap:28px;font-size:33px','gap:22px;font-size:31px').replace('font-size:46px','font-size:44px')
h=ns['page']("Na 2 jaar maakte mijn vriend het uit, totaal uit het niets. Ik heb onze hele chat geüpload op een website die whatolliethinks.com heet om te zien wat er misging. Het kwam niet uit het niets.",
 ["Wat hij me probeerde te vertellen: hij begon 6 keer over samenwonen. Ik maakte er elke keer een grapje van. Na de 6e keer is hij er nooit meer over begonnen.",
  "De zin die hij gebruikte toen hij het vragen had opgegeven: “laat maar, maakt niet uit”. 3 keer in ons eerste jaar. 41 keer in onze laatste 4 maanden.",
  "Hij zei 212 keer “wij” in ons eerste jaar. In onze laatste 3 maanden: 9.",
  "Ollies belangrijkste bevinding: hij dacht dat ik hem niet meer nodig had. Ik dacht dat het hem niks meer kon schelen. We wachtten allebei tot de ander het zou zeggen.",
  "Ben jij het probleem? Ollies eerlijke antwoord: 70% ik."])
J['EX_reddit_uithetniets']=h.replace('font-size:46px','font-size:44px').replace('gap:28px;font-size:33px','gap:22px;font-size:31px').replace('margin-top:26px','margin-top:22px')
# 5-7 chats
w={}; exec(open('/home/claude/de_mix/gen.py').read().split("\nADS = {")[0],w)
cap='ik gaf mijn ex 2 jaar lang de schuld. toen zette ik onze chat in een ai 💀'
CH={
 'EX_chat_afstandelijk':('Tim','T','een ai heeft elk bericht gelezen dat we ooit stuurden','Wie was er afstandelijk','Hij vroeg in jullie laatste 2 maanden 58 keer hoe je dag was. Jij vroeg het hem 4 keer. Je zei 62 keer “druk”.','Hij was niet afstandelijk. Jij wel.','wees eerlijk. was ik dat?','eerlijk... ja. ik voelde het al maanden','23:39'),
 'EX_chat_sorry':('Sem','S','oké een ai heeft net onze hele chat gelezen','Wie zei sorry','Hij zei 38 keer sorry. Jij 6 keer. Bij 5 van die 6 kwam er een “maar” achteraan.','Hij bood zijn excuses aan. Jij onderhandelde.','deed ik dat echt?','beetje wel. elke keer. dus ben ik gestopt met ertegenin gaan','00:17'),
 'EX_chat_laatstemaand':('Jesse','J','blokkeer me niet. ik heb onze chat in een ai gezet','De laatste maand','In jullie laatste maand vroeg hij 9 keer of jullie konden afspreken. Jij zei twee keer ja.','Hij deed nog zijn best. Jij was al weg.','voelde het zo?','ja. ik wist alleen niet hoe ik het moest zeggen','01:06'),
}
for k,(name,ini,op,hd,body,hl,q,a,t) in CH.items():
    J[k]=w['wa'](name,ini,[('me',op,t),('card',hd,body,hl),('me',q,t),('them',a,t)],caption=cap).replace('<div>Nachricht</div>','<div>Bericht</div>')
# 8 card
g={}; exec(open('/home/claude/imsg_mix/gen.py').read().split("\nADS = {")[0],g)
J['EX_card_nietjou']=g['card']('hij zei "het ligt niet aan jou, het ligt aan mij" dus gaf ik een ai al onze berichten van 3 jaar voor een second opinion.','de ai zei: hij heeft gelijk.')
# 10+11 notes
n=open('/home/claude/notes2/gen.py').read()
CSS=re.search(r'CSS = """(.*?)"""',n,re.S).group(1)
def notes(date,title,items,end):
    li=''.join(f'<li>{E(i)}</li>' for i in items)
    return f'<!doctype html><html style="--k:1;--p:1"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="d">{E(date)}</div><h1>{E(title)}</h1><ul>{li}</ul><div class="end" id="end">{E(end)}<span class="cur"></span></div></body></html>'
J['EX_notes_wezienwel']=notes('23 november 2026 om 01:58','dingen die ik ontdekte toen ik een ai 3 jaar chat met mijn ex liet lezen',
 ['hij zei 47 keer "ik hou van je". hij zei 68 keer "we zien wel"','de eerste "ik hou van je" kwam van hem. de laatste van mij','ik zei 41 keer "geeft niet". het gaf wel','de ai vond de week waarin het echt voorbij was. dat was 4 maanden voor hij het zei','de zin die ik steeds teruglees: "je was niet te veel. je was de enige die het probeerde"'],
 'ik heb hem de cijfers gestuurd. hij is al een tijdje aan het typen')
J['EX_notes_probleem']=notes('27 november 2026 om 00:19','dingen die ik ontdekte toen ik een ai de chat met mijn ex liet lezen om te bewijzen dat hij het probleem was',
 ['hij vroeg 58 keer hoe mijn dag was. ik 4 keer','hij zei 14 keer "ik mis je". ik twee keer. ik zei 84 keer "druk"','de ai noemde zijn reactietijd "een golden retriever bij de deur met een tennisbal"','wie is het probleem: 80% ik, 20% hij. zijn 20% was omdat hij te veel geduld had','de laatste zin van het rapport: "stuur hem nu een echt excuus. zonder emoji\'s"'],
 'heb ik gedaan. hij reageerde binnen 4 minuten')
# 12 negative
t=open('/home/claude/top10/out/c6.html').read()
rep=[('⚠ READ THIS FIRST','⚠ LEES DIT EERST'),('Do <s>NOT</s> upload your chat with your ex','Upload je chat met je ex <s>NIET</s>'),('if you:','als je:'),
 ('still want to believe it was 100% his fault','nog wilt geloven dat het 100% zijn schuld was'),("aren't ready to see who said sorry first, and how often",'er niet klaar voor bent om te zien wie als eerste sorry zei, en hoe vaak'),
 ("don't want to know the week it really ended",'niet wilt weten in welke week het echt voorbij was'),('would rather keep guessing','liever blijft gissen'),
 ('Everyone else: Ollie reads all of it. The preview is free.','Alle anderen: Ollie leest alles. De preview is gratis.')]
for a,b in rep:
    assert a in t,a
    t=t.replace(a,b)
J['EX_negative']=t
jobs=[]
for k,hh in J.items():
    f=f'{O}{k}_{D}'
    open(f+'.html','w').write(hh); jobs.append(dict(html=f+'.html',png=f+'.png',w=1080,h=1350))
json.dump(jobs,open('jobs.json','w'))
print(len(jobs))

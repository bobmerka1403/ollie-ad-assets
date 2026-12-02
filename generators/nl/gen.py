import html,re
E_=html.escape
# 1 sweetest (WhatsApp)
src=open('/home/claude/de_mix/gen.py').read().split("\nADS = {")[0]
w={}; exec(src,w)
cap='we hebben het 30 keer gedaan maar we zijn nog steeds "maar een situationship" 💀'
t='23:41'
h=w['wa']('Daan','D',[('me','oké ik heb onze hele chat in een ai gezet',t),('card','Zijn liefste berichten','Zijn 10 liefste berichten kwamen allemaal binnen 24 uur nadat jij afstand nam.','Hij is niet liefdevol. Hij is bang om jou als optie kwijt te raken.'),('me','alle 10?? leg uit',t),('them','oké... ik lees het net terug. wist niet dat ik dat doe. sorry',t)],caption=cap).replace('<div>Nachricht</div>','<div>Bericht</div>')
open('NL_1_sweetest.html','w').write(h)
# 2 notes
n=open('/home/claude/notes2/gen.py').read()
CSS=re.search(r'CSS = """(.*?)"""',n,re.S).group(1)
date='22 november 2026 om 00:41'
title='dingen die ik ontdekte toen ik een ai 6 jaar chat met mijn beste vriend liet lezen'
items=['hij appt 7 van de 10 keer als eerste','hij heeft over elke jongen gehoord met wie ik datete. geen van hen heeft hem ooit ontmoet','hij noemt me "my person". 41 keer','toen ik iemand leerde kennen, appte hij ineens half zo veel','de ai vroeg me: "heeft niemand je dit ooit verteld?"']
end='niemand had me dat verteld. ik vertel het hem zaterdag'
li=''.join(f'<li>{E_(i)}</li>' for i in items)
open('NL_2_notes.html','w').write(f'<!doctype html><html style="--k:1;--p:1"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="d">{E_(date)}</div><h1>{E_(title)}</h1><ul>{li}</ul><div class="end" id="end">{E_(end)}<span class="cur"></span></div></body></html>')
# 3 compare: take rendered EN html and translate strings
c=open('/home/claude/top10/out/c8.html').read()
rep=[('He says “just friends”. Six years of chat disagree.','Hij zegt “gewoon vrienden”. Zes jaar chat zegt iets anders.'),('WHAT HE SAYS','WAT HIJ ZEGT'),('WHAT THE CHAT SAYS','WAT DE CHAT ZEGT'),("“we're just friends”",'“we zijn gewoon vrienden”'),('“i text everyone like this”','“zo app ik met iedereen”'),("“you're like a sister to me”",'“je bent als een zusje voor me”'),("“i'm happy for you two”",'“ik ben blij voor jullie”'),('his median reply time. for six years','zo snel reageert hij meestal. al zes jaar'),('he called you “my person”','noemde hij je “my person”'),('his messages dropped by half every time you dated someone','zijn berichten halveerden elke keer dat jij iemand datete'),('9 of 10','9 van 10'),('hints he dropped that you never noticed','hints van hem die jij nooit zag'),('Free preview · ⭐ 4.7 stars','Gratis preview · ⭐ 4,7 sterren')]
for a,b in rep:
    assert a in c or html.escape(a,quote=False) in c or a.replace("'","&#x27;") in c,(a)
    for v in (a,html.escape(a,quote=False),a.replace("'","&#x27;")): c=c.replace(v,b)
open('NL_3_compare.html','w').write(c)

import sys,re
p=sys.argv[1];s=open(p,encoding='utf8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:60]
    s=s.replace(a,b) if n==0 else s.replace(a,b,n)
R('<html>','<html lang="it">')
R('Me trading my privacy,<br>my dignity, and my situationship’s<br>trust for a translation of<br>8 months of mixed signals.','io che mi gioco la privacy,<br>la dignità e la fiducia della tipa<br>che frequento per farmi tradurre<br>8 mesi di segnali contrastanti')
R('Drop your conversation here','Molla qui la chat')
R('or click to upload','o clicca per sceglierla')
R('Strong signal','Segnale forte')
R('Continue →','Continua →')
R('Tess 🚩 chat.txt','Chat WhatsApp con Bea 🚩.txt')
R("'Uploading…':'Checking messages…'","'Invio in corso…':'Controllo dei messaggi…'")
R('Your report is ready','Il tuo report è pronto')
R('Read the report →','Leggi il report →')
R("toLocaleString('en-US')","toLocaleString('de-DE')")
R("""const L=[['T','my roommate’s gone all weekend 👀'],['','nice, more fridge space 😂'],['T','…yeah'],['T','i had a dream about you'],['','was i a dog again'],['T','no noah'],['T','it’s cold in here'],['','check the thermostat'],['T','you’d make a great boyfriend'],['','haha thanks, for who?'],['T','goodnight noah.']];""",
"""const L=[['T','la coinquilina è via tutto il weekend 👀'],['','grande, più spazio in frigo 😂'],['T','…già'],['T','stanotte ti ho sognato'],['','ero di nuovo un cane?'],['T','no nico'],['T','che freddo qui'],['','controlla il termosifone'],['T','saresti un fidanzato perfetto'],['','ahah grazie, per chi?'],['T','buonanotte nico.']];""")
R("""const HI=['i had a dream about you','you’d make a great boyfriend','goodnight noah.','my roommate’s gone all weekend 👀','it’s cold in here'];""","""const HI=['stanotte ti ho sognato','saresti un fidanzato perfetto','buonanotte nico.','la coinquilina è via tutto il weekend 👀','che freddo qui'];""")
R('<small>Tess</small>','<small>Bea</small>')
R("""const ST=[[313,'Catching up on 41,206 messages…'],[341,'Getting to know Tess…'],[345,'Flagging the 11 PM messages…'],[349,'Decoding the 👀…'],[353,'It means come over…'],[357,'Reading Noah’s reply…'],[361,'Fridge space?…'],[365,'Getting to know Noah…'],[368,'Oh no, Noah…'],[372,'Decoding “it’s cold in here”…'],[376,'He sent a thermostat…'],[380,'Counting the signals…'],[384,'Counting the ones he saw…'],[388,'Still zero…'],[392,'Checking if Noah is ok…'],[396,'Double-checking, it’s bad…'],[400,'Sorry, Noah…']];""",
"""const ST=[[313,'Leggo 41.206 messaggi…'],[341,'Imparo a conoscere Bea…'],[345,'Evidenzio i messaggi delle 23…'],[349,'Traduco 👀…'],[353,'Vuol dire “vieni qui”…'],[357,'Leggo la risposta di Nico…'],[361,'Spazio in frigo?…'],[365,'Imparo a conoscere Nico…'],[368,'Oddio, Nico…'],[372,'Traduco “che freddo qui”…'],[376,'Le ha detto del termosifone…'],[380,'Conto i segnali…'],[384,'Conto quelli che ha visto…'],[388,'Sempre zero…'],[392,'Controllo che Nico stia bene…'],[396,'Ricontrollo, è grave…'],[400,'Mi dispiace, Nico…']];""")
R('<em>Page ${n} of 6</em>','<em>Pagina ${n} di 6</em>')
# page 1
R('Tess, translated','Bea, tradotta');R('>11:48 PM<','>23:48<')
R('my roommate’s<br>gone all weekend 👀','la coinquilina è via<br>tutto il weekend 👀')
R('“Come over, Noah.”','“Vieni qui, Nico.”')
R('<div class="chip" style="top:321px">it’s cold in here</div><div class="yc y" style="left:150px;top:322px">“Hold me.”</div>','<div class="chip" style="top:321px">che freddo qui</div><div class="yc y" style="left:148px;top:322px">“Abbracciami.”</div>')
R('<div class="chip" style="top:360px">had a dream about u</div><div class="yc y" style="left:189px;top:361px">“Ask me.”</div>','<div class="chip" style="top:360px">ti ho sognato</div><div class="yc y" style="left:138px;top:361px">“Chiedimi.”</div>')
R('Noah, nobody has ever sent 👀 about a<br>floor plan. She was not telling you about<br>her roommate.','Nico, nessuno ha mai mandato 👀 per<br>parlare di metri quadri. Non ti stava<br>raccontando della coinquilina.')
# page 2
R('Your reply, Noah','La tua risposta, Nico')
R('height:120px;border-radius:15px;background:#2f8bf5;font-size:33px;line-height:45px;padding:14px 24px;letter-spacing:-.5px;color:#fff;','height:166px;border-radius:15px;background:#d9fdd3;font-size:33px;line-height:45px;padding:14px 24px;letter-spacing:-.5px;color:#111;')
R('nice, more<br>fridge space 😂','grande,<br>più spazio<br>in frigo 😂')
R('left:52px;top:281px;width:258px;height:56px;','left:108px;top:282px;width:204px;height:56px;')
R('SIGNAL MISSED','NON COLTO')
R('style="left:24px;top:362px">Tess is typing…','style="left:24px;top:407px">Bea sta scrivendo…')
R('style="left:24px;top:390px">Tess stopped typing.','style="left:24px;top:435px">Bea ha smesso di scrivere.')
R('<div class="p" style="top:430px">She typed for four minutes and sent “…<br>yeah”. I have read divorces with more hope<br>in them.','<div class="p" style="top:475px">Ha scritto per quattro minuti e ha mandato<br>“…già”. Ho letto divorzi con più speranza.')
# page 4
R('8 months of signals','8 mesi di segnali');R('>Tess sent<','>Bea ne ha mandati<');R('>You noticed<','>Tu ne hai visti<')
R('She said you would make a great boyfriend.<br>You asked “for who?”. I had to take a break<br>here.','Ti ha detto che saresti un fidanzato<br>perfetto. Hai chiesto “per chi?”. Qui ho<br>dovuto fare una pausa.')
# page 6
R('She’s not confusing.<br>You’re just slow.','Lei è stata chiara.<br>Sei tu che sei lento.')
R('She made this her wallpaper. You gave it a<br>thumbs up.','Lei l’ha messa come sfondo. Tu le hai<br>risposto con un 👍.')
R("$('y1').style.width=258*","$('y1').style.width=243*");R("$('y2').style.width=206*","$('y2').style.width=270*")
# end
R('Every chat<br>hides a story.','Ogni chat nasconde<br>una storia.');R('Investigate yours.','Indaga sulla tua.')
open(p,'w',encoding='utf8').write(s)

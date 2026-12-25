import sys
p=sys.argv[1];s=open(p,encoding='utf8').read()
def R(a,b):
    global s
    assert s.count(a)>=1,a[:60]
    s=s.replace(a,b,1)
R('<html>','<html lang="it">')
R('font-size:19.3px;letter-spacing:-.55px;line-height:26.3px','font-size:20.15px;letter-spacing:-.55px;line-height:26.3px')
R('Me trading my privacy,<br>my dignity, and my situationship’s<br>trust for a translation of<br>8 months of mixed signals.','io che mi gioco la privacy,<br>la dignità e la fiducia del tipo<br>che frequento per farmi tradurre<br>8 mesi di segnali contrastanti')
R('Drop your conversation here','Molla qui la chat')
R('or click to upload','o clicca per sceglierla')
R('Strong signal','Segnale forte')
R('Continue →','Continua →')
R('Luca 😑 chat.txt','Chat WhatsApp con Edo 😑.txt')
R("'Uploading…':'Checking messages…'","'Invio in corso…':'Controllo dei messaggi…'")
R('Your report is ready','Il tuo report è pronto')
R('Read the report →','Leggi il report →')
R("toLocaleString('en-US')","toLocaleString('de-DE')")
R("""const L=[['L','i miss you'],['','it’s 2:14 am luca'],['L','i know'],['','so are we doing lisbon?'],['L','we should totally do lisbon 😍'],['','when'],['L','soon!!'],['','i think i need some space'],['L','wait can i see you tonight'],['','ok'],['L','actually crazy week, next week?'],['','sure'],['L','you’re different you know'],['','different how'],['L','haha']];""",
"""const L=[['E','mi manchi'],['','sono le 2:14 edo'],['E','lo so'],['','quindi lisbona la facciamo?'],['E','sì dai andiamo a lisbona 😍'],['','quando'],['E','presto!!'],['','forse ho bisogno di un po’ di spazio'],['E','aspetta ti vedo stasera?'],['','ok'],['E','scusa, settimana incasinata, la<br>prossima?',1],['','va bene'],['E','sei diversa dalle altre sai'],['','diversa come'],['E','ahah']];""")
R("""const HI=['we should totally do lisbon 😍','actually crazy week, next week?','i miss you','soon!!','wait can i see you tonight','haha'];""","""const HI=['sì dai andiamo a lisbona 😍','scusa, settimana incasinata, la<br>prossima?','mi manchi','presto!!','aspetta ti vedo stasera?','ahah','sei diversa dalle altre sai'];""")
R("for(const[n,t]of L){","for(const[n,t,w]of L){const X=w?15:0;")
R("<small>Luca</small>","<small>Edo</small>")
R("MS.push([d,Y,n?35.5:24.5,n&&HI.includes(t)]);Y+=n?46:35}","MS.push([d,Y,(n?35.5:24.5)+X,n&&HI.includes(t)]);Y+=(n?46:35)+X}")
R("const PER=L.reduce((a,[n])=>a+(n?46:35),0);","const PER=L.reduce((a,[n,t,w])=>a+(n?46:35)+(w?15:0),0);")
R("""const ST=[[313,'Catching up on 41,206 messages…'],[341,'Getting to know Luca…'],[345,'Flagging the 2am messages…'],[349,'Decoding “we should”…'],[353,'Counting the maybes…'],[357,'Getting to know Maya…'],[361,'Reading between the lines…'],[365,'Looking for Lisbon…'],[368,'Still looking for Lisbon…'],[372,'Spotting the pattern…'],[376,'Following the plot twists…'],[380,'Noticing who left who on read…'],[384,'Judging the emojis…'],[388,'Translating “haha”…'],[392,'Translating “soon”…'],[396,'Double-checking the receipts…'],[400,'Sorry, Maya…']];""",
"""const ST=[[313,'Leggo 41.206 messaggi…'],[341,'Imparo a conoscere Edo…'],[345,'Evidenzio i messaggi delle 2…'],[349,'Traduco “dai andiamo”…'],[353,'Conto i “forse”…'],[357,'Imparo a conoscere Alice…'],[361,'Leggo tra le righe…'],[365,'Cerco Lisbona…'],[368,'Cerco ancora Lisbona…'],[372,'Vedo uno schema…'],[376,'Seguo i colpi di scena…'],[380,'Guardo chi visualizza e basta…'],[384,'Giudico le emoji…'],[388,'Traduco “ahah”…'],[392,'Traduco “presto”…'],[396,'Ricontrollo le prove…'],[400,'Mi dispiace, Alice…']];""")
R('<em>Page ${n} of 6</em>','<em>Pagina ${n} di 6</em>')
# p1
R('Luca, translated','Edo, tradotto');R('>2:14 AM<','>2:14<')
R('width:211px;height:72px','width:220px;height:73px');R('>i miss you<','>mi manchi<')
R('width:306px;height:70px','width:276px;height:74px');R('“I’m awake.”','“Insonnia.”')
R('sorry just saw this','scusa, visto ora');R('“I saw it.”','“Visto ieri.”')
R('we should hang soon','vediamoci presto');R('“We shouldn’t.”','“Anche no.”')
R('Maya, I read all 41,206 messages so you<br>don’t have to read them again tonight. You<br>have a favorite word and it’s “maybe”. He<br>has one too and it’s “soon”.','Alice, ho letto 41.206 messaggi così<br>stanotte non devi rileggerli tu. La tua parola<br>preferita è “forse”. La sua è “presto”.')
# p3
R('He said “we<br>should go to<br>Lisbon” 63 times.','Ha detto “andiamo<br>a Lisbona” 63 volte.')
R('BOARDING PASS','CARTA D’IMBARCO')
R('YOU <span style="color:#2f6fdc;font-weight:700;font-size:40px;vertical-align:5px;padding:0 6px">→</span> LIS</div>','TU</div><div class="a" style="left:128px;top:52px;font-size:40px;line-height:60px;font-weight:700;color:#2f6fdc">→</div><div class="a" style="right:20px;top:50px;font-size:54px;line-height:60px;font-weight:900;letter-spacing:-1px;color:#111">LIS</div>')
R('>PASSENGERS<','>PASSEGGERI<');R('>DATE<','>DATA<');R('>SEAT<','>POSTO<')
R('Maya + Luca','Alice + Edo');R('>soon!!<','>presto!!<');R('we’ll see','vediamo')
R('left:34px;top:105px;width:250px','left:34px;top:105px;width:194px');R('NEVER BOOKED','MAI PRESO')
R('You looked up flights in March. You sent<br>him three hotels in April. In May he sent you<br>a song about Portugal and you counted it<br>as progress.','A marzo hai guardato i voli. Ad aprile gli hai<br>mandato tre hotel. A maggio ti ha mandato<br>una canzone sul Portogallo e l’hai contata<br>come un passo avanti.')
# p4
R('You pull away.<br>He shows up.','Tu te ne vai. Lui torna.');R('You come back.<br>He’s gone.','Tu torni. Lui se ne va.')
R('Four times in eight months, always in that<br>order. You think it’s timing. It isn’t timing,<br>it’s a system, and he isn’t the one it’s<br>hurting.','Quattro volte in otto mesi, sempre in<br>quest’ordine. Per te è questione di<br>tempismo. Invece è un sistema, e a farsi<br>male non è lui.')
# p6
R('He likes you at<br>exactly this distance.','Gli piaci proprio<br>a questa distanza.')
R('Close enough to lean on, far enough to<br>keep scrolling. He isn’t confused about you,<br>Maya. He’s comfortable.','Abbastanza vicino per appoggiarti,<br>abbastanza lontano per scrollare. Non è<br>confuso, Alice. È comodo.')
R("$('y1').style.width=206*","$('y1').style.width=218*");R("$('y2').style.width=292*","$('y2').style.width=256*")
# end
R('top:204px;font-size:29.5px;line-height:38.5px','top:202px;font-size:33.1px;line-height:39.5px')
R('top:299px;font-size:27.5px','top:297px;font-size:32.6px')
R('Every chat<br>hides a story.','Ogni chat nasconde<br>una storia.');R('Investigate yours.','Indaga sulla tua.')
open(p,'w',encoding='utf8').write(s)

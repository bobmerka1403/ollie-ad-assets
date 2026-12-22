# Foutenlog ads (Claude)

Opdracht van Ivar (20-12, 21:15): "Bij iedere fout die je maakt moet je noteren wat fout is. En moet je zorgen dat je dat nooit meer doet."
Ivar (20-12, 21:24): deze log bijhouden en lezen vóór elke beslissing. Bouwers en keurders lezen hem ook.
Per fout: wat er misging, waarom, en de vaste regel of keuringsvraag die het voortaan voorkomt. Zie ook regels/kringloop-regels.md (foutenlijst a–s, zelfkeuring-vragen). Kopie in het project: claude/foutenlog.md.

## 20-12

1. Ik noemde de vergelijkkaart "nooit echt gedraaid" en bouwde hem opnieuw voor de UK. Hij stond al live (SIT_compare_situationship_v2_UK) en kreeg maar €2 uitgave.
   - Waarom fout: weinig uitgave betekent dat Meta de ad zwak vond. Dan is het een zwakke look, geen nieuwe. Ik koos het makkelijkste in plaats van te zoeken naar een concurrent-format met tractie dat wij nog niet draaiden.
   - Regel: zelfkeuring-vraag 3. Bij elke look kijk ik eerst in het register of in Ads Manager of hij al gedraaid heeft en hoeveel uitgave hij kreeg. Kreeg hij bijna niets, dan valt hij af. Vervangers komen uit de Ad Library: 14+ dagen live, veel bereik, veel varianten of talen.
   - Hersteld: de vergelijkkaart staat op pauze. De vervanger is Brandons best lopende UK-beeldformat (kandide foto zonder tekst plus een lang verhaal in de tekst boven de ad).
2. Ik checkte niet vooraf of formats al live stonden, en dacht niet als Perdriau.
   - Regel: keuring.py controleert of een look al in het land draait. De onafhankelijke keurder krijgt de vraag "is de bron echt een winnaar?" (vraag 3b).
3. Ik zette maar 3 ads per set.
   - Regel: minimaal 4 en het liefst 4–6 ads per concept. keuring.py telt dit.
4. Ik controleerde mezelf niet uit eigen beweging.
   - Regel: elke set gaat door de keuringslus (keuring.py, dan een onafhankelijke keurder, dan herstel, dan een nieuwe keurder, maximaal 5 rondes) voordat Ivar hem ziet.
5. Ik zei dat de UK-reddits "bewezen 1.73 op €187" waren. Dat klopte niet: de "40days"-reddit was verliezer rd0.
   - Regel: een getal noem ik pas nadat ik het vers heb opgehaald, per ad-ID. Nooit uit mijn hoofd.
6. Opvolgers verloren de woorden, conclusie en kop van de winnaar.
   - Regel: een opvolger neemt de woorden, conclusie en tekst boven letterlijk van de winnaar over. Alleen de look is nieuw (regels/ad-tekst-boven-en-onder.md).
7. Twee carrousels met dezelfde opbouw telde ik als twee looks.
   - Regel: een look is een andere visuele vorm, geen andere kleur of tekst.
8. Hooks in één set openden hetzelfde. Twee keer kwam dat door koppen die ik zelf had voorgesteld.
   - Regel: keuring.py controleert de eerste 3 woorden, gedeelde zinnen tussen aanhalingstekens en "lijkt".
9. Advantage+ stond niet uit op carrousels.
   - Regel: volledige OPT_OUT, inclusief contextual_multi_ads en creative_sourcing_spec. Bij het teruglezen check ik dit.
10. Eén Higgsfield-beeld kostte 19 credits terwijl ik 1–2 had geschat.
    - Regel: altijd eerst estimate_image_cost, en de kosten melden.
11. Sets van DE en NL bevatten 10 en 11 actieve concept-ads uit oude drafts.
    - Regel: alleen publiceren met object_ids, en de set vooraf teruglezen op het aantal ACTIVE ads.
12. Er stond een verkeerde startdatum voor NL, en er liepen meer dan 3 testsets tegelijk.
    - Regel: bij het teruglezen check ik de startdatum en het aantal testsets (maximaal 3).
13. In mijn eigen tekst voor de kandide-foto-ad (UK) noemde ik de persoon niet ("situationship" ontbrak, fout p), en ik bedacht een eigen kop in plaats van die van de winnaar ("Finally Get Clarity").
    - Waarom fout: ik schreef de tekst zelf en gaf hem als "EXACTLY" door, zonder hem eerst langs keuring.py en fout 6 te leggen. Mijn eigen voorstellen zijn net zo foutgevoelig als die van een bouwer.
    - Regel: elke tekst die ik zelf aan een bouwer geef, leg ik eerst langs de foutenlijst. Persoon genoemd? Kop van de winnaar overgenomen? Pas daarna gaat hij naar de bouwer.
    - Hersteld: "situationship" staat erin en de kop is nu die van de winnaar.
14. Ik liet Ivar de DE-set zien met de vertaalde excuusbrief, maar zei er niet bij dat die look in DE in november al had gedraaid. Dat was met de ex als persoon: €413 voor de ex-versie met kopie, 16 bestellingen, ROAS 0,61, en €93 voor v2, ROAS 0,29. Ivar moest er zelf naar vragen.
    - Waarom fout: ik keek alleen of een look nu live staat, niet naar zijn geschiedenis in dat land.
    - Regel: bij elke ad die ik voorleg noem ik per land de geschiedenis van die look: eerder gedraaid of niet, met welke persoon, uitgave, bestellingen en ROAS. Uit het register, vers opgehaald.
    - Besluit: de excuusbrief blijft in de DE-set als 1-op-1 vertaling van de UK-winner. Meta gaf de look in DE veel uitgave en de persoon is anders. Ivar is akkoord (20-12, 21:30). Verkoopt hij niets na ongeveer €30, dan gaat hij als eerste uit.
15. Ik zei tegen Ivar dat de kandide foto een format is dat we "nog nooit gedraaid" hebben. Dat klopte niet: SIT2_photo_train_UK_2026-12-09 was dezelfde vorm (foto zonder tekst, verhaal in de tekst boven) en kreeg €25, 772 vertoningen en 0 bestellingen. Ook de UK-groupchat meldde ik als nieuwe look, terwijl het donkere WhatsApp-sjabloon in de UK live staat en bijna niets krijgt.
    - Waarom fout: ik vergeleek looks alleen op de vormnaam in het register, niet op sjabloon of fotovorm.
    - Regel: ik vergelijk een look per land op vormnaam, UI-sjabloon (donker of licht WhatsApp, iMessage, notities) en fotovorm (foto zonder tekst, foto met overlay). De keurder krijgt dit als vaste vraag (kringloop-regels, fout t).
    - Hersteld: ik heb het aan Ivar gecorrigeerd. De UK-groupchat gaat eruit en wordt vervangen door een derde nieuwe concurrent-look.
    - Aanvulling (bouwer 20-12 laat): ook de nieuwe toen/nu-tekening heeft een UK-voorganger: SIT2_split_missyou_UK_2026-12-09 (getekend tweepaneel, vormnaam "overig beeld", €42, 1.247 vertoningen, 3 orders, ROAS 1,71). Staat in de registerregel van SIT_problem_thennow_UK. Zelfkeuring-vraag 3a en kringloop-fout t zijn toegevoegd; open bij twijfel de beelden van ads met vormnaam "overig beeld".
    - Hersteld (20-12 laat): UK-groepschat op pauze in de draft; candid-registerregel noemt SIT2_photo_train; chatcarousel-registerregel noemt de lichte UK-single 2026-11-18_mixed_en_situationship-typing (€21, 0 orders).
16. Ik legde een nieuwe UK-testset voor zonder het aantal lopende testsets te tellen. Met UK 14-12 VIDEO, UK 05-12 SIT statics, de verhaalfilm 2 en de nieuwe set staan er in de UK 4 tegelijk aan. Dat is fout h opnieuw.
    - Regel: bij elke nieuwe set tel ik per land de ACTIVE sets in Ads Manager, en noem ik welke uit moet om op maximaal 3 te blijven.
17. Ik liet de DE-groupchat (donker WhatsApp) staan omdat "het sjabloon in DE wel uitgave kreeg". Die uitgave kwam van sweetest, de enige DE-winnaar, en die slijt. Een look zo dicht bij een vermoeide winnaar is juist verboden (vraag 5, fout t). UK en DE behandelde ik dus inconsequent.
    - Regel: uitgave van een winnaar met hetzelfde sjabloon is geen argument vóór die look, maar tegen: het is overlap met een slijtende winnaar. Dezelfde vraag stel ik in elk land op dezelfde manier.
18. In de DE-ads gebruikten we "Bericht" voor het rapport, zonder de site te controleren. De DE-site zegt "Analyse".
    - Regel: productwoorden per taal neem ik over van de site (whatolliethinks.com/de-de/, /nl-nl/) en niet uit oude generators.
19. Ik stelde voor om DE 27-11 POOL helemaal op pauze te zetten, zonder erbij te zeggen dat daar sweetest in zit, de enige lopende DE-winnaar (totaal €382, 35 bestellingen, ROAS 1,5).
    - Regel: bij elk voorstel om een set te pauzeren noem ik welke winnaars erin zitten en wat die opleveren.

20. Ik koos de crème aantekeningenkaart als "nooit gedraaid", terwijl precies die Brandon-ad (1801231847775662, "What wasn't said") in november al door ons was nagemaakt en in UK draaide: 2026-11-10_C7_annotated-chat_en_im-fine_v2, €20, 0 orders (vormnaam "onbekend"). ("Bericht" in DE: zie 18.)
    - Waarom fout: ik zocht alleen op vormnaam en niet in de beeldbibliotheek van het account (namen zoals "WBT-R2" = What Brandon Thinks nagemaakt).
    - Regel: keuring.py vergelijkt nu ook op sjabloon (format_detail, theme, ad-naam; ook "onbekend"/"overig beeld"). Bij elke concurrent-look zoek ik ook in de Meta-beeldbibliotheek naar een eerdere namaak.
    - Hersteld (20-12 laat): annotated UK op pauze (UK-set 5 actief); "Bericht" vervangen door "Analyse" in printed_DE en chatcarousel_DE.
21. Ik stelde voor om in DE 27-11 POOL losse verliezer-ads uit te zetten en sweetest te laten lopen. Dat is beheer per ad. Perdriau beslist per concept of set: uitgave is het hoofdsignaal, Meta verdeelt het budget zelf, de verliezers kregen al bijna niets (€5–10), en sleutelen aan losse ads in een lopende set kan de levering verstoren. Ivar moest dit zelf aanwijzen.
    - Regel: ik zet nooit losse ads uit in een lopende set om te optimaliseren. De beslissing is per set: laten lopen, of de hele set uit. Een winnaar redden doe je met opvolgers in een nieuwe set, niet door eromheen te snoeien.
22. Ik adviseerde DE 27-11 POOL uit te zetten op een "7-dagen ROAS 0,22" uit een eerdere meting. Vers opgehaald, met Shopify-orders op _first_ad_id over 13–20 dec: 13 orders, €219,90 omzet op €209,86 uitgave, ROAS 1,05 (sweetest 1,03; letssee 3,19 op €15,67). Fout 5 opnieuw: een getal gebruikt zonder het vers op te halen.
    - Regel: een getal waarop een aan/uit- of budgetvoorstel rust, haal ik vers op in hetzelfde bericht als het voorstel (Meta-uitgave plus Shopify _first_ad_id per ad-ID, met de periode erbij). Een getal uit een eerder bericht telt niet.
23. De DE-sweetest-bouwer maakte "askollie": een carrousel waarin Ollie live antwoordt in een chat. Ollie heeft geen chat- of vragenfunctie, dus dat is een onware claim. Die bevinding kwam uit de accountanalyse terwijl de bouwer al bezig was, en ik gaf hem niet meteen door.
    - Regel: een nieuw feit over het product of de regels (een claim die niet mag, een woord dat niet klopt) stuur ik direct naar elke bouwer die op dat moment loopt, en ik zet het in regels/. Ollie laat ik nooit live antwoorden in een chat.
23. Ik bouwde voor DE 22-12 sweetest opvolgers een carrousel (Brandon-familie D) waarin Ollie in een chat live antwoordt. Ollie heeft geen chat- of vragenfunctie (whatolliethinks.com); dat is een onware claim.
    - Waarom fout: ik nam een concurrent-format over (Brandon heeft die functie wel) zonder te checken of ons product kan wat het format belooft.
    - Regel: zelfkeuring-vraag 7 (kringloop-regels): nooit Ollie live laten antwoorden in een chat. Bij elk concurrent-format eerst nagaan of het een functie toont die Ollie niet heeft.
    - Hersteld: SIT_sweetest_askollie_DE op pauze (concept), vervangen door SIT_sweetest_redacted_DE (Brandon-familie H).
24. In de nieuwe looks die van Brandon komen (kandide foto, chatcarrousel, toen/nu, geprint rapport) schreef ik de inhoud deels zelf, bijvoorbeeld het verhaal over "Maya in de auto" en de chatregels. Volgens Ivars regel (24 nov, 13 dec) moet de inhoud uit de winnende Brandon-ad komen, zo dicht mogelijk bij de originele woorden en betekenis. Ivar moest dit zelf vragen.
    - Regel: per ad met een concurrent-look noem ik de bron-ad (library-ID). Elke regel is ofwel tekst van onze winnaar, ofwel tekst uit die bron-ad. Zelf verzonnen tekst mag niet, en de keurder controleert het regel voor regel.
25. UK 14-12 VIDEO moest om 07:00 uit, met Ivars akkoord. Hij ging pas om 08:00 uit, omdat mijn herinnering voor 06:55 niet op tijd doorkwam. Het bijwerken van die herinnering wachtte nog op goedkeuring.
    - Regel: voor een actie op een vast tijdstip controleer ik dezelfde avond dat de geplande taak echt klaarstaat en geen goedkeuring meer nodig heeft. Kan de actie vooraf (bijvoorbeeld een starttijd in de set), dan regel ik het zo, en niet met een herinnering.

Let op (21-12): Ivar heeft het maximum aan testsets geschrapt. De regels bij 12 en 16 over "maximaal 3" vervallen. Wat blijft: elke set moet een potentiële winnaar zijn, en bij elke nieuwe set noem ik wat er per land aan staat.
26. In "DE 21-12 SIT probleem UK-winner (6)" mengde ik de 1-op-1 vertaalde winnaar (excuusbrief) met vijf nieuwe looks (opvolgers). Dat is kringloop-fout d: een landtest en een opvolgertest horen niet in één set. Daardoor is na afloop niet te zeggen of de boodschap in DE werkt of dat een look het verschil maakte. Bovendien is de brief-look in DE al eens verloren.
    - Regel: per set eerst vaststellen wat hij test, landtest of opvolgertest. Bij een landtest gaat alleen de exacte vertaling plus hooguit 2 kopvarianten erin. Opvolgerlooks komen pas daarna in een aparte set.
27. Voor de inhoud van de opvolgers koos ik Brandon-bronnen met een ander verhaal (zoals "just friends" of "We'll see") en plakte onze bevinding erin. Brandon heeft zelf een langlopende ad met precies onze invalshoek: NL #1 1201271555561546, "ik dacht dat hij het probleem was", 37 dagen live. Die had de bron moeten zijn.
    - Regel: bij een opvolger zoek ik eerst de concurrent-ad met dezelfde invalshoek als onze winnaar, en pas daarna een look. De bron moet passen bij de bevinding, niet alleen bij het formaat.

## 21-12 avond (avondrun, keuring NL 22-12 compare bestevriend opvolgers)
28. In de NL-carrousel (kaart 7) stond "vrijdag film bij mij?" onder "Vandaag", terwijl de eerste vrijdag na de start Eerste Kerstdag is. Drie eerdere keuringsrondes misten dit, omdat alleen datums op lockscreens werden nagekeken.
    - Regel: ook weekdagen en tijdwoorden in chatregels ("vrijdag", "dit weekend", "morgen") leg ik naast de kalender van de hele looptijd, inclusief feestdagen. Bij twijfel een woord zonder vaste dag.
29. In het geprinte rapport (NL) ontbrak de conclusie van de winnaar in beeld ("Zes jaar chat zegt iets anders"); "ONTHULD" stond boven zijn ontkenning. Dat is fout 6 en kringloop-fout j opnieuw.
    - Regel: per opvolger wijs ik in het beeld de letterlijke conclusiezin van de winnaar aan. Staat hij er niet, dan is de ad niet klaar. (Uitzondering: foto zonder tekst, dan staat hij in de tekst boven.)
30. In de tekening (NL) sneed het gele markeervlak van regel 2 de onderkant van g en j in regel 1 af. In het hele beeld viel dat niet op.
    - Regel: elke regel met een markeervlak bekijk ik uitvergroot op afgesneden letters.
31. In het Esther-verhaal (NL) botst de overgenomen Brandon-zin "ze hield het vier minuten vol" met onze bevinding "3 min: zo snel reageert hij meestal".
    - Regel: na het plakken van winnaarbevindingen in een bronverhaal lees ik het geheel als één verhaal en controleer ik of cijfers en gebeurtenissen elkaar niet tegenspreken.

## 22-12 (ochtendrun)
32. Mijn eerste Shopify-query (created_at:>=2026-12-14T23:00:00Z zonder aanhalingstekens) gaf een verkeerd venster: Shopify las de dubbele punt in de tijd als een ander zoekveld (waarschuwing "invalid_field 00") en begon bij een willekeurige order. Ik zag het pas aan de eerste en laatste ordertijd.
    - Regel: tijden in een Shopify-zoekopdracht altijd tussen enkele aanhalingstekens; na elke query de waarschuwingen in extensions.search lezen en de eerste en laatste createdAt naast het bedoelde venster leggen. Filteren op tijd gebeurt daarna nog eens in het script.
33. In de concept-besluitlijst zette ik UK 16-12 BF2 en NL 18-12 BF2 onder "laatste keer laten vervallen", terwijl ze nooit eerder gevraagd waren en NL 18-12 BF2 pas 5 dagen ligt. De onafhankelijke keurder vond het.
    - Regel: "laatste keer" en "7 dagen oud" controleer ik per set in de documenten (datum eerste keer gevraagd in winnaars-en-opvolgers.md of het statusdocument, en de bouwdatum), niet op het gevoel van de lijst.
34. Een getal uit de `_attr`-terugval veranderde het beeld: NL 17-11 POOL 7d 1,20 met terugval, 0,96 alleen op `_first_ad_id` (3 orders van 20-12 op naam gekoppeld). Ik noemde alleen 1,20.
    - Regel: bij een set die rond een grens zit (1,0 of 1,3) noem ik beide getallen: met en zonder `_attr`-terugval.

## 22-12 (middag, namaken van Brandons video's)
35. In de namaak van Brandons "haha after 4 hours" nam ik de audio 1-op-1 over en dacht dat het alleen muziek en geluidjes waren. De berichten worden voorgelezen en er werd twee keer "Brandon" gezegd (17,5 s en 24,9 s; de tweede staat niet in beeld). Ivar hoorde het.
    - Regel: bij elke video die ik namaak schrijf ik eerst de audio uit en zoek ik op "Brandon", vóór ik iets bouw. Voor ik verstuur, schrijf ik de audio van het eindbestand opnieuw uit.
    - Hersteld: v2 met twee nieuwe stemmen, muziek en geluidjes van het origineel.

36. De nieuwe stemmen in v2 van dezelfde video klonken naar AI. Ik had ze tot 1,6x versneld, in losse stukjes geknipt en samengedrukt. De voordracht was ook te gespeeld: de toonhoogte ging ongeveer 2x zo sterk op en neer als bij Brandon. Ik verstuurde het zonder de klank naast het origineel te meten.
    - Regel: stemmen neem ik op in lange stukken, meteen in het juiste tempo (Seed Audio 1.5, speech_rate 35-60, stijl "deadpan, flat, throwaway"). Ik rek of versnel ze niet. Vóór verzending vergelijk ik toonhoogte, spreiding en woorden per seconde met het origineel en meet ik de natuurlijkheid (NISQA).
    - Hersteld: v3 met Landon (verteller) en Brooks (Ollie), geen enkele zin versneld.

## Werkwijze tegen luiheid
- Bij elke beslissing: eerst deze log, de documenten en de Perdriau-regels lezen, dan het register en Ads Manager, dan de Ad Library. Pas daarna kiezen.
- Ik twijfel aan mijn eigen eerste idee. De vraag is steeds: "is dit de beste optie, of de makkelijkste?"
- Elke nieuwe fout komt hier en in claude/foutenlog.md, met een vaste keuringsvraag.

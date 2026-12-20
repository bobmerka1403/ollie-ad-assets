# Kringloop-regels voor statics (goedgekeurd door Ivar op 19-12-2026 18:33: "Ja, doe dat. Zorg dat we een perfect werkend systeem hebben."; ad-register toegevoegd 19-12 laat op zijn verzoek; zelfkeuring en keuringslus toegevoegd 20-12 op zijn verzoek)

Kopie in de repo (regels/kringloop-regels.md) zodat agents zonder projecttoegang hem kunnen lezen; bron is het projectdocument claude/kringloop-regels.md. Andere regels in deze map: regels/ivar-voorkeuren.md (Ivars vaste afspraken), regels/report-selling-points.md (wat het rapport echt bevat), regels/ad-tekst-boven-en-onder.md (tekst rond de ad), regels/perdriau-onderzoek.md.

Dit document gaat vóór op oudere werkwijzen in claude/dagelijkse-run.md waar die elkaar tegenspreken. Achtergrond en cijfers: claude/statics-systeem-2026-12-19.md, claude/analyse-account-winnaars-2026-12-19.md, claude/ad-register-analyse-2026-12-19.md, claude/perdriau-onderzoek-2026-12-19.md, claude/agents-audit-2026-12-19.md.

## Altijd Ivars go (per set en per bedrag, in het gesprek zelf)
Live zetten, op pauze zetten, elk budgetbedrag omhoog of omlaag, publiceren (alleen met object_ids), een concept laten vervallen. Een voorstel in een document of een regel hieronder is nooit een go. Uitvoering altijd om 07:00 Nederlandse tijd. Nooit verwijderen. Zie ook claude/budgetregel-en-incident-2026-12-17.md.

## Tellen
Orders per ad en set op het orderkenmerk `_first_ad_id` (claude/attributie-first-ad-id-2026-12-16.md). Per-ad cijfers zijn een ondergrens. url_tags voor nieuwe ads: `utm_source=facebook&utm_medium=paid&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}&utm_id={{campaign.id}}&campaign_id={{campaign.id}}&ad_id={{ad.id}}`. Lopende ads niet aanpassen.

## Het ad-register (de bron voor wat een ad is en wat hij test)
Staat in de repo bobmerka1403/ollie-ad-assets, map register/: ads_register.json en ads_register.csv (één regel per ad: beeld, hook, alle tekst in beeld woordelijk, vorm, persoon, elke bevinding apart, antwoord achtergehouden ja/nee, tekst boven, kop, afkomst en wat er veranderd is, geteste variabele, resultaat en oordeel), sheets/ (overzichtsbeelden per vorm), README.md (uitleg van de velden), keuring.py (automatische zelfkeuring).
- Oordeel nooit op de naam van een ad. Lees de regel in het register; namen klopten bij de controle van 19-12 meerdere keren niet.
- **Elke nieuwe ad wordt bij het bouwen ingeschreven** met register/register_ad.py: hook, volledige beeldtekst, bevindingen, de ad waarvan hij is afgeleid (parent), wat er veranderd is en welke ene variabele de set test. Een set zonder ingeschreven ads wordt niet voorgelegd.
- **De ochtendrun werkt de resultaten bij** met register/update_results.py (uitgave, orders, omzet, frequentie per ad) en commit het register. Lukt de repo niet, meld dat en ga door.
- Een nieuwe test wisselt één ding tegenover zijn parent (hook, of bevinding, of vorm, of land, of persoon). Wisselt hij meer tegelijk, schrijf dat erbij: dan is het een opvolger, geen test.
- Conclusies alleen uit vergelijkingen waar één ding verschilt, met erbij de bewijskracht: sterk (beide kanten €60 of meer en de winnaar 5 of meer orders), zwak, of te dun.

## Wat de data tot 20-12 laat zien (bijwerken zodra een vergelijking sterk wordt)
- Sterk: bevinding "liefste berichten binnen 24 uur na afstand" wint van "reactietijd" in dezelfde chatvorm in DE (1,50 tegen 0,59). Vergelijkkaart wint van notitielijst met dezelfde bevindingen (1,54 tegen 0,69, NL). De oude lange excuusbrief verliest overal (0,58 op €1.660); alleen de korte UK-brief met de achtergehouden vraag "ben jij het probleem?" wint (1,76 op €210, 20 orders): in hetzelfde land en met dezelfde look als de verliezers. De algemene waarschuwing zit overal net onder break-even (0,82 tot 1,15).
- Let op per land: dezelfde DE-winnaar "sweetest" in NL vertaald haalde 0,81 op €74 (3 orders). De liefste-berichten-bevinding is in NL dus niet bewezen.
- Vermoeden, niet bewezen: een vraag oproepen en het antwoord achterhouden werkt; beelden met 30 woorden of minder winnen niet (alle winnaars hebben 54 tot 83 woorden); een bevinding over timing of over haar eigen gedrag doet het beter dan een telling van wie meer doet.
- Nooit eerlijk getest, wel opvallend: "wie is meer verliefd in procenten" (€45, 12 orders) en de UK reddit-post SIT letssee (€24,65, 8 orders; onder de €60 dus verkenning, geen winnaar). Let op: UK reddit 40days is dezelfde ad als C3_reddit_en_rd0 (samen €136, 1,04): geen winnaar.
- Emotiefoto's verloren in ons account (€195, 0,28). Een meme-cover met foto (Brandon-familie C) is dus een bewuste uitzondering met alleen bereik-bewijs; zo melden.
- Nog niet getest per winnaar: zie de variantenkaarten in claude/ad-register-analyse-2026-12-19.md.

## Concept en set
Concept = persoon x bevinding x vorm. Eén set = één concept, 4 tot 6 ads (statics en video's apart), minimaal 3. Hooguit 3 testsets tegelijk in het hele account. Nieuwe ads altijd in een nieuwe set. Een opvolgerset test looks met hetzelfde inzicht; een winnaar-naar-nieuw-land-set test het land met de winnaars 1-op-1 vertaald. Die twee niet mengen in één set. Een land-test met maar één echte winnaar wordt een set van 3 tot 5 varianten van die winnaar (één variabele per variant), niet een bak met losse ads.

## Waar nieuwe tests vandaan komen (in deze volgorde)
1. Opvolger van een versleten winnaar: zelfde persoon en bevinding, in de exacte woorden van de winnaar, met de conclusie van de winnaar en de tekst boven/kop van de winnaar; nieuw beeld en nieuwe hook. Nieuw beeld betekent: een look die in dát land nog niet live stond (zie zelfkeuring vraag 1). Geen onbewezen bijbevindingen erbij.
2. Bewezen combinatie naar een ander land, zo dicht mogelijk bij het origineel vertaald (geen cijfers of zinnen veranderen).
3. Bewezen bevinding in een andere bewezen vorm (korte brief met achtergehouden vraag, vergelijkkaart, reddit-post, chat met Ollie-kaart).
4. Bewezen vorm voor een andere persoon.
5. Iets nieuws (nieuwe bevinding of vorm): hooguit 1 op de 5 tests.
Niet meer bouwen: notitielijst, algemene lockscreen (UK), eerlijkheidskaart, emotiefoto's, de oude lange excuusbrief, ads zonder duidelijke persoon, schaalkopieën van een winnaar, tellingen die ze zelf al ziet (wie appt eerst, wie zegt sorry, verwijderde berichten).

## Statussen (bijhouden in claude/winnaars-en-opvolgers.md, één regel per ad met uitgave van €40 of meer)
- **Winnaar:** set of ad met minstens €100 uitgave en ROAS eerste klik 1,3 of hoger (of minstens €60, 5 orders en 1,3+). Onder €60 heet het "kansrijk", nooit winnaar. Actie: dezelfde dag een variantenset bestellen uit de variantenkaart (één variabele per variant) en de vertaling voor landen waar hij nog niet draaide. Voorstel +30% per dag om 07:00 zolang 7-daagse ROAS 1,3+ en frequentie onder 1,8.
- **Slijt:** frequentie 30 dagen 1,8 of hoger. Actie: opvolger moet gebouwd en gekeurd klaarstaan.
- **Versleten:** frequentie 2,0 of hoger en 7-daagse ROAS dalend of onder 1,0. Actie: vraag "opvolger X morgen 07:00 live en ad Y op pauze? ja/nee". Niet pauzeren voordat de opvolger klaarstaat.
- **Verliezer:** bij €60 onder 0,8 = voorstel uit; bij €100 onder 1,0 = voorstel uit; 1,0 tot 1,3 nog 3 dagen. Niet op één slechte dag. Elke uitgezette set 7 dagen later nog één keer narekenen.
- Verhaalfilm-sets: 7 dagen laten lopen, ondergrens 0,5.

## Zelfkeuring (de vragen)
1. **Stond deze combinatie van look én bevinding al live in dít land?** Dezelfde look met dezelfde soort inhoud al verloren (onder 1,0 op €60+) → eruit. Nu live en vermoeid (frequentie 1,8+) → eruit, want Meta groepeert gelijke beelden en toont ze aan dezelfde mensen. Een look die verloor met andere inhoud mag terug als de nieuwe inhoud elders bewezen won (voorbeeld: de korte UK-brief won met dezelfde look als de verloren lange brieven).
2. **Is de bevinding bewezen in dít land, of alleen elders?** Elders bewezen en hier nooit getest = land-test. Hier al getest en niet gewonnen = niet als basis voor een opvolgerset gebruiken.
3. **Kreeg een eerdere ad met deze look in dit land (bijna) geen uitgave?** Minder dan ongeveer €10 in 7 of meer dagen in een lopende set betekent dat Meta's eigen voorspelling hem zwak vond. Zo'n look telt dan niet als nieuw en ook niet als kansrijk: kies een concurrent-format met aantoonbare tractie (14+ dagen live, groot bereik, meerdere varianten bij die adverteerder) dat wij nog nooit draaiden. Staat hetzelfde sjabloon live in dit land, ook met bijna geen uitgave, dan is het geen nieuwe look.
3b. **Is de bron echt een winnaar?** Eigen drempel (€60+, 1,3+). Controleer of de "winnaar" niet dezelfde ad is als een eerdere verliezer (zelfde beeld of hook onder een andere naam).
4. **Waar komt elke look vandaan?** Bewezen vorm uit een ander land (met cijfers) of een langlopende concurrent-ad (met dagen live en EU-bereik). "Zelf bedacht" mag hooguit 1 op de 5 zijn.
5. **Eén concept, echt verschillende looks?** Geen ads met een ander inzicht of een andere testvraag in dezelfde set; elke ad een ander beeld; geen look die dicht tegen een vermoeide winnaar aan zit. Twee ads met dezelfde opbouw (zelfde kaartvolgorde, kop, icoon) die alleen in kleur of lettertype verschillen zijn één look. Elke look heeft eigen bewijs; een vorm van een concurrent overnemen zonder het element dat hem bewees (bijv. de foto-cover) zeggen.
6. **Exacte woorden?** Vertaalde winnaar: elke zin en elk cijfer naast het origineel. Opvolger: de kernzin, de conclusie en de tekst boven/kop van de winnaar letterlijk; geen bijbevindingen die niet bewezen zijn; geen cijfers "voor consistentie" aangepast.
7. **Kloppen de claims?** Elk rapportonderdeel dat genoemd wordt bestaat echt (regels/report-selling-points.md). Ware claims, geen Trustpilot, geen nepschaarste, geen regel "Dramatised example"; datums en weekdagen in beeld kloppen met de startdag; taal klopt (Duitse zelfstandige naamwoorden met hoofdletter, geen Engelse knoppen tenzij het origineel ze heeft); Ollie ziet eruit als Ollie.
8. **Staat het in Meta precies zo?** Alleen de bedoelde ads staan ACTIVE in de concept-set (de rest op pauze, nooit verwijderen); setnaam en starttijd kloppen; link per land; knop; url_tags; AI-label alleen bij AI-beeld; bij carrousels "optimaal aantal kaarten" uit en de automatische eindkaart (multi_share_end_card) uit; alle Advantage+-creatieve verbeteringen (degrees_of_freedom_spec) op OPT_OUT, ook bij carrousels en inline creatives; in Meta gecontroleerd dat elke kaart het nieuwste beeld draagt; tekst boven/kop volgens het patroon; nog ruimte binnen het maximum van 3 testsets (anders eerst Ivar laten kiezen wat uit gaat).
9. **Zou Perdriau dit zo doen, en wat is het zwakste punt?** Lees regels/perdriau-onderzoek.md. Schrijf het zwakste punt op; los het op of zeg waarom niet.

## Keuringslus (hoe de zelfkeuring wordt afgedwongen; Ivar 20-12 17:52: "zorg dat jij in een eindeloze loop belandt totdat alles perfect gedaan is")
Geldt voor elke set vóór hij aan Ivar wordt voorgelegd, in het gesprek én in de avondrun.
1. **Script:** `python3 register/keuring.py --ads <naam-prefixen>` (of `--set <adset_id>`). Elke FOUT oplossen of in het verslag onderbouwen waarom het mag (vraag 1-uitzondering). Elke LET OP beantwoorden.
2. **Onafhankelijke keurder:** een aparte agent die de ads niet gemaakt heeft. Opdracht: "ga ervan uit dat er fouten in zitten; denk als Perdriau; pas niets aan". Hij leest deze map regels/, het register, elke kaart van elk beeld, en de concepten in Meta (draft-lezing), en beantwoordt vraag 1 t/m 9 per ad met cijfers. Hij meldt elk probleem als BLOKKEREND, BELANGRIJK of KLEIN met bewijs en oplossing.
3. **Herstellen:** alles wat BLOKKEREND en BELANGRIJK is oplossen (of, als het een keuze van Ivar is, als vraag aan Ivar formuleren). KLEIN oplossen als het binnen tien minuten kan.
4. **Opnieuw:** een nieuwe keurder (niet dezelfde) keurt het resultaat. Herhalen tot een ronde 0 BLOKKEREND en 0 BELANGRIJK vindt, hooguit 5 rondes. Na 5 rondes met nog problemen: niet voorleggen als klaar, maar eerlijk melden wat er nog openstaat.
5. **Leren:** elk nieuw soort fout dat een keurder of Ivar vindt, wordt dezelfde dag een vaste vraag hierboven of een controle in keuring.py. Ivars vragen zijn de beste bron: wat hij vraagt, vraagt de keurder voortaan zelf.
6. **Verslag aan Ivar:** per set het aantal rondes, wat er per ronde gevonden en hersteld is, wat bewust zo blijft en waarom, en pas dan de ja/nee-vraag.

Fouten van 20-12 waar dit uit komt: (a) strip-chat met dezelfde look als de vermoeide DE-winnaar; (b) korte brief ten onrechte geschrapt omdat de oude lange brief verloor; (c) NL-set gebouwd op een bevinding die in NL 0,81 haalde; (d) opvolgertest en vertaalde winnaar gemengd in één set; (e) NL-reddit week af van de UK-winnaar (71/29 in plaats van 61/39); (f) concept-sets bevatten 10 en 11 ACTIVE ads terwijl er 4 en 3 live moesten; (g) NL-starttijd stond op maandag; (h) 5 actieve sets terwijl het maximum 3 testsets is; (i) "UK-winnaar" 40days was dezelfde ad als verliezer rd0; (j) opvolgers lieten de exacte woorden, de conclusie en de tekst boven/kop van de winnaar los en kregen onbewezen bijbevindingen; (k) automatische eindkaart aan op carrousels; (l) twee carrousels met dezelfde opbouw in andere kleur als twee looks geteld; (m) Advantage+-uitschakeling ontbrak bij carrousels; (n) een verhaalregel ("zwei Tage") botste met de bevinding ("24 Stunden"); (o) twee hooks in één set openden met hetzelfde citaat; (p) een ad noemde de persoon niet; (q) een vorm werd "bewezen" genoemd door een verliezer mee te tellen (UK-reddits): bewijs per vorm alleen uit ads die zelf €60+ en 1,3+ haalden; (r) een concurrent-vorm overgenomen zonder zijn toon (ironie werd klacht); (s) een look gekozen die al live stond en daar bijna geen uitgave kreeg (UK compare v2: €2), in plaats van een concurrent-format met tractie dat wij nog niet draaiden. keuring.py controleert nu hook-openingen en of de persoon genoemd wordt.

## Wachtrij
Hooguit 2 ongekeurde sets. Staan er meer: niet bouwen maar keuren. Een concept dat 7 dagen ongekeurd ligt wordt in de ochtendlijst voorgesteld als vervallen (blijft concept). Vóór een set wordt voorgelegd: de keuringslus hierboven, starttijd op de eerstvolgende 07:00, datums en weekdagen in beeld gecontroleerd met een kalender, link per land, url_tags volgens hierboven, geen regel "Dramatised example" of "Gedramatiseerd voorbeeld" in beeld.

## Bericht aan Ivar
Elke run eindigt in hooguit drie genummerde ja/nee-vragen, de belangrijkste eerst, elk met set, bedrag en tijdstip. Is er niets te beslissen, zeg dat in één regel. Een vraag die drie dagen open staat komt één keer terug met "laatste keer" en vervalt dan naar claude/winnaars-en-opvolgers.md.

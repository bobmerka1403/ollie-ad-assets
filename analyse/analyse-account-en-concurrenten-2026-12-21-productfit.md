# Productfit: welke ad-concepten echt bij Ollie passen (21 december 2026)

Alleen gelezen. Niets aangepast in Meta of Shopify, geen ads gemaakt.
Eerst gelezen: regels/beslisprotocol.md, foutenlog.md (1–25), kringloop-regels.md, report-selling-points.md, perdriau-onderzoek.md, ad-tekst-boven-en-onder.md, ivar-voorkeuren.md, register/ads_register.json (188 regels), docs_out/analyse-account-en-concurrenten-2026-12-20.md, docs_out/bron-audit/DE_probleem.md en UK_probleem.md.

Werkwijze Perdriau (regels/perdriau-onderzoek.md §3): concept = persona × invalshoek × aanbod (vorm optioneel). Uitgave is het hoofdsignaal. Winnaars eerst naar andere landen, versleten winnaars krijgen opvolgers met nieuwe looks. Het aanbod staat vast (gratis preview, één betaling), dus de variabelen zijn persona en invalshoek.

## 0. Hoe er geteld is
- **Shopify (evinegoods)**: alle orders vanaf 26-11 (#1630 t/m #2035, laatste 21-12 08:19 NL-tijd), 5 pagina's. 406 orders, allemaal PAID, 0 geannuleerd, 0 test, 0 van €0. Omzet €6.639,61 incl. btw, gemiddelde orderwaarde **€16,35**. Bedrag = huidig ordertotaal (na terugbetaling). Ex-btw: GB ÷1,20, DE ÷1,19, NL ÷1,21, CH ÷1,081, US ÷1,00.
- Orderkenmerken die er echt zijn: `_ph_chat_type` (323 van 406), `_ph_variant` (155, waarde altijd "test"), `_first_ad_id` (254 van 406 = 63%), `_first_ad`, en per regel de rapporttitel en het aantal berichten. **Er is geen kenmerk voor situationship/partner/ex/crush**: het chattype is alleen romantic/friend/group/family/work/other. Wie binnen "romantic" koopt, is dus niet uit Shopify te halen; alleen via de ad die de eerste klik kreeg.
- **Meta**: account 4647108915526606, uitgave per ad over 26-11 t/m 21-12 (vers opgehaald 21-12 rond 09:45; 21-12 is nog niet compleet). Totale uitgave in die periode **€5.066,73**. ROAS = Shopify-omzet op `_first_ad_id` ÷ Meta-uitgave van die ad. Per-ad cijfers zijn een ondergrens (37% van de orders heeft geen ad-id).
- **Ad Library**: Claude in Chrome, eigen tabblad (gesloten). Actief, gesorteerd op vertoningen: GB "whatbrandonthinks" (~2.000 resultaten, alle talen), NL in het Nederlands (~94), DE in het Duits (~150), plus de pagina van Let Brian Cook The Chat. Bereikcijfers per ad heb ik niet opnieuw opgehaald; de volgorde is die van de Library ("vertoningen"). Rangnummers hieronder = positie in die lijst.
- **Site**: whatolliethinks.com, /de-de/, /nl-nl/, /pages/faq gelezen (WebFetch; directe download geweigerd door het netwerk). De quiz zelf laadt alleen met JavaScript, dus de subvragen na "Romantic" kon ik niet lezen.

## 1. Wat het product echt is (site, 20–21 dec)
- Je exporteert een chat (WhatsApp; iMessage/Instagram/Messenger via schermopname), Ollie leest elk bericht en schrijft een eerlijk rapport over iedereen in het gesprek. Preview gratis in ongeveer een minuut, zonder kaart; het volledige rapport komt een minuut na betaling op het scherm en per mail. 14 dagen geld terug. "Insight and entertainment, not professional advice." Ollie stuurt nooit iets naar de ander; delen doe je zelf.
- **Chattypes in de quiz** (letterlijk): Romantic ("Partner, situationship, ex, crush"), Friend group, One friend ("Best friend, childhood friend, work friend"), Family, Work / team, Something else ("Roommates, neighbors, anything").
- **Groepschats**: Ollie beschrijft ieders rol, wie het gesprek draagt, en deelt awards uit.
- **Productwoord**: EN "report", DE "Analyse", NL "rapport".
- **"Mogelijke bijwerkingen" op de site** (de site zelf kiest dus deze invalshoeken): "Erachter komen dat jij het probleem was" / "Merken, dass du das Problem warst" · "Een groepsapp die niet meer gaat slapen" · "Eindelijk weten waar je staat" · "Mama die huilt van het lachen aan tafel" · "Zien waar het écht ophield" · "Tranen om vier jaar chaos".
- **Niet op de site**: geen prijs, geen sterren (de 4,7 staat alleen in onze ads), geen lijst van rapportonderdelen. **Wat het rapport bevat** komt dus uit regels/report-selling-points.md (17 nov): 4 grote preview-visuals (match score, who's more in love, who chases whom, affection curve), 16 kleine kaarten (o.a. the misunderstanding, what you are according to the chat, red/green flags, Ollie's plan + "the chance this works out is 72%", who goes dry, how into each other are you, hints given/seen, other names, six months from now, typed then deleted) en 14 hoofdstukken (o.a. "Are you the problem? Ollie's honest answer", "What [naam]'s texts really mean", "The moment things started to change", "What you're really fighting about", "Will this last? Ollie's final verdict").
- **Niet waar voor Ollie** (foutenlog 23, kringloop 7): Ollie live laten antwoorden of "vraag Ollie daarna alles"; deellinks ("hij stuurde me een link"); Ollie die iets naar de ander stuurt.

## 2. Wie koopt er echt (Shopify sinds 26-11)

### 2.1 Chattype, land, orderwaarde
| Chattype | Orders | Omzet | AOV |
|---|---|---|---|
| romantic | 289 (71%; 87% van de bekende) | €4.963 | €17,17 |
| onbekend | 83 | €1.114 | €13,42 |
| friend | 19 | €323 | €16,99 |
| other / group / family / work | 5 / 4 / 4 / 2 | €90 / €62 / €60 / €28 | – |

| Land | Orders | Omzet | AOV | Waarvan herhaalaankoop |
|---|---|---|---|---|
| GB | 163 | €2.901 | €17,80 | 58 |
| DE | 91 | €1.329 | €14,61 | 36 |
| NL | 80 | €1.265 | €15,82 | 15 |
| US | 61 | €981 | €16,08 | 17 |
| CH / AT / IE / CZ | 6 / 3 / 1 / 1 | €97 / €32 / €10 / €24 | – | – |

- **Herhaalaankopen**: 134 van 406 orders (33%, €1.911) zijn de 2e tot 7e order van dezelfde klant (Shopify customerOrderIndex). 112 daarvan zijn weer "romantic". Wie koopt, laat vaak nog een tweede chat lezen. Aanname, niet gemeten: dezelfde persoon met een andere chat (ex, nieuwe date).
- **Lengte van de chat** (272 orders met berichtenaantal): mediaan 4.039 berichten, kwart onder 1.149, kwart boven 13.085; 33 orders boven 30.000. Er kopen dus ook veel mensen met lange chats (vermoedelijk vaste relaties of jarenlange vriendschappen). Dat is een vermoeden: het chattype zegt het niet.
- Groep, familie en werk samen: 10 orders van 406. Die personas kopen bij ons niet.

### 2.2 Welke persona's (via de eerste-klik-ad) kopen
Meta-uitgave 26-11 t/m 21-12 per persona uit het register, orders op `_first_ad_id`:
| Persona (register) | Uitgave | Orders | Omzet | ROAS | ex-btw |
|---|---|---|---|---|---|
| situationship | €2.041 | 123 | €2.120 | 1,04 | 0,87 |
| beste vriend ("gewoon vrienden") | €1.184 | 69 | €1.099 | 0,93 | 0,84 |
| ex | €767 | 30 | €493 | 0,64 | 0,55 |
| geen persoon | €208 | 8 | €134 | 0,64 | 0,53 |
| talking stage | €186 | 13 | €251 | **1,35** | 1,12 |
| effort / relatie / lange afstand | €77 / €76 / €47 | 1 / 2 / 1 | – | 0,24 / 0,63 / 0,39 | – |

Per land: situationship DE 1,18 (€651, 47 orders), UK 1,06 (€1.170, 70), NL 0,59 (€168, 5); beste vriend NL 1,16 (€366, 26), DE 1,35 (€59, 6), UK 0,81 (€149, 6), US 0,78 (€610, 31); ex NL 0,91 (€374, 22), US 0,43, UK 0,36, DE 0,24.

**Opvallend**: wie via een beste-vriend-ad koopt, kiest in de quiz bijna altijd "romantic" (41 van de 46 met bekend chattype; 4 kozen "friend"). De "gewoon vrienden"-persona is dus een romantische koper, geen vriendschapskoper.

### 2.3 Welke invalshoeken verkopen (op naam, haak en bevindingen ingedeeld; grof)
| Invalshoek | Uitgave | Orders | ROAS | ex-btw | Gedragen door |
|---|---|---|---|---|---|
| Alleen lief als zij afstand neemt (sweetest) | €623 | 45 | 1,24 | 1,04 | DE sweetest (€410, 37 orders, 1,47) |
| Probleem/schuld ("ben jij het probleem?") | €501 | 34 | 1,14 | 0,96 | UK apology_problem (€247, 21, 1,50) |
| Label: wat zijn we / let's see | €498 | 32 | 1,13 | 0,94 | UK reddit letssee (€27, 8, 5,00), card letssee verloor |
| Gewoon vrienden | €1.223 | 69 | 0,90 | 0,81 | NL compare (€158, 16, 1,61); US verloor |
| Ex: wat ging er mis | €444 | 12 | 0,50 | 0,43 | – |
| Timing nacht/dag, reactietijd | €246 | 8 | 0,45 | 0,38 | – |
| Algemene waarschuwing | €234 | 9 | 0,67 | 0,56 | – |
| Moeite / wie appt eerst | €87 | 1 | 0,21 | 0,21 | – |
| Hij trekt zich terug / wat veranderde | €86 | 2 | 0,49 | 0,44 | – |
| Wie is meer verliefd (love meter) | ~€75 over 7 ads | 5 | ~1,4 | – | BF_chat_lovemeter_UK €20, 4 orders; LR-lovemeters 0 |
De indeling is op trefwoorden; een paar ads vallen in een grensgeval (EX_compare_ex staat bij "probleem"). Lees dit als richting, niet als bewijs per cel.

**Vaste winnaars nu (vers, 26-11 t/m 21-12):**
| Ad | Uitgave | Orders | Omzet | ROAS | ex-btw | Freq 30d |
|---|---|---|---|---|---|---|
| SIT_apology_problem_UK (120252722984160354) | €247,01 | 21 | €370,46 | 1,50 | 1,25 | 2,24 |
| 2026-11-27_SIT_DE_1_sweetest (120252604483630354) | €409,89 | 37 | €603,72 | 1,47 | 1,24 | 2,47 |
| 2026-12-02_NL_compare_bestevriend (120252679460430354) | €157,60 | 16 | €253,87 | 1,61 | 1,33 | 2,24 |
Kansrijk (onder €60): SIT_reddit_letssee_UK €26,80 / 8 / 5,00; BF_chat_lovemeter_UK €20,09 / 4 / 4,18; talking stage als geheel €186 / 13 / 1,35 (maar verspreid, geen ad boven €81).
Alle drie de winnaars slijten (frequentie boven 2,0).

## 3. Concurrenten: welke invalshoeken schalen (Ad Library, 21-12)
What Brandon Thinks is nog steeds de enige die echt schaalt. Brian (Let Brian Cook The Chat) heeft ~10 ads sinds 9 dec (12 dagen: nog geen bewijs), maar maakt nieuwe kopieën van één invalshoek (zie A).

| Invalshoek | Brandon-bewijs (Library-ID, start, plek) | Ook bij | Door ons getest? |
|---|---|---|---|
| **A. "Ik dacht dat hij/mijn ex het probleem was. Ik was het."** | NL **#1**: 1201271555561546 (14 nov, 37 dagen; titel met eigen naam + "slechterik" + percentage, ex). DE **#2**: 1879420656823128 (19 nov, "mein Ex wär toxisch. Tja… ich war's"). GB: 2213227282949564 (IT, 14 nov, "il problema era Marta. Marta sono io"), 1455309496032063 (21 nov, "She was the villain", huwelijk), 2199907523950469 (11 dec, "wie is de toxische"), KR 1668366141439950 (3 dec, "de vermijder was ik") | Brian: 1901919464497845 (9 dec) + nieuwe kopie 1817724129452436 (17 dec), "uploaded my chat with my ex to prove he was the problem". Site: bijwerking #1 | Ja: UK situationship-winnaar (1,50). Ex-versie: NL compare-ex 1,10 (€93), UK/US notitielijst 0,68/0,78 (dun). **NL situationship-versie nooit live** |
| **B. "Gewoon vrienden?"** | NL 2673086309831513 (29 nov, #8); GB 1506098604697928 (21 nov, beste vriend weet van crush; "Just friends? The chat has an opinion."); GB 1507119671333275 ("Matteo wants you. 58% sure", maar 22 uur actief); DE beste-vriend-ad (ID afgeschermd in de pagina) | – | Ja: NL-winnaar 1,61; US 0,66–0,88; UK 0,81; DE €59 / 1,35 (kansrijk) |
| **C. Situationship: "wat zijn we?" / te lange kennismakingsfase** | DE 1157186270006600 (28 nov, #5, "Kennenlernphase. Seit 7 Monaten… 58-mal 'wir'"); DE 1161558003433374 (14 nov, "14 Monate Kennenlernphase. Eine Probezeit dauert sechs."); NL 1529916242297846 (15 nov, #7); NL 1359604422849120 (14 nov, "Bram is mijn scharrel. Al 2 jaar.") | – | Ja: letssee/label 1,13 overall; "we"-telling verloor (0) |
| **D. Talking stage: "is hij echt geïnteresseerd?"** | GB 2723518671414201 (14 nov, 37 dagen, "31 follow-up questions… he isn't playing it cool. He's nervous."); GB 1937725347240077 (14 nov, man-versie "haha after 4 hours… she asked 31 questions") | – | Ja, verspreid: €186, 13 orders, 1,35. Nooit als één concept met 4–6 looks |
| **E. Wie is er meer verliefd / wie viel eerst** | GB-account, ZH 1020130764442708 en KR 1171583805334156 (14 nov, 37 dagen; "93%") | – | Nauwelijks: lovemeter-ads samen ~€75, 5 orders |
| **F. De ruzie die steeds terugkomt (stel)** | NL 1132361036266437 (29 nov, #10), DE 1181084074263815 (30 nov) | GB PT "Tô exagerando?" 4114866455482552 | **Nooit** |
| **G. Ex appt weer, precies als jij stil bent** | DE 1473830608047766 (15 nov, 36 dagen, "Acht Monate nach der Trennung schreibt er immer noch. Immer dann, wenn ich ein paar Tage still war."); NL 4665176373759384 en DE 1489393476650670 (29 nov, "dat ene appje van je ex twintig keer gelezen"); GB PT 1164567922755184 (29 nov, "oi sumida" om 1:47) | – | Half: ex-traum (5 van 5 keer "van je gedroomd" na ruzie met nieuwe vriend) DE €33 / 3 / 1,64, UK en AT 0 |
| H. Moeite: "dag 5 sinds ik niet meer als eerste app" | NL #4 4558427344445132, DE **#1** 2379898742824681 (beide 10 dec, **11 dagen**) | – | Ja: effort verloor (€87, 1 order) |
| I. Groeps-/familieapp met titels | NL #2/#3 2089801101738863, 1185611427154192 (29 nov); DE 1171096435373725 | – | Gedeeltelijk; groep/familie = 8 orders |
| J. Helderziende/kaartlegster | NL 1488323796761537, DE 1447586264199645 (29 nov) | – | Ja: UK psychic €28,84, 1 order, 0,42 |
| K. Vreemdgaan vermoeden / zijn telefoon | DE 1835443404253375 (15 nov), NL 1778073263456367 (15 nov) | – | Nee |
| L. Lange relatie: "10 jaar in één tabel" / leeg nest / "jullie praten alleen nog over rekeningen" | GB 1447080813614772 (15 nov), NL 1671947741178300 (15 nov), GB PT 1178879011139505 (29 nov) | – | Ja, zwak: relatie €76 / 0,63; DE 4 Jahre €25 / 0,68 |
| M. Terug naar je ex? | DE 2216410102623513 (19 nov) | – | Nee |

**Nooit door ons getest (met tractie)**: F (terugkerende ruzie), de ex-versie van G als eigen concept, de NL-versie van A, en E als echt concept. Twee dingen bij Brandon die wij niet kunnen: "en daarna kun je me alles vragen" (bijna al zijn teksten) en "hij/zij stuurde mij het rapport" (deellink).

## 4. De toets per concept
Een concept past alleen als: (a) de persona koopt bij ons (of een directe buur), (b) de vraag alleen met de hele chat te beantwoorden is, (c) het antwoord een echt rapportonderdeel is, (d) de claim waar is, (e) er tractie is (eigen uitgave/orders, of een concurrent-ad 14+ dagen live met varianten/talen in UK/DE/NL).

## 5. TOP-8 (gerangschikt)

### 1. Situationship × "Ben jij het probleem?" → NL (en DE die al klaarstaat)
- **Persona**: zij, in een situationship, die de chat uploadt om te bewijzen dat het aan hem ligt.
- **Vraag**: "Ligt het echt aan hem, of aan mij?"
- **Rapportantwoord**: hoofdstuk "Are you the problem? Ollie's honest answer" (+ preview-vraag "Who's more to blame for the fights? 60% to 40%").
- **Waarom het past**: (a) situationship = grootste koperspersona (123 orders); (b) niemand kan dit uit zijn eigen herinnering halen, je ziet je eigen gedrag niet; (c) echt hoofdstuk; (d) waar, mits het antwoord achtergehouden wordt; (e) eigen UK-winnaar €247,01 / 21 orders / 1,50 (ex-btw 1,25), plus Brandon NL #1 (37 dagen) en DE #2 (32 dagen) op precies deze invalshoek, en Brian kopieert hem. De site noemt hem zelf als bijwerking #1.
- **Land**: NL (nooit live, de vertaling ligt als concept klaar: SIT_apology_problem_NL_2026-12-21). DE staat al in draft.
- **Beste bewezen look**: onze eigen korte excuusbrief (1-op-1). Voor de opvolgerset in NL: Brandon NL #1 1201271555561546 (verhaal "titel met mijn naam en 'slechterik' en een percentage") als vorm K (foto + lang verhaal).
- **Niet claimen**: dat Ollie een schuldpercentage op het hele rapport zet of een "slechterik"-titel geeft (dat is Brandon); dat je Ollie daarna dingen kunt vragen; het antwoord zelf.
- **Soort**: vertaling van een winnaar (kringloop-bron 2).

### 2. Beste vriend × "Gewoon vrienden?" → DE
- **Persona**: zij en haar jongensbeste vriend ("we zijn gewoon vrienden").
- **Vraag**: "Is hij echt alleen een vriend?"
- **Rapportantwoord**: "How into each other are you?" (reactietijd), "Who's more in love?" (love meter), "What [naam] tried to tell you" (hints gegeven/gezien). De winnaarbevindingen (3 min reactietijd al zes jaar, 41× "my person", berichten halveren als zij datet, 9 van 10 hints) vallen daaronder.
- **Waarom**: (a) 69 orders en 41 van de 46 kopers kiezen "romantic"; (b) patroon over jaren, niet zichtbaar in één bericht; (c) ja; (d) ja; (e) NL-winnaar €157,60 / 16 / 1,61 (ex-btw 1,33); DE-beste-vriend-ads €59 / 6 orders / 1,35 (kansrijk); Brandon B in NL (2673086309831513, 22 dagen) en GB (1506098604697928, 30 dagen).
- **Land**: DE (winnaar nooit 1-op-1 vertaald). Niet de US (0,66–0,88 verloren), UK twijfel (0,81 op €149).
- **Look**: de NL-compare-kaart 1-op-1. Let op zelfkeuring 3: het compare-sjabloon kreeg in DE €1,28 met een situationship-bevinding. Andere persona, maar meld het.
- **Niet claimen**: "Brandon/Ollie weet het 100%"; een uitspraak namens de vriend.
- **Soort**: vertaling van een winnaar.

### 3. Situationship × "Hij is alleen lief als ik afstand neem" → DE-opvolgers (niet NL)
- **Vraag**: "Waarom is hij ineens lief als ik even niks laat horen?"
- **Rapportantwoord**: affection curve (pieken en dalen per week), "What [naam]'s texts really mean".
- **Waarom**: (a) ja; (b) ja, je ziet het pas als je alle lieve berichten naast je eigen stiltes legt; (c) ja (de curve; het getal "10 van 10" is een voorbeeld); (d) ja; (e) DE-winnaar €409,89 / 37 / 1,47 (ex-btw 1,24), freq 2,47 = versleten. Brandon heeft dezelfde dynamiek als ex-verhaal in DE (1473830608047766, 36 dagen).
- **Land**: DE (opvolgers staan in draft). **Niet NL**: NL-vertaling €92,80 / 3 / 0,65.
- **Look**: de opvolgerlooks die al gekeurd worden; geen nieuwe nodig.
- **Niet claimen**: "Ollie zegt dat hij bang is je kwijt te raken" als vaststaand feit over de man zonder chatvoorbeeld; geen live-Ollie-chat (askollie staat terecht op pauze).
- **Soort**: opvolger van een versleten winnaar.

### 4. Talking stage × "Vindt hij me echt leuk?" → UK, als één concept
- **Persona**: zij, een paar weken aan het praten met een jongen, geen idee of hij het meent.
- **Vraag**: "Is hij geïnteresseerd of gewoon beleefd?"
- **Rapportantwoord**: "How into each other are you?" (interest score + reactietijd), "Who chases whom" (preview-visual), "What you are, according to the chat" (talking/situationship/exclusive).
- **Waarom**: (a) talking stage UK €186 / 13 orders / 1,35 (ex-btw 1,12), beste ROAS van alle personas, maar verspreid over 12 ads (geen enkele boven €81: TALK_card_nopressure €81 / 5 / 1,18); (b) ja; (c) ja; (d) ja; (e) Brandon GB 2723518671414201 (14 nov, 37 dagen) en DE 1161558003433374 / 1157186270006600 (Kennenlernphase, 14 en 28 nov).
- **Land**: UK.
- **Look**: Brandon's EN single "31 follow-up questions" (2723518671414201) is een donkere iMessage + Brandon-kaart; **dat sjabloon kreeg bij ons in UK bijna niets** (TALK_chat_followup €1,90) en donker WA/iMessage verloor (zelfkeuring 3). Dus de woorden/invalshoek van die ad, maar in een look die in UK wél uitgave kreeg (korte brief of reddit-post).
- **Niet claimen**: dat het rapport "vervolgvragen" apart telt (niet als onderdeel vastgelegd); gebruik reactietijd/interesse.
- **Soort**: bewezen vorm voor een andere persona (kringloop-bron 4); bundelt kansrijke losse ads tot één concept. Geen opvolger.

### 5. Ex × "Ik gaf mijn ex jarenlang de schuld" → NL
- **Persona**: zij (of hij), uit elkaar, vertelt al jaren dat het aan de ex lag.
- **Vraag**: "Lag het echt aan hem?"
- **Rapportantwoord**: "Are you the problem? Ollie's honest answer", "The misunderstanding that quietly drove you apart" (#1 finding), "The moment things started to change".
- **Waarom**: (a) **zwak punt**: ex verliest bij ons overal (0,64 overall), maar de enige ex-ad boven break-even-buurt is juist de schuldvraag in NL (EX_compare_ex_NL €92,65 / 7 / 1,10); (b) ja; (c) ja; (d) ja; (e) sterkste concurrentbewijs van allemaal: Brandon NL #1 (1201271555561546, 37 dagen) en DE #2 (1879420656823128, 32 dagen), beide ex-versie, plus IT/GB.
- **Land**: NL.
- **Look**: Brandon NL #1 (K: foto + lang verhaal in de tekst boven).
- **Niet claimen**: dat Ollie zegt of je terug moet (dat is Brandon's vraagfunctie); een schuldpercentage als titel.
- **Soort**: bewezen invalshoek (A) voor een andere persona. Eerlijk: dit gaat tegen onze eigen ex-data in. Alleen testen naast nummer 1, nooit in dezelfde set.

### 6. Situationship × "Wie is er meer verliefd?" → UK
- **Vraag**: "Wie van ons twee is er verder in?"
- **Rapportantwoord**: "Who's more in love?" (love meter, percentage per persoon), preview-visual #2 en hoofdstuk 1.
- **Waarom**: (a) ja; (b) ja; (c) ja, het grootste preview-onderdeel; (d) ja; (e) eigen: BF_chat_lovemeter_UK €20,09 / 4 / 4,18, BF_DE_4_lovemeter €14,80 / 1; maar de LR-lovemeters (lange relatie) haalden €0 op ~€40. Kringloop: "nooit eerlijk getest". Brandon: alleen in het GB-account in ZH/KR (37 dagen), niet in EN/NL/DE. Bewijs is dus dun.
- **Land**: UK.
- **Look**: onze reddit-post (de UK reddit letssee bevatte al "wie is meer verliefd"; €26,80 / 8 / 5,00).
- **Niet claimen**: dat Ollie zegt wat de ander "echt voelt"; het is een telling uit de chat.
- **Soort**: nieuw concept (het "1 op de 5"-slot).

### 7. Stel × "De ruzie die steeds terugkomt" → NL
- **Persona**: vaste relatie, steeds dezelfde ruzie.
- **Vraag**: "Waar gaat onze ruzie eigenlijk over?"
- **Rapportantwoord**: hoofdstuk "What you're really fighting about" en "The misunderstanding that quietly drove you apart".
- **Waarom**: (a) half: "partner" staat in de quiz en lange chats kopen (mediaan 4.039 berichten), maar onze relatie-ads verloren (€76 / 0,63; DE 4 Jahre €25 / 0,68); (b) ja, precies wat je van binnenuit niet ziet; (c) ja, letterlijk een hoofdstuk; (d) ja; (e) Brandon NL 1132361036266437 (22 dagen) en DE 1181084074263815 (21 dagen). Wij hebben deze invalshoek nooit gedraaid.
- **Land**: NL.
- **Look**: Brandon's eigen versie is vorm D (chat mét de AI) en **die mag niet** (Ollie heeft geen chat). Dus alleen zijn tekst/invalshoek in een eigen bewezen look (NL-compare of K).
- **Niet claimen**: dat je het samen met Ollie bespreekt; dat Ollie therapie geeft (site: "Ollie is not a therapist").
- **Soort**: nieuw concept.

### 8. Ex × "Hij appt nog steeds, precies als ik stil ben" → DE
- **Vraag**: "Waarom appt mijn ex steeds als ik net verder wil?"
- **Rapportantwoord**: affection curve, "What [naam]'s texts really mean". Inhoudelijk dezelfde bevinding als de DE-winnaar sweetest, nu bij de ex.
- **Waarom**: (a) zwak (ex verliest; DE-ex 0,24); (b) ja; (c) ja; (d) ja; (e) Brandon DE 1473830608047766 (36 dagen) en het "twintig keer gelezen"-ex-appje in NL en DE (22 dagen); eigen: DE ex-traum €33 / 3 / 1,64 (dun).
- **Land**: DE, omdat de bevinding daar al won.
- **Look**: Brandon DE 1473830608047766 (vorm opzoeken vóór bouwen; ik heb alleen de tekst gelezen).
- **Niet claimen**: dat Ollie zegt of je moet reageren of teruggaan.
- **Soort**: bewezen bevinding voor een andere persona (kringloop-bron 4).

## 6. Lijkt aantrekkelijk, maar valt af
| Concept | Waarom niet |
|---|---|
| Groeps-/familieapp met titels voor iedereen (Brandon NL #2/#3, groot bereik) | (a) groep + familie + werk = 10 van 406 orders. De groepsfunctie bestaat wel (awards), maar die koper hebben wij niet |
| Foto-cover + chat mét de AI (Brandon DE #1/vorm D) | (d) Ollie heeft geen chat- of vraagfunctie (foutenlog 23) |
| "Hij/zij stuurde mij het rapport" / "lees het samen" (Brandon-stellen) | (d) geen deellink; delen kan alleen zelf (screenshot). "Ollie stuurt nooit iets naar de ander" |
| "Dag 5 sinds ik niet meer als eerste app" (Brandon DE #1, NL #4) | (e) pas 11 dagen live; eigen effort-ads €87 / 1 order; kringloop: geen tellingen die ze zelf al ziet. Volgen, over 3 dagen opnieuw kijken |
| Ex: "moet ik terug?" (DE 2216410102623513) | (a) ex verliest; (d) het antwoord hangt bij Brandon aan "vraag het me daarna" |
| Vreemdgaan / zijn telefoon (DE 1835443404253375, NL 1778073263456367) | Iemands chat zonder toestemming lezen; past niet bij "alleen ware claims" en ons privacyverhaal; niet doen |
| Helderziende / kaartlegster (NL/DE 29 nov) | Eigen UK-test €28,84 / 1 / 0,42; persona klopt, maar eigen bewijs negatief |
| Timing nacht/dag, reactietijd als hoofdbevinding | Eigen verlies: €246 / 8 / 0,45; verloor ook rechtstreeks van sweetest in DE |
| "Wrapped / year in review" (Brian) | (e) 12 dagen; (c) geen jaaroverzicht in het rapport |
| Baas/werkchat "nog op kantoor? x" (11 dec) | (e) 10 dagen; (a) werk = 2 orders |
| Lange relatie "10 jaar in één tabel" / leeg nest | (e) eigen relatie-ads verloren (€76 / 0,63); een reactietijdtabel is bovendien iets wat je half zelf ziet |
| Algemene waarschuwing, notitielijst, oude lange excuusbrief | Kringloop: niet meer bouwen (verloren op honderden euro's) |

## 7. Perdriau-toets en zwakste punten
- Regel (perdriau-onderzoek §3/§4): "Opschalen doe je met het concept, niet met de advertentie… wissel één pijler: zelfde probleem-vorm voor een andere persona." Nummer 1–3 zijn winnaar → nieuw land of opvolger; 4, 5 en 8 wisselen één pijler (persona) van een bewezen invalshoek; 6 en 7 zijn nieuw. Dat is 2 van de 8 nieuw, binnen 1 op de 5 per testronde als er per keer hooguit één nieuwe bij zit.
- Tegenproef: beslis ik op uitgave? Ja waar mogelijk; maar talking stage (4) en love meter (6) rusten op kleine bedragen per ad. Zwakste punt in de lijst: 5 en 8 gaan tegen onze eigen ex-cijfers in en leunen bijna alleen op Brandon. Zet ze pas in als 1–3 lopen.
- Maximaal 3 testsets (per land of account, nog steeds niet door Ivar vastgelegd): deze lijst is een wachtrij, geen plan om alles tegelijk te starten.

## 8. Twijfels
- Shopify kent alleen "romantic", niet situationship/partner/ex/crush. Persona per koper komt alleen uit de eerste-klik-ad; 37% van de orders heeft geen ad-id.
- 21-12 is nog niet compleet in Meta.
- De invalshoek-tabel (2.3) is een indeling op trefwoorden; grensgevallen kunnen verschuiven.
- De 33% herhaalaankopen: ik weet niet of `_first_ad_id` bij een tweede order de eerste ad van de klant blijft (lijkt zo); als ja, dan tellen winnaar-ads ook tweede rapporten mee.
- Het rapport zelf staat niet op de site; de lijst rapportonderdelen is van 17 nov. Of hoofdstuktitels in NL/DE zo heten, is niet gecontroleerd (de quiz/rapport laadt alleen met JavaScript).
- De 4,7 sterren staan niet op de site.
- Ad Library-volgorde is vertoningen, geen omzet. Eén DE- en één NL-ID kwamen afgeschermd door de pagina en zijn niet genoemd.
- TALK_compare_talking_UK kreeg 3 orders op €0,96: late toewijzing, het telt mee in de talking-stage-som maar zegt weinig.

# Video's van concurrenten (bijgehouden door video-agent 2)

Stand 24-12-2026, 12:50 (run 3; run 2 was 23-12 13:00; eerste versie 22-12 18:30). Nieuw in run 3: hoofdstuk 1 (AdWhispr als bron), 3c, 5b, en de regels in 2, 4, 6 en 7 met "24-12". Bron is het projectdocument claude/video-concurrenten.md; kopie in de repo onder concurrenten/. Opdracht: claude/agent-video-opdracht.md. Wachtrij: claude/namaak-lijst-brandon-ai-en.md (van agent 1). Statics van concurrenten staan in claude/concurrent-ads-tracker.md en claude/nagemaakt-register.md; dit document gaat alleen over video.

## 1. Hoe ik meet, en wat vandaag niet kon
- **Bereik (EU en VK) staat alleen in de Ad Library zelf** ("Transparantie per locatie"), en die is alleen te openen met Chrome op Ivars pc. Deze run draaide in de cloud zonder pc: **bereik niet gemeten op 22-12 (avond)**. De laatste echte meting is die van agent 1 van 22-12 ±14:15 (zie de wachtrij).
- **De Meta-tool ads_library_search** geeft per ad alleen: ID, pagina, kop onder de ad, startdatum en of hij actief is. Geen bereik, geen versies, geen beeld, geen sortering op vertoningen, hooguit 50 ads (nieuwste eerst). Wat ik er wel mee kan: nagaan of een ad nog loopt, sinds wanneer, en hoeveel actieve ads van een pagina op een zoekzin passen (een ruwe maat voor golven).
- Zoeken op trefwoord over alle adverteerders heen levert vooral ruis op (lees-apps, korte drama's). Nieuwe adverteerders vinden lukt alleen goed in de Ad Library zelf.
- **Hoe de zoekfunctie telt (uitgezocht 23-12).** De tool zoekt in de tekst boven en onder de ad, niet in de tekst in de video. Hij zoekt op losse woorden die allemaal moeten voorkomen, niet op de exacte zin; aanhalingstekens veranderen niets (zelfde uitkomst met en zonder). Een onzinzoekopdracht geeft 0, dus er wordt wel echt gefilterd. Gevolg: een korte zin telt te veel mee. Gebruik de hele zin (zes woorden of meer) en lees het aantal als bovengrens. Het landfilter telt alleen ads die in dat land bereik hadden; zonder land krijg je alles. Vergelijk dus alleen tellingen met hetzelfde filter.
- Een ad op library-ID opzoeken kan niet. Wel: zoeken binnen de pagina op de eerste zin van de tekst boven de ad; staat de ad in de uitkomst, dan is hij actief en zie je de startdatum en de kop.
- **AdWhispr (nieuw, 24-12; werkt vanuit de cloud).** De koppeling AdWhispr volgt een deel van de ads van een merk: van What Brandon Thinks 100 van de ±2.400 actieve ads (47 video's), van BetterMe: Mental Health 340, van Paired 57. Per ad geeft hij de volledige tekst boven de ad, de kop, het aantal dagen dat hij loopt en of hij actief is. Geen bereik, geen rang, geen library-ID. Breeze ("From trauma freeze to inner peace") wordt niet gevolgd; toevoegen kan met add_brand (page-ID 125204970673643), maar dat is een wijziging in Ivars AdWhispr-account en doe ik alleen na zijn ja. De video's en thumbnails van AdWhispr staan op een adres dat vanuit de cloud-werkmap is geblokkeerd (eenmaal geprobeerd, niet omzeild): beeld dus niet bekeken. De "performance score" van AdWhispr is een eigen schatting van die tool en geen meting; ik gebruik hem niet.
- Gethookd: de koppeling moet opnieuw verbonden worden (24-12); niet gebruikt.
- Download van een origineel kan alleen via Chrome op de pc. In de repo staan nu: 18 AI-video's van Brandon (concurrenten/brandon-ai-videos-2026-12-21/) en het origineel van "haha" (video/namaak/v3-haha/ref/).

## 2. Wie ik volg
| Adverteerder | Page-ID | Waarom | Actief 22-12 (tool, land GB) |
|---|---|---|---|
| What Brandon Thinks | 1173578719177352 | zelfde product (agent 1 onderzoekt Brandon; ik houd de video-regels hier bij) | 2.018 ads (NL: 1.701) |
| From trauma freeze to inner peace (Breeze) | 125204970673643 | quiz-funnel trauma en relatie, zelfde publiek, schaalt hard met clips van echte stellen | 83 ads in GB. 23-12 zonder landfilter: 686 actief; de 50 nieuwste zijn alle 50 van 23-12 (Breeze zet er dus minstens 50 per dag bij) |
| BetterMe: Mental Health | 119863333184039 | relatie-quiz met AI-animaties, schaalt hard | 803 ads in GB |
| Paired | 107665994137268 | stellen-app (één vraag per dag), zelfde publiek "vaste relatie"; nieuw gevonden 24-12 via AdWhispr | 57 actieve ads; 4 video's, de oudste loopt 144 dagen ("#1 Couples App", creator-beeld), daarna 73 dagen ("I thought I knew everything about my partner, I was so wrong."). Beeld niet bekeken, bereik niet gemeten |
| Chat Read Insights | 1505364682665497 | zelfde product, klein | **24-12: 0 actieve ads** (gisteren nog 1). 23-12: 32 ads gestart tussen 19 en 21-12 (Engels en Frans; koppen "He swore nothing had changed.", "Am I overreacting, or did he change?", "The real story is still in your chat.", "What your messages actually say 💀"), waarvan nog 1 actief (1483892427186285, "What your WhatsApp chat really says"). Test dus kort en zet bijna alles weer uit. Beeld niet bekeken |
| Said and Meant | 1588336307689369 | nieuw gezien 22-12, naam wijst op tekst-uitleg | 23-12: 6 ads gestart op 21 en 22-12, 0 actief. Na een dag gestopt; niet verder volgen tenzij hij terugkomt |
| Sasha Spills / Heart or Lies | 1406207619247283 / 1391750247364983 | directe concurrenten, klein (27-11) | niet opnieuw bekeken |
| Maya Bennett, EFAQ, Omna | 1008609722334729 / 715560094972326 / 723219100868552 | quiz-adverteerders met honderden ads (27-11) | video's nog niet bekeken |

## 3. What Brandon Thinks: video's
Bron: claude/brandon-ai-videos-2026-12-21.md (alle 18 AI-video's met opbouw), de bereikcheck in de wachtrij en mijn controle van 22-12 avond (alleen actief of niet).

| Library-ID | Taal | Live sinds | Bereik EU / VK (meetdatum) | Vorm | Persona en invalshoek | Hook (letterlijk) | Audio | Status bij ons |
|---|---|---|---|---|---|---|---|---|
| 1937725347240077 | EN | 14-11 | 219.632 / 61.896 (22-12 ±15:10; +7.253 in een dag) | chat op B-roll (regenrit), 1:06 | man, onzeker over haar antwoord; vrienden oordelen | "she replied haha after 4 hours, am i cooked" | muziek + voorgelezen berichten | NAGEMAAKT: video 3 (v4). 22-12 avond: actief; tweede versie 2733761293710621 loopt sinds 7-12 |
| 1429752535811389 | EN | 14-11 | 102.376 / 104.537 (22-12; +3.685) | meme met filmfragment, 0:25 | man, zelfspot | "Me trading my privacy, my dignity, and my girlfriend's trust for a 6-page breakdown of our relationship" | alleen muziek | NAGEMAAKT: video 2 (eigen AI-generaal, geen filmbeeld) |
| 1193876819725824 | EN | 13-12 | 48.589 / 41.713 (22-12; +8.671) | villain-meme AI-portret, 0:29 | man, "wie is de toxische" | "Me exporting 187,412 encrypted messages with my girlfriend just to hear an AI say I'm the toxic one." | alleen muziek | NAGEMAAKT: video 1 (v2) |
| 1113559384847421 | EN | 28-11 | 32.129 / 19.641 (22-12; +2.890) | AI-groepsshot + gefilmde laptop, 0:51 | vriendengroep, roast | "this is going to ruin so many friendships" | niet uitgeschreven | ON HOLD (laptopdeel moet echt gefilmd) |
| 1602005865013873 | NL | 14-11 | 35.517 / 116 (21-12; verschil niet gemeten) | AI-vrouw op kantoor + rapportpagina's met haar reacties, 0:21 | vrouw in vaste relatie; positieve twist | "Mijn vriend stuurde me dit en ik ben meteen naar huis gegaan" | alleen muziek (uitgeschreven 22-12: geen spraak) | **NAGEMAAKT door de hoofdchat: video 10** (Engels, v2 van 22-12 ±21:50, wacht op Ivars oordeel; zie claude/namaak-hoofdchat-2026-12-22.md). Was mijn voorstel van 22-12 (zie 5). 23-12: actief, 39 dagen; nog steeds geen Engelse versie bij Brandon (gezocht op "went straight home": 0) |
| 1484274403768407 | KR | 14-11 | 5.092 / 1.328 (21-12); plek 9 wereldwijd op vertoningen | zelfde concept, 0:26 | idem | (Koreaans) | muziek, ander nummer dan NL | bron van het kantoor-concept; niet onze taal |
| 2155755778385971 | ZH | 14-11 | 1.001 / 828 (21-12); plek 58 | zelfde concept, 0:21 | idem | (Chinees) | muziek | niet onze taal |
| 1129902913137667 | EN | onbekend | niet gemeten | chat op B-roll, regen op de voorruit | onbekend (niet uitgeschreven) | onbekend | onbekend | kandidaat; zelfde vorm als video 3, dus pas zinvol als video 3 draait en werkt. Origineel niet in de repo |
| 1144390148501071 | EN | 11-12 | niet gemeten | chat op B-roll, treinraam | "boss texted 10:40pm" (werk, geen liefde) | kop onder de ad: "The small polite smiley" | onbekend | NAGEMAAKT door de hoofdchat (video 7, 22-12; bereik 12.345 EU+VK, rang 142). 22-12 actief, 3 ads met deze kop (11 en 12-12) en 3 met "'hope ur good' is not about you" (11 tot 14-12) = Brandon zet er golven achter; maar de persoon (baas) is niet onze koper |
| 3765341986963025 | EN | 18-11 | 8.861 / 12.905 (22-12; +77) | sfeershot regen, 0:10 | huwelijk | "9 years married. He's never said it. He waits downstairs with an umbrella." | muziek | AFGEWEZEN: bereik staat stil |
| 1435470395022851 | EN | 13-12 | 1.115 / 1.604 (22-12; 0) | villain-meme vrouwelijke officier | ex, "I'm over him" | "Me trading my privacy, my dignity, and 2 years of pretending I'm over him…" | muziek | AFGEWEZEN: bereik staat stil |
| 1481794543930805 / 29424047250541157 | DE | 11-12 / 28-11 | 34.564 / 181 en 76.702 / 75 (21-12) | villain-meme / groepschat | situationship / vriendengroep | "8 Monate gemischte Signale…" / "Das wird so viele Freundschaften zerstören" | muziek | wacht: eerst de Engelse versies; daarna Duits |
| 1173487855216273 | EN | 21-11 | niet gemeten (7-12: plek 5 op vertoningen) | creator-video, man | man met ex | "I deleted her number but then did this!" | gesproken | echte creator: voor de outreach-agent |
| 1455309496032063 | EN | 21-11 | niet gemeten (7-12: plek 24) | creator-video, vrouw | getrouwd; "ik ben de slechterik" | "trying to save our marriage and turns out I am the bad guy" | gesproken | echte creator: voor de outreach-agent. 22-12: actief |
| 1507119671333275 | EN | ? | niet gemeten (7-12: plek 22) | creator-video | beste vriend | "My guy best friend wants to crack me" | gesproken | al nagemaakt als UGC (zie claude/brandon-ugc-top3-2026-11-28.md) |

Nieuw bij Brandon, alleen noteren (2 dagen oud, dus nog geen kandidaat): op 20-12 gestart in ±12 talen, 3 Engelse ads per kop: "Who likes who more? Almost a tie", "Is he hiding something? His texts say yes", "'We're not serious.' His texts disagree" (ook NL: "'Het is niks serieus.' Zijn appjes zeggen wat anders"), "Who's carrying this relationship?" (NL: "Wie trekt hier de kar?"). Video of static is niet te zien met de tool. Volgende meting met de pc: beeld en bereik.

### 3b. Bronnen van de video's die de hoofdchat op 22 en 23-12 namaakte (controle 23-12 ±12:45)
Ivar maakte in de hoofdchat video 4 tot en met 21 (zie claude/namaak-hoofdchat-2026-12-22.md). Rang en bereik komen uit dat document (Ad Library op Ivars pc, 22-12). Van de meeste is het bereik niet gemeten. Wat ik vandaag zonder pc kon nagaan is alleen: loopt het origineel nog, sinds wanneer, en met welke kop.

| Library-ID | Taal | Hook in beeld (letterlijk, van het origineel in de repo) | Live sinds | Actief 23-12 | Kop onder de ad | Bij ons |
|---|---|---|---|---|---|---|
| 1676838027516324 | EN | "Me trading my privacy, my dignity, and 2 years of pretending I'm over him…" | 13-12 | niet nagegaan | – | video 4 (Ivar: "Top") |
| 2213227282949564 | IT | "7 anni a dare la colpa al mio ex e SOLO ADESSO scopro questo 😭😭😭" | 14-11 | ja (39 dagen) | "7 anni a dare la colpa al mio ex" | video 11 |
| 2879630295741220 | IT | "POV: 'non stiamo insieme', ma ci sentiamo ogni giorno 😭" (11 s) | 14-11 | ja (39 dagen) | "'Non stiamo insieme', ma ci sentiamo" | nog niet gemaakt (rang 28; tweede helft is een gefilmd scherm) |
| 1613969136699065 | FR | "Il n'est « pas prêt pour une relation »." | 19-11 | ja (34 dagen) | "Le rendez-vous de 23 h" | video 12 |
| 4276828782523146 | FR | "Toutes mes copines disent que c'était un connard." | 19-11 | ja (34 dagen) | "Des pavés, des « ok » et un point final" | video 14 |
| 1118899037721322 | FR | "Tout le monde m'a dit de le quitter. Je suis restée." | 19-11 | ja (34 dagen) | "Un mur, une cafetière et six ans de « j'arrive »" | video 19 |
| 1016239014869804 | PT | (vrouw met krullen, wang op de vuist) | 19-11 | ja (34 dagen) | "Pedi a prova. Veio a sentença." | video 18 |
| 4565808940351805 | EN | "Everyone says never go back to your ex. I'm going back. Here is why:" | 19-11 | ja (34 dagen) | "The dosa place" | video 20 (de enige met een Engels origineel in deze reeks) |
| 1411950410743326 | IT | (creator met haarband en snoepveter) | onbekend | niet gevonden met zoeken op woorden uit de hook; zegt niets over actief of niet | – | video 21 |
| 1132815422801729, 1473291268092402, 29130912809895075 (JP), 995748156386227 (KR), 2354966422008273 (PT, "day 5") | JP/KR/PT | zie het document van de hoofdchat | niet nagegaan | niet nagegaan (zoeken op Japanse en Koreaanse woorden is niet betrouwbaar) | – | video 13, 15, 16, 17, 9 |

Wat dit zegt en wat niet:
- Alle gevonden bronnen komen uit twee lanceringen van Brandon (14-11 en 19-11) en lopen na 34 tot 39 dagen nog. Dat is geen sterk bewijs: Brandon heeft 2.027 actieve ads in GB en zet weinig uit. Het sterke bewijs is de rang op vertoningen die de hoofdchat mat; het bereik in EU en VK is van video 11 tot en met 21 niet gemeten.
- Brandon heeft in het Engels meer lopende ads op dezelfde invalshoek "ik gaf mijn ex de schuld, het lag aan mij": 1851562026187801 ("8 years blaming him. Then page 4.", sinds 15-11) en 1475478904691061 ("I blamed him for nine years. Page one said 'villain.' It meant me.", sinds 21-11). Vorm niet te zien met de tool. Bij de volgende meting met de pc bekijken: staan die hoger dan de Italiaanse en Japanse versies die nu vertaald zijn, dan is dat de betere bron voor de Engelse tekst.
- Brandons nieuwste 50 actieve ads in GB zijn op 23-12 nog steeds de batch van 20-12 (46 stuks) plus 4 van 15-12. Sinds 20-12 is er dus geen nieuwe batch bijgekomen, en de batch van 20-12 loopt na drie dagen nog.
- Perdriau-kanttekening voor de set-indeling (voor agent 1): video 11 tot en met 21 hebben één opbouw (gezicht 2 tot 5 seconden, dan chat, export, leeskaart, rapport). "Een ander gezicht bij dezelfde opbouw is verf." Elf sets van één video is dus geen elf concepten. Wat wel verschilt is persona en invalshoek: ex en eigen schuld (11, 15, 18), situationship of "niet klaar" (12), vrienden zeggen stop (14, 19), terug naar de ex (20), man over zijn vrouw of vriendin (13, 16), trouwen (17), jaloezie (21).

### 3c. Brandons langstlopende video-ads volgens AdWhispr (24-12 ±12:35; 47 actieve video's in de steekproef)
Wat dit is: een steekproef van 100 ads, niet de hele pagina, zonder bereik of rang. Wat het toevoegt: de volledige tekst boven de ad en de looptijd, vanuit de cloud. De koppeling met een library-ID heb ik gelegd op de hook en de startdatum; waar dat een gok is staat "waarschijnlijk".

| Dagen | Kop onder de ad | Eerste regel van de tekst boven de ad | Is bij ons |
|---|---|---|---|
| 41 | "She asked him 31 questions" | She replied "haha" after 4 hours. The group chat's verdict: cooked. | video 3 |
| 41 | "6 pages. Zero regrets." | Traded my privacy, my dignity, and my girlfriend's trust for a 6-page breakdown of our relationship. Worth it. | video 2 |
| 41 | "7 anni a dare la colpa al mio ex" / "Non stiamo insieme" / "Visualizzato da 3 giorni" (IT) | – | video 11 / 22 / niet gemaakt (rang 22 op 23-12) |
| 41 | (JP) "彼女から返事なし…" ; (KR) "남친이 이거 보내서 회사에서 조퇴함" | – | video 13 ; video 10 (KR-versie) |
| 41 | "3 weeks silent. 1 bot. 1 honest answer" | POV: he ghosts you so you do THIS 😅🤯 | niet gemaakt (2259970424569546, rang 20; creator met gefilmde laptop) |
| 41 | "Is he a red flag or actually trying?" | Not every situationship is a red flag in disguise. … Maybe the verdict isn't "run." Maybe it's "say yes." | niet gemaakt; pratende creator (vorm volgens AdWhispr, niet bekeken). Voor de outreach-agent |
| 40 | **"3 minutes vs 5 hours: 10 years in one table"** | I sent him the longest message of my life. He replied: "too long. tell me later". | **niet gemaakt**: 1447080813614772, rang 7 op 23-12; origineel staat in de repo; zie 5b |
| 40 | **"212 good mornings. Zero labels."** (creator-account no.eavesdropping) | He texts "good morning" every single day. He also says we're "just vibing". | niet gemaakt; waarschijnlijk 1292638986380993 ("Situationship dropped a new banger", rang 30 op 23-12, creator met gefilmde telefoon). Situationship, vrouw: onze eerste koper |
| 36 | "Le rendez-vous de 23 h" / "Des pavés, des « ok » et un point final" (FR) | – | video 12 / 14 |
| 34 | "He deleted her number. The chat was still there." | I deleted her number in January. | video 23 |
| 34 | "Her Best Friend Found Out About Her Crush. An AI Told Him." | 7:26 pm: "Can I ask you something?" 7:27 pm: "Do you have a crush on me?" 7:28 pm: "Brandon says 100%." | inhoud gebruikt in onze crush-emojis v4 (1506098604697928) |
| 34 | "Her husband sent her a report on their marriage. She was the villain." | I'm out here trying to save my marriage. | niet gemaakt (1455309496032063, creator) |
| 34 | "How to Break No Contact Without Saying 'Hey'" | Rule one of breaking no contact: never send "hey." | niet gemaakt (2696257490890872, rang 25; creator, gefilmde tablet). Stap 4 is "Send him the link": Ollie heeft geen deellink |
| 34 | "Six breakups. Six comebacks. All on almost the same day." | Day 1: he leaves. Big speech. "I need to find myself." Day 9: he likes her story. Day 18: | niet gemaakt; library-ID onbekend. Aan/uit-relatie, vrouw. Invalshoek die wij nergens hebben: het patroon met een datum ("hij komt elke keer terug op dag 18") |
| 34 | "His Wedding Card Arrived the Same Week She Read Their Chat" ; "Her Brother Replied With One Word" (creator-account pookagumgum) | – | niet gemaakt; beide "ik gaf mijn ex de schuld" (zelfde invalshoek als video 11, 15, 18, 24) |
| 27 | **"Matteo wants you. 58% sure."** | My guy best friend replies to me in 3 minutes. His own mom waits 41. An AI noticed… | niet gemaakt; library-ID onbekend. Beste vriend, vrouw: onze best verkopende NL-persona, en die heeft bij ons geen enkele video |
| 27 | "Your ex left receipts." | Nine years later and you're still replaying how it ended? | niet gemaakt; korte tekst, vorm onbekend |
| 12–15 | "In my defence, it was a good otter" (EN, KR, PT) ; "Day 5" (ES, PT, ZH) | – | video 1 ; video 9 |

Wat hieruit volgt:
- Alle Engelse video-ads die in deze steekproef 34 dagen of langer lopen en met eigen bouw te maken zijn, hebben wij al, op drie na: "longest message" (5b), "212 good mornings" en "Six breakups". De rest is creator-werk.
- Brandon zet boven zijn video's een lang verhaal (150 tot 300 woorden) dat de video navertelt en eindigt met een rijtje "chats die mensen uploaden". Onze 13 live video-ads hebben één zin van ons vaste patroon. Dat is geen fout (het patroon is van onze winnende statics), maar wel een verschil met het origineel dat we niet getest hebben. Voor claude/ad-tekst-boven-en-onder.md: niet aan mij; staat in mijn logboek voor de andere agents.
- Brandon had op 24-12 12:30 nog steeds 2.027 actieve ads in GB; de 50 nieuwste zijn 47 van 20-12 en 3 van 15-12. Vier dagen geen nieuwe batch.

## 4. Andere adverteerders: video's
Bron: claude/concurrent-ads-tracker.md (laatste echte meting 7-12; daarna is niet meer gemeten) en mijn controle van 22-12 (tool).

| Adverteerder | Concept en hook | Library-ID's | Signaal | Vorm | Status bij ons |
|---|---|---|---|---|---|
| Breeze | Reactie-clip van een stel: "He doesn't know I saw his trauma results… and now I want to hug him all night"; omgekeerd "She doesn't know…" | 1419760932934404 (sinds 16-10), 2886263158422760, 1751608339658197, 1051740327326480 e.a. | 7-12: plek 5 met 13 versies, minstens negen nieuwe golven in een week. **22-12: 51 actieve ads passen op de zin "doesn't know I saw", waarvan 47 gestart tussen 16 en 22-12 (30 op 21-12).** Loopt dus ruim twee maanden en krijgt nog elke week nieuwe golven. Bereik niet gemeten. **Correctie 23-12:** de 51 is een bovengrens, want de tool zoekt op losse woorden. Op de hele zin ("doesn't know I saw his trauma results hug him all night") passen 11 actieve ads, alle 11 gestart op 20 en 21-12; op "She doesn't know I saw her" 27 (gestart 16 tot 23-12). Geen van de gevonden ads is ouder dan 16-12: Breeze laat dit concept niet in één ad doorlopen maar zet het elke week opnieuw in als nieuwe ads. Het concept loopt dus lang, de losse ad kort. Conclusie blijft: sterkste kandidaat buiten Brandon, bereik nog te meten | echt gefilmd stel (omhelzing, in bed, auto), één zin tekst erboven, 10 tot 20 s | **NIET nagemaakt (register Z-01). Sterkste kandidaat buiten Brandon.** Ollie-zin: "He doesn't know I saw what Ollie wrote about our chat… and now I want to hug him all night". Nodig: origineel downloaden (pc), en een bewegende clip van een stel (AI, ±35 credits, of een creator) |
| Breeze | "My reaction when this test showed how long I've been in survival mode…" (wazig beeld + tekst) | 2955593088157477, 2963338374023444, 1173472475105506 | 7-12: plek 12 en 16, golven met 8 tot 9 versies. 23-12: 42 actieve ads met "survival mode" (bovengrens), 30 gestart op 21-12 en één die al sinds 23-11 loopt (1911581746873602) | wazig sfeerbeeld + één zin | NIET (Z-04). Goedkoop; zin voor Ollie nog te bepalen ("…how long I've been the only one trying…") |
| Breeze | "Rare aesthetic: growing up with undiagnosed derealization" | 1492175412728646, 1452792353649208 | 7-12: plek 3 en 6, twaalf dagen in de top 7 | rustig sfeerbeeld + tekst | NIET (Z-03). Thema past niet 1-op-1; alleen de vorm |
| Breeze | Bekentenis-clip: "I thought I survived a narcissistic marriage. Turns out my husband was surviving me" | 1633004901220750 | 7-12: plek 79, geen doorbraak | vrouw alleen + tekst | NIET (Z-12). Volgen |
| BetterMe | AI-animatie van een stel met één ondertitelregel; parkbank "Are you mad at me?" | 1945394440203824, 1916867416356474, 996402686398320 (DE), 3802477286570263 | 7-12: nummer 1 van de pagina, vijf talen, batches van 13 versies | getekende/AI-animatie, 10 tot 30 s | NIET (M-01). Tweede kandidaat buiten Brandon; onze anime-video's zijn een verwante vorm |
| BetterMe | Figuurtjes in bed: "I loved my partner, but after every fight, I wanted to leave." | 1793186626143147, 1406006351533358 (NL, sinds 21-8) | 7-12: NL-versie plek 2, loopt vier maanden | schattige illustratie + één bekentenis | NIET (M-07). Goedkoop; NL-winnaar in onze taal |
| BetterMe | "Here's how I stopped reading into everything my boyfriend did…" | 1175435618149235 (BG) | 7-12: Engels weg, loopt in vertalingen | illustratie + tekst | NIET (M-06). Volgen |

Aanvulling 24-12 (AdWhispr, 14 actieve BetterMe-video's in de steekproef; beeld niet bekeken):
- De langstlopende zijn allemaal dezelfde ad in elf talen met kop "Take the test" en tekst "Your journey to feeling better starts here ✨": PT 145 dagen, NL 124 dagen ("Doe de test! 👉" / "Je reis naar een beter gevoel begint hier ✨"), SE 103, IT 102, JP 81, ES 75, KR 53, BG 39, DE 24, HE 18, HR 11. De NL-versie past op de datum van M-07 (1406006351533358, sinds 21-8 = 125 dagen): waarschijnlijk dezelfde ad, niet bewezen zonder beeld. BetterMe rolt deze dus nog steeds uit naar nieuwe talen (DE pas 24 dagen): sterker signaal dan ik had.
- Engels, 144 en 89 dagen: "Start Your 28-Day Reset" / "42-Day Reset" met de hechtingsstijl-tekst ("You need constant reassurance that your partner likes you…"), vorm animatie.
- Nieuw, 38 dagen: "Start Your 42-Day Plan", tekst "💭 Why does every conversation with your ex keep replaying, long after you want it to stop?" BetterMe adverteert nu dus ook op de ex die blijft malen. Dat is precies ons ex-pijnpunt ("Still wondering what went wrong?").
- Breeze hug-zin (hele zin): 24-12 nog 11 actief, gestart 20 en 21-12. Geen nieuwe golf sinds 21-12.

BetterMe en Breeze op 22-12: de 50 nieuwste actieve ads in GB zijn allemaal van 19 tot 21-12 (BetterMe "Start Your 42-Day Reset", Breeze "Discover Growth Beyond Trauma"). Welke scènes dat zijn is zonder beeld niet te zeggen.

## 5. Voorstel van 22-12: kantoor-concept (Brandon NL 1602005865013873)
**Stand 23-12: afgehandeld buiten mij om.** Ivar zei op 22-12 21:30 in de hoofdchat ja; de hoofdchat bouwde de Engelse versie als video 10 (v2, namen Jack en Emily, twee clips van 35 credits; map video/namaak/v10-office). Mijn regel in de wachtrij is vrijgegeven. Niet gebouwd: de Nederlandse versie, die de exacte en bewezen versie is (het origineel is Nederlands). Die kan uit dezelfde bouw als Ivar video 10 goedkeurt. Wat hieronder staat is de analyse van het origineel en blijft de referentie.

**Bewijs.** Loopt sinds 14-11 (39 dagen) en is op 22-12 nog actief. EU-bereik 35.517 op 21-12 (vrijwel alles Nederland); verschil met vandaag niet gemeten. Hetzelfde concept staat in het Koreaans op plek 9 van Brandons hele account en draait ook in het Chinees. Zwak punt: Brandon heeft er in 39 dagen geen Engelse of Duitse versie van gemaakt (gezocht op 22-12: geen), terwijl hij winnaars normaal in 12 tot 20 talen zet. De Engelse versie is dus een gok; de Nederlandse is de bewezen versie in onze taal.

**Opbouw (origineel, 639 frames, 30 fps, 21,3 s; alle cuts hard).**
| Tijd | Frames | Beeld | Tekst in het zwarte balkje |
|---|---|---|---|
| 0,0–5,2 | 1–156 | AI-vrouw (lang donker haar, donkere blazer) aan een marmeren vergadertafel, typt op haar telefoon en kijkt even op; laptop, bordeauxrode tas, mappen op de voorgrond; camera beweegt licht (uit de hand) | Mijn vriend stuurde me dit en ik ben meteen naar huis gegaan |
| 5,2–7,7 | 157–231 | WhatsApp met Stijn: zij "zit in een meeting, wat is er? 😊"; hij stuurt een link met preview "Stijn & Noor: 44.617 appjes, één vraag" en "lees maar als je thuis bent" | hij heeft een AI onze appjes laten lezen |
| 7,7–9,7 | 232–291 | Titelpagina rapport: "Stijn & Noor: 44.617 appjes, één vraag", knop "Rapport delen" | alle 44.617, van 4 jaar samen |
| 9,7–11,9 | 292–357 | "Hoi Stijn, ik ben Brandon. Ik heb alle 44.617 appjes van jou en Noor gelezen. Je wilde weten of het goed zit tussen jullie. Daar kom ik nog op terug." | ik dacht: nu krijg ik alles te horen wat ik fout doe |
| 11,9–14,2 | 358–426 | "Ik hou van je": Noor 640, Stijn 11. "Dat is niet veel, Stijn. Dat weet je." | hij zegt het dus bijna nooit. dat wist ik |
| 14,2–16,2 | 427–486 | "Wat je dan wel stuurt": "neem je jas mee, buienradar zegt regen". "Dat stuurde je 318 keer. Noor heeft in 4 jaar nooit zonder jas in de regen gestaan." | maar wel 318 keer de buienradar |
| 16,2–18,1 | 487–543 | "Je meest gestuurde zin": "ben je al thuis?" "2.106 keer. Na elke borrel, elke late dienst, elke treinrit." | en dan dit |
| 18,1–21,3 | 544–639 | "Wat ik echt zie. Noor, voor als je dit leest: Hij zegt het nooit. Hij vraagt of je al thuis bent. En pas als jij 'ja' zegt, stuurt hij welterusten." | dus ja. ik ben meteen naar huis gegaan |
Geen eindkaart en geen oproep in beeld: de video stopt op de laatste rapportpagina. Tekst onder de ad bij Brandon: "Stijn zegt het nooit. Hij vraagt dit."

**Audio.** Uitgeschreven met Whisper (22-12): alleen muziek, geen spraak, geen "Brandon". De muziek verschilt per taalversie (NL, KR en ZH zijn drie verschillende sporen). Ik kan zelf niet luisteren; de uitschrijving is de controle.

**Wat voor Ollie anders moet.**
- De link met preview wordt een screenshot van de rapportpagina in de chat (Ollie heeft geen deellink). Zo is het ook in video 1 en 2 gedaan.
- Knop "Rapport delen" weg (wordt "44.617 berichten gelezen").
- "ik ben Brandon" wordt "ik ben Ollie"; kopbalk en figuurtje in Ollie-stijl (witte bal, twee donkere ovale ogen, roze wangen, geen mond); pagina's in de stijl van Ollies rapport.
- Alle andere teksten, cijfers, tijden en cuts gelijk.
- Te bevestigen door Ivar: spreekt Ollies rapport de uploader zo aan ("Hoi Stijn, ik ben Ollie"), en bestaat "meest gestuurde zin" als onderdeel? Tellingen van zinnen ("ik hou van je" 640 tegen 11) staan wel in het rapport.

**Engelse tekst (vertaling, betekenis gelijk; het Nederlands hierboven is het origineel).** Namen zijn een voorstel.
| Beat | Beeld | Balkje |
|---|---|---|
| 1 | (kantoorshot) | My boyfriend sent me this and I went straight home |
| 2 | "in a meeting, what's up? 😊" / screenshot "Josh & Emma: 44,617 messages, one question" / "read it when you're home" | he let an AI read our texts |
| 3 | "Josh & Emma: 44,617 messages, one question" | all 44,617, from 4 years together |
| 4 | "Hi Josh, I'm Ollie. I've read all 44,617 messages between you and Emma. You wanted to know if things are good between you two. I'll come back to that." | I thought: here comes everything I do wrong |
| 5 | "I love you": Emma 640, Josh 11. "That's not a lot, Josh. You know that." | so he almost never says it. I knew that |
| 6 | "What you send instead": "take your coat, forecast says rain". "You sent that 318 times. In 4 years Emma has never stood in the rain without a coat." | but the forecast, 318 times |
| 7 | "Your most-sent sentence": "are you home yet?" "2,106 times. After every night out, every late shift, every train ride." | and then this |
| 8 | "What I really see. Emma, in case you read this: He never says it. He asks if you're home yet. And only when you say 'yes' does he text goodnight." | so yeah. I went straight home |

**Maken en kosten (Higgsfield-schatting van 22-12, niets gegenereerd).** De eerste 5,2 seconden zijn in het origineel bewegend beeld (zij typt, kijkt op, de camera drijft). Exact namaken vraagt één startbeeld (1 credit) plus één bewegende clip van 5 seconden (35 credits) = 36 credits, boven de grens van 20 en dus alleen met Ivars ja. Zonder clip: één stilstaand beeld dat ik met code laat drijven (1 credit), maar dan typt ze niet. De zeven schermen daarna zijn HTML zoals in video 1 en 2 (0 credits). Audio 1-op-1 van het origineel. Saldo 22-12: 395 credits.

**Perdriau-toets.** Regel: "concept = persona x invalshoek x aanbod; een nieuwe kleur of een ander gezicht bij dezelfde opbouw is verf". Dit is een andere persona (vrouw in een vaste relatie) en een andere invalshoek (ze verwacht kritiek en krijgt een liefdesverklaring in cijfers) dan onze drie namaakvideo's (man, zelfspot, groepsapp), dus een echt nieuw concept en een eigen set. Het is ook de eerste namaakvideo die vanuit een vrouw is verteld; video 1, 2 en 3 zijn alle drie vanuit een man, en mannen kochten in de UK slechter (Meta 30 dagen op 8-12: 0,41 tegen 0,78). Tegenproef: (1) bereik is niet vers gemeten en met 35.517 in 37 dagen is het geen grote schaler; (2) geen Engelse versie bij Brandon; (3) de persona "vaste relatie" is bij ons de derde doelgroep, niet de eerste. Daarom: goedkoop bouwen (weinig credits), Nederlands als exacte versie, Engels als vertaling uit dezelfde bouw, en pas bouwen als de meting laat zien dat hij nog groeit.

**Voorspelling (voor de vergelijking na 7 dagen draaien).** Hook rate gemiddeld (rustig beeld, geen schok), hold rate hoog (elke 2 seconden een nieuwe pagina met een nieuwe zin, en een belofte in de hook die pas op het eind wordt ingelost). Zwakste deel: de eerste 3 seconden. Klikratio lager dan bij de statics omdat er geen oproep in beeld is.

## 5b. Klaargelegd, niet voorgesteld: "longest message" (Brandon EN 1447080813614772)
Uit elkaar gehaald op 24-12 uit het origineel in de repo (video/namaak/ref-volgende/). Niet aan Ivar voorgesteld om te bouwen: zie "Waarom nu niet".

**Bewijs.** Rang 7 van ±940 actieve video's op 23-12 ±14:00 (meting van de hoofdchat op Ivars pc). Loopt sinds 15-11 (40 dagen, AdWhispr). Engels origineel. Bereik EU en VK: niet gemeten. De hoofdchat stuurde het origineel op 23-12 al aan Ivar om zelf te beoordelen; een antwoord ken ik niet.

**Opbouw (566 frames, 30 fps, 18,9 s, 360x640; één doorlopende opname van een tablet uit de hand, geen harde cuts, geen gezicht).** De hook staat de hele video in beeld: "watch me breakup with my bf of 10 years ... 😭😭".
| Tijd | Beeld |
|---|---|
| 0,0–2,5 | tablet schuin in beeld, WhatsApp met "Callum ❤️": één heel lang groen bericht van haar ("I'm giving you another chance because I love you, not because you've earned unlimited chances from me. … I'm getting tired of loving you being the reason I keep accepting things that hurt me.") |
| 2,5–4,5 | camera zoomt in op zijn antwoord: "that's too long im not reading that im busy" (10:03 am) |
| 4,5–10,5 | vinger tikt: contactpagina → lijst omlaag → "Export chat" → "Without media" |
| 10,5–13,5 | rapport in de browser: "CALLUM, YOU ARE THE VILLAIN (80% CONFIRMED)", daaronder "Callum. Sit down, put the foam roller away … We need to talk. You submitted 2,140 messages over 224 days convinced that Paula was emotionally distant…" |
| 13,5–16,0 | scrollt naar "The Reply-Time Hierarchy": tabel Paula 4 minutes / 78% of days, Callum 4h 12m / 22% of days; "Paula sent 'I miss you' 14 times. You sent it twice." |
| 16,0–18,9 | slot van het rapport, vinger selecteert de zin "Now text Paula an actual apology." (blauw gemarkeerd, menu Copy / Find Selection / Look Up); "Case closed. Run along." |
Geen eindkaart, geen oproep in beeld.

**Audio.** Uitgeschreven met Whisper (24-12): alleen muziek, geen spraak, geen "Brandon". Niet beluisterd.

**Wat niet klopt in het origineel zelf (bij exact namaken eerst aan Ivar voorleggen, zoals "Eli" in video 2).** (1) De hook zegt "bf of 10 years", het rapport zegt "2,140 messages over 224 days". (2) Zij filmt en verstuurde het lange bericht, maar het rapport spreekt Callum aan als degene die de chat uploadde ("You submitted…"). (3) "80% confirmed" is een verzonnen percentage; hetzelfde punt als de "80%" in video 11 en 15.

**Wat voor Ollie anders moet.** Merk, url en kopbalk; rapport in Ollie-stijl; "Brandon"-avatar wordt Ollies bolletje. Gefilmd scherm mag sinds 23-12 het scherm direct in beeld worden. Te maken met de HTML-bouw, 0 credits, audio 1-op-1.

**Waarom nu niet (Perdriau-toets).** Regel: "een ander gezicht bij dezelfde opbouw is verf" en "klein account: weinig tegelijk". Dit is dezelfde opbouw als video 11 tot en met 24 zonder het gezicht (chat, export, rapport), met dezelfde invalshoek "wie is de slechterik". Er lopen sinds vanochtend 13 video's van die familie op €100 per dag, zonder één dag cijfers. Tegenproef: het is wel het hoogst gerangschikte Engelse origineel dat wij nog niet hebben, en het enige zonder gezicht. Daarom ligt de analyse klaar en stel ik hem pas voor als de UK-set laat zien dat deze familie verkoopt.

## 6. Volgorde na dit voorstel
Aangepast op 24-12: sinds 07:00 lopen 13 namaakvideo's in de UK en 13 in de US. Eerst cijfers, dan nieuwe video's. Na 3 dagen (27-12): kijken welke video Meta het geld geeft en welke verkoopt; van die winnaar variaties (andere hook, andere eerste scène), niet nog meer nieuwe originelen van dezelfde opbouw. Wat ik met de pc als eerste meet: bereik van "longest message" (5b), "212 good mornings" en de twee library-ID's die ik niet heb ("Six breakups", "Matteo 58%"); daarna Breeze Z-01 en BetterMe M-07.

1. Breeze "He doesn't know I saw…" (Z-01): eerst het origineel binnenhalen en het bereik meten (pc nodig).
2. BetterMe parkbank "Are you mad at me?" (M-01) en de Nederlandse "figuurtjes in bed" (M-07): beeld en bereik meten.
3. Brandon 1129902913137667 (chat op B-roll): pas als video 3 gedraaid heeft.
4. Brandons batch van 20-12: over een week opnieuw kijken.

Aangepast op 23-12: er liggen 18 nagemaakte video's (4 tot en met 21) waarvan Ivar de meeste nog niet heeft beoordeeld. Tot die beoordeeld zijn stel ik geen nieuwe video voor en bouw ik niets. Eerstvolgende werk met de pc: (a) bereik EU en VK van de bronnen van video 9 tot en met 21, zodat we weten welke van de 13 echt de grootste zijn en als eerste live moeten; (b) Breeze Z-01 downloaden en meten; (c) de twee Engelse "blaming him"-ads van Brandon bekijken.

## 7. Meetlog
| Datum | Wat | Uitkomst |
|---|---|---|
| 22-12 avond | Eerste run, cloud zonder pc | Bereik niet gemeten. Actief-controle met de tool: 1937725347240077, 1602005865013873, 1144390148501071, 1455309496032063 actief. Breeze "doesn't know I saw": 51 actieve ads, 47 jonger dan 7 dagen. Kantoor-origineel uit elkaar gehaald (8 beats, 7 cuts, geen spraak). |
| 23-12 ±12:45 | Run 2, cloud zonder pc | Bereik niet gemeten. Zoekfunctie uitgezocht (losse woorden, geen exacte zin). Breeze: 686 actief; hele hug-zin 11 actief (20 en 21-12); "survival mode" 42. BetterMe: "Are you mad at me" 111 en "after every fight I wanted to leave" 91 actieve ads (bovengrenzen, startdata 6 tot 23-12). Chat Read Insights: 32 ads in drie dagen, 1 actief. Said and Meant: 6 ads, 0 actief. Brandon: 2.027 actief in GB, geen nieuwe batch sinds 20-12; acht bronnen van de hoofdchat-video's actief sinds 14 of 19-11. |
| 24-12 ±12:30 | Run 3, cloud zonder pc | Bereik niet gemeten. Nieuwe bron AdWhispr: 47 actieve Brandon-video's met tekst boven de ad en looptijd (3c), BetterMe 14 video's, Paired gevonden. Brandon 2.027 actief in GB, geen batch sinds 20-12. Breeze hug-zin 11 actief (20 en 21-12). Chat Read Insights 0 actief. "Longest message" uit elkaar gehaald (5b; alleen muziek). Gethookd niet verbonden. |

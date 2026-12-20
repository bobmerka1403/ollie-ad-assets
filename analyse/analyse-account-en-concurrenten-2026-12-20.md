# Account en concurrenten: analyse 20 december 2026 (avond)

Alleen gelezen, niets aangepast in Meta of Shopify. Eerst gelezen: regels/beslisprotocol.md, foutenlog.md (1–22), kringloop-regels.md, perdriau-onderzoek.md, report-selling-points.md, ivar-voorkeuren.md, register/ads_register.json (177 regels).

## Hoe er geteld is
- **Meta**: account 4647108915526606, vers opgehaald op 20-12 rond 22:40. "7 dagen" = 13 t/m 20 december (8 kalenderdagen, 20-12 is nog niet compleet). "Looptijd" = alles sinds de start van de ad. Frequentie = Meta "laatste 30 dagen" (loopt t/m 19-12).
- **Shopify (evinegoods)**: alle 632 orders sinds 17-11 doorgelopen (7 pagina's van 100). Telling op het orderkenmerk `_first_ad_id`. Niet geannuleerd (er waren 0 geannuleerde), geen testorders, orders van €0 eruit (11 stuks). Bedrag = huidige ordertotaal (na terugbetaling), **inclusief btw**. Ex-btw: UK ÷1,20, DE ÷1,19, NL ÷1,21. Dagindeling in NL-tijd.
- **Let op 1**: `_first_ad_id` bestaat pas sinds 26-11 (eerste order #1631). Looptijd-ROAS van ads die vóór 26-11 uitgaven hadden (NL warning, NL apology) is daardoor te laag. Bij die ads zeg ik dat erbij.
- **Let op 2**: van de 125 betaalde orders in de 7 dagen hebben er 40 (€585,59) géén `_first_ad_id` (GB 18, NL 9, DE 8, AT 3, CH 1, US 1). Per-ad cijfers zijn dus een ondergrens.
- Break-even: ROAS 1,3 bruto (incl. btw). Ex-btw staat ernaast ter info.

---

# DEEL 1 – Het account

## 1.1 Actieve sets: totaal

| Set | Budget/dag | 7d uitgave | 7d orders | 7d omzet | 7d ROAS bruto | ex-btw | Looptijd uitgave | orders | omzet | ROAS | Freq 30d set | CTR 7d | CPM 7d |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UK 05-12 SIT statics (10) | €50 | €354,01 | 32 | €564,08 | **1,59** | 1,33 | €526,61 | 42 | €767,44 | 1,46 | 3,18 | 2,46% | €31,80 |
| UK 14-12 VIDEO verhaal + anime (10) | €50 | €295,87 | 9 | €191,09 | **0,65** | 0,54 | €295,87 | 9 | €191,09 | 0,65 | 1,92 | 3,63% | €35,87 |
| UK 21-12 SIT VIDEO verhaalfilm 2 lengtetest (3) | €50 | start 21-12 07:00 | – | – | – | – | €0 | – | – | – | – | – | – |
| DE 27-11 POOL SIT situationship-chat WA (6) | €26 | €210,24 | 13 | €219,90 | **1,05** | 0,88 | €566,04 | 43 | €695,68 | 1,23 | 3,10 | 1,86% | €39,56 |
| NL 17-11 POOL winners+signs | €30 | €241,85 | 19 | €273,84 | **1,13** | 0,94 | €781,53 | 36* | €583,67* | 0,75* | 3,20 | 2,63% | €28,03 |

\* NL looptijd te laag: de set liep al vanaf 17-11, orders vóór 26-11 hebben geen `_first_ad_id`.

**Hele land, 7 dagen (alle Shopify-omzet uit dat factuurland gedeeld door Meta-uitgave van die campagne; bovengrens, bevat ook e-mail en terugkerende klanten):**
| Land | Meta-uitgave | Omzet alle orders | Blended | ex-btw | Alleen op `_first_ad_id` |
|---|---|---|---|---|---|
| UK | €679,31 | €1.153,09 (63 orders) | 1,70 | 1,42 | 41 orders, €755,17, 1,11 |
| NL | €273,93 | €423,73 (31) | 1,55 | 1,28 | 21 orders, €293,82, 1,07 |
| DE | €210,30 | €329,80 (23) | 1,57 | 1,32 | 13 orders, €219,90, 1,05 |
Gemiddelde orderwaarde 7 dagen: €16,00.

## 1.2 Per ad (actieve sets)

**UK 05-12 SIT statics**
| Ad | Status | 7d uitg. | 7d ord. | 7d omzet | 7d ROAS | Looptijd uitg. | ord. | ROAS | Freq 30d | CTR 7d | CPM 7d |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SIT_apology_problem (korte brief, "ben jij het probleem?") | aan | €195,78 | 20 | €346,51 | **1,77** | €238,59 | 21 | **1,55** | **2,15** | 2,49% | €31,84 |
| SIT_card_letssee (tekstkaart verloop) | aan | €83,23 | 2 | €35,89 | 0,43 | €119,23 | 5 | 0,80 | 1,88 | 3,50% | €36,42 |
| SIT_reddit_letssee | aan | €23,32 | 6 | €97,97 | 4,20 | €26,53 | 8 | 5,05 | 1,65 | 1,28% | €29,82 |
| SIT_chat_we (donker WA) | aan | €19,17 | 1 | €23,93 | 1,25 | €27,03 | 1 | 0,89 | 1,51 | 1,98% | €25,36 |
| SIT_warning | aan | €9,16 | 0 | – | 0 | €20,21 | 0 | 0 | 1,58 | 0,00% | €28,36 |
| SIT_chat_letssee (donker WA) | aan | €8,53 | 0 | – | 0 | €12,68 | 1 | 0,94 | 1,52 | 1,64% | €28,06 |
| SIT_reddit_40days | aan | €4,61 | 2 | €35,82 | 7,77 | €11,03 | 3 | 5,42 | 1,52 | 4,02% | €26,49 |
| SIT_chat_sweetest (donker WA) | aan | €3,46 | 0 | – | 0 | €6,19 | 0 | 0 | 1,39 | 2,56% | €22,18 |
| SIT_compare_situationship_v2 | aan | €1,63 | 0 | – | 0 | €2,21 | 0 | 0 | 1,76 | 0% | €30,19 |
| SIT_notes_situationship_v2 | pauze | €5,12 | 1 | €23,96 | – | €62,91 | 3 | 1,14 | 1,61 | – | – |

**UK 14-12 VIDEO verhaal + anime** (7d = looptijd)
| Ad | uitg. | ord. | omzet | ROAS | Freq | CTR | CPM |
|---|---|---|---|---|---|---|---|
| SIT_verhaalfilm_spijkers | €180,80 | 6 | €119,39 | 0,66 | 1,45 | 3,42% | €35,37 |
| REL_verhaalfilm_spijkers_v5 | €73,49 | 2 | €47,77 | 0,65 | 1,21 | 5,20% | €36,06 |
| EX_verhaalfilm_spijkers | €22,14 | 0 | – | 0 | 1,18 | 2,24% | €41,31 |
| EX_anime_keuken | €7,90 | 0 | – | 0 | 1,19 | 0,90% | €35,43 |
| BF_anime_bank | €7,88 | 1 | €23,93 | 3,04 | 1,28 | 1,38% | €36,15 |
| SIT_anime_bank / REL_anime_huisgenoten / BF_anime_blokhut | €2,24 / €0,82 / €0,60 | 0 | – | 0 | ~1,1 | – | – |

**DE 27-11 POOL SIT situationship-chat WA**
| Ad | Status | 7d uitg. | 7d ord. | 7d omzet | 7d ROAS | Looptijd uitg. | ord. | omzet | ROAS | Freq 30d | CTR 7d | CPM 7d |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SIT_DE_1_sweetest | aan | €164,78 | 10 | €169,92 | **1,03** | €404,35 | 36 | €593,73 | **1,47** | **2,41** | 2,22% | €41,99 |
| SIT_DE_2_letssee | aan | €15,71 | 3 | €49,98 | 3,18 | €23,22 | 3 | €49,98 | 2,15 | 1,48 | 1,41% | €27,71 |
| SIT_DE_5_we | aan | €9,87 | 0 | – | 0 | €18,39 | 0 | – | 0 | 1,56 | 0,98% | €32,36 |
| SIT_DE_6_whatarewe | aan | €8,21 | 0 | – | 0 | €19,34 | 0 | – | 0 | 1,56 | 0% | €42,54 |
| SIT_DE_4_plans | aan | €5,82 | 0 | – | 0 | €12,67 | 0 | – | 0 | 1,53 | 0% | €35,71 |
| SIT_DE_3_timing | pauze | €5,85 | 0 | – | – | €88,07 | 4 | €51,97 | 0,59 | 1,82 | – | – |
Dit klopt met foutenlog 22 (13 orders, €219,90 op €209,86; sweetest 1,03; letssee 3,19).

**NL 17-11 POOL winners+signs**
| Ad | Status | 7d uitg. | 7d ord. | 7d omzet | 7d ROAS | Looptijd uitg. | ord. | ROAS | Freq 30d | CTR 7d | CPM 7d |
|---|---|---|---|---|---|---|---|---|---|---|---|
| NL_compare_bestevriend | aan | €94,00 | 10 | €133,93 | **1,42** | €154,44 | 16 | **1,64** | **2,16** | 2,56% | €28,69 |
| NL_sweetest (donker WA) | aan | €68,07 | 2 | €39,98 | 0,59 | €89,15 | 3 | 0,67 | 2,01 | 2,61% | €24,04 |
| NL_notes_bestevriend | aan | €53,55 | 1 | €19,99 | 0,37 | €109,68 | 5 | 0,82 | 1,56 | 3,08% | €30,02 |
| NL_warning | pauze | €18,65 | 2 | €19,98 | – | €268,14 | 7* | 0,41* | 1,92 | – | – |
| NL_apology | pauze | €7,58 | 4 | €59,96 | – | €150,98 | 5* | 0,46* | 1,55 | – | – |
\* te laag, zie "Let op 1". Register (andere telling, t/m 19-12): warning 14 orders 0,82; apology 7 orders 0,73.
Opvallend: gepauzeerde ads krijgen nog orders (NL_apology 4 orders op €7,58). Dat zijn klikken van eerder; eerste-klik-toewijzing loopt dagen na.

## 1.3 Wat heeft ooit geld opgeleverd en wat nooit (register t/m 19-12 + verse cijfers)

**Per land, per vorm (alleen vormen met €40+ uitgave):**
| Land | Wat verdiende (≥1,3 of winnaar) | Rond break-even | Verloor altijd |
|---|---|---|---|
| UK | korte excuusbrief "ben jij het probleem?" (situationship): 1,55 op €239, 21 orders, **enige echte UK-winnaar**. Reddit letssee 5,05 maar op €27 (kansrijk, geen winnaar). | waarschuwingslijst 1,01 (€395); UGC-video 1,38 op €170 (verspreid over 5 ads, allemaal < €71) | lange excuusbrief (ex/algemeen) 0,77 op €1.274; lockscreen 0,37 (€542); eerlijkheidskaart 0,46 (€484); iMessage-/"video overig" 0,49 (€927); wildcards-video 0,76; notitielijst 0,46 (€392); tekstkaart 0,80; donkere WA-chat 0,84 (€199); verhaalfilm 0,64–0,66 |
| DE | donkere WA-chat met Ollie-kaart, bevinding "liefste berichten binnen 24 uur" (sweetest): 1,47 op €404, 36 orders, **enige DE-winnaar** | lockscreen effort 1,23 (€140); selfie-foto met chat 1,05–1,11 (€180); waarschuwingslijst v1 (gemengd met schaalkopie) | excuusbrief 0,55 (€505); waarschuwingslijst-schaalkopieën 0 op €437; timing-bevinding 0,59 |
| NL | compare-kaart "wat hij zegt / wat de chat zegt", beste vriend: 1,64 op €154, 16 orders, **enige NL-winnaar**. EX-compare 1,10 op €93 | waarschuwingslijst 0,82 | excuusbrief 0,73; notitielijst 0,69–0,82; donkere WA sweetest-vertaling 0,67; EX-waarschuwing 0,65 |

**Per persoon (register, alle landen):** situationship UK 0,93 (€1.854) en DE 1,08 (€762); beste vriend NL 1,13 (€286), US 0,93; **ex verliest overal** (UK 0,58, DE 0,59, NL 0,84, US 0,52); "geen persoon" verliest (UK 0,62, DE 0,82). Bestellingen per chattype in Shopify sinds 17-11: romantic 439, friend 24, group 5, family 4, work 3 (139 onbekend). Groeps- en familiechats verkopen dus nauwelijks.

**Per vorm (alle landen, register):** alleen reddit-post (1,56 op €221, maar gedragen door één kansrijke ad; de UK rd0 verloor 0,65 op €126), compare-kaart (1,21 op €329) en WA-chat met Ollie-kaart (1,07 op €887) komen boven 1. Excuusbrief 0,71 (€1.931) en waarschuwingslijst 0,88 (€1.571) zijn de grootste verliesposten in euro's; de korte UK-probleembrief is de uitzondering binnen de excuusbrief.

## 1.4 Winnaars: vertaald of niet, en slijtage

| Winnaar | Land | Freq 30d | 7d tegen looptijd | Status volgens kringloop | Vertaald naar |
|---|---|---|---|---|---|
| SIT_apology_problem (korte brief) | UK | 2,15 | 1,77 tegen 1,55 (stijgt) | **Slijt** (≥1,8), niet versleten (ROAS daalt niet) | DE: zit in draft "DE 21-12 SIT probleem UK-winner (6)". **NL: nee** (NL-concept geparkeerd) |
| SIT_DE_1_sweetest | DE | 2,41 | 1,03 tegen 1,47 (daalt, onder 1,3) | **Versleten** (≥2,0 en dalend) | UK: live, krijgt €6 (Meta wil hem niet). NL: live, 0,67 op €89 (verliest). Vertaling werkt niet buiten DE |
| NL_compare_bestevriend | NL | 2,16 | 1,42 tegen 1,64 (daalt licht) | **Slijt**, op de grens van versleten (≥2,0 en 7d lager dan looptijd, maar nog boven 1,3) | **UK: nee. DE: nee.** US-versie (Engels) haalde 0,88 op €94. Let op: het compare-sjabloon kreeg in UK €2 (SIT_compare v2) en in DE €1,28 (SIT_gut_compare) = zelfkeuringsvraag 3 slaat aan |
| AT_C2_warning-ex | AT | – | gepauzeerd | oud, €70, 1,35 | niet relevant (AT niet actief) |

Kansrijk (onder €60, dus géén winnaar): UK reddit letssee (€26,53, 8 orders), UK reddit 40days (€11, 3 orders; maar dezelfde ad als verliezer rd0, foutenlog 5), DE letssee (€23, 3 orders).

**Opvolgers klaar?** UK: ja (draft "UK 21-12 SIT probleem opvolgers (5)": memecover, chatcarrousel, candid, toen/nu, geprint rapport). DE: ja, twee drafts ("DE 21-12 SIT sweetest opvolgers (3)": compare, memecover, reddit_sweetest; "DE 21-12 SIT probleem UK-winner (6)"). **NL: nee.** De enige NL-winnaar slijt en er staat niets klaar; de geparkeerde NL-concepten zijn gebouwd op sweetest, een bevinding die in NL verloor (kringloop, fout c).

## 1.5 Testsets per land

| Land | Nu ACTIVE | Gepland (drafts, register) | Als alles live gaat |
|---|---|---|---|
| UK | 3 (05-12 SIT, 14-12 VIDEO, 21-12 verhaalfilm 2 die om 07:00 start) | +1 (21-12 SIT probleem opvolgers) | **4 = boven het maximum van 3** |
| DE | 1 | +2 | 3 |
| NL | 1 | 0 (NL geparkeerd) | 1 |

Twijfel over de regel zelf: kringloop-regels zegt "Hooguit 3 testsets tegelijk **in het hele account**"; foutenlog 16 en jullie opdracht zeggen per land. Nu staan er al 5 in het account. Dat moet Ivar één keer vastleggen.

DE "sweetest opvolgers (3)" heeft maar 3 ads: onder het minimum van 4 (foutenlog 3).

---

# DEEL 2 – Concurrenten: winnende statics

## 2.1 Wie is er eigenlijk
- **Meta MCP ads_library_search** werkt niet bruikbaar voor dit doel: zoekwoorden ("WhatsApp chat analysis relationship", "AI read our chat", "Chat Analyse", "Let Brian Cook The Chat") geven alleen dramaboeken, tandartsmarketing en apps. Daarom alles in Chrome (Ad Library).
- Zoekopdrachten in Chrome (actief, gesorteerd op vertoningen): GB "your whatsapp chat" (26), DE "WhatsApp-Chat" (480, vrijwel allemaal niet-niche), DE "euren Chat" (24), NL "jullie chat" (11).
- **What Brandon Thinks** is nog steeds de enige concurrent die echt opschaalt. Overige namen in onze niche:

| Adverteerder | Land | Sinds | Wat | Telt als bewijs? |
|---|---|---|---|---|
| Let Brian Cook The Chat (page 1493804617152082) | GB/NL | 9 dec (11 dagen) | 5 ads, "meerdere versies", vooral video. Invalshoek "year-in-review / Wrapped": yap-leaderboard, wie laat wie wachten, awards | Nee, < 14 dagen. Volglijst |
| Blunt Bernard | GB | 18 dec (2 dagen) | ~10 ads, singles en carrousels (6 en 5 kaarten) | Nee, te nieuw |
| Chat Read Insights | GB | onbekend | carrousels van 3 kaarten ("Am I overreacting?") | Nee, geen datum, klein |
| What Are We? | DE | 11 dec (9 dagen) | Duitse Brandon-kloon ("Sechs Jahre Nachrichten. Ein ehrlicher Report") | Nee, < 14 dagen. Volglijst |
| Lisora | NL | 11 dec | "Hij opent jullie chat. Sluit hem." | Nee, < 14 dagen |
| zapptales | DE | **9 mei 2026 (225 dagen)**, 2 versies | Aanpalende niche (WhatsApp-chat als boek laten drukken). Foto van het geprinte chatboek tussen bloemen, kop boven "Ich wollte seine Nachrichten nicht verlieren.", regel onder "Jetzt bleiben sie für immer." | Ja, als bewijs voor de look "geprint document op foto". Die look (geprint rapport) staat al in onze UK/DE-drafts |
| Mediumchat | NL | 12 nov, meerdere versies | Waarzeg-chat, sociale-bewijsteller ("105.876 mensen ontvingen hulp") | Andere niche; niet gebruikt |

## 2.2 Brandon nu (gemeten 20-12)
- **GB, alleen afbeeldingen, Engels**: ~29 actieve ads, allemaal kandide foto + lang verhaal (familie K), gestart 29-30 nov (21 dagen). Zonder taalfilter in GB: ~120 actieve beeld-ads, de top 30 bijna allemaal dezelfde K-verhalen in 9 talen (EN, HE, FR, PT, KO, IT, ZH, JA). Dit is het sterkste "veel varianten en talen"-signaal dat er is. K draaien wij morgen al in UK en DE.
- Let op: het filter afbeelding + Engels mist ads. In GB "alle media" staan ook nog Engelse singles van 14–15 nov actief: donkere iMessage + Brandon-kaart (2723518671414201, rang 8), notitielijst "things i found out when i let an ai read 12 years of chat with my wife" (2210883529837219, rang 35), donkere iMessage zonder kaart (2582036125616695, rang 46), meme-cover C (1105674828972372, rang 48), oprichtersbrief (2305908850254226, 29 nov, rang 53), tekstkaart op verloop (3065537507136614, rang 76). Die vormen hebben wij allemaal al gedraaid of in de pijplijn (iMessage US 0,72; notitielijst overal verloren; tekstkaart UK 0,80).
- **NL en DE**: de meting van vanmiddag (docs_out/analyse/brandon_statics_meting_2026-12-20.md, top 40 per taal met EU-bereik) blijft de bron; DE #1 (D) en DE #4 (J) heb ik vanavond in de zoekresultaten nog actief gezien.

## 2.3 Sterke formats en of wij ze draaiden (per land)

| Familie | Voorbeelden (Library ID, start, bereik) | Uiterlijk | UK | DE | NL |
|---|---|---|---|---|---|
| **A Groepsapp-reactie (single)** | 2089801101738863 (NL #1, 29 nov, 145.232), 1185611427154192 (NL #2, 130.473), 1615323620636578 (NL #9), DE 1171096435373725 (#5, 18.302); 3× in globale top 16 | Donkere WhatsApp-groepschat op een fotobehang (mistig landschap). Bovenaan groene eigen bubbel "Ik heb onze groep aan [AI] gegeven… open de link 😂" met emoji-reacties; daaronder 3 vrienden met gekleurde namen die een "titel" uit het rapport citeren. Geen product, geen stroken. Primaire tekst: kort verhaal + lijst. | Gebouwd, op pauze (donker WA-sjabloon kreeg in UK €3–20 = vraag 3) | Gebouwd, op pauze (zelfde sjabloon als slijtende sweetest = vraag 5) | **Nooit** |
| **B Lichte 1-op-1-chatcarrousel + zwarte linkpreview** | 3026812350999530 (NL #3, 40.501), 2673086309831513 (NL #5, 28.846), DE 1925744335082364 (#9), 4976297592677573 (#10); globaal #1 en #2 | 7–10 vierkante kaarten, doorlopende lichte WA-chat (beige behang). Iemand vertelt een vriendin/moeder over de AI; kaart 3–4 zwarte linkpreview "Het rapport van … – [titel]"; daarna rapportcitaten in zwarte bubbels met gele markering; laatste kaart breekt af | In draft (chatcarousel) | In draft (chatcarousel) | **Nooit** (concept geparkeerd, op sweetest) |
| **D Foto-cover "X vraagt [AI] of…" + chat mét de AI** | 1489393476650670 (**DE #1**, 29 nov, 45.483), 1181084074263815 (DE #15), 2671056066679900 (DE #17), 1132361036266437 (NL #7, 18.444), 4665176373759384 (NL #8, 12.353); 2× globaal | Kaart 1: wat donkere telefoonfoto van één persoon (trein, café), onderin witte vette condensed caps over 3–4 regels, kernwoord lichtblauw, klein "SWIPE VOOR MEER". Kaart 2–9: lichte WA-chat met de AI als contact (avatar). Korte vragen in groen, lange antwoorden met cijfers ("Ik heb alle 26.300 berichten gelezen…") | Nooit | Nooit | Nooit |
| C Meme-cover + donkere chats | 1529916242297846 (NL #4, 35 d), 1799863874569741 (DE #3, 35 d), EN 1105674828972372 | Foto met enorme witte caps-kop + ⬅️, dan witte kaarten met korte zin + kleine donkere chat | In draft | In draft (sweetest-set) | Nooit |
| H Lichte chat + zwarte captionstroken + rapportkaart (single) | 1459098918885903 (NL #6, 14 nov, **36 dagen**, 25.956); in EN op 11-12 de grootste familie (10 ads) | Lichte WA-chat staand; bovenaan 1–2 zwarte stroken met witte tekst; onderaan witte rapportkaart met gele markering die uitfadet | Verwant: lichte WA single 2026-11-18_mixed_en_situationship-typing (€21, 0 orders) | Gebouwd (stripchat), nooit live | **Nooit** (stripchat geparkeerd, op sweetest) |
| L Donkere foto + chat-overlay + kaart | 1157186270006600 (DE #2, 47.987), NL 1147779074507508 (#27, 1.164) | Foto in bed, gezicht verlicht door telefoon; zwarte stroken, chatbubbels over de foto, witte AI-kaart | Selfie-chat €34, 0 orders | **Gedraaid**: selfie-foto met chat 1,05–1,11 op €180 | Nooit |
| K Kandide foto + lang verhaal | GB ~120 ads/9 talen sinds 29 nov; NL 1005127458784710 (#10, 5.082) | Gewone telefoonfoto zonder tekst; verhaal in de primaire tekst | In draft (eerder SIT2_photo_train €25, 0) | In draft | **Nooit** |
| G Getekend toen/nu | DE 4734512973437060 (#11), NL 1339561901581003 (#14) | Anime/lo-fi tweepaneel | In draft (eerder SIT2_split_missyou 1,71 op €42) | In draft | Nooit |
| M Crème kaart "Früher/Heute" + snippet | DE 1138256832122188 (#7, 36 d, 9.422) | Effen crème kaart, korte serif-kop, chat-/rapportsnippet | compare-sjabloon €2 | compare €1,28 + in draft | compare = NL-winner |
| J Notitielijst | DE 2355301965298537 (#4, 24.734), EN 2210883529837219 | iPhone-notitie "dingen die ik leerde toen een AI…" | Verloren (0,46 op €392) | – | Verloren (0,69) |
| I Chatlijst + oordeel | NL 1019455307350708, DE 1018810247390696 | WA-chatoverzicht + "Brandon zegt niet dat je moet stoppen." | – | – | – | 
| Q Prüfbericht / geprint | DE 1661594375395784 (217) + zapptales (225 dagen) | Foto van geprint document | In draft (printed) | In draft (printed) | Nooit |

I (chatlijst) loopt pas 10 dagen: volglijst, nog niet testen.

## 2.4 Wat dit samen betekent
1. Brandon heeft in GB zijn statics teruggebracht tot vooral K (verhaal in de tekst, foto zonder tekst). Dat is de duidelijkste stem die er is, en wij testen K morgen al in UK en DE.
2. In NL en DE zijn A, B, D en C zijn grootste bereikers. Van die vier hebben wij in **NL er nog geen enkele gedraaid**, terwijl NL de enige winnaar heeft die slijt zonder opvolger.
3. Nieuwe concurrenten (Brian, Bernard, What Are We?) zijn allemaal jonger dan 14 dagen: nog geen bewijs, wel volgen. Brian's "Wrapped/year-in-review"-hoek is een invalshoek die wij nooit hebben gehad.

---

# TOP-5 nieuwe formats om te testen
Voorwaarden: nooit door ons gedraaid in dat land, aantoonbare tractie (14+ dagen, groot bereik, meerdere varianten/talen), past bij een bewezen Ollie-bevinding. Perdriau-toets per punt: het concept (persoon × bevinding) blijft van onze eigen winnaar, alleen de vorm is nieuw = opvolgerset, één variabele (vorm).

1. **B – lichte 1-op-1-chatcarrousel met zwarte linkpreview → NL, op NL_compare_bestevriend.**
   Bewijs: NL #3 (40.501) en #5 (28.846), 21 dagen, 4 NL- en 4 DE-varianten, globaal #1 en #2. In NL nooit gedraaid. Inhoud: zij vertelt een vriendin dat Ollie de chat met haar beste vriend las; de citaten in de zwarte bubbels zijn letterlijk de woorden en conclusie van de compare-winnaar ("wat hij zegt / wat de chat zegt").
2. **H – lichte chat met zwarte captionstroken + uitfadende rapportkaart → NL, op NL_compare_bestevriend.**
   Bewijs: NL #6, 36 dagen live, 25.956 bereik; in EN de grootste familie op 11-12. In NL nooit gedraaid (stripchat bestaat als NL-concept, maar op de verkeerde bevinding: sweetest verloor in NL). De kaart houdt het antwoord achter (vermoeden uit kringloop: antwoord achterhouden werkt).
3. **A – groepsapp-reactie (single) → NL, op NL_compare_bestevriend.**
   Bewijs: NL #1 en #2 (145.232 en 130.473 in 21 dagen), het grootste bereik van alles; ook DE #5 en globaal. Inhoud: zij deelt Ollie's oordeel over haar beste vriend in de meidengroep, de vriendinnen reageren met de zin uit de winnaar. **Voorbehoud**: het is een donker WhatsApp-sjabloon. In NL staat NL_sweetest (donker WA) live en verliest (0,59 in 7 dagen), dus zelfkeuringsvraag 1/3a slaat half aan. Andere inhoud en een fotobehang maken hem visueel anders, maar dat moet de keurder toetsen.
4. **D – foto-cover "Zij vraagt Ollie of…" + chat → DE, op SIT_DE_1_sweetest.**
   Bewijs: DE #1 (45.483, 21 dagen, 3 DE-varianten) en NL #7/#8. Nooit gedraaid. **Twee voorbehouden**: (a) Ollie heeft geen chatfunctie (de site noemt alleen een eenmalig rapport), dus een chat waarin Ollie live antwoordt is een onware claim; de chat moet de rapportantwoorden tonen zonder te doen alsof je met Ollie kunt chatten, of afvallen. (b) De cover lijkt op de memecover die al in de DE-sweetest-draft zit; niet allebei in één set (vraag 5). D heeft het sterkere DE-bewijs (#1 tegen #3).
5. **K – kandide foto + lang verhaal → NL, op NL_compare_bestevriend.**
   Bewijs: Brandon draait in GB vrijwel alleen nog K (~120 ads, 9 talen, sinds 29 nov); NL-K haalt minder (#10, 5.082). In NL nooit gedraaid. Dit is een bekend format, maar nieuw voor NL. Verhaal: overnemen van een Brandon-K-verhaal over een beste vriend, met de compare-bevinding erin.

Samen vormen 1, 2, 3 en 5 een NL-opvolgerset van 4 echt verschillende looks voor de enige NL-winnaar. Dat is precies kringloop-bron 1 ("opvolger van een slijtende winnaar"). Niet gekozen: I (pas 10 dagen), M in NL (zit te dicht tegen de compare-winnaar), L in NL (NL-bewijs zwak), J notitielijst (bij ons overal verloren, kringloop zegt niet meer bouwen).

# Acties volgens de regels (feiten, geen budgetvoorstellen)
- **UK 05-12 SIT statics** (7d 1,59; winnaar apology_problem 1,77): laten lopen. Winnaar slijt (freq 2,15), dus geen +30% volgens de regel (die vereist freq < 1,8). Opvolgerset staat in draft. Geen losse ads uitzetten (foutenlog 21).
- **UK 14-12 VIDEO** (7 dagen vol, 0,65 op €296): boven de verhaalfilm-ondergrens van 0,5, maar onder de algemene regel "€100 en onder 1,0 = voorstel uit". Na de 7 dagen geldt de algemene regel, dus voorstel uit (Ivars go nodig). Dat maakt ook ruimte: met de UK-probleemset erbij staan er anders 4 UK-testsets.
- **UK 21-12 verhaalfilm 2**: heeft nog niet gedraaid, dus niet uitzetten (Ivar 11-11). Wel een twijfel: het is een lengtetest van een concept dat in UK verliest (0,66 op €181); zelfkeuringsvraag 2 zegt dat een hier verloren concept geen basis voor een opvolger is.
- **DE 27-11 POOL** (7d 1,05; looptijd 1,23): regel "€100+ en 1,0–1,3 → nog 3 dagen". Sweetest is versleten (2,41, ROAS dalend); de kringloop zegt dan "opvolger live, ad op pauze", maar foutenlog 21 (nieuwer, van Ivar) verbiedt losse ads uitzetten. Dus: set laten lopen tot de opvolgersets lopen, daarna per set beslissen. In sweetest zit nog 36 orders / €594 looptijd.
- **NL 17-11 POOL** (7d 1,13): regel "nog 3 dagen". Winnaar compare_bestevriend slijt (2,16) en er staat **geen opvolger klaar**. Volgens de regels hoort er nu een NL-opvolgerset gebouwd en gekeurd te worden (top-5 punten 1, 2, 3, 5).
- **Testsets**: UK zit op 3; de UK-probleemset kan pas live als er één UK-set uit gaat. DE-sweetest-draft heeft 3 ads, onder het minimum van 4.

# Twijfels
- `_first_ad_id` bestaat pas sinds 26-11; looptijd-ROAS van oudere ads is te laag. 32% van de 7-dagen-orders heeft geen ad-id.
- "7 dagen" is 13–20 dec en 20-12 is nog niet compleet.
- Maximaal 3 testsets per land of in het hele account? De regels spreken elkaar tegen.
- NL-compare naar UK of DE vertalen (Perdriau: winnaar 1-op-1 naar een nieuw land) botst met vraag 3: het compare-sjabloon kreeg in UK €2 en in DE €1,28. Dat waren wel andere personen (situationship).
- Bereik in de Ad Library is geen omzet. Het taalfilter mist ads (de Engelse 14–15 nov-singles stonden er niet in).
- D heeft een claimprobleem (Ollie heeft geen chat); A heeft een sjabloonprobleem (donker WA). Beide moeten langs de keurder.
- Groepschats verkopen bij ons nauwelijks (5 orders sinds 17-11), dus A moet de romantische of beste-vriend-inhoud dragen, niet "vriendengroep".

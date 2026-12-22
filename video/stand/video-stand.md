# Video-stand: alle video's die wij draaien of gedraaid hebben

Eerste versie 22-12-2026 (video-agent 1, run van 17:38). Cijfers vers opgehaald 22-12 rond 18:00: Meta per ad over de hele looptijd, Shopify 436 orders van 25-11 t/m 22-12 15:51 (geen geannuleerde, test- of €0-orders), geteld op `_first_ad_id`, daarna `_attr` ad1 (ad-id, anders ad-naam). Orders van vóór 25-11 hadden geen ad-id: voor oudere video's staat alleen wat Meta zelf telde. Per-ad cijfers zijn een ondergrens. Het volledige bestand met alle 203 video's staat in de repo: video/stand/video_stand_2026-12-22.csv.

Wat ik niet kon ophalen: 3 seconden gekeken per video (Meta geeft dat via deze koppeling alleen per set). Per video gebruik ik daarom 25% gekeken en ThruPlay. Ik heb in deze run geen video's bekeken of beluisterd; de kolom vorm komt uit namen en documenten, en de letterlijke hook van de oudere video's is nog niet vastgelegd.

Totaal: 203 video-ads met uitgave, samen €2675,16 (van €14.160,41 in het hele account). Nu live: alleen UK 21-12 SIT VIDEO verhaalfilm 2 (3 video's, €50 per dag).

## 1. Videosets (hook rate = 3 seconden gekeken gedeeld door vertoningen, per set uit Meta)

| Set | Status | Looptijd-uitgave | Hook rate | Shopify eerste klik | ROAS | Oordeel |
|---|---|---|---|---|---|---|
| UK 21-12 SIT VIDEO verhaalfilm 2 lengtetest (3) 120252952916410354 | live sinds 21-12, €50 | €70,22 | 49% | 1 order, €23,87 (Meta telt 2, €47,86) | 0,34 | dag 2, te vroeg; afspraak 7 dagen, ondergrens 0,5. Hoogste hook rate die wij ooit hadden |
| UK 14-12 VIDEO verhaal + anime (10) 120252864740300354 | uit sinds 21-12 | €310,57 | 40% | 14 orders, €298,64 | 0,96 | uit blijft terecht als set; REL-naaldenfilm v5 is de beste film erin (1,26) |
| UK 03-12 SIT video (5) 120252695920330354 | uit sinds ±9-12 | €124,98 | 39% | 11 orders, €181,87 | 1,46 | **nagerekend een winnaar** (€100+ en 1,3+). Is uitgezet bij 0,52 op €118; de orders kwamen later binnen (laatste op 17-12). Stond op maar €20 per dag |
| UK 01-12 POOL SITV (3 video's + 5 statics) 120252663700490354 | uit | video's samen €17,54 | set 5% (gemengd) | video's 0 orders | – | video's kregen bijna geen uitgave |
| UK TEST 18-11 wildcards (11 video's) 120252455154190354 | uit | €423,80 | 32% | vóór 25-11, alleen Meta: 20 aankopen, €432,57 | Meta 1,02 | rond break-even volgens Meta |
| AS4_UK_P9_SOMEONE-ELSE (3) 120252174713210354 | uit | €581,37 | 23% | alleen Meta: 28 aankopen, €484,54 | Meta 0,83 | verliezer |
| UK 12-11 POOL C9 ugc-report (14) 120252352054220354 | uit | €164,95 | 33% | alleen Meta: 9, €175,28 | Meta 1,06 | rond break-even |
| Overige 28 sets (november, UGC-pools, GEO- en US-tests) | uit | samen €981,73 | – | zie csv | – | geen winnaar; kleine uitgaven |

Let op: de live set en de vorige twee videosets staan op leeftijd 18 tot 65+. De afspraak met Ivar is 18 tot 60. Niets aan gewijzigd; nieuwe videosets bouw ik op 18 tot 60.

## 2. Per video (alle video's met €8 of meer uitgave; kijkcijfers als deel van de vertoningen)

| Video | Set | Land | Vorm | Uitgave | 25% / 50% / 75% / uit | ThruPlay | Klikratio | Kosten per paginabezoek | Paginabezoek → checkout | Shopify orders, omzet, ROAS | Meta aankopen | Freq |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UK_AS4_P9_losing-interest_CH1_916-45_v1 (120252174713200354) | AS4_UK_P9_SOMEONE-ELSE_18-44 | UK | niet bekeken | €486,97 | 19% / 12% / 8% / 4.7% | 5% | 1.5% | €6,49 | 39 van 75 | vóór 25-11: n.v.t. | 24, €413,28 | 2.24 |
| 2026-11-18_wildcards_en_effort (120252457685910354) | UK TEST 18-11 wildcards | UK | niet bekeken | €252,45 | 15% / 9% / 6% / 2.4% | 15% | 2.6% | €3,37 | 40 van 75 | vóór 25-11: n.v.t. | 12, €251,14 | 1.53 |
| SIT_verhaalfilm_spijkers_UK_2026-12-14 (120252864749150354) | UK 14-12 VIDEO verhaal + anime (10 | UK | verhaalfilm (spijkers) | €190,02 | 24% / 19% / 16% / 3.2% | 24% | 3.1% | €2,64 | 19 van 72 | 8, €155,27, 0,82 | 5, €79,75 | 1.48 |
| UK_AS1_P1_situ-numbers_C3_916-45_long_v1 (120252173756710354) | AS3_UK_ROMANCE_W2_CHALLENGER_18-44 | UK | niet bekeken | €167,01 | 16% / 10% / 8% / 2.4% | 13% | 2.0% | €5,22 | 23 van 32 | vóór 25-11: n.v.t. | 11, €219,27 | 1.74 |
| 2026-11-18_wildcards_en_situationship (120252457687250354) | UK TEST 18-11 wildcards | UK | niet bekeken | €112,15 | 14% / 10% / 8% / 2.6% | 15% | 2.7% | €3,12 | 12 van 36 | vóór 25-11: n.v.t. | 7, €157,58 | 1.35 |
| UK_AS4_P9_goodnight-story_CH2_916-45_v1 (120252174806740354) | AS4_UK_P9_SOMEONE-ELSE_18-44 | UK | niet bekeken | €93,02 | 14% / 8% / 6% / 2.1% | 9% | 2.2% | €5,47 | 5 van 17 | vóór 25-11: n.v.t. | 4, €71,26 | 1.48 |
| ad12_crush-emojis_916_v1 (120252152016930354) | AS1_UK_ROMANCE_18-44 | UK | niet bekeken | €89,61 | 13% / 6% / 3% / 2.3% | 3% | 1.8% | €4,72 | 8 van 19 | vóór 25-11: n.v.t. | 4, €62,89 | 1.46 |
| SIT_video_wildcards_UK_2026-12-03 (120252695950800354) | UK 03-12 SIT video (5) | UK | niet bekeken | €77,95 | 14% / 9% / 7% / 2.6% | 14% | 2.5% | €4,33 | 10 van 18 | 3, €59,93, 0,77 | 4, €83,94 | 1.34 |
| REL_verhaalfilm_spijkers_v5_UK_2026-12-14 (120252864801880354) | UK 14-12 VIDEO verhaal + anime (10 | UK | verhaalfilm (spijkers) | €75,57 | 28% / 22% / 19% / 4.3% | 28% | 4.6% | €1,89 | 10 van 40 | 4, €95,56, 1,26 | 3, €59,69 | 1.27 |
| 2026-11-12_C9_ugc_en_situationship-2_smooth (120252366043710354) | UK 12-11 POOL C9 ugc-report | UK | UGC met AI | €70,96 | 7% / 4% / 3% / 2.0% | 6% | 1.6% | €3,94 | 9 van 18 | vóór 25-11: n.v.t. | 1, €20,34 | 1.41 |
| 2026-11-18_losing-interest_en_B03 (120252457463560354) | UK TEST 18-11 losing-interest | UK | niet bekeken | €43,76 | 12% / 8% / 5% / 3.2% | 5% | 0.8% | €14,59 | 2 van 3 | vóór 25-11: n.v.t. | 0, €0,00 | 1.3 |
| 2026-11-12_C8_ugc_de_relationship-explained_smooth (120252366060940354) | DE 12-11 POOL C8 ugc-report | DE | UGC met AI | €35,17 | 7% / 3% / 1% / 0.9% | 6% | 1.6% | €4,40 | 1 van 8 | vóór 25-11: n.v.t. | 0, €0,00 | 1.11 |
| 2026-11-18_wildcards_en_changed (120252457686600354) | UK TEST 18-11 wildcards | UK | niet bekeken | €34,55 | 21% / 15% / 7% / 2.6% | 21% | 2.5% | €5,76 | 1 van 6 | vóór 25-11: n.v.t. | 1, €23,85 | 1.32 |
| US_C6_CH1A-hook-twice-as-slow (120252216886640354) | US_C_CH1A-DATA-HOOK_18-44 | US | niet bekeken | €31,87 | 20% / 15% / 10% / 4.7% | 5% | 2.9% | €2,90 | 1 van 11 | vóór 25-11: n.v.t. | 1, €8,11 | 1.27 |
| SIT_video_3years_UK_2026-12-03 (120252695920340354) | UK 03-12 SIT video (5) | UK | UGC met AI | €30,10 | 12% / 9% / 6% / 2.1% | 13% | 2.8% | €3,76 | 12 van 8 | 6, €97,96, 3,25 | 4, €59,86 | 1.41 |
| SIT_verhaalfilm2_V3_kort_36s_UK_2026-12-21 (120252952926510354) | UK 21-12 SIT VIDEO verhaalfilm 2 l | UK | verhaalfilm (spijkers) | €26,34 | 34% / 22% / 20% / 2.7% | 27% | 2.1% | €2,93 | 2 van 9 | 0, €0,00, 0,00 | 0, €0,00 | 1.12 |
| 2026-11-18_losing-interest_en_A05 (120252457462920354) | UK TEST 18-11 losing-interest | UK | niet bekeken | €26,19 | 20% / 13% / 10% / 6.2% | 10% | 1.7% | €5,24 | 2 van 5 | vóór 25-11: n.v.t. | 1, €23,95 | 1.22 |
| 2026-11-12_C9_ugc_en_situationship-3_smooth (120252366051970354) | UK 12-11 POOL C9 ugc-report | UK | UGC met AI | €24,37 | 6% / 2% / 2% / 1.2% | 6% | 1.5% | €4,87 | 6 van 5 | vóór 25-11: n.v.t. | 2, €44,30 | 1.24 |
| SIT_verhaalfilm2_V2_midden_51s_UK_2026-12-21 (120252952926220354) | UK 21-12 SIT VIDEO verhaalfilm 2 l | UK | verhaalfilm (spijkers) | €23,34 | 35% / 27% / 21% / 4.8% | 34% | 3.1% | €2,59 | 3 van 9 | 0, €0,00, 0,00 | 1, €23,93 | 1.14 |
| 2026-11-19_C11_ugc_de_situationship-2_smooth (120252429637300354) | DE 17-11 POOL C11 ugc-retest | DE | UGC met AI | €23,04 | 4% / 2% / 2% / 0.5% | 4% | 1.9% | €2,56 | 5 van 9 | vóór 25-11: n.v.t. | 1, €12,00 | 1.14 |
| 2026-11-17_C12_ugc_en_relationship-explained_smooth (120252430002530354) | UK 17-11 POOL C12 ugc-retest2 | UK | UGC met AI | €23,01 | 7% / 4% / 3% / 2.3% | 5% | 1.6% | €5,75 | 2 van 4 | vóór 25-11: n.v.t. | 0, €0,00 | 1.15 |
| EX_verhaalfilm_spijkers_UK_2026-12-14 (120252864749400354) | UK 14-12 VIDEO verhaal + anime (10 | UK | verhaalfilm (spijkers) | €22,97 | 20% / 18% / 9% / 1.8% | 21% | 2.1% | €11,48 | 1 van 2 | 0, €0,00, 0,00 | 0, €0,00 | 1.26 |
| US_A5_CH1I-engaged (120252215835080354) | US_A_CH1-IMESSAGE-WHO_18-44 | US | niet bekeken | €22,69 | 19% / 11% / 6% / 3.4% | 3% | 1.7% | €5,67 | 0 van 4 | vóór 25-11: n.v.t. | 0, €0,00 | 1.3 |
| 2026-11-12_C9_ugc_en_situationship-2 (120252352112280354) | UK 12-11 POOL C9 ugc-report | UK | UGC met AI | €21,37 | 10% / 7% / 5% / 4.1% | 9% | 1.8% | €4,27 | 3 van 5 | vóór 25-11: n.v.t. | 3, €59,82 | 1.18 |
| SIT_verhaalfilm2_V1_lang_59s_UK_2026-12-21 (120252952925910354) | UK 21-12 SIT VIDEO verhaalfilm 2 l | UK | verhaalfilm (spijkers) | €20,54 | 32% / 29% / 24% / 4.8% | 32% | 4.4% | €3,42 | 1 van 6 | 1, €23,87, 1,16 | 1, €23,93 | 1.09 |
| 2026-11-18_report-style_en_E04 (120252457652630354) | UK TEST 18-11 report-style | UK | niet bekeken | €20,22 | 20% / 11% / 9% / 5.8% | 8% | 1.0% | €5,05 | 2 van 4 | vóór 25-11: n.v.t. | 1, €11,98 | 1.22 |
| NL_crush-emojis_916_v2 (120252263794320354) | GEO_EN-WA_NL_18-44 | NL | niet bekeken | €19,70 | 14% / 8% / 5% / 3.0% | 5% | 1.4% | €3,94 | 5 van 5 | vóór 25-11: n.v.t. | 13, €28,89 | 1.31 |
| 2026-11-18_report-style_en_E01 (120252457649980354) | UK TEST 18-11 report-style | UK | niet bekeken | €19,68 | 31% / 20% / 18% / 13.0% | 15% | 2.0% | €19,68 | 1 van 1 | vóór 25-11: n.v.t. | 1, €10,26 | 1.53 |
| 2026-11-17_C12_ugc_de_situationship-3_smooth (120252430004150354) | DE 17-11 POOL C12 ugc-retest2 | DE | UGC met AI | €17,86 | 11% / 8% / 2% / 1.2% | 6% | 1.5% | €8,93 | 0 van 2 | vóór 25-11: n.v.t. | 0, €0,00 | 1.09 |
| 2026-11-17_C12_ugc_en_i-am-the-toxic-one_smooth (120252430002820354) | UK 17-11 POOL C12 ugc-retest2 | UK | UGC met AI | €17,46 | 2% / 2% / 1% / 0.3% | 1% | 0.9% | €5,82 | 0 van 3 | vóór 25-11: n.v.t. | 0, €0,00 | 1.14 |
| IE_crush-emojis_916_v2 (120252263790430354) | GEO_EN-WA_IE_18-44 | IE | niet bekeken | €17,16 | 10% / 5% / 3% / 1.2% | 2% | 1.1% | €1,91 | 5 van 9 | vóór 25-11: n.v.t. | 2, €33,98 | 1.41 |
| 2026-11-19_C11_ugc_en_situationship-2 (120252429626630354) | UK 17-11 POOL C11 ugc-retest | UK | UGC met AI | €16,88 | 7% / 3% / 2% / 0.7% | 6% | 1.6% | €5,63 | 1 van 3 | vóór 25-11: n.v.t. | 0, €0,00 | 1.09 |
| 2026-11-19_C11_ugc_de_situationship-2 (120252429639980354) | DE 17-11 POOL C11 ugc-retest | DE | UGC met AI | €15,99 | 4% / 1% / 2% / 1.2% | 3% | 1.2% | €4,00 | 1 van 4 | vóór 25-11: n.v.t. | 1, €19,37 | 1.09 |
| 2026-11-24_V_ugc1_350mal (120252551293430354) | DE 24-11 POOL V ugc-hooks (6) | DE | UGC met AI | €14,61 | 10% / 4% / 2% / 1.0% | 7% | 3.5% | €4,87 | 0 van 3 | vóór 25-11: n.v.t. | 0, €0,00 | 1.11 |
| SIT_video_numbers_UK_2026-12-03 (120252695950790354) | UK 03-12 SIT video (5) | UK | niet bekeken | €14,60 | 15% / 9% / 6% / 0.4% | 11% | 1.7% | €7,30 | 0 van 2 | 2, €23,98, 1,64 | 1, €11,99 | 1.34 |
| 2026-11-12_C9_ugc_en_ex-at-fault-goat_smooth (120252366048270354) | UK 12-11 POOL C9 ugc-report | UK | UGC met AI | €14,38 | 5% / 4% / 3% / 2.1% | 5% | 1.0% | €4,79 | 4 van 3 | vóór 25-11: n.v.t. | 0, €0,00 | 1.23 |
| UK_AS2_P7_export-trick_C2_916-45_v1 (120252157512500354) | AS2_UK_FRIENDS_18-44 | UK | niet bekeken | €14,22 | 14% / 8% / 6% / 4.7% | 5% | 3.8% | €2,03 | 1 van 7 | vóór 25-11: n.v.t. | 0, €0,00 | 1.23 |
| UK_AS2_P5_ok-fullstop_C6_916-45_v1 (120252157222090354) | AS2_UK_FRIENDS_18-44 | UK | niet bekeken | €13,57 | 21% / 10% / 5% / 3.1% | 3% | 2.1% | €3,39 | 3 van 4 | vóór 25-11: n.v.t. | 0, €0,00 | 1.95 |
| 2026-11-17_C12_ugc_de_bestfriend-in-love_smooth (120252430006140354) | DE 17-11 POOL C12 ugc-retest2 | DE | UGC met AI | €12,84 | 1% / 1% / 0% / 0.3% | 1% | 2.0% | €4,28 | 2 van 3 | vóór 25-11: n.v.t. | 1, €19,99 | 1.1 |
| IE_situ-numbers_C3_916-45_long_v2 (120252263793810354) | GEO_EN-WA_IE_18-44 | IE | niet bekeken | €12,36 | 9% / 6% / 5% / 1.5% | 7% | 0.3% | €12,36 | 0 van 1 | vóór 25-11: n.v.t. | 0, €0,00 | 1.44 |
| NL_situ-numbers_C3_916-45_long_v2 (120252263798040354) | GEO_EN-WA_NL_18-44 | NL | niet bekeken | €12,28 | 16% / 7% / 5% / 1.2% | 10% | 0.9% | €6,14 | 0 van 2 | vóór 25-11: n.v.t. | 0, €0,00 | 1.29 |
| 2026-11-19_C11_ugc_en_best-friend-in-love_smooth (120252429635130354) | UK 17-11 POOL C11 ugc-retest | UK | UGC met AI | €12,28 | 3% / 1% / 1% / 0.3% | 3% | 1.1% | €6,14 | 1 van 2 | vóór 25-11: n.v.t. | 0, €0,00 | 1.1 |
| 2026-11-18_wildcards_en_ex-hoodie (120252457688590354) | UK TEST 18-11 wildcards | UK | niet bekeken | €10,12 | 11% / 9% / 6% / 5.0% | 11% | 1.5% | €5,06 | 1 van 2 | vóór 25-11: n.v.t. | 0, €0,00 | 1.23 |
| UK_AS1_P4_ex-3am_V3A_916-45_v1 (120252157006570354) | AS1_UK_ROMANCE_18-44 | UK | niet bekeken | €9,96 | 19% / 11% / 6% / 2.5% | 3% | 1.2% | €1,99 | 1 van 5 | vóór 25-11: n.v.t. | 2, €30,55 | 1.14 |
| 2026-11-19_C11_ugc_en_situationship-3_smooth (120252429631610354) | UK 17-11 POOL C11 ugc-retest | UK | UGC met AI | €9,29 | 6% / 1% / 1% / 0.7% | 5% | 0.0% | – | 0 van 0 | vóór 25-11: n.v.t. | 0, €0,00 | 1.07 |
| 2026-11-12_C9_ugc_en_best-friend-in-love_smooth (120252366046450354) | UK 12-11 POOL C9 ugc-report | UK | UGC met AI | €9,22 | 5% / 2% / 1% / 0.4% | 5% | 0.4% | – | 2 van 0 | vóór 25-11: n.v.t. | 3, €50,82 | 1.25 |
| 2026-11-12_C9_ugc_en_ex-at-fault_smooth (120252366047320354) | UK 12-11 POOL C9 ugc-report | UK | UGC met AI | €9,11 | 4% / 1% / 0% / 0.4% | 3% | 1.1% | €9,11 | 2 van 1 | vóór 25-11: n.v.t. | 0, €0,00 | 1.21 |
| EX_anime_keuken_UK_2026-12-14 (120252864749900354) | UK 14-12 VIDEO verhaal + anime (10 | UK | anime-verhaal | €9,09 | 38% / 28% / 23% / 6.1% | 6% | 0.8% | €9,09 | 2 van 1 | 1, €23,88, 2,63 | 1, €23,93 | 1.31 |
| 2026-11-25_USM_song_situationship (120252602399780354) | US SCALE POOL M imsg-mix (7) | US | songvideo | €8,58 | 15% / 12% / 11% / 5.1% | 15% | 4.0% | €2,15 | 3 van 4 | 1, €18,28, 2,13 | 1, €18,35 | 1.3 |
| US_A9_CH1I-her-pov-girlfriend (120252215835090354) | US_A_CH1-IMESSAGE-WHO_18-44 | US | niet bekeken | €8,55 | 20% / 9% / 5% / 3.2% | 3% | 3.2% | €2,85 | 0 van 3 | vóór 25-11: n.v.t. | 0, €0,00 | 1.18 |
| BF_anime_bank_UK_2026-12-14 (120252864750350354) | UK 14-12 VIDEO verhaal + anime (10 | UK | anime-verhaal | €8,47 | 32% / 22% / 17% / 6.1% | 8% | 1.2% | €8,47 | 2 van 1 | 1, €23,93, 2,83 | 2, €38,31 | 1.34 |
| UK_AS1_P2_notes-receipts_W2BS_static-916-45_v1 (120252172658760354) | AS3_UK_ROMANCE_W2_CHALLENGER_18-44 | UK | niet bekeken | €8,18 | 17% / 8% / 5% / 1.2% | 1% | 0.3% | €8,18 | 0 van 1 | vóór 25-11: n.v.t. | 0, €0,00 | 1.93 |

De andere 151 video's kregen elk minder dan €8 (samen €293,48): te weinig om iets over te zeggen. Ze staan in het csv-bestand.
## 3. De video's die ertoe doen: persoon, hook, zwakste deel en les
| Video | Persoon en pijnpunt | Hook (eerste seconden) | Lengte | Bevindingen | Bron | Zwakste deel | Les |
|---|---|---|---|---|---|---|---|
| SIT_verhaalfilm2 V1 lang / V2 midden / V3 kort (live) | vrouw, situationship | "9 months of this." (keuken, 0–2 s) "…and still not his girlfriend." (trein); V4 en V5 met een andere hook staan niet in de set | 59 / 51 / 36 s | op het dakterras toont zij het rapport; welke bevindingen precies: nog overnemen uit het script van 17-12 | eigen | na de klik: 67 klikken, 24 paginabezoeken, 6 checkouts. Kijken is juist sterk (hook rate 49%, V1 houdt 24% vast tot 75%) | te vroeg (dag 2). Voorspelling: V2 wint op kijkcijfers, de set blijft onder 1,0 zolang de pagina na de klik het verhaal niet voortzet |
| SIT_verhaalfilm_spijkers_UK | vrouw, situationship | chatbubbel, pijnzin in beeld na 1,5 s | 55,3 s | 12 hints / 1 gezien, 74% / 26%, liefste berichten na afstand (aan de man getoond) | eigen (naar een reel met naalden) | na de klik: 72 paginabezoeken, 19 checkouts (26%; UK-statics halen ongeveer 55%) | veel kijkers en goedkope klikken, weinig kopers: 0,82 op €190. De film laat niet zien wat zij krijgt |
| REL_verhaalfilm_spijkers_v5_UK | vrouw, relatie (ik doe al het werk) | alleen beeld: schreeuw en spijkers, geen tekst | 57,7 s | zelfde drie bevindingen | eigen | na de klik (40 paginabezoeken, 10 checkouts) | beste film: 1,26 op €76, 4 orders, klikratio 4,6%, €1,89 per paginabezoek. Kansrijk, nog geen winnaar (onder 5 orders) |
| EX_verhaalfilm_spijkers_UK | vrouw, ex | pijnzin direct in beeld, één stilstaand shot van 3,5 s | 51,1 s | aan haar gericht | eigen | hook en midden: helft haakt af tussen 50% en 75%; 2 paginabezoeken op €23 | Meta gaf hem bijna niets; opening begint met de eindtoestand |
| SIT_video_3years_UK_2026-12-03 | vrouw, situationship van 3 jaar | "He cracked like 200 times. And we're still just a situationship. So I did this 😭😭" (AI-creator, hand voor de mond, tekstvak bovenin; daarna de WhatsApp-export met haar rechtsonder) | 68,8 s | – | eigen, UGC met AI | het kijken: maar 12% haalt 25% | **beste video per euro: €30,10, 6 orders, €97,96, ROAS 3,25**; 12 checkouts uit 8 gemeten paginabezoeken. Kansrijk (onder €60). Nooit vervolgd |
| SIT_video_wildcards_UK_2026-12-03 | situationship | niet bekeken | – | – | eigen (heruitgave van 2026-11-18_wildcards_en_situationship) | – | 0,77 op €78; kreeg het meeste geld van de set |
| 2026-11-18_wildcards_en_effort | relatie (effort) | niet bekeken | – | – | eigen | – | €252, Meta 12 aankopen €251 (Meta 0,99). Geen Shopify-telling uit die tijd |
| UK_AS1_P1_situ-numbers_C3 long | situationship | niet bekeken | – | – | eigen | – | €167, Meta 11 aankopen €219 (Meta 1,31): beste van november volgens Meta |
| UK_AS4_P9_losing-interest_CH1 | relatie (hij verliest interesse) | niet bekeken | – | – | eigen | hook: gemiddeld 3 s gekeken, €6,49 per paginabezoek | grootste uitgave ooit op één video (€487), Meta 0,85 |
| Anime-video's 14-12 (bank, trein, keuken, slapen, huisgenoten, blokhut) | diverse | drie snelle scènes met tekst | ±10 s | één bevinding op het eindscherm | eigen | – | Meta gaf ze samen €30; twee losse orders. Het korte anime-format krijgt geen uitgave naast een lange film in dezelfde set |

## 4. Wat de cijfers zeggen (Perdriau: per set oordelen, uitgave eerst)
1. **UGC met AI is onze enige videovorm die als set boven 1,3 uitkwam** (UK 03-12 SIT video, 1,46 op €125), en hij is gestopt vóór de orders binnen waren. Bewijskracht: zwak (één set, €125, 11 orders, waarvan 6 op één video). Wel het sterkste wat we hebben.
2. **Verhaalfilms trekken kijkers en klikken, maar verkopen nog niet**: 0,96 op €311 (set 14-12). Het lek zit elke keer na de klik: ongeveer een kwart van de paginabezoekers start de checkout, tegen ruim de helft bij statics.
3. **Hook rates stijgen per ronde** (23% → 32% → 39% → 40% → 49%). De opening is niet meer het probleem; het midden en de pagina wel.
4. **Eén persona per set werkt beter leesbaar**: de set van 14-12 mengde vier persona's, waardoor het oordeel niets per pijnpunt zegt.
5. Mannen kochten in de UK slechter dan vrouwen (Meta 30 dagen op 8-12: vrouwen 0,78, mannen 0,41). Video 1, 2 en 3 hieronder zijn alle drie vanuit een man verteld.

## 5. Klaar en nog niet live
| Video | Bestand (repo video/namaak/uit/) | Lengte | Vorm | Persoon | Bron | Status |
|---|---|---|---|---|---|---|
| Video 1 "generaal" | Ollie_video1_generaal_v2.mp4 | 28,6 s | namaak-meme (villain) | man met vriendin, "ik ben de toxische" | Brandon 1193876819725824 | v2 klaar. Open: generaal moet boos kijken en bewegen; AI-foto van het koppel in het rapport; vette koppen ja of nee |
| Video 2 "traded my privacy" | Ollie_video2_traded-privacy_v2.mp4 | 24,9 s | namaak-meme (villain) | man met vriendin | Brandon 1429752535811389 | Ivar: "Oké, top". Open: "Eli" of "Sloane"; AI-foto in het rapport |
| Video 3 "haha after 4 hours" | Ollie_video3_haha_v4.mp4 (+ vergelijk_video3_v4.mp4) | 65,7 s | chat op B-roll, voorgelezen | man, beginfase, groepsapp met vrienden | Brandon 1937725347240077 | Ivar: "top", nog niet per zin. Achtergrond is een AI-foto die met code beweegt |
| SIT_verhaalfilm2 V4, V5 (hooks) en V6, V7 (eindschermen) | 2026-12-19-sit2-varianten/ | 51–53 s | verhaalfilm | vrouw, situationship | eigen | wachten op de uitslag van de lengtetest (28-12) |

Geen van deze staat in Meta. Voorstel set-indeling (22-12, wacht op Ivar): twee UK-conceptsets, alleen Reels en Stories, 18 tot 60, AI-label aan, link whatolliethinks.com: (A) "villain-meme" met video 1 en 2 (zelfde concept, twee hooks; Meta ziet ze toch als bijna dezelfde ad, dus samen in één set en niet tegen elkaar in twee sets), (B) "groepsapp" met video 3 (ander concept en andere invalshoek). Niet in één set met video's vanuit een vrouw (regel 8-12). Zwakste punt: alle drie vanuit een man, en mannen kochten in de UK slechter.

## 6. Welke vormen en persona's ontbreken
- **UGC met een echte creator**: nooit gedraaid (outreach-agent). UGC met AI is onze beste vorm; een vervolg op "3years" met 3 tot 5 hooks is de goedkoopste volgende test uit eigen data.
- **Namaak-meme en chat op B-roll**: liggen klaar, nooit gedraaid.
- **Beste vriend**: alleen twee anime-video's die geen uitgave kregen. Onze best verkopende NL-persona heeft geen video.
- **Ex**: alleen de zwakste film. **Talking stage**: geen video.
- **DE en NL**: sinds november geen enkele video; alle recente video's zijn UK.
- **Positieve twist** (Brandons kantoor-concept "he sent me this and I went straight home"): hebben wij in geen enkele vorm.


## Aanvulling run 2 (22-12-2026, 19:15). Het projectdocument claude/video-stand.md is de bron en is volledig bijgewerkt.
- Live set UK 21-12 SIT VIDEO verhaalfilm 2: 76,49 euro, hook rate 48%, 73 klikken, 27 paginabezoeken, 6 checkouts, Shopify 1 order 23,87 (0,31), Meta 2 aankopen 47,86 (0,63).
- V3 kort 32,51 euro (0 orders), V2 midden 23,44 (Meta 1), V1 lang 20,54 (Shopify 1, klikratio 4,4%).
- Vorm en hook van zeven video's van 18-11 uit de bestanden gehaald: effort, situationship en changed zijn 3D-animaties van ruim een minuut; B03, A05, E01 en E04 zijn korte video's met woord-voor-woord ondertitel.
- Klaar en niet live, van de hoofdchat: Ollie_video4_over-him_v2.mp4 (24,9 s) en Ollie_video5_notes_v1.mp4 (12,0 s).

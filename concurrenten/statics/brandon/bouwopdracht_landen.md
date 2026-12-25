# Bouwopdracht: top 3 statics per markt ombouwen voor What Ollie Thinks (25-12-2026)

Bron: concurrenten/statics/brandon/top3_per_markt_2026-12-25.md (beschrijving per ad: vorm en inhoud in eigen woorden). Lees alleen het deel "Vaste bouwstenen" en het hoofdstuk van jouw markt.

## Wat je maakt
Per markt drie ads, in de taal van die markt, als jpg van 1080x1350 (bij een carrousel één jpg per kaart).
- Map voor de beelden: landen/2026-12-25/<MARKT>/ (MARKT = KR, SG, ES, BR of IT).
- Bestandsnamen: <MARKT>_<1|2|3>_<korte-naam>.jpg, bij een carrousel <MARKT>_<n>_<korte-naam>_k01.jpg, _k02.jpg, …
- landen/2026-12-25/<MARKT>/tekst.md: per ad de bron (library-ID, rang), en per kaart ALLE tekst in beeld in de taal van de markt met direct daaronder een Nederlandse vertaling; plus de tekst boven de ad (hooguit 60 woorden), de kop (hooguit 6 woorden) en de beschrijving, ook met vertaling.
- landen/2026-12-25/<MARKT>/overzicht_<n>.jpg: per ad een contactblad met alle kaarten naast elkaar (elk 432x540), in volgorde.
- Generator: generators/landen_2026-12-25/<markt>/gen.py (HTML naar jpg met Playwright, chromium.launch() zonder opties; lettertypen Inter, Noto Color Emoji en Noto Sans CJK zijn geïnstalleerd; voor Koreaans font-family 'Noto Sans CJK KR').
Niet committen, niets in Meta doen, geen andere mappen wijzigen.

## Regels (hard)
1. **Zelfde vorm, zelfde idee, eigen woorden.** Houd de opbouw, de volgorde van de berichten, de pointe, de cijfers-achtige details en de toon van de bron aan, maar schrijf elke zin zelf opnieuw in natuurlijke, hedendaagse taal van die markt (zoals mensen daar echt appen). Geen letterlijke overname en geen woord-voor-woordvertaling. Namen, plaatsen en getallen kies je zelf opnieuw (lokale namen; andere getallen in dezelfde orde van grootte).
2. **Het product heet Ollie** (What Ollie Thinks, whatolliethinks.com). Nergens "Brandon". Ollie is een AI die de geüploade chat leest en er een rapport over schrijft. Gratis preview, daarna één betaling. "4.7 sterren" mag (vertaald); Trustpilot nooit noemen.
3. **Ollie heeft geen chatfunctie.** Niemand stelt Ollie vragen en Ollie antwoordt nooit live. Is de bron een chat met de AI (vraag en antwoord), bouw die dan om: zij stuurt stukken uit haar rapport door aan een vriendin of aan hem, of de antwoorden staan als rapportfragmenten ("uit je rapport") in beeld. Zelfde inhoud, zelfde volgorde.
4. **Ollie heeft geen deellink.** Geen linkvoorbeeld van een gedeeld rapport. Vervang dat door een doorgestuurde schermafbeelding van het rapport: een donkere kaart met klein Ollie-icoon, het label "Ollie's rapport" in de taal van de markt, en de rapporttitel.
5. **Ollie ziet eruit als:** ronde witte bal, twee donkere verticale ovale ogen, roze wangen, geen mond (CSS-voorbeeld in generators/run9_winnaars_nieuwe_vormen/gen.py, klasse .ol).
6. **Alleen wat het rapport echt bevat** (regels/report-selling-points.md). Ollie leest alleen de ene geüploade chat. Geen medische of therapieclaims. Geen bekende mensen, geen merklogo's van anderen (een chat mag eruitzien als WhatsApp of KakaoTalk in vorm en kleur, zonder hun logo).
7. **Geen weekdagen of datums die aan een startdag vastzitten.** Kloktijden mogen.
8. **Foto's:** heeft de bron een foto-omslag, dan mag je hooguit 2 beelden maken met de Higgsfield-tool generate_image (model auto, aspect_ratio 4:5, use_case passend, 1 versie; kost ongeveer 0,75 credit per beeld), zonder tekst in het beeld, geen bestaande personen; haal het resultaat op met curl van de result_url. Lukt dat niet: gebruik een donker verloop met de kop en meld het.
9. **Leesbaar op een telefoon:** kleinste tekst 28px of groter op het canvas van 1080 breed; niets afgesneden of overlappend. Bekijk elk gerenderd beeld zelf met de Read-tool en herstel wat niet klopt.

## Bestaande bouwstenen die je mag hergebruiken
- generators/de_mix/gen.py: donkere WhatsApp-chat met kaart (CSS in WA, functie wa()).
- generators/sit_uk_bif/gen.py: lichte chat (functie light_chat).
- generators/run9_winnaars_nieuwe_vormen/gen.py: Ollie-icoon, tekstkaarten.

## Wat je terugmeldt (hooguit 250 woorden)
Per ad: bestandsnamen, aantal kaarten, wat je hebt omgebouwd vanwege regel 3 of 4, en wat een moedertaalspreker nog moet nakijken. Eerlijk zeggen wat niet lukte.

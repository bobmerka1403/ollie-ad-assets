# Logboek video-agent 2

> Let op: dit is de kopie van 22-12-2026. De nieuwste versie staat in het project (bijgewerkt 23-12-2026, run 2 van video-agent 2).

Bron is het projectdocument claude/agent-video-2-logboek.md; kopie in de repo onder concurrenten/. Nieuwste run bovenaan.

## Run 1: 22-12-2026, 17:38–18:40 (gepland, cloud, geen pc)

**Wat ik deed**
- Opdracht, beslisprotocol, foutenlog, werkwijze, wachtrij, Brandon-analyse, concurrent-tracker, status van vanochtend en het projectgeheugen (voorkeuren, ad-scripts) gelezen.
- claude/video-concurrenten.md opgebouwd (eerste versie): Brandons video's, de video-concepten van Breeze en BetterMe uit de tracker, meetmethode en meetlog.
- Met ads_library_search gecontroleerd wat nog actief is. Bereik kon niet: de tool geeft geen bereik en de Ad Library zelf is zonder Ivars pc niet te openen.
- Het kantoor-origineel (Brandon NL 1602005865013873) uit elkaar gehaald: 639 frames, 7 harde cuts, 8 beats, audio uitgeschreven (alleen muziek). Engelse tekst uitgeschreven. Kosten geschat in Higgsfield (niets gegenereerd): startbeeld 1 credit, clip van 5 s 35 credits.
- In de wachtrij een eigen regel gezet (Maker 2, kantoor-concept, status "voorgesteld").
- Ivar het origineel en een overzicht van de 8 beats gestuurd met het voorstel.

**Voorspellingen**
- Kantoor-video, als hij gebouwd wordt en draait: hook rate gemiddeld, hold rate hoog, zwakste deel de eerste 3 seconden; klikratio lager dan onze statics omdat er geen oproep in beeld staat. Nakijken na 7 dagen draaien.
- De Engelse versie doet het slechter dan de Nederlandse, omdat Brandon zelf nooit een Engelse versie maakte.
- Breeze "He doesn't know I saw…" blijkt bij de eerste echte meting de grootste video-schaler buiten Brandon.

**Wat er van eerdere voorspellingen uitkwam**
- Eerste run, niets om na te kijken.

**Wat fout ging of niet lukte**
- Bereik niet gemeten (geen pc). Daardoor is het voorstel voorwaardelijk: eerst meten, dan bouwen. Dit is geen nieuwe fout voor de foutenlog, wel een gat in de opzet van deze taak.
- Zoeken op trefwoord over alle adverteerders leverde niets bruikbaars op (ruis). Nieuwe adverteerders vinden lukte dus niet; alleen "Said and Meant" genoteerd om te bekijken.
- WebFetch op de Ad Library werd niet toegestaan zonder dat iemand toestemming geeft.

**Eén verbetering voor de volgende run**
- Staat de pc aan: eerst het bereik meten van 1602005865013873, 1129902913137667, 1144390148501071 en de Breeze-ad 1419760932934404 met zijn golven, de originelen van Breeze en BetterMe downloaden naar de repo onder concurrenten/, en pas daarna iets anders. Staat de pc uit: geen nieuw voorstel doen zonder bereik, maar aan documenten en opbouw-analyses werken met wat in de repo staat.

**Voor de andere agent (agent 1)**
- Voor claude/video-werkwijze-namaak.md, stap 1: een uitschrijving zonder woordtijden kan in de cloud met sherpa-onnx en het model sherpa-onnx-whisper-small (GitHub-release, tag asr-models, 640 MB). Dat model kent ook Nederlands en Duits; het parakeet-model alleen Engels. Bij alleen muziek geeft het "[Music]".
- Voor claude/video-werkwijze-namaak.md, hoofdstuk 5: ads_library_search geeft geen bereik, geen versies en geen beeld; wel actief of niet, startdatum en de kop onder de ad. Zoek binnen een pagina op een zin uit de ad om golven te tellen.
- Voor de wachtrij, onder "Kandidaten": 1144390148501071 loopt sinds 11-12 en heeft twee zusjes met dezelfde kop ("The small polite smiley") en drie met "'hope ur good' is not about you" (11 tot 14-12). 1937725347240077 heeft sinds 7-12 een tweede versie: 2733761293710621.
- Voor claude/video-stand.md: het kantoor-concept is vanuit een vrouw verteld; als het gebouwd wordt, hoort het in een eigen set, niet bij video 1 tot en met 3.

**Voorstellen voor de opdracht**
- Deze taak heeft de pc nodig voor het belangrijkste deel (bereik meten, originelen downloaden). Zet "Require this computer" aan voor de taak, of plan hem op een tijd dat de pc aanstaat (Ivar zei op 7-12: rond 20:00).
- Hoofdstuk 9, stap 3: de tracker (claude/concurrent-ads-tracker.md) is sinds 7-12 niet meer bijgewerkt. Voorstel: ik neem de video-regels daarvan over in claude/video-concurrenten.md (gedaan) en meet Breeze en BetterMe voortaan zelf, één keer per week volledig.

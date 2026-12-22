# Werkwijze: een winnende video exact namaken voor Ollie

Stand 22-12-2026. Gemaakt uit het werk aan video 1, 2 en 3 (zie claude/namaak-lijst-brandon-ai-en.md). Bron is het projectdocument claude/video-werkwijze-namaak.md; kopie in de repo onder regels/. Video-agent 1 houdt dit document bij; elke opmerking van Ivar wordt hier een vaste stap.

## 1. Wat "exact" betekent (Ivar, 22-12)
Zelfde lengte, zelfde tempo, zelfde animatiesnelheid, cuts op dezelfde frames (op de maat van de muziek), zelfde teksten en betekenis, zelfde chatinhoud. Website- en rapportschermen in Ollie-stijl. Zelfde muziek en geluidjes als het origineel. Een meme-beeld mag een ander beeld zijn met dezelfde look. Ivar legt het resultaat naast het origineel en corrigeert op details: knippert de man in het origineel, dan knippert de onze op hetzelfde moment; kijkt hij boos, dan kijkt de onze boos.

## 2. Wat er al staat (repo bobmerka1403/ollie-ad-assets, map video/namaak/)
| Map | Inhoud |
|---|---|
| v1-generaal/ | Video 1 (Brandon 1193876819725824, "Me exporting 187,412 private messages…"). src/ad.html + render.js (de hele video als HTML), shotlist.md (voorbeeld van een goede shotlist: elk moment met frame, seconde en tel van de muziek), colormatch.py, out/ (AI-beelden generaal en koppel, audio van Brandon) |
| v2-traded-privacy/ | Video 2 (Brandon 1429752535811389). src/ad.html, render.js, cm.py (kleur gelijk trekken), general.py (zet de bewegende generaal in beide shots, knipperen op frame 52 en 286), out/grim_raw.png en grim_clip.mp4 (de grimmige generaal met ooglap, donker pak zonder symbolen: herbruikbaar) |
| v3-haha/ | Video 3 (Brandon 1937725347240077, groepsapp op een regenrit). src/ad.html (chatlaag), render.js, comp.py (achtergrond + chat samenvoegen), bg_raw.png, audio/nov.mp3 (muziek en geluidjes zonder stem), audio/voc.mp3 (alleen de stem van Brandon), audio/takes/ (de gebruikte stemopnames), ch5.json + takes.txt (welke zin uit welke opname komt), en de scripts hieronder |
| uit/ | De eindbestanden: video 1 v2, video 2 v2, video 3 v4 en de vergelijking |

De scripts verwijzen naar /home/claude/namaak/v1, v4 en v5. Zet de mappen daar neer (v1-generaal → v1, v2-traded-privacy → v4, v3-haha → v5) of pas de paden aan. De originelen van Brandon staan in concurrenten/brandon-ai-videos-2026-12-21/ en v3-haha/ref/.

## 3. De stappen
**Stap 1. Origineel uit elkaar halen.**
- ffprobe: lengte, frames, fps, formaat (de Ad Library levert 360x640).
- Alle frames als jpg wegschrijven. Cuts en gebeurtenissen vinden met het verschil tussen opeenvolgende frames. Overzichtsbladen maken (sh.py) en zelf bekijken.
- **Audio eerst uitschrijven** (foutenlog 35). Neem niet aan dat er alleen muziek is. Zoek op "Brandon" en op elke gesproken zin die niet in beeld staat.
- Tempo van de muziek bepalen (librosa-beattracker) en per cut noteren op welke tel hij valt.
- Shotlist schrijven zoals v1-generaal/shotlist.md: per moment frame, seconde, wat er gebeurt, posities in 360x640, en de tel.

**Stap 2. Bepalen wat voor Ollie anders moet.** Alleen wat niet waar is of niet van ons is: naam en logo, Ollies uiterlijk, schermen in Ollie-stijl, "encrypted" wordt "private", geen deellink (wordt een screenshot van het rapport), geen "nothing is saved", geen chatfunctie, geen foto's in het rapport. Al het andere blijft letterlijk gelijk. Leg elke wijziging vast in de wachtrij onder "Aanpassingen voor Ollie".

**Stap 3. Beeld bouwen.**
- De hele video is één HTML-pagina met een functie `render(f)` die frame f tekent. Playwright maakt per frame een screenshot op 360x640 met schaal 3 (= 1080x1920). ffmpeg maakt er 30 fps van.
- AI-beeld (Higgsfield): eerst de kosten schatten. Een stilstaand beeld kost ongeveer 1 credit, een bewegende clip van een paar seconden ongeveer 35. Clips alleen na Ivars ja. Beschrijf de look van het origineel precies (leeftijd, uitdrukking, licht, kleding, kader). Nooit een filmscène, een echte acteur of een beschermd figuur.
- Kleur gelijk trekken met het origineel in LAB (gemiddelde en spreiding per kanaal; cm.py, colormatch.py).
- Achtergrond die beweegt zonder clip: een AI-foto met code in beweging zetten (comp.py in v3-haha: zoom rond het verdwijnpunt, bewegende wegstrepen, opspattend water, druppels, ruitenwissers met een vaste periode).
- Korrel maakt het bestand groot (video 3 was eerst 131 MB). Houd het eindbestand onder ongeveer 50 MB.

**Stap 4. Beeld controleren.** Zet per gebeurtenis ons frame naast het frame van het origineel (cmp.py) en bekijk het. Elke cut, elk bericht, elke kaart en elke teller moet op hetzelfde frame vallen. Bij video 3 waren dat 41 momenten.

**Stap 5. Audio.**
- Geen spraak in het origineel: de audiostream 1-op-1 overnemen.
- Wel spraak: stem en muziek scheiden (Higgsfield separate_stems, of htdemucs in de Higgsfield-sandbox). De muziek zonder stem blijft; de stem maken we opnieuw. We klonen de stem van het origineel niet; we gebruiken vaste stemmen.
- Woordtijden van het origineel bepalen (asr.py). Daaruit volgt per zin de starttijd en hoeveel ruimte hij heeft.

**Stap 6. Stemmen (dit ging op 22-12 drie keer mis; lees hoofdstuk 4).**

**Stap 7. Samenvoegen en nalopen.**
- Audio onder de video zetten zonder het beeld opnieuw te coderen (`-c:v copy`).
- De audio van het eindbestand opnieuw uitschrijven: staat er nergens "Brandon", wordt "Ollie" goed gezegd, klopt elke zin.
- Geluidssterkte naast het origineel leggen (ffmpeg ebur128; het origineel van video 3 zat op −13,9 LUFS).
- Vergelijking naast elkaar maken (links Brandon, rechts Ollie) en erbij zeggen welke audio je hoort.
- Eindbestanden en bronbestanden in de repo zetten.

## 4. Stemmen: wat werkt en wat niet
**Wat Ivar zei.** Over v2: "Er zit echt een AI-walm achter die stemmen. Bij What Brandon Thinks klinkt het veel menselijker." Over v3: "De tonatie klopt niet. Ze moeten niet super enthousiast praten, maar bij grappige dingen moeten ze wel een beetje lachen. Kijk goed naar de stem van de ad van What Brandon Thinks." Over de duur: "Je bent nu al 1,5 uur bezig met deze ene video. Dit duurt veel te lang."

**Wat fout ging.**
1. v2: stemmen van Eleven v4, daarna tot 1,6 keer versneld, in losse stukjes geknipt en samengedrukt. Dat geeft de blikkerige AI-klank. De toonhoogte ging ook twee keer zo sterk op en neer als in het origineel.
2. v3: alles vlak en droog opgenomen. Natuurlijker van klank, maar de grappen vielen dood.
3. Te veel rondes opnemen en meten voordat Ivar iets hoorde.

**Wat werkt (stand v4).**
- Model: Seed Audio 1.5 (`seed_audio_1_5`) met `voice_type` preset, `voice_id`, `voice_style` (regie in gewone woorden, hooguit 500 tekens) en `speech_rate`. Kosten: ongeveer een kwart tot één credit per opname.
- Verteller van de chat: Landon (dc1c0a41-53cd-53af-aec5-ab637840505f). Ollie: Brooks (c2acff45-84b2-4974-892d-89fa2d4e5598).
- Neem op per beat van 1 tot 5 zinnen die bij elkaar horen, met een eigen regie per beat. Voorbeeld dat werkte: "Relaxed and fast. First defending himself a bit offended, then a teasing friend delivering a burn, grinning, with a small chuckle. Dry comic timing. Never loud."
- Zet in elke regie "relaxed, low voice, never loud or high". Zonder die woorden schiet de stem bij "excited" of "shocked" naar een hoge, schelle toon.
- Vraag om "a small chuckle" of "a smile you can hear" op de grap zelf, niet om "laughing".
- Tempo regel je met `speech_rate` (40 tot 90 voor snelle groepsapp-tekst), niet achteraf. Achteraf versnellen mag hooguit ongeveer 10%.
- Schrijf "Ollie" gewoon zo. De spraakherkenning hoort soms "Ali": schrijf elke opname uit en neem opnieuw op als de naam niet klopt.
- "haha" in de tekst wordt uitgesproken als een droog lachje. Dat klopt met het origineel.
- Fluisteren of een heel zachte zin klinkt als een andere microfoon. Zet "clear, close to the mic, no whispering" in de regie.
- Plaats elke zin op de starttijd van het origineel. Trek het volume per stem gelijk met het origineel; laat per zin hooguit 1,5 dB verschil toe. Zet een limiter op het geheel.

**Hoe je de toon van het origineel leest (je kunt zelf niet luisteren).**
- Toonhoogte per zin meten (librosa pyin): gemiddelde, bereik en of de zin omhoog of omlaag eindigt. score.py knipt een opname in zinnen en vergelijkt de toonlijn per zin met het origineel; pick.py zet de opnames per zin op volgorde; mix4.py bouwt het geheel uit een keuzebestand (zin → opname).
- Een luistercheck laten doen door Higgsfield video_analysis_create (mode deep) met de vraag om per zin emotie, energie, klemtoon, stijgend of dalend einde en hoorbaar lachen te geven, en daarna als strenge castingdirecteur te zeggen welke zinnen vlak, overdreven, gedempt of als een ander persoon klinken. Dit vond bij v4 onder meer een gefluisterde zin en een overdreven "we're so back". Kijk vooraf wat het kost.
- Natuurlijkheid meten met NISQA (github.com/gabrielmittag/NISQA, model nisqa_tts). De stem van het origineel haalde ongeveer 2,9 tot 4,5; onze onbewerkte opnames 4,2 tot 4,6; de versnelde vertelstem van v2 2,7 tot 2,9. Het is een hulpmiddel, geen oordeel.
- Deze metingen zeggen niet of het goed klinkt. Ivars oor beslist. Zeg in je bericht dat je zelf niet kunt luisteren.

**Volgorde die je voortaan aanhoudt.**
1. Het origineel per zin beschrijven: wie praat, welke emotie, waar de grap zit.
2. Eén beat van ongeveer 10 seconden opnemen en naar Ivar sturen met de vraag of de toon klopt.
3. Na zijn ja de rest opnemen, hooguit twee opnames per beat.
4. Samenvoegen, één luistercheck, versturen. Daarna vervang je alleen de zinnen die Ivar noemt (hij geeft de seconde).

## 5. Gereedschap dat je in een nieuwe werkmap opnieuw moet neerzetten
- Node met Playwright (Chromium), ffmpeg, Python met opencv, numpy, soundfile, librosa, sherpa-onnx.
- Spraakherkenning met woordtijden: sherpa-onnx met het model sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8 (github.com/k2-fsa/sherpa-onnx, releases, tag asr-models). asr.py verwacht het in /tmp/spk/asr/.
- Stemvergelijking: wespeaker_en_voxceleb_resnet34_LM.onnx (zelfde repo, releases met de sprekermodellen). spk.py verwacht het in /tmp/spk/.
- huggingface.co en dl.fbaipublicfiles.com zijn vanuit de werkmap niet bereikbaar; GitHub-releases, PyPI, npm en het Higgsfield-CDN wel. Loopt een installatie vast, gebruik dan de Higgsfield-sandbox (sandbox_exec) voor demucs of whisper.
- Bestanden van Higgsfield haal je op met de result_url uit jobs_wait.
- Uitschrijven zonder woordtijden, ook Nederlands en Duits: sherpa-onnx met het model sherpa-onnx-whisper-small (GitHub-release, tag asr-models, 640 MB). Het parakeet-model kent alleen Engels. Bij alleen muziek geeft het "[Music]". (Van agent 2, 22-12.)
- De Meta-tool ads_library_search geeft geen bereik, geen versies en geen beeld; wel actief of niet, de startdatum en de kop onder de ad. Zoek binnen een pagina op een zin uit de ad om versies te tellen. Bereik meten kan alleen in de Ad Library zelf, met Ivars pc. (Van agent 2, 22-12.)
- Higgsfield weigert een clip als het startbeeld te veel op het origineel lijkt ("copyright restrictions", er wordt niets afgeschreven). Maak het personage vanaf het begin duidelijk eigen: zelfde soort look en blik, andere kleding, kleuren en gezicht. (Les van "over him", 22-12.)

## 6. Naar Ivar sturen
Het eindbestand met een naam waar het pijnpunt of concept in staat, plus de vergelijking naast elkaar. In het bericht: wat gelijk is, wat bewust anders is en waarom, wat het kostte, en wat je niet kon controleren. Vraag bij twijfel om de seconde waar het niet klopt.

## 7. Open punten bij video 1 tot en met 3 (stand 22-12, 17:05)
- Video 3 (v4): Ivar zei "top"; hij heeft nog niet gezegd of elke zin goed is. Achtergrond is een AI-foto die met code beweegt; het origineel heeft een inhalende vrachtwagen. Een echt gefilmde rit (ongeveer 70 seconden door de voorruit in de regen, bijrijder filmt, telefoon rechtop) kan hem vervangen.
- Video 1: de generaal is nog het oude, stilstaande en te vriendelijke beeld. De grimmige bewegende generaal van video 2 kan erin zonder extra credits. Wacht op Ivar.
- Video 2: het rapport gaat in de chat naar "Eli" terwijl de hook "my girlfriend" zegt (zo zit het ook in het origineel). Voorstel: "Sloane". Wacht op Ivar.
- Video 1 en 2: op een rapportpagina staat een AI-foto van een koppel, terwijl Ollies echte rapport geen foto's heeft. Ivar moet dit bevestigen vóór livegang.
- Video 1 en 2 hebben dezelfde generaal en bijna dezelfde opbouw. Meta ziet ze waarschijnlijk als bijna dezelfde ad. Denk na over de set-indeling vóór je iets voorstelt.
- De groepschat-video (1113559384847421) staat stil: het laptopdeel is in het origineel echt gefilmd. Ivar laat iemand met een MacBook filmen. Voorstel dat nog niet is goedgekeurd: een pagina bouwen die alles vanzelf afspeelt in Brandons tempo, om af te filmen.

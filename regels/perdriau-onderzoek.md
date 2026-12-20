# Onderzoek: hoe Nathan Perdriau statics test op Meta

Datum onderzoek: 19 december 2026. Alleen lezen; niets in accounts aangepast.

## 0. Wie is hij en hoe betrouwbaar zijn de bronnen

- Juiste spelling: **Nathan Perdriau**. Mede-oprichter en Director of Product van **Blue Sense Digital** (Melbourne, performance-bureau voor e-commerce merken met 8-9 cijfers omzet). Mede-oprichter: Sebastian Bensch. Bron: [bluesensedigital.com.au](https://www.bluesensedigital.com.au/).
- Zijn bureau richt zich op merken boven circa A$5M omzet per jaar. Bijna alles wat hij zegt is dus voor grote accounts bedoeld. Wat hij over kleine accounts zegt is dun.

Drie soorten bewijs in dit rapport:

- **(a) Zelf gezegd/geschreven**: essays met zijn naam op de site van Blue Sense, en het transcript van de podcast met Dain Walker.
- **(b) Samenvatting door derden**: AI-samenvattingen (Glimpse, VideoHighlight) van zijn YouTube-video's. Inhoud is van hem, maar de samenvatting kan fouten bevatten. De video's zelf kon ik niet openen.
- **(c) Eigen afleiding**: van mij, uitdrukkelijk zo gemarkeerd.

Uitspraken van zijn collega Gaby (creative strategist bij Blue Sense) zijn apart gemarkeerd: het is zijn bureau, maar niet zijn mond.

---

## 1. Wat is een "winner"?

**Geen harde drempel gevonden.** Hij geeft nergens (in wat ik kon lezen) een regel als "X keer CPA uitgegeven" of "na Y dagen".

Wat wel gevonden is:

- (b) **Uitgegeven bedrag is de belangrijkste maatstaf**, met ROAS/CPA ernaast. Reden: ROAS per advertentie is vertekend doordat één klant op meerdere advertenties klikt. Je beoordeelt tegen de hypothese waarmee je het concept startte. CTR en CPC zijn vroege signalen; hook rate en hold rate alleen voor video. Bron: [samenvatting "Meta Ads Creative Strategy in 2026"](https://videohighlight.com/v/vUbLw80KTpo).
- (b) **Beoordeel op adset-niveau (= concept), niet per advertentie.** Hoe lager in de structuur, hoe onbetrouwbaarder de ROAS; campagneniveau is het betrouwbaarst. Bron: [samenvatting "How To Structure Meta For High Creative Volume"](https://videohighlight.com/v/hIP72qtXqJo).
- (a) De vraag is welk **concept** meer budget krijgt, niet welke advertentie "won". Na één week de hoogste ROAS uit 10 bijna gelijke advertenties kiezen noemt hij optimaliseren op ruis. Bron: [essay concepttesten](https://www.bluesensedigital.com.au/essay-concept-testing.html), [Method](https://www.bluesensedigital.com.au/method).
- (a) Meten met **7-daags klik**; 1-daags view laat hij buiten beslissingen (blaast Meta's resultaat volgens hem 20-40% op). Bestaande klanten uitsluiten van koude campagnes. Bron: [Method](https://www.bluesensedigital.com.au/method), [essay platform-ROAS](https://www.bluesensedigital.com.au/essay-platform-roas.html).
- (a) Zijn eindmaatstaf voor het account: **brutowinst eerste 30 dagen gedeeld door acquisitiekosten** (30-day LTGP:CAC). Onder 1 = verlies; 1-2 = zwak, eerst uitzoeken; 2-3 = gezond en schaalbaar; boven 3 = waarschijnlijk te weinig budget. Bron: [Method](https://www.bluesensedigital.com.au/method).
- (b) **Top-of-funnel statics niet afrekenen op last-click ROAS.** Onderin de funnel zie je vaak 7x+, bovenin 2-3x; wie de bovenste uitzet haalt de goedkope instroom weg. Meet op accountniveau. Bron: [samenvatting statics-video](https://glimpse.wozart.com/v/gu051yi4).

Niet gevonden: drempels voor hook rate, hold rate, CTR, first-time impression ratio; minimale spend of tijd voor een oordeel.

---

## 2. Accountstructuur: testen versus schalen

- (a) **Drie taken, niet twaalf campagnes**: één testcampagne, één schaalcampagne (breed, gevoed vanuit de test), en retargeting apart. Bron: [essay concentratie](https://www.bluesensedigital.com.au/essay-concentration.html).
- (a) In de testcampagne: **adsets indelen per concept**, niet per doelgroep of product. Elke adset genoeg budget zodat een winnaar binnen een redelijke termijn leesbaar is, daarna "graduaten" naar schaal. Hoe precies (dupliceren, post-ID) staat er niet.
- (b) **Eén concept per adset, minimaal 3 advertenties per adset**, meer naarmate het budget groeit. Concepten mengen in één adset verwart de doelgroepkeuze en maakt ROAS onbruikbaar. Bron: [samenvatting creative strategy 2026](https://videohighlight.com/v/vUbLw80KTpo).
- (b) Omdat de hit rate rond 5% ligt, heeft een concept **10+ advertenties** nodig voor je er iets over kunt zeggen. Zelfde bron.
- (a) Elke campagne en adset leert apart; data wordt niet gedeeld. Budget over twaalf adsets splitsen geeft twaalf te zwakke tests. Toets vooraf: welke beslissing voedt deze adset, en krijgt hij ooit genoeg conversies? Bron: [essay concentratie](https://www.bluesensedigital.com.au/essay-concentration.html).
- (b) **Budget op de best lopende adsets begrenzen** terwijl je nieuwe concepten blijft testen, zodat één winnaar niet alles opslokt. Bron: [samenvatting high creative volume](https://videohighlight.com/v/hIP72qtXqJo).
- (a) Waarschuwing voor CBO-concentratie: in een audit ging circa 80% van het budget naar de top 1% van de advertenties, de rest kreeg ongeveer een dollar per dag en dus geen oordeel. Advies: concentratie doorbreken zodat een brede basis elk genoeg spend krijgt. Bron: [audit fashion/DPA](https://www.bluesensedigital.com.au/audit-dpa-no-testing-fashion.html).
- (b) Winnaars: **budget verhogen in plaats van uitzetten**; oude toppers opnieuw live zetten. Nieuwe advertenties toevoegen aan een lopende set kan de leerfase resetten, dus voorzichtig. Voorbeeld: account met $350K/maand en 15 actieve advertenties ging naar circa 60 door oude toppers te herlanceren; CAC daalde 20-30%. Bron: [samenvatting creative strategy 2026](https://videohighlight.com/v/vUbLw80KTpo).
- (b) Budgetverdeling over de funnel: 70-90% bovenin, rond 20% midden, 5-10% onderin (de cijfers tellen niet exact op; overgenomen zoals samengevat). Zelfde bron.

Niet gevonden: uitspraak ABO versus CBO als regel, cost caps/bid caps, Advantage+ Shopping, hergebruik van post-ID, exacte budgetten per adset. De video "How To Structure A Meta Ads Account At Every Spend Tier In 2026" behandelt dit waarschijnlijk, maar was niet te openen.

---

## 3. Systeem voor nieuwe winnaars

**Definitie concept (let op: twee versies)**

- (a) Essay en Method: een concept = **persona + invalshoek + aanbod + vorm**. Eén van de vier wijzigen = nieuw concept. Alles daaronder (kop, thumbnail, kleur, lettertype) is iteratie, door hem "verf" genoemd. Bron: [essay concepttesten](https://www.bluesensedigital.com.au/essay-concept-testing.html).
- (b) Statics-video en 2026-video: drie pijlers (persona, invalshoek, aanbod); **vorm is optioneel**. (a) In de Dain Walker-podcast noemt hij vorm een vierde variabele: carrousel, static, video, UGC bereiken andere mensen. Bronnen: [Glimpse](https://glimpse.wozart.com/v/gu051yi4), [Dain Walker](https://www.dainwalker.com/agency-podcast/your-audience-doesnt-want-your-ads-anymore-nathan-perdriau).

**Hoe kiezen wat je maakt**

- (a) **Conceptmatrix**: 3-4 persona's op de ene as, 3-4 invalshoeken op de andere. Kies de 4-6 meest verschillende cellen en brief daarop, elk met vast aanbod en vaste vorm. Bron: [essay concepttesten](https://www.bluesensedigital.com.au/essay-concept-testing.html).
- (a) Ritme "bij serieuze spend": **4-6 nieuwe concepten per maand**. Daaronder heb je te weinig signaal. Hij noemt geen bedrag bij "serieus".
- (a) In 28 van 30 creative audits zag hij hetzelfde gat: te veel aspiratie, te weinig pijnpunt-verhaal. Pijnpunt-hooks met een benoemde nichedoelgroep deden het beter. (b) Mix: 60/40 tot 70/30 pijnpunt boven verlangen.
- (b) Volgorde van werken bij statics: onderzoek (circa 80% van de tijd; pijnpunten, wensen en taal van de klant), dan concept (mensenwerk), dan bouwen, dan variaties, dan controle door een mens, dan live. Begin in een tekstdocument, niet in een ontwerpprogramma. Bron: [Glimpse](https://glimpse.wozart.com/v/gu051yi4).
- (b) Eén variabele tegelijk wijzigen, **invalshoek vóór aanbod**. Bron: [VideoHighlight 2026](https://videohighlight.com/v/vUbLw80KTpo).
- (a) Statics zijn zijn goedkope testmiddel: invalshoeken, persona's en aanbiedingen eerst als static testen voor je video betaalt. (b) Een static kost ongeveer een kwart van een video; met AI rond $1.

**Hoeveel**

- (a) Vuistregel: **1 nieuwe advertentie per $1.000 maandspend**. Bron: [Dain Walker](https://www.dainwalker.com/agency-podcast/your-audience-doesnt-want-your-ads-anymore-nathan-perdriau), [audit CPG](https://www.bluesensedigital.com.au/audit-market-saturation-cpg.html).
- (a) Uitgebreid: reken terug vanaf omzetdoel met gemiddelde spend per advertentie, hit rate en rendement.
- (b) **Nieuw: churn-model.** Meet hoeveel winnaars per maand afvallen, deel door je hit rate. Voorbeeld: 10 winnaars, 20% valt af = 2 vervangen; bij 5% hit rate zijn dat 20 advertenties per winnaar, dus 40 per maand. Hit rate grote accounts 5-15%. Bron: [Glimpse](https://glimpse.wozart.com/v/gu051yi4).
- (a) Pareto: circa 20% van de advertenties krijgt 80% van de spend, circa 4% krijgt 64%. Veel merken met 8 cijfers leunen op twee of drie advertenties.

**Verhouding herhalen/variëren/nieuw**

- De verdeling 50% / 20-30% / 20-30% uit onze notities heb ik in de gelezen bronnen **niet teruggevonden**.
- Collega Gaby (niet Perdriau): circa **80% volgens bewezen formules, 20% verkenning**; bij de meeste merken vindt ze 3-8 winnende videovormen en 4-5 winnende static-vormen. Nieuwe assets elke week of elke twee weken. Bron: [BSD Pod aflevering 3, 6 nov 2025](https://bluesbrotherspodcast.buzzsprout.com/2319661/episodes/18134768-bsd-pod-episode-3-creative-strategy-for-2025-26).
- Niet-Perdriau, wel vrijwel dezelfde rekensom: bureau Exposure noemt 60% herhalen, 20% itereren, 20% nieuw. Bron: [Exposure, 16 juni 2026](https://www.exposure.com.au/blog/how-many-ad-creatives-per-month).

---

## 4. Itereren op een winnende static

- (b) **Opschalen doe je met het concept, niet met de advertentie.** Houd de vorm vast en wissel één pijler: zelfde probleem-vorm voor een andere persona, of voor een ander aanbod. Bron: [Glimpse](https://glimpse.wozart.com/v/gu051yi4).
- (a) Zodra een concept wint: **5-10 variaties** (nieuwe hooks, andere lopende tekst, andere scènes, andere klantquotes) om de levensduur te rekken. Eerst concept, dan iteratie. Bron: [essay concepttesten](https://www.bluesensedigital.com.au/essay-concept-testing.html).
- (b) **Alleen het ontwerp wijzigen is géén nieuw concept.** Meta (Andromeda) groepeert advertenties die op elkaar lijken; micro-variaties zoals achtergrondkleur of pose zijn weggegooid budget. Alleen een andere persona, invalshoek of aanbod telt als nieuw.
- (a) Vergelijkbare advertenties komen bij dezelfde mensen terecht: frequentie omhoog, bereik omlaag. Diversiteit in vorm, presentatie en boodschap verlaagt frequentie. Bron: [Dain Walker](https://www.dainwalker.com/agency-podcast/your-audience-doesnt-want-your-ads-anymore-nathan-perdriau).
- Collega Gaby: werkt een video, zet dan de hook of kop om naar statics om te zien of de boodschap of de vorm het werk doet. Lukt dat niet, dan nieuwe invalshoeken en doelgroepen.

Niet gevonden: een door hem genoemde technische grens wanneer Meta iets als "ander creatief" ziet; een vaste volgorde kop / beeld / bewijs.

---

## 5. Regels voor statics

Alles hieronder (b), bron: [Glimpse-samenvatting "How to Make Static Image Ads That Scale in 2026"](https://glimpse.wozart.com/v/gu051yi4) (video van Blue Sense, 54 min; samenvatting gepubliceerd 11 juli 2026).

**Drie fouten**
1. Statics alleen onderin de funnel gebruiken.
2. Ontwerpwijzigingen aanzien voor nieuwe concepten.
3. Blind varen op last-click.

**Drie taken van een static**
1. Scroll stoppen: óf zo "native" dat het niet als advertentie voelt, óf bewust schurend/clickbait.
2. Boodschap overbrengen: native statics leunen op de primaire tekst; clickbait-statics gebruiken beeld voor nieuwsgierigheid en kop/tekst voor context (denk: YouTube-thumbnail plus titel).
3. Tot actie aanzetten: ondubbelzinnige vervolgstap.

**Helderheid of nieuwsgierigheid: kies een uiterste.** Óf het aanbod is in 3-4 seconden duidelijk, óf de kijker kan bewust niet zien wat er verkocht wordt. Het midden presteert slecht.

**Visuele volgorde**: stuur wat eerst gezien wordt met grootte, contrast en witruimte. **Het eerste element bepaalt het bewustzijnsniveau**: productnaam eerst = lage funnel; probleem eerst = hoger.

**Vormen per bewustzijnsniveau**
| Niveau | Vormen |
|---|---|
| Onbewust | Probleem aanwakkeren, veel primaire tekst, landingspagina |
| Probleembewust | Probleem-statics, native statics |
| Oplossingsbewust | Advertorials, founder-statics |
| Productbewust | Vergelijkingen, voor/na, lijstjes |
| Meest bewust | Aanbod, reviews, productfoto |

De meeste adverteerders maken alleen de onderste twee rijen.

**Voorbeelden die hij goed noemt**: native static over haarverlies met verborgen aanbod naar een educatieve pagina; persoonlijk verhaal via een andere (whitelisted) pagina; clickbait-beeld met lange tekst; advertorial via de pagina van een arts; "paparazzi"-foto. Slecht: half-duidelijke koppen met productfoto, en beeld dat niet bij de tekst past.

(a) Extra uit de podcast: zou je dit organisch posten? Zo nee, dan is het waarschijnlijk een zwakke advertentie of hoort hij onderin de funnel. De landingspagina moet de kleine belofte van de advertentie direct waarmaken.

Niet gevonden bij hem: notitie-app, chatgesprekken, reviewkaarten als benoemde winnende vormen; "lelijke ads" als term.

---

## 6. Verversen en vermoeidheid

- (a) Na meer dan twee keer dezelfde advertentie zien zakt de koopkans naar bijna nul; hij verwijst naar een Meta-rapport van circa vijf jaar oud. Bron: [Dain Walker](https://www.dainwalker.com/agency-podcast/your-audience-doesnt-want-your-ads-anymore-nathan-perdriau). Het getal "30-dagen frequentie onder 2" als harde regel stond daar niet letterlijk.
- (b) Twee oorzaken van vermoeidheid: de advertentie heeft zijn maximale spend bereikt, of de doelgroep is te klein. Oplossing is portefeuillebeheer: meer verschillende concepten, niet meer van hetzelfde.
- (a) Twee overlappende schaalcampagnes leken los elk in orde, samen was de frequentie per persoon 6+. Kijk dus naar frequentie over campagnes heen. Bron: [audit CPG](https://www.bluesensedigital.com.au/audit-market-saturation-cpg.html).
- (a) Blijft de aanvoer achter bij de spend, dan vermoeien winnaars sneller dan ze vervangen worden. Bron: [essay bottleneck](https://www.bluesensedigital.com.au/essay-bottleneck-stage.html).
- Aflevering-omschrijving (niet zijn letterlijke woorden): niet testen midden in Black Friday; hergebruik toppers. Bron: [Remarkable Digital, 9 sept 2025](https://www.remarkabledigital.com.au/podcast/108-2025-ecomm-bfcm-playbook-i-nathan-perdriau-i-blue-sense-digi/). Collega Gaby: oude winnaars live houden en licht opfrissen (banner, tekst), circa 20% nieuw.

**Klein budget (circa €5.000 per maand)**

- (a) Bij $10k budget 400 advertenties lanceren geeft elke advertentie bijna niets; je leert niets. Minder volume, meer kwaliteit.
- (b) $4K-$30K per maand: founder maakt zelf content met simpele middelen, nadruk op script. Kwaliteitsdrempel (bijv. 7 uit 10) vóór je volume opvoert.
- (c) Eigen afleiding voor ons: vuistregel geeft circa 5 nieuwe advertenties per maand; met "één concept per adset, minimaal 3 advertenties" en "elke adset genoeg budget" kom je bij €150-200 per dag op 2-3 concepten tegelijk. Dat sluit aan op onze notitie "drie concepten onder $30k". Bij 5% hit rate en 5 advertenties per maand is een winnaar zeldzaam; statics zijn goedkoop, dus meer statics per concept is verdedigbaar, zolang ze écht verschillen. Dit is mijn redenering, niet zijn uitspraak.

---

## 7. Dag- en weekritme

Geen dagelijkse checklist of kill-regels met getallen gevonden. Wat er wel staat ((a), [Method](https://www.bluesensedigital.com.au/method) en [Capabilities](https://www.bluesensedigital.com.au/capabilities)):

- **Doorlopend**: dagelijks en wekelijks inkoopritme (niet verder uitgewerkt).
- **Wekelijks**: concept-briefings, creatieve review na elke test, acquisitie-MER naast totaal-MER leggen.
- **Maandelijks**: testplan op conceptniveau, knelpunt-review, winst per kanaal op eerste bestelling.
- **Per kwartaal**: 90-dagenplan, plan voor spreiding over vormen, incrementaliteitstest.
- Volgorde van kijken: eerst structuur, dan creatief (nieuw concept of iteratie nodig?), dan of de cijfers kloppen met de boekhouding.
- Signalen van te versnipperd account: spend schommelt bij vast budget; elke week een andere "beste" advertentie; veel campagnes met "beperkt door budget".

Niet gevonden: uitzetregel (bijv. na X keer CPA zonder aankoop), stapgrootte budgetverhoging, vaste lanceerdag.

---

## 8. Kleine accounts en tegendraadse punten

- Kleine accounts: zie 6. Verder: bedrijven onder $10M omzet hebben volgens zijn podcast geen incrementaliteits-tooling nodig; 80-100% van de spend op Meta en Google houden. Bron: [RSS Blue Sense Podcast](https://rss.buzzsprout.com/2319661.rss).
- Tegen "meer volume is beter": volume zonder strategie helpt niet; een account met bijna 200 advertenties per maand had géén volumeprobleem maar een budgetverdelingsprobleem.
- Tegen "kijk per advertentie naar ROAS": doe het per concept/adset, spend is het hoofdsignaal.
- Tegen "statics zijn voor retargeting": statics kunnen op elk niveau, juist bovenin.
- Tegen "hoogste ROAS wint": de campagne met de hoogste ROAS kan het minst toevoegen.
- Tegen "boost je organische posts": hij draait betaalde advertenties los; wel zegt hij dat organisch zijn betaalde funnel 3-4x verbeterde.
- Tegen "meer campagnes bij meer budget": meer budget vraagt meer concentratie.

---

## Andere bronnen (niet Perdriau)

1. **Data** — Admetrics, 2,2 miljoen openbare Meta-advertenties van 8.007 webwinkels (1 dec 2026): video wint 8,1% van de keren, beeld 5,7%; gemiddelde advertentie vermoeit na circa drie weken; gemiddeld merk lanceert 3,8 nieuwe creatives per week, topkwart circa 19 en wint 1,3x zo vaak; 32% van de merken had in tien weken geen enkele winnaar. "Winnaar" wordt niet gedefinieerd; gebaseerd op de advertentiebibliotheek, dus zonder spend. [Bron](https://www.admetrics.io/post/2-million-meta-ads-decoded)
2. **Data (via derde)** — Motion, 550.000 advertenties, $1,3 miljard spend, zoals weergegeven door Alex Neiman (17 mrt 2026): circa 5% wordt winnaar (gedefinieerd als 10x de mediane spend per advertentie in het account), circa de helft krijgt nauwelijks spend. Motion's eigen pagina kon ik niet openen. [Bron](https://alexneiman.com/meta-ads-creative-testing-5-percent-winners/)
3. **Data, kleine steekproef** — Alex Neiman, 6 merken, 1.847 creatives: 5,1% winnaars; concept-eerst testen 6,8% tegen 3,9% bij volume-eerst. **Mening**: 72 uur en 1.000 vertoningen wachten, dan onderste 60% uitzetten. Zelfde bron.
4. **Meta's advies, weergegeven door Jon Loomer** (20 okt 2025): diversiteit is officieel advies; verschillen moeten groot zijn, niet subtiel; de oude aanbeveling van maximaal zes advertenties per adset is losgelaten. **Mening Loomer**: meer is niet per se beter, begin klein. [Bron](https://www.jonloomer.com/meta-andromeda-creative-diversification/)
5. **Mening** — Jon Loomer (6 mei 2026): begin met een paar echt verschillende advertenties; snoeien lijkt te helpen bij zwakke resultaten; noemt het zelf een vermoeden. Harde grens is 50 advertenties per adset. [Bron](https://pubcast.jonloomer.com/does-adding-more-ads-actually-hurt-performance/)
6. **Data** — Haus, 640 incrementaliteitstests (28 juli 2025; gemiddelde adverteerder $14M per jaar, dus grote accounts): alleen-klik rapportage onderschat Meta circa 15%; 58% van de merken haalde meer uit handmatige campagnes dan uit Advantage+; upper-funnel bracht 81% nieuwe klanten tegen 67%. [Bron](https://www.haus.io/blog/the-meta-report-lessons-from-640-haus-incrementality-experiments)
7. **Deels Meta, deels mening** — Common Thread Collective (9 sept 2026): Meta toont sinds 26 aug 2026 per adset een diversiteitsscore (laag/midden/hoog), door Meta "in ontwikkeling" genoemd. Dat kleur, uitsnede of kop wijzigen niet telt, is de mening van de auteur. [Bron](https://commonthreadco.com/blogs/coachs-corner/metas-new-creative-diversity-score-is-live-in-ads-manager-what-ecommerce-brands-must-act-on-now)
8. **Mening op eigen klantdata** — Biddyco (26 sept 2026, circa 100 accounts): 10-30% van de advertenties krijgt 70-80% van de spend; kleine budgetten 3-6 sterke, verschillende advertenties; één concept testen met 2-4 variaties. [Bron](https://www.biddyco.com/blog-posts/how-many-ads-per-ad-set-meta)

---

## Niet gelukt / geblokkeerd

- YouTube-video's zelf (toestemmingsverzoek niet beantwoord): "Every Spend Tier" (Nn5yt6DVVKs), "$400M a Year" (aFRMC2gNbLM), "Copywriting Masterclass" (LoL1w-k9Mgg). Ook hun VideoHighlight-pagina's en Motion's bibliotheek (verwijst door naar runneth.com) waren niet te openen.
- X-profiel, LinkedIn-posts (o.a. zijn post dat de frequentie-metriek verkeerd gelezen wordt) en de Spotify-aflevering van eCommerce Australia: door de sites zelf geweigerd.
- De YouTube-pagina van "Meta Ads Mini Master Class" (The Founders Method, 16 april 2026) gaf alleen de omschrijving.

# Brandons variantengolven volgen (werkwijze voor de twee golf-agents)

Vastgesteld 25-12-2026 in de hoofdchat, in opdracht van Ivar: "als ze een echte winner hebben, dan maken ze ineens van die ad allemaal varianten. En die gooien ze dan ineens live. Dus hetzelfde concept, maar dan met andere varianten. Die agent moet op een perfecte manier gaan bijhouden wanneer ze dat doen."

Projectdocument: claude/brandon-golven-werkwijze.md. Kopie: regels/ in de repo.
- Statics-golf-agent houdt bij: claude/brandon-golven-statics.md
- Video-golf-agent houdt bij: claude/brandon-golven-videos.md
Elke agent schrijft alleen in zijn eigen document.

## 1. Het idee
Uitgave en omzet staan niet in de Ad Library. Wel zichtbaar is waar Brandon opnieuw werk in steekt. Maakt hij van een ad die al even loopt ineens een reeks varianten, dan is die ad (de moeder) het bewijs. De golf wijst de winnaar aan. De varianten zelf zijn nog niet bewezen.

## 2. Twee bewezen voorbeelden (meting 25-12, 900 van ongeveer 930 actieve video's)
1. **De generaal-meme.**
   - Moeder 1429752535811389 ("Traded my privacy, my dignity, and my girlfriend's trust"), live 14-11, rang 12.
   - Dag 20 (4-12): drie varianten met een andere persoon: vriend 4926396547593640, man 3355174724674679, groepsapp 1338219338406660.
   - Dag 27 tot 34 (11, 13 en 18-12): acht scripts in ongeveer vijftien talen, ongeveer 110 video's.
   - Van die 110 hebben er 50 al "Weinig weergaven" en staan er 10 in de top 100. Dus: de moeder en de vorm zijn bewezen, een willekeurige variant niet.
2. **"Dag 5 zonder als eerste te appen".**
   - Moeder 1700807671635149 (Chinees), live 28-11, rang 38.
   - Dag 12 (10-12): hetzelfde script in het Engels, Duits, Nederlands, Frans, Spaans, Italiaans en Portugees. Dit is een taalgolf.
**Nog geen bewijs:** op 20-12 gingen ongeveer 50 video's van 12 seconden live (vier koppen, veel talen: "Who likes who more?", "Is he hiding something?", "We're not serious", "Who's carrying this relationship?"). Een moeder is niet gevonden, 30 van de 50 hebben "Weinig weergaven" en geen staat in de top 100. Volgen, niet als winnaar melden.
Laatste startdatum op 25-12: 20-12 (video, filter video; één ad van 21-12 in de Meta-zoekfunctie).

## 3. Begrippen
- **Batch:** alles wat op één dag start. Een batch met losse, verschillende concepten is een test en geen golf.
- **Concept:** dezelfde vorm plus dezelfde invalshoek (hook-zin, opbouw, soort beeld). Vergelijk op beeld en hook, niet alleen op de kop.
- **Variantengolf (sterkste signaal):** 3 of meer nieuwe ads van hetzelfde concept binnen 4 dagen, met een echt verschil (andere persoon, hook, personage, chat of eerste beeld), terwijl er al een moeder is die 7 dagen of langer loopt. Vertalingen van één script tellen samen als één.
- **Taalgolf (goed signaal):** één script dat 7 dagen of langer liep, komt in 3 of meer nieuwe talen.
- **Conceptuitrol (nog geen signaal):** veel nieuwe ads van één concept zonder moeder. Volgen en na 7 en 14 dagen opnieuw kijken.
- **Regioversie:** zelfde script met andere namen en details. Telt niet als variant.

## 4. Oordeel over de moeder
| Oordeel | Voorwaarde |
|---|---|
| **Bewezen winnaar** | variantengolf, moeder nog actief, 14 dagen of ouder, geen "Weinig weergaven", en in de top 100 van zijn lijst |
| **Sterk** | variantengolf of taalgolf, moeder 7 dagen of ouder en nog actief, maar één voorwaarde ontbreekt (noem welke) |
| **Volgen** | conceptuitrol zonder moeder, of golf met een moeder die uit staat |
Tweede golf op dezelfde moeder: altijd bovenaan het bericht. Moeder uitgezet na de golf: melden, dat verzwakt het signaal.

## 5. Meten (elke run)
Browser: altijd deviceId 0e5bddef-e72b-45c3-920f-4ae6d204c4ae (Browser 0e5b, lghunter1403@gmail.com). Ivar hoeft daar niet voor gevraagd te worden. Eigen nieuw tabblad, aan het eind sluiten. Open nooit business.facebook.com. Geen CAPTCHA oplossen; na drie mislukte pogingen stoppen en melden.

Link (vul MEDIA in: `video` voor video's, `image_and_meme` voor statics; het filter `image` mist ongeveer 1.190 statics):
`https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=ALL&media_type=MEDIA&search_type=page&sort_data[mode]=total_impressions&sort_data[direction]=desc&view_all_page_id=1173578719177352`
De datumfilter van de pagina betekent "getoond op of na" en niet "gestart op of na". Filter dus zelf op de startdatum op de kaart.

**Stap A, laden.** Plak dit in het tabblad. Gewoon naar beneden scrollen loopt vast rond 360 ads; daarom steeds een stuk terug en weer omlaag.
```js
window.G=new Map();window.running=true;window.done=false;
window.grab=()=>{for(const e of [...document.querySelectorAll('span,div')].filter(e=>e.children.length===0&&/^Bibliotheek-ID: \d+/.test(e.textContent))){const id=e.textContent.match(/\d+/)[0];if(G.has(id))continue;let c=e;while(c.parentElement&&(c.parentElement.innerText.match(/Bibliotheek-ID:/g)||[]).length===1)c=c.parentElement;G.set(id,{r:G.size+1,t:c.innerText})}return G.size};
window.run=async()=>{let still=0,last=0;while(running&&still<12){for(const o of [9000,5000,2500,1000,0]){window.scrollTo(0,document.body.scrollHeight-o);await new Promise(r=>setTimeout(r,700))}await new Promise(r=>setTimeout(r,2500));const n=grab();still=n===last?still+1:0;last=n}window.done=true};run();1
```
Kijk om de paar minuten met `JSON.stringify([G.size,window.done])`. Vergelijk het eindaantal met het aantal boven aan de pagina en noteer beide. Is minder dan 90% geladen, schrijf dan "onvolledige scan" en noem geen ads verdwenen. Staat de pagina niet in het Nederlands, pas dan de zoekwoorden aan.

**Stap B, alleen het nieuwe tonen.** Zet VANAF op de startdatum van de laatste geslaagde scan min 1 dag.
```js
window.running=false;const VANAF='2026-12-24';const M={jan:'01',feb:'02',mrt:'03',apr:'04',mei:'05',jun:'06',jul:'07',aug:'08',sep:'09',okt:'10',nov:'11',dec:'12'};
window.rows=[...G.entries()].map(([id,v])=>{const t=v.t.replace(/\u200b/g,'');const d=t.match(/(?:vanaf|sinds) (\d+) (\w+)\.? (\d{4})/);const L=t.split('\n').map(s=>s.trim()).filter(Boolean);const g=L.indexOf('Gesponsord');const w=L.findIndex(s=>/^WWW\..*\.COM$/i.test(s));return [v.r,'i'+id.slice(0,6)+'-'+id.slice(6),d?d[3]+'-'+M[d[2].toLowerCase().slice(0,3)]+'-'+d[1].padStart(2,'0'):'?',/Weinig weergaven/i.test(t)?'laag':'',(L[g+1]||'').slice(0,90),w>0?(L[w+1]||'').slice(0,70):'']});
const per={};rows.forEach(p=>per[p[2]]=(per[p[2]]||0)+1);const uit=rows.filter(p=>p[2]>=VANAF||p[2]=='?'||p[0]<=40).map(p=>p.join(' ¦ '));
document.body.innerHTML='<article><pre id=o></pre></article>';document.getElementById('o').textContent=JSON.stringify(per)+'\n'+uit.join('\n');uit.length
```
Lees daarna met get_page_text. Haal nooit de hele lijst binnen: die kost veel gebruik en is niet nodig, want elke kaart draagt zijn eigen startdatum. Het streepje in het ID moet erin blijven bij het uitlezen, anders wordt een deel van de nummers verborgen; haal het weg voor je het opschrijft. Het vaste ID-lijstje van moeders zoek je op met `rows.filter(p=>['i...'].includes(p[1]))`.

**Stap C, groeperen.** Leg de nieuwe ads per startdag naast elkaar op hook en opbouw, over de talen heen. Zoek bij elke groep van 3 of meer de moeder: zoek in `G` op woorden uit de hook, ook vertaald, en kijk naar oudere startdatums.

**Stap D, kijken.** Open bij elke mogelijke golf de moeder en minstens twee varianten en bekijk het beeld. Een golf zonder bekeken beeld is "mogelijk", niet "bevestigd".

**Zonder pc of Chrome:** gebruik ads_library_search (page_ids 1173578719177352, ACTIVE, limit 50, nieuwste eerst). Daarmee zie je of er een nieuwe batch is en welke koppen, maar geen beeld, rang of soort ad. Schrijf er dan bij: "alleen koppen, video of static onbekend".

## 6. Na 7 en 14 dagen
Kijk van elke golf welke varianten nog actief zijn, geen "Weinig weergaven" hebben en in de top 100 staan. Dat zijn de varianten om als eerste na te maken. Noteer ook hoe vaak een golf goed voorspelde, en pas zo nodig de regels in hoofdstuk 4 aan met de reden erbij.

## 7. Wat naar Ivar gaat
Alleen bericht bij een nieuwe golf, een oordeel dat verandert, of een scan die niet lukte. Is er niets nieuws: één regel.
Bij een golf, in gewone taal en hooguit 12 regels:
1. Wat de moeder is, hoe lang hij loopt, zijn plek, en het oordeel.
2. Wat Brandon varieert en wat hij gelijk houdt.
3. Beeld van de moeder en van 2 tot 4 varianten naast elkaar (schermafbeeldingen).
4. Hebben wij hem al, en met welk resultaat (claude/statics-bibliotheek.md, claude/video-stand.md, claude/nagemaakt-register.md).
5. Voorstel welke we namaken en in welke volgorde, met één ja/nee-vraag.
Engelse originelen eerst. Alleen voorstellen wat past bij Ollie: geen vraag- of chatfunctie, geen deellink, geen filmfragmenten, geen bekende mensen.

## 8. Taakverdeling
De golf-agents meten, beoordelen en stellen voor. Ze bouwen niets, zetten niets in Meta en geven geen Higgsfield-tegoed uit. Na Ivars ja schrijven ze de winnaar in hun eigen document onder "Goedgekeurd om te maken". De bouwende agents (Ollie statics-agent en video-agent 1 en 2) lezen dat daar. De dagelijkse scan uit claude/brandon-statics-volgplan.md hoofdstuk 4 hoeft de statics-agent niet nog eens te doen als de golf-agent die dag al heeft gescand.

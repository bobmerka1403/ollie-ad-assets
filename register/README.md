# Ad-register What Ollie Thinks

Eén regel per ad: hoe hij eruitziet, wat erop staat, wat ermee getest werd en wat het opleverde.
Gemaakt op 19 december 2026. Meta en Shopify zijn alleen gelezen.

## Bestanden
- `ads_register.json`: het register (bron). `findings` is een lijst, `all_text_on_image` de volledige tekst.
- `ads_register.csv`: dezelfde gegevens als tabel (bevindingen gescheiden door ` | `). Wordt elke keer opnieuw geschreven uit de JSON; pas de CSV dus niet met de hand aan.
- `sheets/`: contactbladen per vorm, van best naar slechtst, hooguit 8 ads per blad, elk beeld 480 px breed.
- `analyse_2026-12-19.md`: wat de data zegt (gecontroleerde vergelijkingen, ranglijsten, variantenkaarten).
- `register_ad.py`: nieuwe ad toevoegen. `update_results.py`: verse cijfers inlezen. `make_sheets.py`: contactbladen opnieuw maken.

## Wat staat erin (148 ads)
Alle ads met €20 of meer uitgave over de hele looptijd (119), alle ads die op 19-12 actief waren, en de concepten voor 21-12 (DE en NL "SIT opvolgers", UK verhaalfilm 2 lengtetest).

## Velden
| Veld | Betekenis |
|---|---|
| ad_id, ad_name, creative_id | Zoals in Meta. Bij concepten is ad_id het concept-id. |
| adset_name, adset_id, campaign | Set en campagne in Meta. |
| country, language | Land van de set; taal van het beeld. |
| status_today | actief, pauze (ad, set of campagne uit), concept. |
| first_day, last_day | Eerste en laatste dag met uitgave. |
| media_type | beeld, video of carrousel. |
| image_path | Bestand in deze repo (bij video het videobestand, bij carrousel kaart 1). "bron niet gevonden" als het er niet is. |
| image_commit_live | De commit van dat bestand op of voor de eerste dag met uitgave. Staat er dat het bestand later is toegevoegd, dan is niet te bewijzen dat dit de versie is die draaide. |
| image_match_basis | Waarop de koppeling tussen ad en bestand rust (beeldnaam in Meta, zelfde beeld-hash, ad-naam, README). |
| generator_file | Het script waaruit het beeld komt, als dat in de repo staat. |
| text_source | "generator" = elke regel is teruggevonden in de generatorbron én op het beeld nagekeken; "afgelezen van beeld" = geen generator, tekst van het beeld overgenomen; "bron niet gevonden"; "n.v.t. (video)". |
| hook | De eerste regel die een kijker op het beeld leest. |
| all_text_on_image | Elk woord op het beeld, letterlijk, in leesvolgorde. Tijdstempels van berichten staan achter het bericht. |
| words_on_image | Aantal woorden in all_text_on_image. |
| format, format_detail | Vorm in één vaste term (voor filteren) en de precieze omschrijving. |
| theme | Licht, donker, kleur of foto. |
| has_ollie_mascot, has_person_photo, has_closing_line_free_preview, has_star_rating | ja of nee: Ollie-logo of mascotte in beeld; foto of getekend portret van een persoon; slotregel met gratis preview op het beeld; sterren (4,7). |
| person | De persoon of het pijnpunt: situationship, beste vriend, ex, lange relatie, talking stage, effort, geen. |
| findings | Elke Ollie-bevinding op het beeld als eigen punt, met de cijfers. |
| answer_withheld | ja = de ad roept een vraag op en houdt Ollies antwoord achter; nee = het antwoord of de conclusie staat op het beeld. |
| primary_text, headline, description, link, button | De advertentietekst zoals Meta hem bewaart. Meerdere versies staan achter elkaar met ` || `. |
| url_tags_version | nieuw = met ad_id (bestelling is aan de ad te koppelen); oud = alleen utm; geen. |
| parent, what_changed | De ad waarvan deze is afgeleid en wat er anders is (taal, hook, bevinding, uiterlijk). "onbekend" als het niet te bepalen is. |
| test_variable | Wat de set tussen zijn ads varieerde: vorm, bevinding, hook, persoon of gemengd. |
| spend, impressions, ctr_link_pct | Uit Meta, hele looptijd. |
| shopify_orders, shopify_revenue, shopify_roas | Bestellingen met deze ad als eerste klik; omzet na terugbetaling; omzet gedeeld door uitgave. |
| roas_note | Altijd "ondergrens" (niet elke bestelling is aan een ad te koppelen); "dun" bij minder dan 5 bestellingen. |
| meta_roas, frequency_30d | Volgens Meta. |
| verdict | winner = €60+ en ROAS 1,3+; near = 0,8 tot 1,3 bij €60+; loser = onder 0,8 bij €60+; te weinig data = onder €60. |
| verdict_basis | "ad", of "creative" als de ad zijn UTM deelt met een kopie in een andere set. Dan zijn de bestellingen niet te scheiden en telt het geheel. |
| creative_family, creative_spend, creative_orders, creative_roas | Alleen gevuld bij gedeelde UTM: de cijfers van origineel en kopie samen. |
| results_date | Datum van de cijfers. |
| video_length_s | Lengte van de video in seconden. |
| notes, registered_on | Opmerkingen; datum van registratie. |

## Een nieuwe ad registreren
Doe dit in de generator, direct nadat het beeld is gerenderd. Dan komt de tekst uit de bron en hoeft niemand hem later af te lezen.

```python
import sys; sys.path.insert(0, 'register')          # pad naar deze map
from register_ad import register_ad
register_ad(
    ad_name='SIT_compare_sweetest_DE_2026-12-21',     # exact de naam die de ad in Meta krijgt
    image_path='2026-12-21-de-nl-sit-opvolgers/SIT_compare_sweetest_DE.jpg',
    generator_file='generators/sit_opvolgers_nlde/gen.py',
    language='DE', country='DE', person='situationship', format='compare-kaart',
    hook='Er sagt „du fehlst mir“. Acht Monate Chat zeigen, wann.',
    all_text_on_image=alle_tekst,                     # elk woord, in leesvolgorde
    findings=['alle 10 liefste berichten binnen 24 uur', '23x "mal schauen"'],
    parent='SIT_compare_situationship_v2_UK_2026-12-05',
    what_changed='taal: Duits; nieuwe kop',           # één ding, als het een test is
    test_variable='vorm (5 vormen, zelfde persoon)')
```

Extra velden uit de tabel hierboven mogen mee als trefwoord (bijvoorbeeld `answer_withheld='ja'`, `has_star_rating='ja'`). Een naam die al bestaat wordt geweigerd; met `update=True` worden alleen de meegegeven velden overschreven. Vanaf de opdrachtregel: `python3 register/register_ad.py --help`.

Regels:
1. Gebruik voor `format` en `person` de termen die al in het register staan, anders kloppen de tabellen niet meer.
2. Vul `parent` en `what_changed` altijd in. Een variant die twee dingen tegelijk verandert is geen test; schrijf dan beide op.
3. Staat de ad in Meta, vul dan ad_id, creative_id, set en advertentietekst aan (met `update=True`).
4. Commit de JSON en de CSV samen met het beeld.

## Resultaten bijwerken
Maak een CSV met de kolommen `ad_id` (of `ad_name`), `spend`, `orders`, `revenue` en eventueel `frequency`, `impressions`, `ctr_link`, `meta_roas`, `status`, `first_day`, `last_day`. Dan:

```
python3 register/update_results.py resultaten.csv --date 2026-12-26
python3 register/make_sheets.py
```

Het script rekent de ROAS en het oordeel opnieuw uit, meldt welke oordelen zijn veranderd en welke regels het niet kon koppelen. Komt een ad-naam twee keer voor (zelfde ad in twee sets), dan is `ad_id` verplicht. Bij ads met `verdict_basis` "creative" (gedeelde UTM) zijn cijfers per ad niet betrouwbaar; lever daar de cijfers van het geheel aan of laat de regel weg.

## Hoe het register is gemaakt
- Resultaten: `account_winnaars_2026-12-19_per_ad.csv` (Meta-uitgave, Shopify eerste klik).
- Ad, set, status en advertentietekst: Meta, gelezen op 19-12.
- Beeld: gekoppeld via de beeldnaam die Meta bij de beeld-hash geeft, de ad-naam en de datum. Beelden met dezelfde hash zijn hetzelfde bestand.
- Tekst: elk beeld is bekeken en overgeschreven; waar een generator bestaat is elke regel daarna automatisch teruggezocht in de generatorbron (alle versies in de git-geschiedenis).
- Wat niet te vinden was staat er als "bron niet gevonden", "onbekend" of "niet teruggegeven". Er is niets geraden.

## Bekende beperkingen
- De repo begint op 19-11; van oudere beelden is niet te bewijzen dat het bestand de versie is die draaide.
- Van video's is de tekst in beeld niet uitgeschreven.
- De testvariabele per set is afgeleid uit de ad-namen, behalve bij de sets waarvan alle beelden zijn bekeken.

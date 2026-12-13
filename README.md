# ollie-ad-assets
Creatives only (images/video). No customer data.

## 2026-12-13-rel-ex-uk (UK RELATIE2 "lang samen" en UK EX2 "uit het niets")
Twee statics-sets in vormen die wij nog niet draaiden (bron: inventaris What Brandon Thinks van 12-12, claude/vormenbank.md). Alleen de opbouw is overgenomen; verhaal, namen en cijfers zijn van ons.
Bestandsnaam: `<PIJNPUNT>_<SET>_<NN>_<vorm>[_kNN].png`. NN is het nummer van de ad in de set; kNN de kaart van een carrousel.
Mappen: `UK-RELATIE2_lang-samen/` (10 ads, 20 beelden), `UK-EX2_uit-het-niets/` (10 ads, 25 beelden), `foto/` (bronbeelden), `overzicht_*.jpg`.
Generator: `generators/rel_ex_uk/gen.py`. Niets hiervan staat in Meta.

### Aanvulling 13-12: UK BF2 "gewoon vrienden" en UK SIT4 "geen label"

Zelfde map (`2026-12-13-rel-ex-uk/`), zelfde naamgeving: `<PIJNPUNT>_<SET>_<NN>_<vorm>[_kNN].png`.

- `UK-BF2_gewoon-vrienden/` 9 ads, 20 beelden (01 rapportpagina 7 kaarten, 02 lange chat 6 kaarten, 03 t/m 09 los beeld)
- `UK-SIT4_geen-label/` 9 ads, 15 beelden (01 rapportpagina 7 kaarten, 02 t/m 09 los beeld)
- `UK-EX2_uit-het-niets/` is nu 9 ads (10 exit interview geschrapt), `UK-RELATIE2_lang-samen/` blijft 10.
- `overzicht_<SET>.jpg` per set: eerste kaart van elke ad. Opnieuw maken met `generators/rel_ex_uk/overzicht.py`.
- Generator: `generators/rel_ex_uk/gen_bf_sit.py` (gebruikt de vormen uit `gen.py`).

Versie van 13-12 middag: elke ad volgt de situatie, de bevinding en de grap van een winnende ad van What Brandon Thinks (in onze eigen zinnen)
of gebruikt een eigen best verkopende bevinding. Welke ad waarop is gebouwd staat in het projectdocument `claude/statics-vier-sets-uk-2026-12-13.md`.

Status: alleen bestanden. Niets hiervan staat in Meta.

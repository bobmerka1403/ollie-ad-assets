#!/usr/bin/env python3
"""Ad-register: een nieuwe ad toevoegen aan register/ads_register.json en de CSV opnieuw schrijven.

Gebruik vanuit een generator (direct na het renderen van het beeld):

    import sys; sys.path.insert(0, '<repo>/register')
    from register_ad import register_ad
    register_ad(
        ad_name='SIT_compare_sweetest_DE_2026-12-21',
        image_path='2026-12-21-de-nl-sit-opvolgers/SIT_compare_sweetest_DE.jpg',
        generator_file='generators/sit_opvolgers_nlde/gen.py',
        language='DE', country='DE', person='situationship',
        format='compare-kaart',
        hook='Er sagt „du fehlst mir“. Acht Monate Chat zeigen, wann.',
        all_text_on_image='...elk woord op het beeld...',
        findings=['alle 10 liefste berichten binnen 24 uur', '23x "mal schauen"'],
        parent='SIT_compare_situationship_v2_UK_2026-12-05',
        what_changed='taal: Duits; nieuwe kop',
        test_variable='vorm (5 vormen, zelfde persoon)')

Of vanaf de opdrachtregel:

    python3 register/register_ad.py --ad-name X --image-path p.png --generator-file g.py \
        --language EN --country UK --person situationship --format reddit-post \
        --hook "..." --text-file tekst.txt --finding "..." --finding "..." \
        --parent Y --what-changed "..." --test-variable "..."

Een ad-naam die al bestaat wordt geweigerd, tenzij update=True / --update (dan worden alleen de
meegegeven velden overschreven; resultaten en Meta-velden blijven staan).
"""
import argparse, csv, datetime, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_REGISTER = os.path.join(HERE, 'ads_register.json')

# Vaste kolomvolgorde van de CSV. De JSON heeft dezelfde sleutels; findings is daar een lijst.
FIELDS = [
    'ad_id', 'ad_name', 'creative_id', 'adset_name', 'adset_id', 'campaign', 'country', 'language',
    'status_today', 'first_day', 'last_day',
    'media_type', 'image_path', 'image_commit_live', 'image_match_basis', 'generator_file', 'text_source',
    'hook', 'all_text_on_image', 'words_on_image',
    'format', 'format_detail', 'theme', 'has_ollie_mascot', 'has_person_photo', 'has_closing_line_free_preview',
    'has_star_rating', 'person', 'findings', 'answer_withheld',
    'primary_text', 'headline', 'description', 'link', 'button', 'url_tags_version', 'meta_copy_source',
    'parent', 'what_changed', 'test_variable',
    'spend', 'impressions', 'ctr_link_pct', 'shopify_orders', 'shopify_revenue', 'shopify_roas', 'roas_note',
    'meta_roas', 'frequency_30d', 'verdict', 'verdict_basis',
    'creative_family', 'creative_spend', 'creative_orders', 'creative_roas', 'results_date',
    'video_length_s', 'notes', 'registered_on',
]

MIN_SPEND = 60.0      # onder dit bedrag: te weinig data
WIN_ROAS = 1.3        # winner vanaf deze ROAS (Shopify eerste klik)
NEAR_ROAS = 0.8       # near tussen 0,8 en 1,3; daaronder loser
THIN_ORDERS = 5       # minder bestellingen dan dit: "dun"


def verdict(spend, roas):
    """Oordeel volgens de vaste regels van het register."""
    try:
        spend = float(spend)
    except (TypeError, ValueError):
        return 'te weinig data'
    if spend < MIN_SPEND:
        return 'te weinig data'
    try:
        roas = float(roas)
    except (TypeError, ValueError):
        return 'te weinig data'
    if roas >= WIN_ROAS:
        return 'winner'
    if roas >= NEAR_ROAS:
        return 'near'
    return 'loser'


def roas_note(orders):
    try:
        orders = float(orders)
    except (TypeError, ValueError):
        return 'ondergrens'
    return 'ondergrens; dun' if orders < THIN_ORDERS else 'ondergrens'


def load(path=DEFAULT_REGISTER):
    if not os.path.exists(path):
        return []
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def _cell(v):
    if isinstance(v, list):
        return ' | '.join(str(x) for x in v)
    if v is None:
        return ''
    return v


def write_csv(rows, json_path=DEFAULT_REGISTER):
    csv_path = os.path.splitext(json_path)[0] + '.csv'
    extra = sorted({k for r in rows for k in r} - set(FIELDS))
    with open(csv_path, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=FIELDS + extra)
        w.writeheader()
        for r in rows:
            w.writerow({k: _cell(r.get(k, '')) for k in FIELDS + extra})
    return csv_path


def save(rows, path=DEFAULT_REGISTER):
    """Schrijft de JSON en daarna de CSV met dezelfde gegevens."""
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(rows, f, ensure_ascii=False, indent=1)
        f.write('\n')
    os.replace(tmp, path)
    return write_csv(rows, path)


def register_ad(ad_name, image_path, generator_file, language, country, person, format, hook,
                all_text_on_image, findings, parent, what_changed, test_variable,
                register_path=DEFAULT_REGISTER, update=False, **extra):
    """Voegt een rij toe (of werkt hem bij met update=True) en schrijft JSON + CSV. Geeft de rij terug."""
    if not ad_name or not str(ad_name).strip():
        raise ValueError('ad_name is verplicht')
    if isinstance(findings, str):
        findings = [x.strip() for x in findings.split('|') if x.strip()]
    findings = list(findings or [])
    unknown = set(extra) - set(FIELDS)
    if unknown:
        raise ValueError('onbekende velden: ' + ', '.join(sorted(unknown)))
    rows = load(register_path)
    given = dict(ad_name=ad_name, image_path=image_path, generator_file=generator_file, language=language,
                 country=country, person=person, format=format, hook=hook,
                 all_text_on_image=all_text_on_image, findings=findings, parent=parent,
                 what_changed=what_changed, test_variable=test_variable)
    given['words_on_image'] = len(str(all_text_on_image or '').split())
    given.update(extra)
    existing = [r for r in rows if r.get('ad_name') == ad_name]
    if existing and not update:
        raise ValueError(f'ad_name staat al in het register: {ad_name} (gebruik update=True om bij te werken)')
    if existing:
        for r in existing:
            r.update(given)
        row = existing[0]
    else:
        row = {k: '' for k in FIELDS}
        row.update({
            'ad_id': 'nog niet in Meta', 'creative_id': 'nog niet in Meta', 'status_today': 'gerenderd, nog niet in Meta',
            'media_type': 'beeld', 'text_source': 'generator (bij het renderen geregistreerd)',
            'primary_text': 'nog niet in Meta', 'headline': 'nog niet in Meta', 'description': 'nog niet in Meta',
            'link': 'nog niet in Meta', 'button': 'nog niet in Meta', 'url_tags_version': 'nog niet in Meta',
            'spend': 0, 'shopify_orders': 0, 'shopify_revenue': 0, 'shopify_roas': '', 'roas_note': '',
            'verdict': 'te weinig data', 'verdict_basis': 'ad', 'findings': [],
            'registered_on': datetime.date.today().isoformat(),
        })
        row.update(given)
        rows.append(row)
    save(rows, register_path)
    return row


def main(argv=None):
    p = argparse.ArgumentParser(description='Voeg een ad toe aan het ad-register.')
    p.add_argument('--ad-name', required=True)
    p.add_argument('--image-path', required=True)
    p.add_argument('--generator-file', required=True)
    p.add_argument('--language', required=True)
    p.add_argument('--country', required=True)
    p.add_argument('--person', required=True)
    p.add_argument('--format', required=True)
    p.add_argument('--hook', required=True)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument('--text', help='alle tekst op het beeld')
    g.add_argument('--text-file', help='bestand met alle tekst op het beeld')
    p.add_argument('--finding', action='append', default=[], help='een bevinding; herhaal voor meer')
    p.add_argument('--parent', required=True)
    p.add_argument('--what-changed', required=True)
    p.add_argument('--test-variable', required=True)
    p.add_argument('--register', default=DEFAULT_REGISTER)
    p.add_argument('--update', action='store_true')
    a = p.parse_args(argv)
    text = a.text if a.text is not None else open(a.text_file, encoding='utf-8').read().strip()
    row = register_ad(a.ad_name, a.image_path, a.generator_file, a.language, a.country, a.person, a.format,
                      a.hook, text, a.finding, a.parent, a.what_changed, a.test_variable,
                      register_path=a.register, update=a.update)
    print(f"geregistreerd: {row['ad_name']} ({len(load(a.register))} ads in het register)")


if __name__ == '__main__':
    try:
        main()
    except ValueError as e:
        sys.exit('fout: ' + str(e))

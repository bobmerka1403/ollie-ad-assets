#!/usr/bin/env python3
"""Ad-register: verse resultaten inlezen en de resultaatvelden en oordelen bijwerken.

    python3 register/update_results.py resultaten.csv [--register register/ads_register.json] [--date 2026-12-26]

De CSV heeft een kopregel met minstens: ad_id of ad_name, spend, orders, revenue.
Optioneel: frequency, impressions, ctr_link, meta_roas, status, first_day, last_day.
(orders en revenue = Shopify eerste klik; revenue na terugbetaling.)

Koppelen gaat eerst op ad_id, anders op ad_name. Staat een ad_name meer dan eens in het register
(zelfde ad in twee sets), dan is ad_id verplicht en wordt de regel overgeslagen. Regels die niet te
koppelen zijn worden gemeld en overgeslagen. ROAS = revenue / spend; het oordeel volgt de regels
in register_ad.py (winner vanaf 60 euro en 1,3; near 0,8 tot 1,3; loser onder 0,8; anders te weinig data).
"""
import argparse, csv, datetime, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from register_ad import DEFAULT_REGISTER, load, save, verdict, roas_note


def num(v):
    if v is None:
        return None
    s = str(v).strip().replace('€', '').replace(' ', '')
    if s == '':
        return None
    if ',' in s and '.' not in s:
        s = s.replace(',', '.')
    return float(s)


def update(results_csv, register_path=DEFAULT_REGISTER, date=None):
    date = date or datetime.date.today().isoformat()
    rows = load(register_path)
    by_id, by_name = {}, {}
    for r in rows:
        by_id[str(r.get('ad_id', ''))] = r
        by_name.setdefault(r.get('ad_name', ''), []).append(r)
    updated, skipped, changed = [], [], []
    with open(results_csv, newline='', encoding='utf-8-sig') as f:
        rd = csv.DictReader(f)
        cols = set(rd.fieldnames or [])
        if not ({'ad_id', 'ad_name'} & cols) or not {'spend', 'orders', 'revenue'} <= cols:
            raise ValueError('de CSV mist kolommen: nodig zijn ad_id of ad_name, en spend, orders, revenue')
        for line in rd:
            aid = (line.get('ad_id') or '').strip()
            name = (line.get('ad_name') or '').strip()
            row = by_id.get(aid) if aid else None
            if row is None and name:
                hits = by_name.get(name, [])
                if len(hits) == 1:
                    row = hits[0]
                elif len(hits) > 1:
                    skipped.append((aid or name, 'ad_name komt %d keer voor; geef ad_id mee' % len(hits)))
                    continue
            if row is None:
                skipped.append((aid or name, 'niet in het register'))
                continue
            try:
                spend, orders, revenue = num(line['spend']), num(line['orders']), num(line['revenue'])
            except ValueError:
                skipped.append((aid or name, 'spend, orders of revenue is geen getal'))
                continue
            if spend is None or orders is None or revenue is None:
                skipped.append((aid or name, 'spend, orders of revenue ontbreekt'))
                continue
            old = row.get('verdict')
            row['spend'] = round(spend, 2)
            row['shopify_orders'] = int(orders) if orders == int(orders) else orders
            row['shopify_revenue'] = round(revenue, 2)
            row['shopify_roas'] = round(revenue / spend, 3) if spend > 0 else ''
            row['roas_note'] = roas_note(orders)
            row['verdict'] = verdict(spend, row['shopify_roas'])
            row['verdict_basis'] = 'ad'
            row['results_date'] = date
            for src, dst in (('frequency', 'frequency_30d'), ('impressions', 'impressions'),
                             ('ctr_link', 'ctr_link_pct'), ('meta_roas', 'meta_roas')):
                try:
                    v = num(line.get(src))
                except ValueError:
                    v = None
                if v is not None:
                    row[dst] = v
            for src, dst in (('status', 'status_today'), ('first_day', 'first_day'), ('last_day', 'last_day')):
                if (line.get(src) or '').strip():
                    row[dst] = line[src].strip()
            updated.append(row['ad_name'])
            if old != row['verdict']:
                changed.append((row['ad_name'], old, row['verdict']))
    save(rows, register_path)
    return updated, skipped, changed


def main(argv=None):
    p = argparse.ArgumentParser(description='Werk de resultaten in het ad-register bij.')
    p.add_argument('results_csv')
    p.add_argument('--register', default=DEFAULT_REGISTER)
    p.add_argument('--date', help='datum van de cijfers (standaard vandaag)')
    a = p.parse_args(argv)
    updated, skipped, changed = update(a.results_csv, a.register, a.date)
    print(f'bijgewerkt: {len(updated)} ads; overgeslagen: {len(skipped)}')
    for name, old, new in changed:
        print(f'  oordeel gewijzigd: {name}: {old} -> {new}')
    for key, why in skipped:
        print(f'  overgeslagen: {key} ({why})')


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError) as e:
        sys.exit('fout: ' + str(e))

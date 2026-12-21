#!/usr/bin/env python3
"""Automatische zelfkeuring van een set concept-ads tegen het ad-register.

Gebruik:  python3 register/keuring.py --set <adset_id>            (alle ads in het register met dat adset_id)
          python3 register/keuring.py --ads NAAM1 NAAM2 ...      (ad_name-prefixen)
Schrijft een rapport naar stdout. Elke regel met FOUT moet opgelost zijn vóór voorleggen;
LET OP moet in het keuringsverslag beantwoord worden. Het script vervangt de onafhankelijke
keurder niet: het doet alleen de mechanische vragen (zie claude/kringloop-regels.md, zelfkeuring).
"""
import argparse, json, os, re, collections, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROWS = json.load(open(os.path.join(HERE, 'ads_register.json')))
ROWS = ROWS if isinstance(ROWS, list) else ROWS['ads']
LINKPAD = {'NL': '/nl-nl', 'DE': '/de-de', 'AT': '/de-de', 'CH': '/de-de'}
VERBODEN = ['trustpilot', 'gedramatiseerd', 'dramatised', 'dramatisiert', 'nu gratis', 'now free', 'jetzt gratis']
STOP = set('de het een en van in op dat die is zijn was hij zij ze je jij jullie ik we wij er niet met voor aan als bij om te tot '
           'the a an and of in on that is was he she they you i we to for with at as by der die das ein eine und von im auf '
           'dass ist er sie du ich wir zu mit für an als bei alle allemaal kwamen nadat binnen uur '
           # 20-12 ronde 4: Duitse/Engelse functiewoorden, anders matchte "Er ist nicht liebevoll. Er hat Angst …" op "Er ist nicht unsicher. Er hat's bequem."
           'nicht hat ist sind kein keine nur noch auch wenn dich dir mich mir dein deine sein seine ihr ihm ihn uns euch '
           'not has have his her him your our niet heeft nog ook maar'.split())


def spent(r):
    return (r.get('spend') or 0) > 0


def roas(rs):
    s = sum(r.get('spend') or 0 for r in rs); v = sum(r.get('shopify_revenue') or 0 for r in rs)
    return s, sum(r.get('shopify_orders') or 0 for r in rs), (v / s if s else 0)


def toks(t):
    t = t.lower()
    return {w for w in re.findall(r"[a-zà-ÿß0-9%]+", t) if w not in STOP and len(w) > 2}


def nums(t):
    return sorted(set(re.findall(r'\d+(?:[.,]\d+)?', t or '')))


def lijkt(f1, f2):
    a, b = toks(f1), toks(f2)
    # minstens 2 gedeelde inhoudswoorden én de helft van de kortste bevinding (één gedeeld woord is toeval)
    return len(a & b) >= 2 and len(a & b) / max(1, min(len(a), len(b))) >= 0.5 if a and b else False


# 20-12 laat (keurder ronde 2): looks ook vergelijken op sjabloon (UI en fotovorm), niet alleen op vormnaam.
# Leest format, format_detail, theme en ad_name, zodat "overig beeld" en "onbekend" ook meetellen.
def sjablonen(r):
    t = ' '.join(str(r.get(k) or '') for k in ('format', 'format_detail', 'theme', 'ad_name')).lower()
    tags = set()
    wa = 'whatsapp' in t or '_chat_' in t or 'chat met ollie-kaart' in t
    if wa and ('donker' in t or 'dark' in t): tags.add('WhatsApp donker')
    if wa and ('licht' in t or 'light' in t): tags.add('WhatsApp licht')
    if 'imessage' in t or 'imsg' in t: tags.add('iMessage')
    if 'notitielijst' in t or 'notes-app' in t or '_notes_' in t: tags.add('notities')
    if 'zonder tekst' in t or 'geen tekst' in t or 'kandide foto' in t or '_photo_' in t: tags.add('foto zonder tekst')
    if 'aantekening' in t or 'annotated' in t or 'annotat' in t: tags.add('handschrift-annotatie')
    if ('twee helften' in t or 'tweepaneel' in t or '_split_' in t) and ('getekend' in t or 'illustratie' in t or 'split' in t): tags.add('getekend tweepaneel')
    return tags


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--set'); ap.add_argument('--ads', nargs='*')
    a = ap.parse_args()
    if a.set:
        ads = [r for r in ROWS if str(r.get('adset_id')) == a.set and r.get('status_today') == 'concept']
    else:
        ads = [r for r in ROWS if any(r['ad_name'].startswith(p) for p in a.ads)]
    if not ads:
        print('FOUT geen ads gevonden in het register; eerst inschrijven met register_ad.py'); return
    fout = let = 0
    print(f'# Keuring {len(ads)} ads\n')
    for ad in ads:
        cc = ad['country']; print(f"## {ad['ad_name']} ({cc}, {ad['format']})")
        # 1 look in dit land
        zelfde = [r for r in ROWS if r['country'] == cc and r['format'] == ad['format'] and spent(r) and r is not ad]
        if zelfde:
            s, o, ro = roas(zelfde)
            live = [r for r in zelfde if r.get('status_today') == 'actief']
            fr = max([r.get('frequency_30d') or 0 for r in live] or [0])
            tag = 'FOUT' if (s >= 60 and ro < 1.0) or fr >= 1.8 else 'LET OP'
            print(f"- {tag} look al gedraaid in {cc}: {len(zelfde)} ads, €{s:.0f}, {o} orders, ROAS {ro:.2f}; nu live {len(live)} (max freq {fr:.2f})."
                  + (' Mag alleen terug als de inhoud elders bewezen won (vraag 1).' if tag == 'FOUT' else ''))
            fout += tag == 'FOUT'; let += tag == 'LET OP'
        else:
            print(f'- ok look nooit gedraaid in {cc}')
        # 1b sjabloon (UI/fotovorm) in dit land, ook bij een andere vormnaam
        for tag in sorted(sjablonen(ad)):
            same = [r for r in ROWS if r['country'] == cc and r is not ad and r['ad_name'] != ad['ad_name']
                    and tag in sjablonen(r) and (spent(r) or r.get('status_today') == 'actief')]
            if not same:
                print(f'- ok sjabloon "{tag}" nooit gedraaid in {cc}'); continue
            s, o, ro = roas(same)
            live = [r for r in same if r.get('status_today') == 'actief']
            fr = max([r.get('frequency_30d') or 0 for r in live] or [0])
            tag2 = 'FOUT' if (s >= 60 and ro < 1.0) or fr >= 1.8 else 'LET OP'
            voorb = ', '.join(f"{r['ad_name']} (€{(r.get('spend') or 0):.0f}, {r.get('shopify_orders') or 0} orders{', ACTIEF' if r.get('status_today') == 'actief' else ''})" for r in sorted(same, key=lambda r: -(r.get('spend') or 0))[:4])
            print(f'- {tag2} sjabloon "{tag}" al in {cc}: {len(same)} ads, €{s:.0f}, {o} orders, ROAS {ro:.2f}; nu actief {len(live)}. Bv. {voorb}')
            fout += tag2 == 'FOUT'; let += tag2 == 'LET OP'
        # 2 bevinding in dit land
        for f in ad.get('findings') or []:
            hits = [r for r in ROWS if r['country'] == cc and spent(r) and r is not ad and any(lijkt(f, g) for g in r.get('findings') or [])]
            if hits:
                s, o, ro = roas(hits)
                tag = 'FOUT' if s >= 60 and ro < 1.0 else ('LET OP' if ro < 1.3 else 'ok')
                print(f"- {tag} bevinding \"{f[:70]}\" al in {cc}: €{s:.0f}, {o} orders, ROAS {ro:.2f} ({', '.join(r['ad_name'] for r in hits[:3])})")
                fout += tag == 'FOUT'; let += tag == 'LET OP'
            else:
                elders = [r for r in ROWS if r['country'] != cc and spent(r) and any(lijkt(f, g) for g in r.get('findings') or [])]
                s, o, ro = roas(elders) if elders else (0, 0, 0)
                print(f"- LET OP bevinding \"{f[:70]}\" nooit in {cc}" + (f"; elders €{s:.0f}, {o} orders, ROAS {ro:.2f}" if elders else '; nergens bewezen'))
                let += 1
        # 5 vertaalde winnaar 1-op-1
        par = [r for r in ROWS if ad.get('parent') and r['ad_name'].startswith(ad['parent']) and r is not ad]
        for p in par[:1]:
            # 20-12 ronde 4: alleen "dezelfde ad" bij gelijke hook EN (zelfde beeldbestand (md5) of zelfde bevinding);
            # een gelijke hook alleen (bijv. vertaling of andere vorm met dezelfde kop) is geen tweeling.
            def md5(r):
                fp = os.path.join(HERE, '..', r.get('image_path') or '')
                return hashlib.md5(open(fp, 'rb').read()).hexdigest() if r.get('image_path') and os.path.isfile(fp) else None
            def tweeling(r):
                if r is p: return True
                if not (r.get('hook') and r['hook'] == p.get('hook')): return False
                m1, m2 = md5(p), md5(r)
                if m1 and m1 == m2: return True
                return any(lijkt(f, g) for f in p.get('findings') or [] for g in r.get('findings') or [])
            tw = [r for r in ROWS if spent(r) and tweeling(r)]
            alleen_hook = [r for r in ROWS if spent(r) and r is not p and r.get('hook') and r['hook'] == p.get('hook') and r not in tw]
            if alleen_hook:
                print(f"- ok zelfde hook als {', '.join(r['ad_name'] for r in alleen_hook)}, maar ander beeld en andere bevinding: geen tweeling")
            if len(tw) > 1:
                s_, o_, ro_ = roas(tw)
                tag = 'FOUT' if s_ >= 60 and ro_ < 1.0 else 'LET OP'
                print(f"- {tag} parent {p['ad_name']} is dezelfde ad als {', '.join(r['ad_name'] for r in tw if r is not p)}; samen €{s_:.0f}, {o_} orders, ROAS {ro_:.2f}"
                      + (' (winnaar volgens eigen regel vraagt €60+)' if s_ < 60 else '')); fout += tag == 'FOUT'; let += tag == 'LET OP'
            n1, n2 = nums(p.get('all_text_on_image')), nums(ad.get('all_text_on_image'))
            if n1 != n2:
                print(f"- LET OP cijfers wijken af van parent {p['ad_name']}: parent {n1} / ad {n2} (bij een vertaalde winnaar = FOUT tenzij bewust)")
                let += 1
        # zelfde beeld als een eerdere ad (zelfde bestand-inhoud) = die geschiedenis telt mee
        try:
            h = hashlib.md5(open(os.path.join(HERE, '..', ad['image_path']), 'rb').read()).hexdigest()
            for r in ROWS:
                if r is ad or not spent(r) or not r.get('image_path'): continue
                fp = os.path.join(HERE, '..', r['image_path'])
                if os.path.isfile(fp) and hashlib.md5(open(fp, 'rb').read()).hexdigest() == h:
                    print(f"- FOUT zelfde beeld als {r['ad_name']} ({r['country']}): €{r['spend']:.0f}, {r.get('shopify_orders')} orders, ROAS {r.get('shopify_roas')}"); fout += 1
        except Exception:
            pass
        # 7 mechanisch
        txt = ' '.join(str(ad.get(k) or '') for k in ('all_text_on_image', 'primary_text', 'headline', 'description')).lower()
        for v in VERBODEN:
            if v in txt: print(f'- FOUT verboden tekst: "{v}"'); fout += 1
        if cc in LINKPAD and LINKPAD[cc] not in (ad.get('link') or ''):
            print(f"- FOUT link {ad.get('link')} past niet bij {cc}"); fout += 1
        if not str(ad.get('url_tags_version') or '').startswith('nieuw'):
            print(f"- FOUT url_tags niet de nieuwe versie ({ad.get('url_tags_version')})"); fout += 1
        if ad.get('has_closing_line_free_preview') != 'ja':
            print('- LET OP geen slotregel met gratis preview op het beeld'); let += 1
        print()
    # 4 één concept per set
    print('## Set als geheel')
    kern = collections.Counter()
    for ad in ads:
        for f in ad.get('findings') or []:
            kern[min((g for g in kern if lijkt(f, g)), default=f, key=len)] += 1
    top, n = kern.most_common(1)[0]
    buiten = [ad['ad_name'] for ad in ads if not any(lijkt(top, f) for f in ad.get('findings') or [])]
    print(f'- gedeelde kernbevinding: "{top[:80]}" in {n} van {len(ads)} ads')
    if buiten and len(buiten) < len(ads):
        print(f"- LET OP andere testvraag in dezelfde set (concepten gemengd?): {', '.join(buiten)}"); let += 1
    fm = collections.Counter(ad['format'] for ad in ads)
    for f, k in fm.items():
        if k > 1: print(f'- LET OP {k} ads met dezelfde vorm "{f}" in één set'); let += 1
    if len(ads) < 3: print(f'- FOUT minder dan 3 ads in de set ({len(ads)})'); fout += 1
    # hooks binnen de set: zelfde opening of zelfde geciteerde zin
    def opening(h):
        return ' '.join(re.findall(r"[a-zà-ÿß]+", (h or '').lower())[:3])
    def citaten(h):
        return {c.strip().lower() for c in re.findall(r'[„“"«»]([^„“"«»]{4,60})[“”"«»]', h or '')}
    for i, a1 in enumerate(ads):
        for a2 in ads[i + 1:]:
            h1, h2 = a1.get('hook') or '', a2.get('hook') or ''
            zelfde = (opening(h1) and opening(h1) == opening(h2)) or (citaten(h1) & citaten(h2)) or lijkt(h1, h2)
            if zelfde:
                print(f"- FOUT hooks openen te gelijk: {a1['ad_name']} / {a2['ad_name']}: \"{h1[:60]}\" / \"{h2[:60]}\""); fout += 1
    # persoon genoemd in beeld of tekst boven
    PERS = {'situationship': ['situationship'], 'ex': [' ex', 'ex-', 'exfreund', 'mijn ex', 'my ex'],
            'beste vriend': ['beste vriend', 'bester freund', 'best friend', 'vrienden', ' vriend', 'freunde', 'friend'],  # ' vriend': tekst boven van de NL-winnaar "Is hij echt alleen een vriend?" (20-12 laat)
            'talking stage': ['kennenlern', 'talking', 'praatfase', 'date']}
    for ad in ads:
        woorden = PERS.get((ad.get('person') or '').split(' (')[0])
        txt = ' ' + ' '.join(str(ad.get(k) or '') for k in ('all_text_on_image', 'primary_text', 'headline')).lower()
        if woorden and not any(w in txt for w in woorden):
            print(f"- FOUT {ad['ad_name']} noemt de persoon ({ad.get('person')}) niet in beeld, tekst boven of kop"); fout += 1
    print(f'\nTotaal: {fout} FOUT, {let} LET OP. Daarnaast altijd: onafhankelijke keurder, Meta-preview/instellingen, elke set een potentiele winnaar.')


if __name__ == '__main__':
    main()

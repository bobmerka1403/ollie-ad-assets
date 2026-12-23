# Maakt register/statics_bibliotheek.md: het overzicht van ALLE statics (beeld en carrousel) die ooit in het account stonden.
# Bron: register/ads_register.json (orders, ROAS, frequentie, beeldbeschrijving) + een verse Meta-uitdraai (uitgave, status) als die is meegegeven.
# Gebruik: python3 register/make_library.py [meta_ads_dump.json] [sets_30d.json] [campagnes_30d.json]
#   meta_ads_dump.json = lijst ads uit ads_get_ad_entities (level ad, date_preset maximum, velden id,name,adset_name,campaign_name,effective_status,amount_spent,impressions,frequency)
# Een "look" = vorm + sjabloon (donker/licht, foto, getekend). Vergelijk altijd op look per land, nooit op de naam van een ad.
import json, os, sys, collections, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
REG = json.load(open(os.path.join(HERE, 'ads_register.json'), encoding='utf-8'))
def val(x): return float(x['value']) if isinstance(x, dict) else float(x or 0)
def load_entities(p):
    d = json.load(open(p, encoding='utf-8'))
    if isinstance(d, dict) and 'ad_entities' in d: d = json.loads(d['ad_entities'])
    return d
META = {}; SETS = []; CAMPS = []
if len(sys.argv) > 1: META = {str(a['id']): a for a in load_entities(sys.argv[1])}
if len(sys.argv) > 2: SETS = load_entities(sys.argv[2])
if len(sys.argv) > 3: CAMPS = load_entities(sys.argv[3])

def look(r):
    f = r.get('format') or ''; n = (r.get('ad_name') or '').lower(); th = (r.get('theme') or '').lower(); d = (r.get('format_detail') or '')
    if f == 'excuusbrief':
        return 'Korte excuusbrief met achtergehouden vraag' if ('problem' in n or 'probleem' in n) else 'Lange excuusbrief'
    if f == 'WhatsApp-chat met Ollie-kaart':
        if 'donker' in th: return 'WhatsApp-chat DONKER met Ollie-kaart (los beeld)'
        if any(k in n for k in ('toen_nu', 'then_now', 'stripchat', 'fadechat')): return 'Lichte chat met zwarte stroken en rapportkaart (toen/nu)'
        return 'WhatsApp-chat LICHT, overig (los beeld)'
    if f == 'iMessage-chat': return 'iMessage-chat donker (los beeld)'
    if f == 'selfie-foto met chat': return 'Foto van persoon met chat eroverheen'
    if f == 'carrousel':
        if 'rapportpagina' in d: return 'Rapportpagina-carrousel (crème)'
        if 'zwarte brief' in d: return 'Zwarte tekstcarrousel zonder foto-omslag'
        return 'Meme-omslag-carrousel met donkere chats'
    if f == 'tekstkaart':
        if 'kleurverloop' in d or 'kleurverloop' in th or 'verloop' in th: return 'Tekstkaart op kleurverloop'
        if '3 zeichen' in d.lower(): return '"3 tekenen"-kaart'
        return 'Tekstkaart effen'
    if f in ('overig beeld', 'onbekend (bron niet gevonden)'):
        dl = d.lower()
        for key, name in (('mythe', 'Mythe/feit-kaart'), ('helderziende', 'Lichte chat met de waarzegster'), ('gewone foto zonder tekst', 'Kandide foto zonder tekst + lang verhaal boven'),
                          ('twee helften', 'Getekend tweepaneel (toen/nu, hij zei/chat zegt)'), ('news', 'Nieuwsbericht (breaking news)'), ('nieuws', 'Nieuwsbericht (breaking news)'),
                          ('3 signs', '"3 tekenen"-kaart'), ('meme', 'Meme met foto'), ('rapportpagina', 'Rapport-/uitslagbeeld (voorbeeldrapport)'), ('rapport op telefoon', 'Rapport-/uitslagbeeld (voorbeeldrapport)'),
                          ('poster', 'Poster met grote kop en chatballon'), ('agenda', 'Overig: agenda-kaarten'), ('houtskool', 'Getekende plaat met één zin'), ('zoekbalk', 'Zoekbalk (Google-stijl)'),
                          ('aantekeningen', 'Chat met handgeschreven aantekeningen'), ('imessage', 'iMessage-chat donker (los beeld)')):
            if key in dl: return name
        return 'Overig: ' + d[:50]
    return {'compare-kaart': 'Vergelijkkaart (wat hij zegt / wat de chat zegt)', 'notitielijst': 'Notitielijst (Notes-app)', 'waarschuwingslijst': 'Waarschuwingslijst (bijwerkingen)',
            'lockscreen': 'Lockscreen met meldingen', 'reddit-post': 'Reddit-post', 'eerlijkheidskaart': 'Eerlijkheidskaart',
            'lichte 1-op-1 chatcarrousel': 'Lichte 1-op-1 chatcarrousel met rapportfragment', 'kandide foto + lang verhaal': 'Kandide foto zonder tekst + lang verhaal boven',
            'getekend toen/nu-tweepaneel': 'Getekend tweepaneel (toen/nu, hij zei/chat zegt)', 'geprint rapport op tafel (foto) met kopbalk': 'Foto van geprint rapport met kopbalk (ONTHULD)',
            'meme-cover met donkere chatscreenshots': 'Meme-omslag-carrousel met donkere chats', 'WhatsApp-groepschat (donker)': 'WhatsApp-groepschat donker (vriendinnen reageren)',
            'zwarte verhaalcarrousel met foto-cover': 'Zwarte verhaalcarrousel met foto-omslag', 'crème kaart met handgeschreven aantekeningen': 'Chat met handgeschreven aantekeningen',
            'foto-cover + chat met Ollie (carrousel)': 'NIET TOEGESTAAN: carrousel waarin Ollie live antwoordt'}.get(f, f)

VIDEO_TOK = ('ugc', 'video', '916', 'song', 's3d_', '_w_', 'wildcards', 'film', 'anime', 'ch1', 'ch2', 'v3a', '_u_', 'us_c', '.mp4', 'report-style_en_e0')
NAME_LOOKS = (  # (tokens in ad- of setnaam, look). Volgorde telt. Alleen voor ads onder €10 die niet in het register staan: op naam, beeld niet bekeken.
    (('carousel', 'carrousel', '_car'), 'Meme-omslag-carrousel met donkere chats'),
    (('fotochat', 'selfie', 't25_', 'de-t02', 'darkselfie'), 'Foto van persoon met chat eroverheen'),
    (('frueher_heute', 'toen_nu', 'then_now', 'losing-interest_en_then'), 'Lichte chat met zwarte stroken en rapportkaart (toen/nu)'),
    (('t26_', 'de-t04', 'groupchat-card', 'group-awards'), 'Lichte groepschat met AI-kaart (awards; november)'),
    (('compare',), 'Vergelijkkaart (wat hij zegt / wat de chat zegt)'),
    (('notes', '_nt_', 'notizen'), 'Notitielijst (Notes-app)'),
    (('chat-card', 'text-screenshot'), 'Chatscreenshot-kaart (november)'),
    (('_q_us', 'vraagkaart'), 'Vraagkaart "Am I the problem?" (quiz-stijl)'),
    (('_r_us', 'tekstkaart overthinking'), 'Uitnodigingskaart "Why do I need reassurance" (quiz-stijl)'),
    (('pool d is-it-me', '_d_'), 'Korte brief/kaart "is it me?" (pool D)'),
    (('editorial-question', '_e_'), 'Foto met redactionele vraag (pool E)'),
    (('wanted', '_x_'), 'WANTED-kaart (pool X)'),
    (('search', '_s_'), 'Zoekbalk (Google-stijl)'),
    (('card',), 'Tekstkaart op kleurverloop'),
    (('reddit', 'pool i reddit'), 'Reddit-post'),
    (('lock',), 'Lockscreen met meldingen'),
    (('apology', 'pool a apology', 'pool c apology', '_c_'), 'Lange excuusbrief'),
    (('warning', 'warn', 'pool b warning'), 'Waarschuwingslijst (bijwerkingen)'),
    (('poster',), 'Poster met grote kop en chatballon'),
    (('illustration', 'de-t03', 'busy_uk', 'kitchen'), 'Getekende plaat met één zin'),
    (('honesty', 't23_', 'de-t01', '_st1'), 'Eerlijkheidskaart'),
    (('mythfact',), 'Mythe/feit-kaart'), (('signs',), '"3 tekenen"-kaart'), (('meme',), 'Meme met foto'), (('news',), 'Nieuwsbericht (breaking news)'),
    (('blanks',), 'Invulzin (fill in the blanks)'), (('annotated',), 'Chat met handgeschreven aantekeningen'), (('report-style',), 'Rapport-/uitslagbeeld (voorbeeldrapport)'),
    (('emo35', 'emoy', 'pool emo'), 'Emotiefoto met tekst (pool EMO)'),
    (('usm', '_m_', 'imsg', 'ch1i', '_us_'), 'iMessage-chat donker (los beeld)'),
    (('chat', '_sit_', '_bf_', '_lr_', '_ex_', 'sitv_uk_static', '_n_'), 'WhatsApp-chat DONKER met Ollie-kaart (los beeld)'),
)
def name_look(ad, st):
    a = ad.lower(); t = (ad + ' ' + (st or '')).lower()
    if any(k in a for k in VIDEO_TOK) or any(k in (st or '').lower() for k in ('ugc', 'video', 'songstyle', 'data-hook', 'avatar')): return None
    for toks, lk in NAME_LOOKS:
        if any(k in t for k in toks): return lk
    return 'Onbekend (op naam niet in te delen)'
def name_land(c, st):
    t = ((st or '') + ' ' + (c or '')).upper()
    for l in ('UK', 'NL', 'DE', 'US', 'AT', 'CH'):
        if t.startswith(l + ' ') or f' {l} ' in f' {t} ' or f'_{l}_' in t or t.startswith(l + '_') or f'{l}-WA' in t or f'_{l} ' in t: return l
    return 'overig'

def person(r):
    p = (r.get('person') or 'geen').lower()
    for k in ('situationship', 'beste vriend', 'talking', 'lange relatie', 'lange afstand', 'effort', 'trekt zich terug', 'affaire', 'crush'):
        if k in p: return {'talking': 'talking stage', 'effort': 'moeite', 'trekt zich terug': 'hij trekt zich terug'}.get(k, k)
    if p.startswith('ex'): return 'ex'
    return 'geen/algemeen'

def status(r, m):
    s = (m or {}).get('effective_status') or r.get('status_today') or ''
    sl = s.lower()
    if s == 'ACTIVE': return 'LIVE'
    if 'concept' in sl: return 'concept'
    if not m and 'concept' not in sl and not r.get('spend'): return 'concept'
    return 'uit'

rows = []
for r in REG:
    if str(r.get('media_type', '')).startswith('video'): continue
    m = META.get(str(r.get('ad_id')))
    sp = val(m.get('amount_spent')) if m else float(r.get('spend') or 0)
    o = int(r.get('shopify_orders') or 0); rev = float(r.get('shopify_revenue') or 0)
    counted = (r.get('first_day') or '9999') >= '2026-11-25' or o > 0 or (r.get('last_day') or '') >= '2026-11-25'
    rows.append(dict(r=r, look=look(r), person=person(r), land=r.get('country') or '?', st=status(r, m), spend=sp, orders=o, rev=rev, counted=counted,
                     freq=r.get('frequency_30d'), roas=(rev / sp if sp >= 1 else None)))

EXTRA = collections.defaultdict(list)
if META:
    _ids = {str(r.get('ad_id')) for r in REG}
    for a in META.values():
        if val(a.get('amount_spent')) > 0 and str(a['id']) not in _ids:
            lk = name_look(a['name'], a.get('adset_name'))
            if lk: EXTRA[(lk, name_land(a.get('campaign_name'), a.get('adset_name')))].append(a)

def verdict(sp, o, rev, counted, anylive, anyconcept, days=99):
    if sp < 1: return 'ALLEEN CONCEPT (nooit live)' if anyconcept else 'geen uitgave'
    if sp < 10 and days <= 2 and not anylive: return 'KORT LIVE (1-2 dagen, geen oordeel)'
    if sp < 10: return 'KREEG GEEN UITGAVE (Meta gaf <€10)'
    if not counted: return 'gedraaid, orders niet te tellen (vóór 25-11)'
    ro = rev / sp
    if sp < 60: return f'te dun ({ro:.2f})'
    if ro >= 1.3: return f'WON ({ro:.2f})'
    if ro < 1.0: return f'VERLOOR ({ro:.2f})'
    return f'rond break-even ({ro:.2f})'

def eur(x): return ('€%.0f' % x) if x >= 10 else ('€%.2f' % x).replace('.', ',')
LANDS = ['UK', 'NL', 'DE', 'US', 'AT', 'CH']
out = []
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=1))).strftime('%d-%m-%Y %H:%M')
out.append('# Statics-bibliotheek: elke static die ooit in ons account stond\n')
out.append(f'Gemaakt: {now} NL door register/make_library.py (repo bobmerka1403/ollie-ad-assets). Niet met de hand aanpassen: het script opnieuw draaien.')
out.append('Bron: het ad-register (265 ads, alle ads met €10+ uitgave, alle lopende ads en de concepten sinds 19-12) met uitgave en status vers uit Meta; orders en ROAS = Shopify op eerste ad-klik (ochtendrun), per ad een ondergrens. Orders van vóór 25-11 zijn niet te tellen.')
out.append('\n**Zo gebruik je dit document.** Een look = vorm + sjabloon (donker of licht, foto, getekend). Vóór je een look voorstelt: zoek hem in deel 2 op **look en land**, niet op de naam van een ad. Staat hij er met "LIVE", "WON", "VERLOOR", "rond break-even" of "KREEG GEEN UITGAVE", dan is hij in dat land al gedaan. Alleen "ALLEEN CONCEPT" of geen regel betekent: nog nooit live geweest. Twijfel je of twee looks dezelfde zijn, open dan de beelden (kolom Beeld, pad in de repo).\n')

# deel 1 vermoeidheid
out.append('## 1. Vermoeidheid (frequentie)\n')
if CAMPS:
    out.append('Laatste 30 dagen per campagne (Meta, alle sets samen). Dit is de frequentie per persoon over alle ads heen; Perdriau kijkt hiernaar, niet alleen per ad.\n')
    out.append('| Campagne | Uitgave | Bereik (personen) | Vertoningen | Frequentie | CPM |\n|---|---|---|---|---|---|')
    for c in sorted(CAMPS, key=lambda c: -val(c.get('amount_spent'))):
        if val(c.get('amount_spent')) < 30: continue
        out.append(f"| {c['name']} | {eur(val(c.get('amount_spent')))} | {c.get('reach')} | {c.get('impressions')} | {float(c.get('frequency') or 0):.2f} | €{val(c.get('cpm')):.0f} |")
if SETS:
    out.append('\nLopende sets, laatste 30 dagen:\n\n| Set | Uitgave | Bereik | Frequentie |\n|---|---|---|---|')
    for s in sorted(SETS, key=lambda s: -val(s.get('amount_spent'))):
        if s.get('effective_status') == 'ACTIVE':
            out.append(f"| {s['name']} | {eur(val(s.get('amount_spent')))} | {s.get('reach')} | {float(s.get('frequency') or 0):.2f} |")
live = [x for x in rows if x['st'] == 'LIVE']
out.append('\nStatics die nu live staan, met frequentie 30 dagen per ad (grens: 1,8 = slijt, 2,0 = versleten):\n\n| Land | Ad | Look | Uitgave looptijd | Orders | ROAS | Freq 30d |\n|---|---|---|---|---|---|---|')
for x in sorted(live, key=lambda x: (x['land'], -x['spend'])):
    r = x['r']; out.append(f"| {x['land']} | {r['ad_name']} | {x['look']} | {eur(x['spend'])} | {x['orders']} | {('%.2f' % x['roas']) if x['roas'] is not None else '-'} | {x['freq'] or '-'} |")

# deel 2 matrix
out.append('\n## 2. Look per land: wat is al gedaan\n')
out.append('Per look en land alle ads samen, ook de ads onder €10 die niet in het register staan (die zijn op ad- en setnaam ingedeeld en niet één voor één bekeken; ze kunnen een look alleen "al gedaan" maken, nooit "nieuw"). Een oordeel over een look is pas eerlijk vanaf ongeveer €60 uitgave; daaronder staat "te dun" of "kreeg geen uitgave". "Personen" = voor wie de look gedraaid heeft. Bij WON/VERLOOR staat de ROAS over alle ads van die look in dat land; kijk in deel 3 welke ad het droeg.\n')
looks = collections.OrderedDict()
for x in rows: looks.setdefault(x['look'], []).append(x)
for (lk, land) in EXTRA: looks.setdefault(lk, [])
def espend(lk): return sum(val(a['amount_spent']) for (l2, _), xs in EXTRA.items() if l2 == lk for a in xs)
order = sorted(looks, key=lambda k: -(sum(x['spend'] for x in looks[k]) + espend(k)))
out.append('| Look | ' + ' | '.join(LANDS) + ' |\n|---|' + '---|' * len(LANDS))
MATRIX = {}
for lk in order:
    cells = []
    for land in LANDS:
        xs = [x for x in looks[lk] if x['land'] == land]
        ex = EXTRA.get((lk, land), []); exs = sum(val(a['amount_spent']) for a in ex)
        extxt = f"; plus {len(ex)} kleine ads op naam, {eur(exs)}" if ex else ''
        if not xs:
            if ex:
                v = f'KREEG GEEN UITGAVE ({len(ex)} kleine ads samen {eur(exs)}, op naam ingedeeld)'; cells.append(v); MATRIX[(lk, land)] = v
            else: cells.append('nooit'); MATRIX[(lk, land)] = 'nooit'
            continue
        sp = sum(x['spend'] for x in xs); o = sum(x['orders'] for x in xs); rev = sum(x['rev'] for x in xs)
        def ndays(x):
            r = x['r']
            try: return (datetime.date.fromisoformat(r['last_day'][:10]) - datetime.date.fromisoformat(r['first_day'][:10])).days + 1
            except Exception: return 0
        v = verdict(sp, o, rev, any(x['counted'] for x in xs), any(x['st'] == 'LIVE' for x in xs), any(x['st'] == 'concept' for x in xs), max([ndays(x) for x in xs if x['spend'] >= 1] or [99]))
        ps = ', '.join(sorted({x['person'] for x in xs if x['spend'] >= 1} or {x['person'] for x in xs}))
        lv = ' **LIVE**' if any(x['st'] == 'LIVE' for x in xs) else ''
        if v.startswith('ALLEEN CONCEPT') and ex: v = f'KREEG GEEN UITGAVE ({len(ex)} kleine ads samen {eur(exs)}, op naam; daarnaast concepten)'
        cells.append(f"{v}{lv}; {len(xs)} ads, {eur(sp)}, {o} orders; {ps}{extxt}"); MATRIX[(lk, land)] = v
    out.append(f'| **{lk}** | ' + ' | '.join(cells) + ' |')

# deel 3 alle ads
out.append('\n## 3. Alle statics per land en look\n')
out.append('Status: LIVE = staat nu aan; uit = heeft gedraaid, staat uit; concept = staat als concept in Meta en is nooit live geweest. Hook = eerste regel in beeld.\n')
for land in LANDS:
    xs = [x for x in rows if x['land'] == land]
    if not xs: continue
    out.append(f'### {land} ({len(xs)} statics, {eur(sum(x["spend"] for x in xs))})\n')
    for lk in order:
        ys = sorted([x for x in xs if x['look'] == lk], key=lambda x: -x['spend'])
        if not ys: continue
        out.append(f'**{lk}** ({MATRIX[(lk, land)]})\n')
        if EXTRA.get((lk, land)): out.append(f"Daarnaast {len(EXTRA[(lk, land)])} ads onder €10 buiten het register (op naam): " + ', '.join(f"{a['name']} ({eur(val(a['amount_spent']))})" for a in sorted(EXTRA[(lk, land)], key=lambda a: -val(a['amount_spent']))[:6]) + ('…' if len(EXTRA[(lk, land)]) > 6 else '') + '\n')
        out.append('| Ad | Ad-ID | Status | Periode | Persoon | Hook | Bevinding | Uitgave | Orders | ROAS | Freq 30d | Beeld |\n|---|---|---|---|---|---|---|---|---|---|---|---|')
        for x in ys:
            r = x['r']; hook = (r.get('hook') or '').replace('|', '/').replace('\n', ' ')[:90]
            f = r.get('findings') or []; f = f if isinstance(f, list) else [str(f)]
            fnd = '; '.join(str(i) for i in f)[:110].replace('|', '/').replace('\n', ' ')
            per = f"{(r.get('first_day') or '')[5:]} t/m {(r.get('last_day') or '')[5:]}" if r.get('first_day') else '-'
            roas = ('%.2f' % x['roas']) if (x['roas'] is not None and x['counted'] and x['spend'] >= 10) else ('n.t.t.' if x['spend'] >= 10 else '-')
            out.append(f"| {r['ad_name']} | {r.get('ad_id')} | {x['st']} | {per} | {x['person']} | {hook} | {fnd} | {eur(x['spend'])} | {x['orders']} | {roas} | {x['freq'] or '-'} | {r.get('image_path') or '-'} |")
        out.append('')

# deel 4 ads onder de 10 euro die niet in het register staan
if META:
    ids = {str(r.get('ad_id')) for r in REG}
    miss = [a for a in META.values() if val(a.get('amount_spent')) > 0 and str(a['id']) not in ids]
    by = collections.defaultdict(list)
    for a in miss: by[(a.get('campaign_name') or '?', a.get('adset_name') or '?')].append(a)
    out.append('## 4. Ads met uitgave die niet in het register staan (elk onder €10)\n')
    out.append(f'{len(miss)} ads, samen {eur(sum(val(a["amount_spent"]) for a in miss))}. Dit zijn vooral de grote pools van november (20 tot 49 ads per set), waar Meta elke ad maar een paar euro gaf, en ook video\'s. Hun beelden zijn niet één voor één beschreven. Regel: een look die alleen hier voorkomt telt als "kreeg geen uitgave", niet als "nooit gedaan". Zoek bij twijfel op de setnaam en open de map met beelden in de repo.\n')
    out.append('| Campagne | Set | Ads | Uitgave samen | Grootste ad | Look op naam |\n|---|---|---|---|---|---|')
    for (c, s), xs in sorted(by.items(), key=lambda kv: -sum(val(a['amount_spent']) for a in kv[1])):
        top = max(xs, key=lambda a: val(a['amount_spent']))
        lks = collections.Counter(name_look(a['name'], a.get('adset_name')) or 'video' for a in xs)
        out.append(f"| {c} | {s} | {len(xs)} | {eur(sum(val(a['amount_spent']) for a in xs))} | {top['name']} ({eur(val(top['amount_spent']))}) | {', '.join(f'{k} ({n})' for k, n in lks.most_common(3))} |")
open(os.path.join(HERE, 'statics_bibliotheek.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
json.dump({f'{k[0]} || {k[1]}': v for k, v in MATRIX.items()}, open(os.path.join(HERE, 'statics_look_matrix.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('statics:', len(rows), 'looks:', len(order), 'bytes:', len('\n'.join(out).encode()))
for lk in order:
    print(lk[:52].ljust(58), ' | '.join(f"{l}:{MATRIX[(lk, l)][:22]}" for l in ('UK', 'NL', 'DE')))

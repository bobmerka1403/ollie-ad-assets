# Keurder NL r1 (20-12): NL-ads met (bijna) geen uitgave in het register, en verse cijfers van de winnaar.
# Meta (ads_get_ad_entities, 20-12 ~23:30, looptijd) + Shopify _first_ad_id (orders sinds 26-11, niet test/geannuleerd/€0; 0 orders voor deze 3 ads).
import os, sys, csv, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(REPO, 'register'))
from register_ad import register_ad, load
REG = os.path.join(REPO, 'register', 'ads_register.json'); names = {r['ad_name'] for r in load(REG)}
NOTE = 'ingeschreven 20-12 laat op verzoek keurder NL r1: weinig uitgave = Meta vond de look zwak (zelfkeuring vraag 3). Uitgave vers uit Meta 20-12 ~23:30; orders Shopify _first_ad_id: 0.'
common = dict(country='NL', language='NL', campaign='OLLIE_NL_TEST_ABO_v1', status_today='pauze (set uit)', link='https://whatolliethinks.com/nl-nl/',
              button='LEARN_MORE', url_tags_version='oud (utm + ad_id, zonder campaign_id)', shopify_orders=0, shopify_revenue=0, verdict='te weinig data',
              verdict_basis='ad', results_date='2026-12-20', registered_on='2026-12-20', description='⭐ 4,7 sterren. Het eerlijke antwoord waar je naar zocht')
ROWS = [
 dict(ad_name='SIT_toen_nu_NL_2026-12-09', ad_id='120252776169780354', creative_id='30628483620073607', adset_name='NL 09-12 SIT statics (10)', adset_id='120252776156280354',
      image_path='2026-12-09-sit/SIT_toen_nu_NL_2026-12-09.png', generator_file='generators/sit_nlde/gen_toen_nu.py', text_source='afgelezen van beeld',
      person='situationship', format='WhatsApp-chat met Ollie-kaart', theme='licht', media_type='beeld',
      format_detail='lichte WhatsApp-chat staand met drie zwarte captionstroken bovenaan ("Toen/Nu"), chatbubbels met datum en "Vandaag", witte Ollie-kaart onderaan met gele markering (= Brandon-familie H-sjabloon)',
      hook='Toen: “ik wil je zien.” Nu: “kom je nog langs?” Sinds wanneer eigenlijk?',
      all_text_on_image='Toen: “ik wil je zien.”\nNu: “kom je nog langs?”\nSinds wanneer eigenlijk?\n2 mei 2026\nik wil je zien ❤️ 23:12\nVandaag\nkom je nog langs? 😊 23:40\nja is goed ❤️ 23:41\nOllie, na 8 maanden WhatsApp\nSinds 14 september schreef hij 31 keer “ik wil je zien”. Daarna niet één keer. Sindsdien is het “kom je nog langs?”. Hij vraagt niet meer naar jou. Hij vraagt of je komt.',
      findings=['tot 14 september 31× "ik wil je zien", daarna nooit meer; sindsdien "kom je nog langs?"'], answer_withheld='nee',
      has_ollie_mascot='ja', has_person_photo='nee', has_closing_line_free_preview='nee', has_star_rating='nee',
      primary_text='Acht maanden en nog steeds geen antwoord op “wat zijn wij”? Ollie leest je hele chat en zegt het wel. Gratis preview, je betaalt alleen als je het geweldig vindt. ❤️',
      headline='Weet eindelijk wat jullie zijn', spend=2.85, impressions=95, frequency_30d=1.08, first_day='2026-12-09', last_day='2026-12-11',
      parent='onbekend', what_changed='-', test_variable='gemengd (vorm en bevinding)'),
 dict(ad_name='SIT_compare_v2_NL_2026-12-09', ad_id='120252776168770354', creative_id='1689152876194377', adset_name='NL 09-12 SIT statics (10)', adset_id='120252776156280354',
      image_path='2026-12-09-sit/SIT_compare_v2_NL_2026-12-09.png', generator_file='generators/sit_nlde/gen_v2.py', text_source='afgelezen van beeld',
      person='situationship', format='compare-kaart', theme='licht met donkere kolom', media_type='beeld',
      format_detail='compare-kaart (wat hij zegt / wat de chat zegt), zelfde sjabloon als de NL-winnaar',
      hook='Hij zegt “ik heb het druk”. Acht maanden chat zeggen iets anders.',
      all_text_on_image='Hij zegt “ik heb het druk”. Acht maanden chat zeggen iets anders.\nWAT HIJ ZEGT\n“ik heb het gewoon druk”\n“we zien wel waar het heen gaat”\n“we moeten een keer weg samen”\n“ik ben gewoon slecht in appen”\nWAT DE CHAT ZEGT\n44 van 50\nzijn liefste appjes kwamen na 22:00\n23×\nschreef hij “we zien wel”. waarheen zei hij nooit\n6 dagen\nzijn verste plan met jou ooit. in 8 maanden\n11 van 11\nkeer dat jij een dag stil was, appte hij als eerste\nWhat Ollie Thinks\nGratis preview · ⭐ 4,7 sterren',
      findings=['44 van 50 liefste appjes na 22:00', '23× "we zien wel"', '6 dagen: zijn verste plan in 8 maanden', '11 van 11 keer appte hij eerst als zij een dag stil was'],
      answer_withheld='nee', has_ollie_mascot='ja', has_person_photo='nee', has_closing_line_free_preview='ja', has_star_rating='ja',
      primary_text='Hij zegt “we zien wel”. Je chat zegt allang waar dit heen gaat. Ollie leest hem in een paar minuten. Gratis preview, je betaalt alleen als je het geweldig vindt. ❤️',
      headline='Weet eindelijk wat jullie zijn', spend=1.08, impressions=22, frequency_30d=1.0, first_day='2026-12-09', last_day='2026-12-11',
      parent='2026-12-02_NL_compare_bestevriend', what_changed='persoon (situationship) en bevindingen; zelfde sjabloon', test_variable='gemengd (vorm en bevinding)'),
 dict(ad_name='BF_compare_bestevriend_NL_2026-12-08', ad_id='120252766727560354', creative_id='1463760868625954', adset_name='NL 08-12 BF statics (10)', adset_id='120252766717690354',
      image_path='bron niet gevonden', generator_file='bron niet gevonden', text_source='bron niet gevonden (beeld niet in de repo; Meta-CDN niet bereikbaar vanuit deze sessie)',
      person='beste vriend', format='compare-kaart', theme='licht met donkere kolom (vermoedelijk; zelfde naam/sjabloon)', media_type='beeld',
      format_detail='compare-kaart beste vriend (naam en tekst boven gelijk aan de winnaar; beeld niet gecontroleerd)',
      hook='onbekend (beeld niet gecontroleerd)', all_text_on_image='bron niet gevonden', findings=[], answer_withheld='onbekend',
      has_ollie_mascot='onbekend', has_person_photo='nee', has_closing_line_free_preview='onbekend', has_star_rating='onbekend',
      primary_text='Is hij echt alleen een vriend? Ollie leest je hele chat en vertelt het je binnen een paar minuten. Gratis preview, je betaalt alleen als je het geweldig vindt. ❤️',
      headline='Weet eindelijk wat hij voelt', spend=2.09, impressions=49, frequency_30d=1.2, first_day='2026-12-08', last_day='2026-12-11',
      parent='2026-12-02_NL_compare_bestevriend', what_changed='onbekend (kopie van de compare-kaart in een andere set)', test_variable='gemengd (vorm)'),
]
for r in ROWS:
    nm = r.pop('ad_name'); kw = dict(common); kw.update(r)
    kw['notes'] = NOTE; kw['meta_copy_source'] = f"Meta (creative {kw['creative_id']})"; kw['words_on_image'] = 0 if kw['all_text_on_image'].startswith('bron') else len(kw['all_text_on_image'].split())
    keys = ('image_path', 'generator_file', 'language', 'country', 'person', 'format', 'hook', 'all_text_on_image', 'findings', 'parent', 'what_changed', 'test_variable')
    register_ad(ad_name=nm, update=nm in names, **{k: kw.pop(k) for k in keys}, **kw)
# winnaar: verse cijfers looptijd (Meta + Shopify _first_ad_id) via update_results.py
p = os.path.join(HERE, 'out', 'winnaar_2026-12-20.csv'); os.makedirs(os.path.dirname(p), exist_ok=True)
with open(p, 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['ad_id', 'spend', 'orders', 'revenue', 'frequency', 'impressions'])
    w.writerow(['120252679460430354', '154.87', '16', '253.87', '2.24', '5254'])
subprocess.run([sys.executable, os.path.join(REPO, 'register', 'update_results.py'), p, '--date', '2026-12-20'], check=True)
rows = load(REG)
from register_ad import save
for r in rows:
    if r['ad_id'] == '120252679460430354':
        r['notes'] = ((r.get('notes') or '') + ' | 20-12 laat vers: looptijd €154,87, 16 orders, €253,87, ROAS 1,64, freq 2,24; 13-20 dec €94,43, 10 orders, €133,93, ROAS 1,42, freq 7d 2,06 (Meta + Shopify _first_ad_id).').strip(' |')
save(rows, REG); print('klaar')

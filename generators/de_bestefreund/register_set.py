# Schrijft de 4 ads van "DE 23-12 beste Freund NL-winner (4)" in het register (na het aanmaken in Meta, 21-12).
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(REPO, 'register'))
from register_ad import register_ad
META = json.load(open(os.path.join(HERE, 'meta.json')))
SET, SETID, CAMP = 'DE 23-12 beste Freund NL-winner (4)', '120252968793690354', 'OLLIE DE TESTING'
PT = 'Ist er wirklich nur ein Freund? Ollie liest euren ganzen Chat und sagt es dir in wenigen Minuten. Vorschau gratis, du zahlst nur, wenn sie dir gefällt. ❤️'
HL = 'Endlich wissen, was er fühlt'
DS = '⭐ 4,7 Sterne. Die ehrliche Antwort, nach der du gesucht hast'
FIND = ['3 Min.: so schnell antwortet er meistens, seit sechs Jahren', '41× nannte er dich „my person“',
        '½: seine Nachrichten halbierten sich jedes Mal, wenn du jemanden gedatet hast', '9 von 10 Hinweise von ihm, die du nie gesehen hast']
PARENT = '2026-12-02_NL_compare_bestevriend'
HIST = ('Geschiedenis in DE: (1) compare-kaart-look: SIT_gut_compare_DE_2026-12-09 €1,28 / 42 vertoningen / 0 orders (situationship-inhoud "mal schauen", '
        'in een set van 10 ads die samen ~€72 kreeg; 6 van de 10 ads kregen < €2,50), SIT_compare_sweetest_DE_2026-12-21 nooit live (concept, geparkeerd). '
        'De DE-beste-vriend-compare-beelden van 08-12 en 10-12 (2026-12-08-de-win/, 2026-12-10-de-bf/) staan niet in Meta (nooit geüpload als ad). '
        '(2) beste vriend in DE: DE 26-11 POOL BF bestfriend-chat WA (6), WhatsApp-chat met Ollie-kaart, samen €59,12 (Meta), 6 orders, ROAS 1,35 '
        '(productfit-analyse 21-12; na 02-12 vers geteld: 3 orders op _first_ad_id); nooit de NL-winnaarbevindingen. '
        'Vraag-1-uitzondering: de look kreeg in DE bijna niets met ANDERE inhoud (situationship) en in een volle set van 10 korter dan 7 dagen; '
        'de inhoud (beste vriend, deze 4 bevindingen) won in NL met precies deze look (€157,81 / 16 orders / €253,87 / ROAS 1,61, Meta + Shopify 21-12). '
        'Ook de exacte NL-winnaar kreeg in een volle set van 10 maar €2,09 (BF_compare_bestevriend_NL_2026-12-08): verhongeren in een volle set zegt dus weinig over de look. '
        'Advantage+ volledig OPT_OUT (83 features + contextual_multi_ads + creative_sourcing_spec), gekopieerd van SIT_problem_apology_DE (set 120252962993230354). AI-label: uit (geen AI-beeld). '
        'Watermerk: echte Ollie (witte bal) i.p.v. de zwarte bal van de NL-winnaar (regel "Ollie ziet eruit als Ollie"); verder identiek opgebouwd.')
ADS = {
 'BF_compare_nurfreunde_DE_2026-12-23': ('120252968799910354', '4b6acafe8e74b8501dcc407a559e7dbd', 'exact: 1-op-1 vertaling (taal Duits, land DE); kop „Er sagt „nur Freunde“. Sechs Jahre Chat sagen etwas anderes.“ = NL "Hij zegt “gewoon vrienden”. Zes jaar chat zegt iets anders." = EN "He says “just friends”. Six years of chat disagree."'),
 'BF_compare_nurfreunde_h41_DE_2026-12-23': ('120252968799930354', '981f1d0fe933ccab7600d0c5d711eec5', 'één variabele t.o.v. de exacte vertaling: kopregel = bevinding 2 van de winnaar ("41× noemde hij je “my person”"); rest van beeld en tekst identiek'),
 'BF_compare_nurfreunde_h9von10_DE_2026-12-23': ('120252968800190354', 'db4b7b59857e9ac4de51780a83342e69', 'één variabele t.o.v. de exacte vertaling: kopregel = bevinding 4 van de winnaar ("9 van 10 hints van hem die jij nooit zag"); rest identiek'),
 'BF_compare_nurfreunde_hhalb_DE_2026-12-23': ('120252968800270354', 'bcc393b310c22a645e546f8eeb039f7b', 'één variabele t.o.v. de exacte vertaling: kopregel = bevinding 3 van de winnaar ("zijn berichten halveerden elke keer dat jij iemand datete"); rest identiek; kop op 66 px om in 3 regels te passen'),
}
for name, (aid, h, wc) in ADS.items():
    m = META[name]
    register_ad(ad_name=name, image_path=f'2026-12-23-de-bestefreund/{name}.jpg', generator_file='generators/de_bestefreund/gen.py',
        language='DE', country='DE', person='beste vriend', format='compare-kaart',
        hook=m['hook'], all_text_on_image=m['all_text_on_image'], findings=FIND, parent=PARENT, what_changed=wc,
        test_variable='hook (kopregel bovenaan; land-test NL-winnaar, 4 varianten, één variabele per variant)',
        ad_id=aid, adset_name=SET, adset_id=SETID, campaign=CAMP, status_today='concept', media_type='beeld',
        format_detail='compare-kaart (wat hij zegt / wat de chat zegt), 1-op-1 opbouw van de NL-winnaar', theme='licht met donkere kolom',
        text_source='generator (elke regel uit generators/de_bestefreund/gen.py; beeld bekeken)',
        has_ollie_mascot='ja', has_person_photo='nee', has_closing_line_free_preview='ja', has_star_rating='ja', answer_withheld='nee',
        primary_text=PT, headline=HL, description=DS, link='https://whatolliethinks.com/de-de/', button='LEARN_MORE',
        url_tags_version='nieuw (met ad_id)', meta_copy_source=f'Meta-concept (image_hash {h})',
        notes=HIST)
print('ok', len(ADS))

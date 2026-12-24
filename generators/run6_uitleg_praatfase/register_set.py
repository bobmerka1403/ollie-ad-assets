# Schrijft de 9 ads van run 6 (24-12 avond) in het register (status concept).
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(REPO, 'register'))
from register_ad import register_ad, load
T = json.load(open(os.path.join(HERE, 'tekst.json')))
names = {r['ad_name'] for r in load(os.path.join(REPO, 'register', 'ads_register.json'))}
GENF = 'generators/run6_uitleg_praatfase/gen.py'
UK = dict(set='UK 25-12 SIT probleem uitleg (4)', camp='OLLIE UK TESTING', person='situationship', lang='EN', link='https://whatolliethinks.com/',
          pt='Still asking "what are we"? Ollie reads your whole chat and answers it in minutes. Free preview, only pay if you love it. ❤️',
          hl='Finally Get Clarity', ds="⭐ 4.7 stars. The honest answer you've been looking for",
          parent='SIT_apology_problem_UK_2026-12-05', findings=['hoofdstuk “Are you the problem?” (antwoord niet getoond)'],
          test='opvolger van de versleten UK-winnaar: zelfde persoon, bevinding en woorden; vier uitleg-looks (vorm)')
NL = dict(set='NL 25-12 PRAATFASE hij zegt geen haast (5)', camp='OLLIE_NL_TEST_ABO_v1', person='talking stage', lang='NL', link='https://whatolliethinks.com/nl-nl/',
          pt='Weet je niet zeker of hij je echt leuk vindt? Ollie leest je hele chat en vertelt het je binnen een paar minuten. Gratis preview, je betaalt alleen als je het geweldig vindt. ❤️',
          hl='Weet eindelijk wat hij voelt', ds='⭐ 4,7 sterren. Het eerlijke antwoord waar je naar zocht',
          parent='2026-12-02_NL_compare_bestevriend', findings=None,
          test='bewezen NL-vorm (vergelijkkaart) voor een nieuwe persoon (praatfase); vier andere looks met dezelfde invalshoek (vorm)')
FMT = {'reportpage': 'rapportpagina', 'rapportpagina': 'rapportpagina', 'steps': 'uitleg-static', 'stappen': 'uitleg-static', 'chapters': 'hoofdstukkenlijst',
       'questions': 'vragen vooraf', 'compare': 'compare-kaart', 'brief': 'excuusbrief', 'reddit': 'reddit-post'}
FIND = {'TALK_compare_geenhaast_NL': ['reactietijd: hij 4 min, zij 11', 'love meter: hij 58%, zij 42%', 'kortaf antwoorden: zij 21%, hij 9%', 'over zes maanden: 71% samen'],
        'TALK_brief_verliefd_NL': ['hoofdstuk wie er meer verliefd is (antwoord niet getoond)'],
        'TALK_reddit_geenhaast_NL': ['wat jullie zijn volgens de chat: nog aan het daten, geen naam', 'love meter: hij 58%, zij 42%', '#1 bevinding: 9 hints, zij zag er 2; hij dacht dat zij geen interesse had', 'het exacte bericht om te sturen'],
        'TALK_stappen_NL': ['hoofdstuk wie er meer verliefd is (antwoord niet getoond)', 'rapport binnen een paar minuten'],
        'TALK_rapportpagina_NL': ['hoofdstuk wie er meer verliefd is, love meter met vervaagde percentages (antwoord niet getoond)']}
KEEP = {'SIT_problem_reportpage_UK', 'TALK_compare_geenhaast_NL', 'TALK_brief_verliefd_NL', 'TALK_reddit_geenhaast_NL'}
for k, x in T.items():
    c = UK if x['country'] == 'UK' else NL
    nm = k + '_2026-12-25'
    at = '\n'.join(l.replace(' [vet]', '').replace(' [met Ollie]', '').replace(' [geel gemarkeerd]', '') for l in x['lines'] if not l.startswith('['))
    fmt = next(v for kk, v in FMT.items() if f'_{kk}_' in k or k.endswith('_' + kk + '_NL') or f'_{kk}_' in k + '_')
    register_ad(ad_name=nm, image_path=f"{x['dir']}/{k}.jpg", generator_file=GENF, language=c['lang'], country=x['country'], person=c['person'],
                format=fmt, hook=x['hook'], all_text_on_image=at, findings=c['findings'] or FIND[k], parent=c['parent'],
                what_changed=('look: ' + x['look'] + ('; woorden van de winnaar letterlijk' if x['country'] == 'UK' else '; persoon: praatfase i.p.v. beste vriend; nieuwe tekst met dezelfde opbouw')),
                test_variable=c['test'], update=nm in names, adset_name=c['set'], campaign=c['camp'], status_today='concept' if k in KEEP else 'vervallen (keuring 24-12: onder de 8, niet voorgelegd als kandidaat)', media_type='beeld',
                format_detail=x['look'], theme='licht' if 'chapters' not in k else 'donker', words_on_image=len(at.split()),
                has_ollie_mascot='nee' if 'reddit' in k else 'ja', has_person_photo='nee', has_closing_line_free_preview='ja', has_star_rating='nee' if 'brief' in k or 'reddit' in k else 'ja',
                answer_withheld='nee' if 'compare' in k or 'reddit' in k else 'ja', primary_text=c['pt'], headline=c['hl'], description=c['ds'], link=c['link'], button='LEARN_MORE',
                url_tags_version='nieuw (met ad_id en campaign_id)', text_source='generator (elke regel uit gen.py; op het beeld nagekeken)',
                spend=0, shopify_orders=0, shopify_revenue=0, verdict='te weinig data', verdict_basis='ad', registered_on='2026-12-24',
                notes='Run 6 statics-agent (24-12 avond). AI-label uit (geen AI-beeld). Nog niet in Meta.')
print('register klaar')

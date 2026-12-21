# Schrijft de 4 ads van "NL 23-12 SIT probleem UK-winner (4)" (draft-set 120252968784860354) in het register.
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(REPO, 'register'))
from register_ad import register_ad, load
REG = os.path.join(REPO, 'register', 'ads_register.json')
T = json.load(open(os.path.join(HERE, 'tekst.json')))
SET, SETID, CAMP = 'NL 23-12 SIT probleem UK-winner (4)', '120252968784860354', 'OLLIE_NL_TEST_ABO_v1'
DIRN = '2026-12-23-nl-probleem'; GENF = 'generators/nl_probleem/gen.py'; COMMIT = '4a0ffad'
PARENT = 'SIT_apology_problem_UK_2026-12-05'
PT = 'Vraag je je nog steeds af “wat zijn wij”? Ollie leest je hele chat en beantwoordt het binnen een paar minuten. Gratis preview, je betaalt alleen als je het geweldig vindt. ❤️'
PT_UK = 'Still asking "what are we"? Ollie reads your whole chat and answers it in minutes. Free preview, only pay if you love it. ❤️'
HL, HL_UK = 'Eindelijk duidelijkheid', 'Finally Get Clarity'
DS, DS_UK = '⭐ 4,7 sterren. Het eerlijke antwoord waar je naar zocht', "⭐ 4.7 stars. The honest answer you've been looking for"
ADS = {'SIT_probleem_exact_NL': ('120252968792240354', 'a786eaae3b421440e80b3492a0208028', '10:00:36'),
       'SIT_probleem_hkvraag_NL': ('120252968797170354', '7ada92bcb904e9d1a001284442c0425a', '10:00:38'),
       'SIT_probleem_hkschuld_NL': ('120252968797330354', '7d4d5b8b78d0c8dc795e7ab18e9c8e7c', '10:00:41'),
       'SIT_probleem_hkmaanden_NL': ('120252968797460354', '60fc02d56f56148dcebf4c73728d7136', '10:00:43')}
WIN = ('winnaar SIT_apology_problem_UK_2026-12-05 (UK ad 120252722984160354): Meta looptijd €247,65 (vers 21-12 ~10:05), '
       'Shopify _first_ad_id 26-11 t/m 21-12: 21 orders, €370,46, ROAS 1,50 (analyse productfit 21-12); freq 30d 2,24 = slijt, blijft lopen. ')
HIST = ('Geschiedenis in dit land (NL): look "excuusbrief" (lila brief, zelfde sjabloon) draaide als 2026-11-17_NL_apology (persoon ex, oude lange brief '
        '"We bieden je ex onze excuses aan", antwoord niet achtergehouden): 17-11 t/m 13-12, €150,98 (Meta vers 21-12), 4.659 vertoningen, '
        '7 orders, €109,93, ROAS 0,73 (register 19-12) = verliezer. Andere inhoud en andere persoon; de korte situationship-brief met het '
        'achtergehouden hoofdstuk won wel in UK (vraag-1-uitzondering, zoals in UK en DE). Situationship-versie in NL nooit live '
        '(SIT_apology_problem_NL_2026-12-21 bleef concept in de geparkeerde set). Persoon situationship in NL: €168, 5 orders, ROAS 0,59 '
        '(andere looks/bevinding, analyse productfit 21-12). DE-tegenhanger SIT_problem_apology_DE_2026-12-21 staat nog als concept. ')
VAR = {'SIT_probleem_exact_NL': ('taal: Nederlands, 1-op-1 vertaling van de winnaar (beeld, tekst boven, kop, beschrijving)', 'land'),
       'SIT_probleem_hkvraag_NL': ('land-variant: alleen de kop op het beeld anders (hoofdstukvraag van de winnaar + persoonswoord); beeld, lopende tekst, tekst boven en kop gelijk aan SIT_probleem_exact_NL', 'hook'),
       'SIT_probleem_hkschuld_NL': ('land-variant: alleen de kop op het beeld anders (zin 1 van de winnaar "to prove it was all his fault", "his" = je situationship); rest gelijk aan SIT_probleem_exact_NL', 'hook'),
       'SIT_probleem_hkmaanden_NL': ('land-variant: alleen de kop op het beeld anders ("Seven months of messages" uit zin 1 + persoonswoord); rest gelijk aan SIT_probleem_exact_NL', 'hook')}
names = {r['ad_name'] for r in load(REG)}
for k, (ad_id, h, t) in ADS.items():
    nm = k + '_2026-12-23'; x = T[k]
    at = '\n'.join(l.replace(' [vet]', '').replace(' [met Ollie]', '') for l in x['lines'])
    naast = ' | '.join(f'NL "{b}" = UK "{a}"' for a, b in x['pairs'])
    register_ad(ad_name=nm, image_path=f'{DIRN}/{k}.jpg', generator_file=GENF, language='NL', country='NL', person='situationship',
                format='excuusbrief', hook=x['hook'], all_text_on_image=at,
                findings=['hoofdstuk “Ben jij het probleem?” (antwoord niet getoond)', 'zeven maanden appjes gelezen'],
                parent=PARENT, what_changed=VAR[k][0], test_variable=f'land-test van één winnaar: 4 varianten, één variabele per variant ({VAR[k][1]})',
                update=nm in names, ad_id=ad_id, creative_id='inline (concept)', adset_name=SET, adset_id=SETID, campaign=CAMP, status_today='concept',
                media_type='beeld', format_detail='korte excuusbrief (zelfde generator uitleg/gen_apology_warning_lock.py en look als de UK-winnaar) met achtergehouden hoofdstukvraag',
                theme='licht (lila)', words_on_image=len([w for w in at.split() if w]), has_ollie_mascot='ja', has_person_photo='nee',
                has_closing_line_free_preview='ja', has_star_rating='nee', answer_withheld='ja',
                primary_text=PT, headline=HL, description=DS, link='https://whatolliethinks.com/nl-nl/', button='LEARN_MORE',
                url_tags_version='nieuw (met ad_id en campaign_id)',
                meta_copy_source=f'tekst boven/kop/beschrijving 1-op-1 van de UK-winnaar: "{PT_UK}" / "{HL_UK}" / "{DS_UK}"',
                image_commit_live=f'{COMMIT} (geüpload naar Meta 21-12 {t}, hash {h})', image_match_basis='ad-naam + hash',
                text_source='generator (elke regel uit gen.py; op het beeld nagekeken)',
                spend=0, shopify_orders=0, shopify_revenue=0, verdict='te weinig data', verdict_basis='ad',
                notes=(WIN + HIST + 'Zin voor zin: ' + naast + '. Hoofdstuktitel “Ben jij het probleem?” = onze vertaling van hoofdstuk 5 "Are you the problem? '
                       'Ollie\'s honest answer" (NL-naam in het rapport niet gecontroleerd). Kopbron: ' + x['hook_bron'] + '. AI-label uit (geen AI-beeld).'),
                registered_on='2026-12-21')
print('register klaar')

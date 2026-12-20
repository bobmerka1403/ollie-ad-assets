# Register ronde 5 (keurder 2, 20-12 laat): candid DE erbij, DE-groupchat en UK-annotated op pauze, tekstcorrecties
# ("Analyse", ik-vorm memecover, derde persoon printed), nieuwe hashes. Eenmalig: python3 register_r5.py
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(REPO, 'register')); sys.path.insert(0, HERE)
from register_ad import register_ad, load, save
from candid_de import PT_DE
REG = os.path.join(REPO, 'register', 'ads_register.json')
C = 'd5b2454'
T1 = json.load(open(os.path.join(HERE, 'tekst.json'))); T4 = json.load(open(os.path.join(HERE, 'tekst_r4.json')))
def alltext(cards): return '\n'.join((f'[{lab}]\n' if len(cards) > 1 else '') + '\n'.join(lines) for lab, lines in cards)
W = 'winnaar SIT_apology_problem_UK_2026-12-05: UK, EUR 210, 20 orders, ROAS 1,76; slijt (freq 2,07, 7d ROAS 1,77 niet dalend) — winnaar blijft lopen'
rows = load(REG); by = {r['ad_name']: r for r in rows}
uk = by['SIT_problem_candid_UK_2026-12-21']
register_ad(ad_name='SIT_problem_candid_DE_2026-12-21', image_path='2026-12-21-uk-de-probleem/SIT_problem_candid_DE.jpg',
            generator_file='generators/probleem_ukde/candid_de.py', language='DE', country='DE', person='situationship',
            format='kandide foto + lang verhaal', hook='Maya hatte die Screenshots schon bereit, bevor sie die Seite überhaupt geöffnet hatte.',
            all_text_on_image='(geen tekst op het beeld)\n[AI-foto, gespiegelde UK-candidfoto: vrouw eind 20 alleen achter het stuur van een geparkeerde auto ’s nachts, kijkt beduusd naar haar telefoon]',
            findings=['hoofdstuk „Bist du das Problem?“ (antwoord niet getoond; alleen in de tekst boven)'],
            parent='SIT_problem_candid_UK_2026-12-21', test_variable='vorm (t.o.v. de DE-vertaling van de winnaar)',
            what_changed='Duitse 1-op-1 vertaling van SIT_problem_candid_UK (tekst boven, "report" -> "Analyse" zoals de DE-site); foto horizontaal gespiegeld (bestuurder links, zoals in DE); kop/beschrijving = de andere DE-opvolgers. Vervangt SIT_problem_groupchat_DE (op pauze, keurder 2). Look-geschiedenis DE: foto zonder tekst nooit gedraaid in DE (wel "selfie-foto met chat" met chat-overlay: DE-T02, €181, 11 orders — andere vorm).',
            format_detail='Brandon-familie K ("candid photo + long story"): telefoonfoto van één persoon, GEEN tekst in beeld; lange Duitse tekst boven met verhaal in de derde persoon, "So funktioniert’s", gratis preview. Foto = UK-candidfoto (Higgsfield nano_banana_3, AI) gespiegeld; de bakstenen flats op de achtergrond zien er Brits uit.',
            theme='foto', media_type='beeld', answer_withheld='ja', has_ollie_mascot='nee', has_person_photo='ja',
            has_closing_line_free_preview='nee', has_star_rating='nee', status_today='concept', ad_id='120252963538240354',
            creative_id='inline (concept)', adset_name='DE 21-12 SIT probleem UK-winner (6)', adset_id='120252962993230354', campaign='OLLIE DE TESTING',
            primary_text=PT_DE, headline='Endlich Klarheit', description='⭐ 4,7 Sterne. Die ehrliche Antwort, nach der du gesucht hast',
            link='https://whatolliethinks.com/de-de/', button='LEARN_MORE', url_tags_version='nieuw (met ad_id)',
            meta_copy_source='tekst boven = 1-op-1 vertaling van SIT_problem_candid_UK; kop/beschrijving = DE-situationship-patroon',
            text_source='generator (candid_de.py)', image_commit_live=f'{C} (geüpload 20-12 23:30 NL, hash ad9945efbd65c66f92b4d3aaaf12b093)',
            image_match_basis='ad-naam + hash',
            notes=f'{W}. Afkomst look: Brandon K draait in ~15 talen sinds 29-11 (Ad Library 20-12: GB/EN-lijst bijna alleen K, o.a. 1165633782629587, 1450174636750905; DE 1127425740162328, 29550255037927139). AI-label: aan. Advantage+ volledig OPT_OUT.',
            update=True)
rows = load(REG); by = {r['ad_name']: r for r in rows}
g = by['SIT_problem_groupchat_DE_2026-12-21']
g['status_today'] = 'pauze (concept; 21-12 r5 keurder 2: vervangen door SIT_problem_candid_DE)'
a = by['SIT_problem_annotated_UK_2026-12-21']
a['status_today'] = 'pauze (concept; 21-12 r5 keurder 2: dezelfde look draaide al in UK)'
a['what_changed'] += (' r5: ZELFDE LOOK draaide al in UK als 2026-11-10_C7_annotated-chat_en_im-fine_v2 (creative 1454615302818765, beeld "UK_WBT-R2_im-fine-what-wasnt-said", hash 0f92b057b726b644db24f874ae9df1c6): '
                      'een nagemaakte versie van precies Brandon 1801231847775662 (rood omcirkeld "fine", handgeschreven "That’s doing a lot of work", pijl, Ollie-kaart "What wasn’t said." met vervaagde regels): €20, 500 vertoningen, 0 orders. Daarom op pauze.')
a['format_detail'] += ' Voorganger in UK: 2026-11-10_C7_annotated-chat_en_im-fine_v2 (zelfde look, €20, 0 orders).'
for nm, src, key in [('SIT_problem_memecover_UK', T1, None), ('SIT_problem_chatcarousel_DE', T1, None)]:
    r = by[nm + '_2026-12-21']; r['all_text_on_image'] = alltext(src[nm]); r['words_on_image'] = len(r['all_text_on_image'].split())
by['SIT_problem_memecover_UK_2026-12-21']['what_changed'] += ' r5: slotkaart in ik-vorm "Ollie’s honest answer wasn’t the one I expected." (kaart 6 hash 8108df6046a796b42c39267758185225, commit d5b2454).'
by['SIT_problem_chatcarousel_DE_2026-12-21']['what_changed'] += ' r5: "Bericht" -> "Analyse" (DE-site noemt het product Analyse): kaart 2 "es gibt eine ganze analyse. guck mal, dieses kapitel", kaart 3 "Ollies Analyse" (hashes d2dc2070…, 5b6a0f7f…, commit d5b2454).'
for nm, h in [('SIT_problem_printed_UK', '0e70e9ca9e2c540ff56d9e712794a2d0'), ('SIT_problem_printed_DE', '8af9632cf423ad416c89d84dcac9f232'), ('SIT_problem_thennow_DE', '112e292c9ae8e34539c91c67eb6b4edd')]:
    r = by[nm + '_2026-12-21']; r['all_text_on_image'] = alltext(T4[nm]); r['words_on_image'] = len(r['all_text_on_image'].split())
    r['image_commit_live'] = f'geüpload 20-12 23:30 NL, hash {h}, commit {C}'
by['SIT_problem_printed_DE_2026-12-21']['hook'] = 'PLOT-TWIST: SIE WOLLTE BEWEISEN, DASS ALLES AN IHM LIEGT. OLLIES ANALYSE HATTE ANDERE PLÄNE.'
by['SIT_problem_printed_DE_2026-12-21']['format_detail'] = by['SIT_problem_printed_DE_2026-12-21']['format_detail'].replace('OLLIE’S REPORT · YOU & YOUR SITUATIONSHIP', 'OLLIES ANALYSE · DU & DEINE SITUATIONSHIP')
for nm in ['SIT_problem_printed_UK', 'SIT_problem_printed_DE']:
    by[nm + '_2026-12-21']['what_changed'] += ' r5: handschrift in derde persoon (she/sie), kopbalk meer regelafstand' + (', "Bericht" -> "Analyse"' if nm.endswith('DE') else '') + '.'
by['SIT_problem_thennow_DE_2026-12-21']['what_changed'] += ' r5: voetregel 28px zodat "hab." niet alleen op de laatste regel staat.'
for r in rows:
    if r.get('adset_id') == '120252962992980354': r['adset_name'] = 'UK 21-12 SIT probleem opvolgers (5)'
save(rows, REG)
print('r5 klaar')

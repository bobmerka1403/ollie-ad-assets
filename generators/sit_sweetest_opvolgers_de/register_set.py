# Schrijft de 4 ads van "DE 22-12 SIT sweetest opvolgers (4)" in het register en zet de geparkeerde ads van dezelfde set-ID op pauze.
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(REPO, 'register')); sys.path.insert(0, HERE)
from register_ad import register_ad, load, save
import adtekst as cp
REG = os.path.join(REPO, 'register', 'ads_register.json')
T = json.load(open(os.path.join(HERE, 'tekst.json')))
SET, SETID, CAMP = 'DE 22-12 SIT sweetest opvolgers (4)', '120252953939650354', 'OLLIE DE TESTING'
DIRN = '2026-12-22-de-sweetest-opvolgers'; GENF = 'generators/sit_sweetest_opvolgers_de/gen.py'
PARENT = '2026-11-27_SIT_DE_1_sweetest'
COMMIT = '28567b8'
FIND = ['zijn 10 liefste berichten kwamen allemaal binnen 24 uur nadat zij afstand nam', '"Er ist nicht liebevoll. Er hat Angst, die Option zu verlieren."']  # zelfde woorden als de winnaar in het register
def alltext(cards): return '\n'.join((f'[{lab}]\n' if len(cards) > 1 else '') + '\n'.join(lines) for lab, lines in cards)
def words(t): return len([w for w in t.replace('\n', ' ').split() if not w.startswith('[')]) if t else 0
WIN = ('winnaar 2026-11-27_SIT_DE_1_sweetest (ad 120252604483630354): lifetime €382, 35 orders, ROAS 1,5 (Shopify _first_ad_id); '
       'laatste 8 dagen ROAS 1,03, frequentie 1,92 = slijt (cijfers uit de opdracht van 20-12, niet opnieuw opgehaald). ')
ADS = [
 dict(key='SIT_sweetest_thennow_DE', ad_id='120252963643660354', media='beeld', fmt='getekend toen/nu-tweepaneel',
      detail=('single 1080x1350: AI-illustratie (vlakke pastel-cartoon met dikke contouren, Higgsfield nano_banana_3 job f916c430-b857-4e3c-968f-cd24c805cc34, 0,5 credit), '
              'twee panelen NAAST elkaar: links koelblauw, zij alleen op de bank met telefoon, label "Wenn ich mich melde", bubbel van hem "ok"; rechts roze, zij lacht met vriendinnen in een café, '
              'telefoon op tafel met zwevende hartjes, label "24 Stunden, nachdem ich auf Abstand gehe", bubbel "denk grad nur an dich ❤️". Kop boven met gele markering, witte Ollie-kaart onder '
              '(titel, bevinding, conclusie geel gemarkeerd), voetregel gratis preview + 4,7. Brandon-familie G/M. Anders dan zus SIT_problem_thennow_DE (lo-fi anime, boven/onder, warm interieur, typemachine-captions).'),
      theme='kleur (getekend)', mascot='ja', photo='ja', close='ja', star='ja', withheld='nee', body=cp.WIN_BODY,
      hist=('DE: getekend tweepaneel nooit met uitgave gedraaid; zus SIT_problem_thennow_DE staat als concept in DE 21-12 probleem (start 21-12). '
            'UK: SIT2_split_missyou_UK €42, 3 orders, ROAS 1,71 (te weinig data).')),
 dict(key='SIT_sweetest_printed_DE', ad_id='120252963646500354', media='beeld', fmt='geprint rapport op tafel (foto) met kopbalk',
      detail=('single 1080x1350: AI-foto recht van boven (Higgsfield nano_banana_3 job fd417ac3-bdef-4ae8-a703-8896c7b4e283, 0,5 credit) van een blanco A4 op een grijsblauw linnen dekbed (niet op tafel) '
              'met neongele markeerstift en telefoon; door ons op de pagina: Ollie-logo + "OLLIES ANALYSE · DU & DEINE SITUATIONSHIP", titel (schreef), bevinding, conclusie geel gemarkeerd, vervaagde regels; '
              'blauw handschrift "alle 10?!" met pijl; zwarte kopbalk (Anton, wit) met de hook van de winnaar, "situationship" geel; witte pil gratis preview + 4,7. '
              'Anders dan zus SIT_problem_printed_DE (houten tafel, thee, rode stift, rood label PLOT-TWIST, witte kopbalk, Ollie-cirkel).'),
      theme='foto', mascot='ja', photo='nee', close='ja', star='ja', withheld='nee', body=cp.WIN_BODY,
      hist='DE: geprint rapport (foto) nooit met uitgave gedraaid; zus SIT_problem_printed_DE staat als concept in DE 21-12 probleem. UK: alleen concept (SIT_problem_printed_UK).'),
 dict(key='SIT_sweetest_candid_DE', ad_id='120252963649670354', media='beeld', fmt='kandide foto + lang verhaal',
      detail=('Brandon-familie K ("candid photo + long story"): kandide foto zonder tekst (AI, Higgsfield nano_banana_3 job 2d3507f3-28bf-474e-8b9a-b3bda8a8e228, 0,5 credit): jonge vrouw op de vensterbank '
              'van een zonnige Altbau-keuken, daglicht, glimlacht naar haar telefoon. Verhaal (derde persoon, Jana) in de tekst boven met bevinding en conclusie letterlijk, daarna de tekst boven van de winnaar 1-op-1. '
              'Anders dan zus SIT_problem_candid_DE (nacht, vrouw in de auto, Britse bakstenen flats).'),
      theme='foto', mascot='nee', photo='ja', close='nee', star='nee', withheld='nee', body=cp.CANDID_BODY,
      hist=('DE: foto zonder tekst nooit met uitgave gedraaid; zus SIT_problem_candid_DE staat als concept in DE 21-12 probleem. Verwant maar andere fotovorm: DE-T02 selfie-foto mét chat-overlay '
            '(3 ads, €180, 11 orders, ROAS 1,11). UK: SIT2_photo_train_UK (zelfde fotovorm) €25, 0 orders.')),
 dict(key='SIT_sweetest_askollie_DE', ad_id='120252963652280354', media='carrousel', fmt='foto-cover + chat met Ollie (carrousel)',
      detail=('Brandon-familie D (DE #1, 1489393476650670, 45.483 EU-bereik, sinds 29-11): 5 kaarten 1080x1350. Kaart 1 AI-foto (Higgsfield nano_banana_3 job e38b24bb-7a33-4604-ab84-555189ca72b6, 0,5 credit): '
              'vrouw met donkere krullen op bed in violet ledlicht, Anton-caps-kop "Sie fragt Ollie, warum ihre Situationship nur lieb ist, wenn sie sich zurückzieht" ("Situationship" geel), "WISCHEN ➜". '
              'Kaart 2-4: lichte iMessage-stijl chat MET Ollie (blauwe bubbels zij, grijze Ollie, kop "Ollie / liest euren ganzen Chat", "Heute 23:41"): de hook van de winnaar, Ollies kaart met titel en bevinding, '
              '"alle 10?? erklär", conclusie geel gemarkeerd, slotvraag van Ollie houdt hoofdstuk "de exacte tekst om te sturen" achter. Kaart 5 crème slotkaart met Ollie, gratis preview, 4,7, domein. '
              'Anders dan zus SIT_problem_chatcarousel_DE (chat tussen vriendinnen, beige behang, groene bubbels) en zus blackstory_DE (blonde vrouw in de bus, zwarte kaarten).'),
      theme='foto + licht', mascot='ja', photo='ja', close='ja', star='ja', withheld='ja', body=cp.WIN_BODY,
      hist=('DE: deze vorm nooit gedraaid; iMessage-stijl nooit in DE. Carrousels met foto-cover in DE alleen als concept (zus SIT_problem_blackstory_DE; geparkeerde SIT_memecover_DE). '
            'Elders: iMessage-chats tussen mensen in de US (andere vorm, chat zonder Ollie).')),
]
UP = {  # hash, Meta created_time (NL)
 'SIT_sweetest_thennow_DE': '11668afeed3ebdaf61483b2c2a4c62ec (20-12 22:46:32)',
 'SIT_sweetest_printed_DE': '1cec676b63264465e6eb9f45bf28afcc (20-12 22:46:34)',
 'SIT_sweetest_candid_DE': '87c66464ad461d931b601a5046e24bd4 (20-12 22:46:38)',
 'SIT_sweetest_askollie_DE': 'kaarten 1-5: 91ca47c11397a3165f40b095c179c699, 46697d08c60bbdd7ea35758ec65fcbbc, 61687365aa981a3e7d4434710f63f761, 1272858778a5fe5b132f45e5e7961242, 92e0c191c08b5dbea0b905ed5f149472 (20-12 22:46:40-51)',
}
rows = load(REG); names = {r['ad_name'] for r in rows}
for a in ADS:
    k = a['key']; nm = k + '_2026-12-22'; t = T[k]
    img = f'{DIRN}/{k}.jpg' if a['media'] == 'beeld' else f'{DIRN}/{k}_1.jpg'
    at = alltext(t['cards'])
    hook = t['hook'] or cp.CANDID_STORY.split('\n')[0]
    register_ad(ad_name=nm, image_path=img, generator_file=GENF, language='DE', country='DE', person='situationship', format=a['fmt'], hook=hook,
                all_text_on_image=at, findings=FIND, parent=PARENT,
                what_changed=('opvolger: nieuwe look; titel, bevinding en conclusie van de winnaar letterlijk; tekst boven, kop en beschrijving 1-op-1 van de winnaar'
                              + ('; verhaal in de tekst boven vóór de winnaarstekst (beeld heeft geen tekst)' if 'candid' in k else '')
                              + ('; hook van de winnaar in beeld' if k in ('SIT_sweetest_printed_DE', 'SIT_sweetest_askollie_DE') else '; nieuwe hook')),
                test_variable='vorm (opvolgers van één winnaar: 4 looks, zelfde woorden)', update=nm in names,
                ad_id=a['ad_id'], creative_id='inline (concept)', adset_name=SET, adset_id=SETID, campaign=CAMP, status_today='concept',
                media_type=a['media'], format_detail=a['detail'], theme=a['theme'], words_on_image=words(at) if 'candid' not in k else 0,
                has_ollie_mascot=a['mascot'], has_person_photo=a['photo'], has_closing_line_free_preview=a['close'], has_star_rating=a['star'],
                answer_withheld=a['withheld'], primary_text=a['body'], headline=cp.WIN_TITLE, description=cp.WIN_DESC,
                link='https://whatolliethinks.com/de-de/', button='LEARN_MORE', url_tags_version='nieuw (met ad_id en campaign_id)',
                meta_copy_source='tekst boven, kop en beschrijving 1-op-1 van de winnaar (creative 1189542563631779, ads_get_creatives 20-12)',
                image_commit_live=f'{COMMIT} (geüpload naar Meta, hash {UP[k]})', image_match_basis='ad-naam + hash', text_source='generator (elke regel uit gen.py/adtekst.py; op het beeld nagekeken)',
                spend=0, shopify_orders=0, shopify_revenue=0, verdict='te weinig data', verdict_basis='ad',
                notes=WIN + 'Geschiedenis in dit land: ' + a['hist'] + ' Andromeda: zus-look in DE 21-12 probleem; bewust ander beeld (zie format_detail).',
                registered_on='2026-12-20')
rows = load(REG)
for r in rows:
    if str(r.get('adset_id')) == SETID and not r['ad_name'].startswith('SIT_sweetest_'):
        r['adset_name'] = SET
        if r.get('status_today') == 'concept':
            r['status_today'] = 'pauze (concept; 20-12 laat geparkeerd, vervangen door de 4 opvolgers van 22-12)'
save(rows, REG); print('register klaar')

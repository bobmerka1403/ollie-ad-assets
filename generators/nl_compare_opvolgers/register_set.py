# Schrijft de 4 ads van "NL 24-12 compare (was NL 22-12) bestevriend opvolgers (4)" (draft-set 120252963716580354) in het register.
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(REPO, 'register'))
from register_ad import register_ad, load
REG = os.path.join(REPO, 'register', 'ads_register.json')
T = json.load(open(os.path.join(HERE, 'tekst.json')))
SET, SETID, CAMP = 'NL 24-12 compare bestevriend opvolgers (4)', '120252963716580354', 'OLLIE_NL_TEST_ABO_v1'
DIRN = '2026-12-22-nl-compare-opvolgers'; GENF = 'generators/nl_compare_opvolgers/gen.py'
PARENT = '2026-12-02_NL_compare_bestevriend'; COMMIT = '088fe08'; COMMIT_R3 = 'a06bb5e'; COMMIT_R4 = '5476f34'; COMMIT_R5 = 'ad4a3d7'
# letterlijk de bevindingen van de winnaar zoals ze in het register staan
F = ['3 min: zo snel reageert hij meestal, al zes jaar', '41× noemde hij je "my person"',
     '½: zijn berichten halveerden elke keer dat jij iemand datete', '9 van 10 hints van hem die jij nooit zag']
PT = 'Is hij echt alleen een vriend? Ollie leest je hele chat en vertelt het je binnen een paar minuten. Gratis preview, je betaalt alleen als je het geweldig vindt. ❤️'
HL = 'Weet eindelijk wat hij voelt'; DS = '⭐ 4,7 sterren. Het eerlijke antwoord waar je naar zocht'
CANDID = json.load(open(os.path.join(HERE, 'adtekst_candid.json')))['CANDID']
WIN = ('winnaar 2026-12-02_NL_compare_bestevriend (ad 120252679460430354): stand register 22-12 ochtend: looptijd €171,78, 21 orders, ROAS 2,00, freq 30d 2,37; 7d €90,83, 10 orders, 1,65 (alleen _first_ad_id: 7 orders, 1,10). Bij de bouw op 20-12: 13-20 dec €94,43, 10 orders, €133,93, ROAS 1,42; looptijd €154,87, 16 orders, €253,87, ROAS 1,64; '
       'freq looptijd 2,24 (7d 2,06) = slijt (vers 20-12 ~23:30: Meta + Shopify _first_ad_id). ')
NLLOW = ('NL-sjablonen met (bijna) geen uitgave, gecontroleerd in Meta 20-12 (looptijd): compare-kopieën SIT_compare_v2_NL €1,08 en BF_compare_bestevriend_NL €2,09; '
         'lichte WA-chat met zwarte stroken + Ollie-kaart SIT_toen_nu_NL_2026-12-09 €2,85 (set 09-12, 3-5 dagen live; daarom Brandon-familie H hier NIET gebruikt).')
def alltext(cards): return '\n'.join((f'[{lab}]\n' if len(cards) > 1 else '') + '\n'.join(lines) for lab, lines in cards)
def words(t): return len([w for w in t.replace('\n', ' ').split() if not w.startswith('[')]) if t else 0
ADS = [
 dict(key='BF_opv_chatcarousel_NL', ad_id='120252963721210354', media='carrousel', fmt='lichte 1-op-1 chatcarrousel', find=F,
      detail=('6 kaarten 1080x1350 (r5; Brandon had er 7), één doorlopende lichte WhatsApp-chat (beige behang, Lot groen, Ruben wit, invoerbalk "Bericht"), kaart 1 kop "Ruben / online" en "Vandaag"; '
              'kaart 3 screenshot (zwarte kaart, Ollie-logo, "HET RAPPORT VAN OLLIE", hook van de winnaar, vervaagde regels; geen klikbare linkpreview); doorgestuurde rapportcitaten in zwarte bubbels met gele markering '
              '(3 min / ½ / 41× / 9 van 10, woorden van de winnaar); Brandon-zin en winnaarszin als aparte zwarte bubbels; r5 22-12: 6 kaarten; "vrijdag" uit "film bij mij?" (Kerst), "vast woord"-zin weg, rapportcitaten in je-vorm, AI-label uit; chat eindigt op "oké 23:12" (Brandons "trek wel die groene trui aan" geschrapt: verwijst naar zijn rapporttitel); witte onderstrook Ollie-logo + gratis preview + 4,7 + domein. '
              'Inhoud = Brandon NL #5 2673086309831513 (sinds 29-11, EU-bereik 28.846, 7 kaarten): chatregels letterlijk (Brandon -> Ollie; "kwam voorbij op TikTok" weggelaten; "dat is toeval" van haar naar hem; '
              'zaalvoetbal-/knie-, Efteling- en Droomvlucht-regels vervangen door de citaten van de winnaar; r3 21-12: "zo app ik met iedereen" weg (kaart 3) en kaart 5 weer Brandons letterlijke "Hij: “nee joh, veel plezier”" (keurder BELANGRIJK 2). Geen AI-beeld (avatar = letter R); AI-label uit.'),
      theme='licht', mascot='ja', photo='nee', close='ja', star='ja', withheld='nee', body=PT,
      hist=('NL: lichte 1-op-1 chatcarrousel nooit gedraaid (SIT_chatcarousel_NL_2026-12-21 bleef concept). Andere NL-carrousel SIT_carrousel_appjes_v2_NL (foto-omslag + donkere chatkaarten, '
            '€26,81, 2 orders, 3 dagen) is een andere vorm. Licht WA-sjabloon in NL alleen als single SIT_toen_nu_NL €2,85 (zwarte stroken + Ollie-kaart). '
            'UK/DE: zelfde familie als concept (SIT_problem_chatcarousel_UK/DE, 1080x1080, Jess/Lena, ander verhaal). Concurrent: Brandon B NL #3 3026812350999530 (40.501) en #5 2673086309831513 (28.846), globaal #1/#2.')),
 dict(key='BF_opv_candid_NL', ad_id='120252963720580354', media='beeld', fmt='kandide foto + lang verhaal', find=F[1:],
      detail=('Brandon-familie K ("candid photo + long story"): kandide foto zonder tekst (AI, Higgsfield nano_banana_3 job 1214e635-4fa6-45a2-9c28-430553c779f0, 0,5 credit): vrouw eind twintig op een klein balkon '
              'in een Amsterdamse straat bij schemer, plaid over haar jas, thee en telefoon, fiets en kerstlampjes. Verhaal in de tekst boven = Brandon NL 1005127458784710 ("Op de pont naar haar werk legde Esther…", sinds 29-11) '
              'zin voor zin (r3 21-12, keurder BELANGRIJK 1; volledige brontekst in docs_out/bron-audit/NL_compare.md): namen Esther/Martin zoals Brandon; alleen "Op de pont naar haar werk" -> "Op haar balkon" (past bij de foto); "Twee jaar samen" -> "Zes jaar vrienden" (winnaar: zes jaar); "Maar sinds de zomer was er iets veranderd, en ze kon niet zeggen wat" -> "Maar er klopte iets niet aan “gewoon vrienden”, en ze kon niet zeggen wat" (winnaarwoorden in Brandons zin); Brandon -> Ollie; middenstuk = de 4 bevindingen van de winnaar (3e persoon), daarna hook-conclusie en tekst boven van de winnaar 1-op-1. '
              'Anders dan UK/DE-candids (auto bij nacht; Altbau-vensterbank bij daglicht).'),
      theme='foto', mascot='nee', photo='ja', close='nee', star='nee', withheld='nee', body=CANDID,
      hist=('NL: foto zonder tekst nooit gedraaid. NL-fotovormen die wel draaiden hadden tekst in beeld: SIT_fotochat_v2_NL (foto + chat-overlay, €4,44) en SIT_carrousel_appjes_v2_NL (foto-omslag met kop, €26,81, 2 orders). '
            'UK: SIT2_photo_train_UK (zelfde fotovorm) €25, 0 orders; UK/DE-candid als concept. Concurrent: Brandon K ~120 beeld-ads in GB in 9 talen sinds 29-11; NL #10 1005127458784710 (5.082).')),
 dict(key='BF_opv_thennow_NL', ad_id='120252963717760354', media='beeld', fmt='getekend toen/nu-tweepaneel', find=[F[0], F[2]],
      detail=('single 1080x1350: AI-illustratie (inkt + aquarel, Higgsfield nano_banana_3 job 526477ad-4416-4699-8ec9-6bbc2f6b6a95, 0,5 credit), twee panelen BOVEN elkaar van dezelfde jonge man op de bank: '
              'boven warm geel, grijnzend snel typend; onder koel grijsblauw, alleen in het donker, gekwetst naar zijn telefoon. Captions in Courier op donkere stroken, boven "HIJ ZEI: “…”" en onder het feit '
              '(opbouw van Brandon NL 1778073263456367 "Hij zei dat zijn telefoon leeg was. Om 2:14 was hij nog online", sinds 15-11); zinnen en feiten van de winnaar. '
              'Slotregel hook-conclusie (geel), Ollie-watermerk, gratis preview + 4,7. Anders dan UK/DE-toen/nu (lo-fi anime vrouw met laptop; vlakke pastel naast elkaar).'),
      theme='kleur (getekend)', mascot='ja', photo='ja', close='ja', star='ja', withheld='nee', body=PT,
      hist=('NL: getekend tweepaneel nooit gedraaid (SIT_toen_nu_NL_2026-12-09 heette "toen/nu" maar was een lichte WA-chat, €2,85). UK: SIT2_split_missyou_UK €42, 3 orders, ROAS 1,71 (te weinig data); '
            'UK/DE-concepten SIT_problem_thennow, DE SIT_sweetest_thennow. Concurrent: Brandon G NL #14 1339561901581003, #16 1778073263456367 (35 dagen).')),
 dict(key='BF_opv_printed_NL', ad_id='120252963718590354', media='beeld', fmt='geprint rapport op tafel (foto) met kopbalk', find=F,
      detail=('single 1080x1350: AI-foto recht van boven (Higgsfield nano_banana_3 job da3cce55-b154-42da-ac13-6de1b3ca33ad, 0,5 credit) van een blanco A4 op een terrazzo cafétafel met cappuccino, stroopwafel, telefoon, '
              'oranje fineliner, bril; door ons op de pagina: Ollie-logo + "HET RAPPORT VAN OLLIE", "Wat de chat zegt" (schreef), de 4 bevindingen van de winnaar, vervaagde regels; oranje cirkel om "41×", '
              'oranje label ONTHULD + witte kopbalk (Anton) "HIJ ZEGT “GEWOON VRIENDEN”. ZES JAAR CHAT ZEGT IETS ANDERS." (r4: kop en conclusie van de winnaar letterlijk); Ollie in oranje cirkel rechtsonder; witte pil gratis preview + 4,7. '
              'Opbouw van Brandon EN 994541163245555 (rood label REVEALED + witte kopbalk op tafelfoto + avatar-cirkel, sinds 26-11). Anders dan UK (houten tafel, rood PLOT TWIST) en DE (dekbed, zwarte balk).'),
      theme='foto', mascot='ja', photo='nee', close='ja', star='ja', withheld='nee', body=PT,
      hist=('NL: geprint rapport (foto) nooit gedraaid. UK/DE alleen als concept (SIT_problem_printed_UK/DE, SIT_sweetest_printed_DE). Concurrent: Brandon EN 994541163245555 (rang 36 van ~520 EN-ads op 20-12), '
            'zapptales DE geprint chatboek 225 dagen live.')),
]
# r5 (statics-agent 22-12 ~19:35, commit ad4a3d7): carrousel 6 kaarten (kaart 6 en 7 samen), kaart 3-5 opnieuw; AI-label op de carrousel uit (geen AI-beeld)
UP = {'BF_opv_chatcarousel_NL': 'kaarten 1-6: 7c307d4a1a5e0b4b1e6ea551e449611a, 7d57c7b914cc95fae366ed52b549a9ac (kaart 1-2, gelijk aan 20-12), e0c6967eca488e98ee1fd53b77b4da30, 639f2c9c2cb73923c1006b3f859a9056, 85481721157ae3097c97c56bdd776056 (kaart 3-5 r5, 22-12), a1077e8334e303ba4ae7a03dfc9996e2 (kaart 6, 22-12)',
      'BF_opv_candid_NL': '130ab79e255502e6001e93409a026663 (20-12 23:11:40; r4: alleen tekst boven gewijzigd)',
      'BF_opv_thennow_NL': '07ac0043ac2c77312075258b11e028d5 (r4, 22-12)',
      'BF_opv_printed_NL': 'c703bcd82a5c4269479d83b2de058b4d (r4, 22-12)'}
names = {r['ad_name'] for r in load(REG)}
for a in ADS:
    k = a['key']; nm = k + '_2026-12-22'; t = T[k]
    img = f'{DIRN}/{k}.jpg' if a['media'] == 'beeld' else f'{DIRN}/{k}_1.jpg'
    at = alltext(t['cards']); hook = t['hook'] or CANDID.split('\n')[0]
    register_ad(ad_name=nm, image_path=img, generator_file=GENF, language='NL', country='NL', person='beste vriend', format=a['fmt'], hook=hook,
                all_text_on_image=at, findings=a['find'], parent=PARENT,
                what_changed=('opvolger: nieuwe look; woorden en bevindingen van de winnaar letterlijk; tekst boven, kop en beschrijving 1-op-1 van de winnaar; inhoud van de look uit één Brandon-ad (zie format_detail)'
                              + ('; verhaal in de tekst boven vóór de winnaarstekst (beeld zonder tekst)' if 'candid' in k else '')
                              + '; nieuwe hook'),
                test_variable='vorm (opvolgers van één winnaar: 4 looks, zelfde woorden)', update=nm in names,
                ad_id=a['ad_id'], creative_id='inline (concept)', adset_name=SET, adset_id=SETID, campaign=CAMP, status_today='concept',
                media_type=a['media'], format_detail=a['detail'], theme=a['theme'], words_on_image=words(at) if 'candid' not in k else 0,
                has_ollie_mascot=a['mascot'], has_person_photo=a['photo'], has_closing_line_free_preview=a['close'], has_star_rating=a['star'],
                answer_withheld=a['withheld'], primary_text=a['body'], headline=HL, description=DS,
                link='https://whatolliethinks.com/nl-nl/', button='LEARN_MORE', url_tags_version='nieuw (met ad_id en campaign_id)',
                meta_copy_source='tekst boven, kop en beschrijving 1-op-1 van de winnaar (creative 1439838394886560, ads_get_creatives 20-12)',
                image_commit_live=f'{COMMIT_R3 if k == "BF_opv_candid_NL" else COMMIT_R5 if "carousel" in k else COMMIT_R4} (geüpload naar Meta, hash {UP[k]})', image_match_basis='ad-naam + hash',
                text_source='generator (elke regel uit gen.py; op het beeld nagekeken)',
                spend=0, shopify_orders=0, shopify_revenue=0, verdict='te weinig data', verdict_basis='ad',
                notes=WIN + 'Geschiedenis in dit land: ' + a['hist'] + ' ' + NLLOW, registered_on='2026-12-20')
print('register klaar')

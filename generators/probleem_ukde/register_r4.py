# Register ronde 4 (20-12 laat, voor 21-12): 5 nieuwe ads (thennow UK/DE, printed UK/DE, annotated UK) + correcties
# (UK groupchat op pauze, candid/chatcarousel-geschiedenis, setnamen "(6)"). Eenmalig: python3 register_r4.py
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(REPO, 'register'))
from register_ad import register_ad, load, save
REG = os.path.join(REPO, 'register', 'ads_register.json')
TEXT = json.load(open(os.path.join(HERE, 'tekst_r4.json')))
DIRN = '2026-12-21-uk-de-probleem'; COMMIT = '26ff11a'
W = 'winnaar SIT_apology_problem_UK_2026-12-05: UK, EUR 210, 20 orders, ROAS 1,76; slijt (freq 2,07, 7d ROAS 1,77 niet dalend) — winnaar blijft lopen'
SET = {'UK': ('UK 21-12 SIT probleem opvolgers (6)', '120252962992980354', 'OLLIE UK TESTING', 'https://whatolliethinks.com/',
              'Still asking "what are we"? Ollie reads your whole chat and answers it in minutes. Free preview, only pay if you love it. ❤️',
              'Finally Get Clarity', "⭐ 4.7 stars. The honest answer you've been looking for", 'tekst boven/kop/beschrijving van de winnaar'),
       'DE': ('DE 21-12 SIT probleem UK-winner (6)', '120252962993230354', 'OLLIE DE TESTING', 'https://whatolliethinks.com/de-de/',
              'Fragst du dich immer noch, was ihr seid? Ollie liest euren ganzen Chat und beantwortet es in Minuten. Vorschau gratis, du zahlst nur, wenn sie dir gefällt. ❤️',
              'Endlich Klarheit', '⭐ 4,7 Sterne. Die ehrliche Antwort, nach der du gesucht hast',
              'tekst boven van de UK-winnaar 1-op-1 vertaald (zoals de andere DE-opvolgers in de set); kop/beschrijving = DE-situationship-patroon')}
IDS = {'SIT_problem_thennow_UK': ('120252963472060354', '518ee85de0662b96364d6fa2eeb97fe9', '20-12 22:35 NL, commit 4ee25f7'),
       'SIT_problem_printed_UK': ('120252963474890354', '7989820ebc178e2a8d47738351939a98', '20-12 22:27 NL, commit 26ff11a'),
       'SIT_problem_annotated_UK': ('120252963475040354', '81461cfad4125344bf5f4b74ea66396a', '20-12 22:35 NL, commit 4ee25f7'),
       'SIT_problem_thennow_DE': ('120252963475060354', '9ba7fce4a74fa05a8314b3ecf5ec7981', '20-12 22:35 NL, commit 4ee25f7'),
       'SIT_problem_printed_DE': ('120252963475080354', 'e7cd26128e897d09507c070554bce841', '20-12 22:28 NL, commit 26ff11a')}
FIND = {'UK': ['hoofdstuk "Are you the problem?" (antwoord niet getoond)'], 'DE': ['hoofdstuk „Bist du das Problem?“ (antwoord niet getoond)']}
HOOK = {'SIT_problem_thennow_UK': '21:04 Seven months of my situationship’s receipts. Ollie will back me up.',
        'SIT_problem_thennow_DE': '21:04 Sieben Monate Beweise gegen meine Situationship. Ollie wird mir recht geben.',
        'SIT_problem_printed_UK': 'PLOT TWIST: SHE WANTED PROOF IT WAS ALL HIS FAULT. OLLIE’S REPORT HAD OTHER PLANS.',
        'SIT_problem_printed_DE': 'PLOT-TWIST: SIE WOLLTE BEWEISEN, DASS ALLES AN IHM LIEGT. OLLIES BERICHT HATTE ANDERE PLÄNE.',
        'SIT_problem_annotated_UK': '“Dear Ollie, please confirm it was all him.”'}
META = {
 'thennow': dict(format='getekend toen/nu-tweepaneel', theme='kleur (getekend)', photo='ja', ai='ja', star='ja', ol='nee',
   fd='single 1080x1350: AI-illustratie (lo-fi anime, Higgsfield nano_banana_3 job e38192df-d9cb-4973-8a7d-17baca93ee36, 0,5 credit) in twee panelen van dezelfde vrouw op de bank met laptop: boven zelfverzekerd (21:04), onder geschrokken met hand voor de mond (21:31); witte typemachine-captions met gele kloktijd; onderaan de zinnen van de winnaar (chat geüpload om te bewijzen dat het zijn schuld was; eerlijke antwoord niet wat ik verwachtte) + gratis preview en 4,7. Geen weekdag of datum, alleen kloktijden.',
   prov=('Brandon-familie G (getekende toen/nu-tweepanelen) en M ("Früher/Heute"). Ad Library 20-12 laat (Claude in Chrome): EN 29573710748891052 ("In 2009 he texted me…", 2009/2026-tweepaneel, sinds 15-11 = 35 dagen, rang 69 van ~520 EN-ads op vertoningen), '
         '1499504312032278 ("HER, LONDON, 11:47PM / HIM, BENGALURU", sinds 15-11, rang 85), 1790990805289112 (2009-variant, sinds 15-11, rang 112), 4630312557256761 (anime-carrousel, sinds 15-11, rang 103); '
         'DE 2345160732975484 ("SIE, 23:47 / ER, 6:47", sinds 15-11, EU-bereik 1.975), 4734512973437060 ("tag 1", EU-bereik 2.979); familie G: 8 DE-ads, 3 NL-ads, in EN/DE/NL/PT. M: DE 1138256832122188 Früher/Heute (EU-bereik 9.422, 36 dagen). '
         'Bij Brandon is het tweepaneel kaart 1 van een carrousel van 9; wij maken een single (zoals onze eigen UK-split). Geen spend/ROAS in de Ad Library.')),
 'printed': dict(format='geprint rapport op tafel (foto) met kopbalk', theme='foto', photo='ja', ai='ja', star='ja', ol='ja',
   fd='single 1080x1350: AI-foto van bovenaf (Higgsfield nano_banana_3 job f7c28b4d-09b8-4ab3-9aec-eabbdfb60fd1, 0,75 credit) van een geprinte pagina op een houten keukentafel met thee, telefoon en rode stift; door ons op de pagina gezet: Ollie-logo + "OLLIE’S REPORT · YOU & YOUR SITUATIONSHIP", zeven maanden/Ollie read every one, het hoofdstuk rood omcirkeld, "Ollie’s honest answer" met vervaagde regels, rood handschrift; rood label PLOT TWIST + witte kopbalk (Anton) bovenaan; witte pil "The preview is free · ⭐ 4.7"; Ollie in blauwe cirkel rechtsonder (zoals Brandons avatar-cirkel).',
   prov=('Brandon "REVEALED"-thumbnail met papier/rapport op bureau: EN 994541163245555 ("REVEALED: the three words…", foto bureau met telefoon + vergrootglas, sinds 26-11 = 24 dagen, rang 36 van ~520 EN-ads op vertoningen), '
         '2240977866796970 ("REVEALED: the pattern Brandon finds…", geprinte grafiek op bureau met rode cirkel, herstart 28-11, rang 41 terwijl hij maar 23 uur actief stond); verwant "BREAKING"/"ALERT"-varianten (1670644281257741 video, 2116800722289010). '
         'DE: alleen Prüfbericht 1661594395375784 (foto van geprint formulier met post-it, sinds 16-11, EU-bereik 217 = zwak). Bewijs is dus EN-sterk, DE-zwak.')),
 'annotated': dict(format='crème kaart met handgeschreven aantekeningen', theme='licht (crème)', photo='nee', ai='nee', star='ja', ol='ja',
   fd='single 1080x1350, geen foto, geen chat-UI: crème achtergrond, haar zin als citaat in schreefletter (“Dear Ollie, please confirm it was all him.”) met rood omcirkeld "all him", rode handgeschreven pijlen en notities (Caveat), gele markering "Ollie read every one.", witte Ollie-kaart met "A CHAPTER CALLED / Are you the problem?" en vergrendeld vervaagd antwoord, onderaan de zin van de winnaar in rood handschrift en "The preview is free · ⭐ 4.7 stars".',
   prov=('Brandon 1801231847775662 (crème kaart, rood omcirkeld "fine", handgeschreven "That’s doing a lot of work", Brandon-kaart "What wasn’t said.", sinds 14-11 = 36 dagen, rang 77 van ~520 EN-ads op vertoningen); '
         'verwant M (crème kop + rapportsnippet, DE 1161558003433374, 36 dagen, EU-bereik 2.052). Eén ad als bewijs in EN, dus zwakker dan thennow/printed. Bij Brandon staan er chatbubbels in de kaart; die hebben wij bewust weggelaten (geen chat-UI in UK, opdracht keurder).')),
}
HIST = {
 ('thennow', 'UK'): 'Look-geschiedenis UK: dezelfde vorm (getekend tweepaneel) draaide als SIT2_split_missyou_UK_2026-12-09 (andere inhoud: "miss you 27 times"): €42, 1.247 vertoningen, 3 orders, ROAS 1,71 in een set van 10 op €50/dag = boven het gemiddelde van die set; te weinig data voor winnaar, wel kansrijk. Dus geen nieuwe look in UK maar een eigen vorm met positief signaal + concurrent-tractie.',
 ('thennow', 'DE'): 'Look-geschiedenis DE: getekend tweepaneel nooit gedraaid in DE (alleen mythe/feit-kaartjes, €50, 4 orders, andere vorm).',
 ('printed', 'UK'): 'Look-geschiedenis UK: foto van geprint rapport nooit gedraaid. Verwant qua inhoud: 2026-11-18_report-style_en_editorial (digitale rapportpagina, geen foto): €22, 424 vertoningen, 0 orders, 1 dag = zwak signaal voor "rapportpagina"; andere visuele vorm (grafische pagina zonder foto/kopbalk).',
 ('printed', 'DE'): 'Look-geschiedenis DE: foto van geprint rapport nooit gedraaid. Verwant: 2026-11-11_C6_news_de_reread (nieuwsscherm "EILMELDUNG"): €24, 751 vertoningen, 0 orders = de nieuwsachtige kopbalk kreeg in DE weinig; andere visuele vorm (geen foto, geen papier).',
 ('annotated', 'UK'): 'Look-geschiedenis UK: crème kaart met handgeschreven aantekeningen nooit gedraaid. Verwant qua losse elementen: compare-kaart (€2, op pauze) en tekstkaart op kleurverloop (€268) — andere opbouw (geen handschrift, geen citaat).',
}
for nm, cards in TEXT.items():
    kind, cc = nm.split('_')[2], nm.split('_')[3]; m = META[kind]
    setn, setid, camp, link, pt, hl, ds, src = SET[cc]
    adid, h, t = IDS[nm]
    alltext = '\n'.join('\n'.join(lines) for lab, lines in cards)
    register_ad(ad_name=f'{nm}_2026-12-21', image_path=f'{DIRN}/{nm}.jpg', generator_file='generators/probleem_ukde/gen_r4.py',
                language='EN' if cc == 'UK' else 'DE', country=cc, person='situationship', format=m['format'], hook=HOOK[nm],
                all_text_on_image=alltext, findings=FIND[cc], parent='SIT_apology_problem_UK_2026-12-05', test_variable='vorm' if cc == 'UK' else 'vorm (t.o.v. de DE-vertaling van de winnaar)',
                what_changed=('nieuwe look; kernzinnen van de winnaar (chat geüpload om te bewijzen dat het zijn schuld was, zeven maanden, Ollie las ze allemaal, hoofdstuk, eerlijke antwoord niet wat ze verwachtte, preview gratis) in beeld; antwoord achtergehouden; tekst boven/kop/beschrijving = ' + ('winnaar' if cc == 'UK' else 'de andere DE-opvolgers (1-op-1 vertaald)') + (' DE = 1-op-1 vertaling van de UK-versie (vorm en land tegelijk = opvolger, geen zuivere test).' if cc == 'DE' else '') + ' ' + HIST[(kind, cc)]),
                format_detail=m['fd'], theme=m['theme'], media_type='beeld', answer_withheld='ja', has_ollie_mascot=m['ol'], has_person_photo=m['photo'],
                has_closing_line_free_preview='ja', has_star_rating=m['star'], status_today='concept', ad_id=adid, creative_id='inline (concept)',
                adset_name=setn, adset_id=setid, campaign=camp, primary_text=pt, headline=hl, description=ds, link=link, button='LEARN_MORE',
                url_tags_version='nieuw (met ad_id)', meta_copy_source=src, text_source='generator (elke regel uit de generatorbron; ook op het beeld nagekeken)',
                image_commit_live=f'geüpload {t}, hash {h}', image_match_basis='ad-naam + hash',
                notes=f'{W}. Afkomst look: {m["prov"]} AI-label: {"aan" if m["ai"] == "ja" else "uit"}. Advantage+ volledig OPT_OUT (83 features + contextual_multi_ads + creative_sourcing_spec), gekopieerd van de groupchat-ad in dezelfde set.',
                update=True)
    print('geregistreerd', nm)

rows = load(REG); by = {r['ad_name']: r for r in rows}
g = by['SIT_problem_groupchat_UK_2026-12-21']
g['status_today'] = 'pauze (concept; 21-12 r4 op pauze: zelfde donkere WhatsApp-sjabloon als de chat-ads in "UK 05-12 SIT statics" die €6-20 in 13 dagen kregen = vraag 3)'
c = by['SIT_problem_candid_UK_2026-12-21']
c['format_detail'] = c['format_detail'].replace('Nooit door ons gedraaid (onze "selfie-foto met chat" had chat-overlay; verloren "emotiefoto\'s" hadden pijnpunt-titels op het beeld).',
    'Draaide eerder in UK als SIT2_photo_train_UK_2026-12-09 (€25, 772 vertoningen, 0 orders, andere inhoud; in een set van 10 ads op €50/dag kreeg hij gemiddelde uitgave, dus geen "bijna geen uitgave"-geval). Onze "selfie-foto met chat" had chat-overlay; verloren "emotiefoto\'s" hadden pijnpunt-titels op het beeld.')
c['format_detail'] = c['format_detail'].replace('; kop = hook, beschrijving kort', '; kop = winnaar "Finally Get Clarity", beschrijving = winnaar')
c['what_changed'] = c['what_changed'].replace('(Brandon-familie K, nooit door ons gedraaid)', '(Brandon-familie K; draaide eerder in UK als SIT2_photo_train_UK_2026-12-09, €25, 0 orders, andere inhoud)')
if 'r4 (20-12 laat)' not in c['notes']: c['notes'] = c['notes'] + ' r4 (20-12 laat): draaide eerder in UK als SIT2_photo_train_UK_2026-12-09 (€25, 772 vertoningen, 0 orders, andere inhoud; in een set van 10 ads op €50/dag kreeg hij gemiddelde uitgave, dus geen "bijna geen uitgave"-geval).'
k = by['SIT_problem_chatcarousel_UK_2026-12-21']
k['what_changed'] = k['what_changed'].replace('(Brandon B, nooit in UK; UK-chatads zijn donker, deze is licht)',
    '(Brandon B, als carrousel nooit in UK; let op: een lichte 1-op-1-WhatsApp-single liep wel in UK: 2026-11-18_mixed_en_situationship-typing, €21, 0 orders)')
for r in rows:
    if r.get('adset_id') == '120252962992980354': r['adset_name'] = 'UK 21-12 SIT probleem opvolgers (6)'
    if r.get('adset_id') == '120252962993230354': r['adset_name'] = 'DE 21-12 SIT probleem UK-winner (6)'
save(rows, REG)
print('correcties opgeslagen')

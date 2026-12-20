# Register r7 (bron-audit, 20-12 nacht): inhoud uit de Brandon-bronnen; text_source = Brandon library-ID per ad;
# beeldtekst, tekst boven (candid), hooks, hashes en Meta-uploadtijden (created_time) van de r7-upload (commit 6b01d0e).
import os, sys, json, datetime
from zoneinfo import ZoneInfo
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(REPO, 'register'))
from register_ad import load, save
REG = os.path.join(REPO, 'register', 'ads_register.json')
T = json.load(open(os.path.join(HERE, 'tekst.json'))); T4 = json.load(open(os.path.join(HERE, 'tekst_r4.json')))
H = json.load(open(os.path.join(HERE, 'hashes_r7.json')))
PT_UK = open(os.path.join(HERE, 'candid_uk_tekst.txt')).read(); PT_DE = open(os.path.join(HERE, 'candid_de_tekst.txt')).read()
def alltext(cards): return '\n'.join((f'[{lab}]\n' if len(cards) > 1 else '') + '\n'.join(lines) for lab, lines in cards)
def t(k): return datetime.datetime.fromtimestamp(H[k][1], ZoneInfo('Europe/Amsterdam')).strftime('%d-%m %H:%M:%S')
def up(keys): return ', '.join(f'{k.split("_")[-1] if k[-1].isdigit() else "beeld"}: {H[k][0]} ({t(k)})' for k in keys)
C = '6b01d0e'
rows = load(REG); by = {r['ad_name']: r for r in rows}
SRC = {
 'memecover_UK': ('Brandon 1529916242297846 (familie C, NL, sinds 15-11; DE-tegenhanger 1799863874569741): kaart 2-6 = zijn vijf chats + koppen 1-op-1 vertaald (Tikkie -> merkloos betaalverzoek), kaart 7 = zijn slotkaart met ons hoofdstuk; kaart 1 en tekst boven/kop/beschrijving = winnaar SIT_apology_problem_UK_2026-12-05',
                  ['SIT_problem_memecover_UK_%d' % i for i in range(2, 8)], 'kaart 1 ongewijzigd (c209a6dd74cb2a6be74f2b48f69bd368, bcc309a)'),
 'chatcarousel_UK': ('Brandon 2673086309831513 (familie B, NL, sinds 29-11, "gewoon vrienden"): chatregels 1-op-1 vertaald (Brandon -> Ollie, zes jaar -> seven months of situationship, TikTok -> Instagram); citaatbubbels met rapportinhoud vervangen door winnaarzin; tekst boven/kop/beschrijving = winnaar',
                     ['SIT_problem_chatcarousel_UK_%d' % i for i in range(1, 7)], ''),
 'candid_UK': ('Brandon 2698037407306077 (familie K, EN, sinds 29-11, "We\'ll see 🙂"): tekst boven = bron met onze bevinding (zie bron-audit UK §3); vraagfunctie-regel geschrapt; kop/beschrijving = winnaar; beeld zonder tekst', [], 'beeld ongewijzigd (f05e2ef03ab29cd070a40ff7c2a14312, d8902ab); alleen tekst boven vervangen 20-12 r7'),
 'thennow_UK': ('Brandon 995666406951043 (familie G, DE, sinds 15-11; NL-tegenhanger 1778073263456367): captions in zijn vorm "ER SAGT: „…“ / wat de chat laat zien", geen kloktijden; voetregel/pil/tekst boven/kop = winnaar',
                ['SIT_problem_thennow_UK'], ''),
 'printed_UK': ('Brandon 994541163245555 ("REVEALED", EN, sinds 26-11): rood label REVEALED + zijn kopzinsbouw "THE [ding] [wie] … " met de winnaarzin; pagina, pil en tekst boven/kop = winnaar', ['SIT_problem_printed_UK'], ''),
 'blackstory_DE': ('Brandon 1686355423156079 (familie E, DE, sinds 29-11): cover in zijn formule "… DANN LAS BRANDON 6 JAHRE CHAT", kaart 2 en 4 met zinnen letterlijk uit zijn tekst boven; koppen kaart 2-5 en tekst boven/kop = winnaar (vertaald)',
                   ['SIT_problem_blackstory_DE_1', 'SIT_problem_blackstory_DE_2', 'SIT_problem_blackstory_DE_4'], 'kaart 3 (137cb5bdbf69e6539878035bdaca3958) en 5 (f980fb2fa6c87a350728f8b753dc7110) ongewijzigd'),
 'chatcarousel_DE': ('Brandon 2673086309831513 (familie B, NL, sinds 29-11; geen DE-versie gevonden): 1-op-1 Duitse vertaling van de nieuwe UK-chat ("nur freunde"), productwoord Analyse; tekst boven/kop = winnaar (vertaald)',
                     ['SIT_problem_chatcarousel_DE_%d' % i for i in range(1, 7)], ''),
 'thennow_DE': ('Brandon 995666406951043 (familie G, DE, sinds 15-11): captions in zijn vorm "SIE SAGT: „…“ / …", geen kloktijden; voetregel/pil/tekst boven/kop = winnaar (vertaald)', ['SIT_problem_thennow_DE'], ''),
 'printed_DE': ('Brandon 994541163245555 ("REVEALED", EN, sinds 26-11; geen DE-versie gevonden): label ENTHÜLLT + zijn kopzinsbouw met de winnaarzin; pagina/pil/tekst boven/kop = winnaar (vertaald)', ['SIT_problem_printed_DE'], ''),
 'candid_DE': ('Brandon 1127425740162328 (familie K, DE, sinds 29-11, „Mal sehen 🙂“): tekst boven = bron met onze bevinding (bron-audit DE §6), „Bericht“ -> „Analyse“, vraagfunctie-regel geschrapt; kop/beschrijving = winnaar (vertaald); beeld zonder tekst', [], 'beeld ongewijzigd (ad9945efbd65c66f92b4d3aaaf12b093, d5b2454); alleen tekst boven vervangen 20-12 r7'),
}
HOOK = {
 'chatcarousel_UK': 'my mum just asked again when we’re finally getting married',
 'chatcarousel_DE': 'meine mama hat gerade schon wieder gefragt, wann wir endlich heiraten',
 'candid_UK': PT_UK.split('\n')[0], 'candid_DE': PT_DE.split('\n')[0],
 'thennow_UK': 'SHE SAYS: “MY SITUATIONSHIP IS THE PROBLEM.”', 'thennow_DE': 'SIE SAGT: „MEINE SITUATIONSHIP IST DAS PROBLEM.“',
 'printed_UK': 'REVEALED: THE CHAPTER SHE GOT AFTER UPLOADING THE MESSAGES AS PROOF IT WAS ALL HIS FAULT',
 'printed_DE': 'ENTHÜLLT: DAS KAPITEL, DAS SIE BEKAM, NACHDEM SIE DEN CHAT HOCHGELADEN HATTE, UM ZU BEWEISEN, DASS ALLES AN IHM LIEGT',
 'blackstory_DE': 'SIE WOLLTE BEWEISEN, DASS IHRE SITUATIONSHIP SCHULD IST. DANN LAS OLLIE 7 MONATE CHAT',
}
WC = {
 'memecover_UK': 'r7 (bron-audit): 7 kaarten; Exhibit-captions en zelfbedachte chats vervangen door Brandons vijf chats (daglabels Tuesday/Saturday/Wednesday/Friday/4 weeks later zoals de bron); slotkaart "so I ran the whole chat through Ollie and THIS is the chapter I got 💀" + rapportkaart met hoofdstuk, vervaagde regels en winnaarzin in gele markering.',
 'chatcarousel_UK': 'r7 (bron-audit): gesprek met Jess vervangen door Brandons gesprek met de situationship zelf (Ryan, "just friends"); doorlopende chat (eerdere berichten bovenaan elke kaart); "seven months of situationship" toegevoegd zodat de persoon genoemd blijft (audit had alleen "seven months"); slot "is that a date / no / ok" niet afgebroken.',
 'candid_UK': 'r7 (bron-audit): tekst boven exact de vervangende tekst uit bron-audit UK §3 (Maya/auto/20 minuten/"It wasn\'t cruel"/slotvraag weg).',
 'thennow_UK': 'r7 (bron-audit): kloktijden weg; boven "SHE SAYS: “MY SITUATIONSHIP IS THE PROBLEM.”" (audit: "IT\'S ALL HIS FAULT." — aangepast: persoon moet genoemd zijn en de hook leek volgens keuring.py op de memecover-hook), onder "OLLIE READ SEVEN MONTHS OF CHAT. THEN CAME THE CHAPTER “ARE YOU THE PROBLEM?”".',
 'printed_UK': 'r7 (bron-audit): label REVEALED; kopbalk "THE CHAPTER SHE GOT AFTER UPLOADING THE MESSAGES AS PROOF IT WAS ALL HIS FAULT" (audit: "…UPLOADING THE CHAT TO PROVE…" — aangepast omdat keuring.py die hook te gelijk vond aan de memecover-hook).',
 'blackstory_DE': 'r7 (bron-audit): cover "SIE WOLLTE BEWEISEN, DASS IHRE SITUATIONSHIP SCHULD IST. DANN LAS OLLIE 7 MONATE CHAT"; kaart 2 "Das liest niemand noch mal. Du nicht, er nicht, deine Freundinnen nicht. Ollie schon." (chatbubbels weg); kaart 4 "So ist das mit dem eigenen Chat. Du hast ihn erlebt, also glaubst du, du kennst ihn."',
 'chatcarousel_DE': 'r7 (bron-audit): Lena-chat vervangen door 1-op-1 vertaling van de nieuwe UK-chat (Jonas, "nur freunde"); "sieben monate situationship" (persoon genoemd); doorlopende chat; lettergrootte 39px.',
 'thennow_DE': 'r7 (bron-audit): kloktijden weg; boven "SIE SAGT: „MEINE SITUATIONSHIP IST DAS PROBLEM.“" (audit: „ES IST ALLES SEINE SCHULD." — aangepast: persoon ontbrak in beeld/tekst boven), onder "OLLIE HAT SIEBEN MONATE CHAT GELESEN. DANN KAM DAS KAPITEL „BIST DU DAS PROBLEM?“".',
 'printed_DE': 'r7 (bron-audit): label ENTHÜLLT; kopbalk = lange audit-variant.',
 'candid_DE': 'r7 (bron-audit): tekst boven = vervangende tekst bron-audit DE §6 (met Duitse aanhalingstekens „…“ i.p.v. de rechte " in het auditbestand).',
}
for k, (src, keys, extra) in SRC.items():
    kind, cc = k.split('_'); nm = f'SIT_problem_{k}'; r = by[nm + '_2026-12-21']
    r['text_source'] = src
    if nm in T: r['all_text_on_image'] = alltext(T[nm]); r['words_on_image'] = len(r['all_text_on_image'].split())
    if nm in T4 and kind in ('thennow', 'printed'): r['all_text_on_image'] = alltext(T4[nm]); r['words_on_image'] = len(r['all_text_on_image'].split())
    if kind == 'candid': r['primary_text'] = PT_UK if cc == 'UK' else PT_DE; r['words_on_image'] = 0
    if k in HOOK: r['hook'] = HOOK[k]
    r['what_changed'] = (r.get('what_changed') or '') + ' ' + WC[k]
    ic = (f'{C} (r7, geüpload volgens Meta created_time NL: ' + up(keys) + ')') if keys else ''
    r['image_commit_live'] = '; '.join(x for x in (ic, extra) if x)
    if kind == 'memecover':
        r['format_detail'] = ('7 kaarten 1080x1080: AI-coverfoto (cover_de.jpg) met Anton-caps-kop "I UPLOADED MY SITUATIONSHIP CHAT TO PROVE IT WAS ALL HIS FAULT" + ⬅️; '
                              'kaart 2-6 witte kaart met kop + donkere WhatsApp-uitsnede met daglabel (Brandons vijf chats); kaart 7 crème rapportkaart (Ollie-logo, "A chapter called", "Are you the problem?", vervaagde regels, winnaarzin geel gemarkeerd, Preview free, 4,7, domein). AI-label aan (cover).')
    if kind == 'chatcarousel':
        r['format_detail'] = (f'6 kaarten 1080x1080, één doorlopende lichte WhatsApp-chat met de situationship ({"Ryan" if cc == "UK" else "Jonas"}, wit; zij groen, beige behang), kaart 1 kop "{"Ryan" if cc == "UK" else "Jonas"} / online"; '
                              f'elke volgende kaart toont bovenaan de vorige berichten (scroll); kaart 3 screenshot van {"Ollie’s report" if cc == "UK" else "Ollies Analyse"} met het hoofdstuk en vervaagde regels; zwarte bubbel met gele markering = winnaarzin; '
                              'laatste kaart eindigt op "ok"/"okay" boven zwarte onderstrook met gratis preview, 4,7, domein. Geen AI-beeld (getekend profielplaatje); AI-label uit.')
    if kind == 'blackstory':
        r['format_detail'] = r['format_detail'].replace(' (kaart 2 met twee witte chatbubbels van hem)', '') + ' r7: geen chatbubbels meer; cover in Brandons formule met "7 MONATE CHAT" in blauw.'
    if kind == 'printed':
        r['format_detail'] = r['format_detail'].replace('PLOT-TWIST', 'ENTHÜLLT').replace('PLOT TWIST', 'REVEALED').replace('"SIE WOLLTE BEWEISEN, DASS ALLES AN IHM LIEGT. OLLIES ANALYSE HATTE ANDERE PLÄNE."', '"' + HOOK[k].split(': ', 1)[1] + '"')
    if kind == 'thennow':
        r['format_detail'] = (r.get('format_detail') or '') + ' r7: captions in witte typemachine-caps zonder kloktijden (Brandon G-vorm).'
save(rows, REG); print('r7 register klaar')

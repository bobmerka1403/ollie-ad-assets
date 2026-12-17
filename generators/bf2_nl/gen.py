# NL 18-12 BF2 statics (beste vriend / "gewoon vrienden", Nederland, alleen voor vrouwen), gebouwd 17-12 avond.
# De Nederlandse vertaling van UK 16-12 BF2 (9 ads: generators/bf2_uk en generators/rel_ex_uk/gen_bf_sit.py), zo letterlijk mogelijk,
# plus ad 10: de brief van de UK-winnaar SIT_apology_problem_UK (hoofdstukvraag "Are you the problem?", antwoord achtergehouden) omgezet naar beste vriend.
# Namen en plaatsen zijn Nederlands gemaakt (Ella & Josh -> Lotte & Daan, Cornwall -> de Ardennen, five-a-side -> zaalvoetbal, navy jumper -> donkerblauwe trui).
# Engelse tekst van ad 10 (eerst Engels, dan vertaald):
#   We owe your best friend a formal apology / You uploaded the chat to prove he's the one giving mixed signals. Six years of messages. /
#   Ollie read every one. Then came the chapter called "Are you the problem?" / Ollie's honest answer wasn't the one you expected. The preview is free. / Sorry (not sorry),
# Draaien: python3 gen.py [map voor html]  (schrijft png's naar ../../2026-12-18-bf-nl)
import os, sys, asyncio, datetime, shutil, glob
HERE = os.path.dirname(os.path.abspath(__file__)); GEN = os.path.dirname(HERE); REPO = os.path.dirname(GEN)
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out')
DEST = os.path.join(REPO, '2026-12-18-bf-nl'); os.makedirs(OUT, exist_ok=True); os.makedirs(DEST, exist_ok=True)
D = '2026-12-18'; assert datetime.date(2026, 12, 18).weekday() == 4  # vrijdag
J = {}
s = open(f'{GEN}/uitleg/genI_reddit.py').read()
rd = {}; exec(s.split('\nV = [')[0].replace("OUT = '/home/claude/pools1124/I'", f"OUT = '{OUT}'") + '\ndef page' + s.split('\ndef page')[1].split('\njobs = []')[0], rd)
rd['END'] = "Ik wist niet dat dit allemaal in onze chat stond. De preview is gratis, kijk er alsjeblieft naar als je echt de waarheid wilt weten."
rd['NOTE'] = "Gedramatiseerd voorbeeld. Jouw rapport is gebaseerd op je eigen chat."
src = open(f'{GEN}/uitleg/gen_apology_warning_lock.py').read().split('V = {}')[0]
aw = {}; exec(src.replace("OUT = '/home/claude/batch1109/v2'", f"OUT = '{OUT}/_unused'"), aw)

# 1 apology-brief (vertaling van BF2_apology_justfriends_UK)
J[f'BF2_apology_gewoonvrienden_NL_{D}'] = aw['apology']("We zijn je beste vriend een officieel excuus verschuldigd",
    ["Je uploadde de chat om te bewijzen dat jullie gewoon vrienden zijn. Zes jaar aan berichten.",
     "Ollie las ze allemaal. Toen kwam het hoofdstuk “Wat zijn appjes echt betekenen”."],
    "Hij deed nooit zomaar aardig. De preview is gratis.", "Sorry (not sorry),", 1350)
# 2 reddit-post (vertaling van BF2_reddit_justfriends_UK)
J[f'BF2_reddit_gewoonvrienden_NL_{D}'] = rd['page'](
    "Ik heb 6 jaar chat met mijn beste vriend geüpload op een website die whatolliethinks.com heet, omdat iedereen zegt dat hij me leuk vindt. Ik wist zeker dat ze ongelijk hadden.",
    ["Wat we zijn, volgens de chat: niet gewoon vrienden. Ik moest lachen. Toen las ik verder.",
     "Zijn liefste berichten komen steeds op hetzelfde moment: vlak nadat ik een paar dagen stil ben geweest. 14 keer in 6 jaar.",
     "Het bericht dat hem raakte: eentje dat ik in 2023 stuurde en zelf was vergeten. Hij is er sindsdien 9 keer op teruggekomen.",
     "Over zes maanden, volgens Ollie: samen, als een van ons het als eerste zegt."])
# 3 warning (vertaling van BF2_warning_UK)
J[f'BF2_warning_NL_{D}'] = aw['warning']("WAARSCHUWING", "Bijwerkingen als je Ollie de chat met je beste vriend laat lezen:",
    ["Erachter komen of hij echt alleen een vriend is", "Zien wat jullie zijn, volgens de chat", "Lezen wat zijn appjes echt betekenen",
     "Niet meer alles navragen in de groepsapp", "Weten waar jullie over zes maanden staan"],
    "Ollie leest elk bericht. Aan gemengde signalen doet hij niet.", 1350).replace('.t{font-size:110px', '.t{font-size:74px')
# 4 lockscreen (vertaling van BF2_lock_UK). 18 december 2026 is een vrijdag. Gaat de set later live: nieuwe datum.
J[f'BF2_lock_NL_{D}'] = aw['lock']("01:07", "vrijdag 18 december", "Hij", "2 min geleden", "ben je nog wakker?",
    "Ik heb alle 6 jaar aan berichten gelezen. Hij checkt niet zomaar even hoe het gaat. Wil je zien wat hij echt zegt?", 1350).replace('>now<', '>nu<')
# 10 apology-brief met achtergehouden hoofdstukvraag (skelet van de UK-winnaar SIT_apology_problem_UK)
J[f'BF2_apology_probleem_NL_{D}'] = aw['apology']("We zijn je beste vriend een officieel excuus verschuldigd",
    ["Je uploadde de chat om te bewijzen dat híj degene is die gemengde signalen geeft. Zes jaar aan berichten.",
     "Ollie las ze allemaal. Toen kwam het hoofdstuk “Ben jij het probleem?”"],
    "Ollies eerlijke antwoord was niet wat je verwachtte. De preview is gratis.", "Sorry (not sorry),", 1350)

# ---------- ad 5 tot en met 9: de vormen uit rel_ex_uk ----------
sys.path.insert(0, f'{GEN}/rel_ex_uk')
import gen
from gen import add, report, notes, twopanel, wa_head, chat_rows, WA, OLCSS
sys.argv = sys.argv[:1]
import gen_bf_sit as g2          # voor photocard en MIST; de Engelse BF- en SIT-jobs gooien we weg
gen.JOBS.clear()
TMP = os.path.join(OUT, 'rel'); gen.DEST = TMP; gen.OUT = OUT; gen.SETS['BF'] = 'NL'; os.makedirs(os.path.join(TMP, 'NL'), exist_ok=True)

# 6 rapportpagina-carrousel (7 kaarten)
report('BF', '01', g2.MIST, ('cover_bf.jpg', ['ik liet een AI 5 jaar aan appjes', 'met mijn beste vriend lezen']),
    'Lotte & Daan · vijf jaar aan berichten', 'Vijf jaar en 184 keer “geen date”',
    ['Hoi Lotte, hier is Ollie. Ik heb alle 43.870 berichten tussen jou en Daan gelezen. Vijf jaar, van een groepsapp voor een werkgroep tot je moeder die, alweer, vraagt wanneer jullie nou gaan trouwen.',
     'Je vroeg me één ding: ben ik de enige die dit voelt? Ik zal eerlijk tegen je zijn. Maar kijk eerst wat ik vond.'],
    [('I.', 'Wat ik las', ['Jullie hebben een huisregel: het is “geen date”. De sushi op 3 mei was er geen. Het pretpark was er geen. [Het weekend in de Ardennen was “gewoon makkelijker met één auto”.]',
        'Samen hebben jullie het 184 keer gezegd. In vijf jaar vond ik precies één avond die een van jullie een date noemde. Die was niet met elkaar.']),
     ('II.', 'Het appje waar ik bij bleef hangen', ['6 september, 19:02:',
        ('me', 'Lotte', 'huisgenoten zijn het hele weekend weg. heb het huis voor mezelf'),
        ('he', 'Daan', 'ik zeg zaalvoetbal af. wat gaan we kijken'),
        'Dat stuurde hij om 19:04. Een man die “gewoon een vriend” is, zegt zaalvoetbal niet binnen twee minuten af.']),
     ('III.', 'Wat jullie echt zijn', ['Je vertelt hem over elke date. Die van de app, die van sales, de fysio. [Dat is niet open zijn tegen hem. Je kijkt hoe snel hij reageert.]',
        'Op 11 november vroeg je of hij het erg vond dat je met iemand afsprak. Hij schreef: “tuurlijk niet, veel plezier”. Mijn gok: hij is liever de vriend op jouw bank dan dat hij riskeert helemaal niet meer gevraagd te worden.']),
     ('IV.', 'Wat ik zou doen als ik jou was', ['Vraag de volgende keer dat hij je uitnodigt voor een film niet of het een date is. Jullie weten allebei wat je gaat zeggen.',
        '[Jullie hebben 184 keer “geen date” gezegd. Noem het er één. Eén keer maar.] En trek de donkerblauwe trui aan. Daar vroeg hij om.'])],
    ('Daan', 'av_bf.jpg', '23:18', '23:09', [('Lotte.', '23:13'), ('ik heb het twee keer gelezen. dat van het zaalvoetbal', '23:15'), ('vrijdag film bij mij? trek de donkerblauwe trui aan', '23:17')]))

# 5 lange chat-carrousel
LONG = [('d', 'Gisteren'), ('in', 'ik heb een uur voor de bioscoop gestaan', '22:40'), ('in', 'het is prima', '22:41'), ('d', 'Vandaag'), ('out', 'ik ben na mijn werk in slaap gevallen. het spijt me zo', '08:55'),
 ('in', 'nee echt, het is prima. ik laat je met rust', '09:44'), ('out', 'doe nou niet dat ding dat je altijd doet', '09:45'), ('in', 'welk ding', '09:45'),
 ('out', 'oké. ik heb vorige week onze hele chat in Ollie gezet en die heeft er een naam voor', '09:46'), ('in', 'wat is Ollie', '09:47'),
 ('out', 'een AI. mijn nicht gebruikte het voor haar en haar vriend. je geeft hem de hele WhatsApp-chat, alle zeven jaar, en hij schrijft een rapport over jullie als stel', '09:48'),
 ('in', 'we zijn geen stel', '09:48'), ('out', 'weet ik', '09:48'),
 ('lk', 'Zeven jaar, één plan B en het stel dat iedereen ziet behalve zijzelf', '09:49'),
 ('q', ['Hij zegt zijn eigen plannen af nog voor ze het vraagt, wacht een uur buiten en zegt “het is prima”. Daarna houdt hij stilletjes bij wat het hem heeft gekost.', 'Op 19 november zei hij het zelf: [“als iedereen druk is, ben ik je trouwe plan B.”]'], '09:50'),
 ('in', 'dat heb ik één keer gezegd. ik was geïrriteerd', '09:53'), ('out', 'vier keer. het staat er allemaal in', '09:53'), ('in', 'oké ik lees het wel', '10:02'),
 ('q', ['Voor haar is een tijdstip een ruwe schatting. Ze stuurt [“ik bel je over 10 min”] en verdwijnt in een familiecrisis of valt in slaap op de bank.', 'Ze gaat ervan uit dat hij wacht, omdat hij dat altijd heeft gedaan.'], '10:06'),
 ('out', 'oké, terecht', '10:07'), ('out', 'heel terecht eigenlijk', '10:07'),
 ('q', ['Als hij haar nodig heeft, zegt hij dat nooit. Hij belt één keer, spreekt niks in en wacht af of ze het doorheeft.', 'In juni gaf zij hem het antwoord in hoofdletters: [“APP ME GEWOON”.]'], '10:11'),
 ('out', 'APP ME GEWOON', '10:12'), ('in', 'weet ik', '10:12'), ('in', 'ben je al op pagina 4', '10:19'), ('out', 'ja', '10:19'),
 ('q', ['Iedereen die jullie ontmoet denkt dat jullie een stel zijn. Jullie houden allebei vol dat jullie als broer en zus zijn.', 'Mijn gok: die zin houdt jullie allebei veilig. [Het kan niet uitgaan als het nooit aan is.]'], '10:20'),
 ('out', 'denk jij dat het klopt', '10:31'), ('in', 'jij?', '10:31'), ('out', 'ik vroeg het eerst', '10:32'), ('in', 'ik heb om 11 uur een call', '10:36'), ('out', 'dat is geen antwoord', '10:36'),
 ('in', 'het café om 6 uur', '10:38'), ('out', 'oké', '10:38'), ('in', 'en dan kom je ook echt', '10:39'), ('out', 'ik zet twee wekkers', '10:39')]
add('BF', 'BF_NL_02_lange-chat', WA + OLCSS + 'body{overflow:visible}', wa_head('Sam', 'av_sam.jpg') + f'<div class="c">{chat_rows(LONG)}</div>', h=None, slices=7)

# 7 notitielijst
notes('BF', '03', '11 december 2026 om 00:52', 'dingen die ik ontdekte toen ik een ai 5 jaar aan appjes met mijn beste vriend liet lezen',
    ['hij appt “veilig thuis?” echt elke keer dat ik uitga', 'bij elke vriend die ik had, had hij “er geen goed gevoel bij”', 'hij heeft me 203 keer “lastpak” genoemd',
     'toen ik een vriend kreeg, was hij 11 dagen stil', 'de ai vroeg me: “en wie van jullie gaat het als eerste zeggen?”'], 'blijkbaar ik. ik zie hem vrijdag')
# 8 foto met stroken en vervagende rapportkaart
g2.photocard('BF', '07', 'mood_bf.jpg', ['hij zegt dat we “gewoon vrienden” zijn.', 'dus liet ik een AI alle 5 jaar lezen.'], 640, 'las 5 jaar van hun WhatsApp',
    'Hij gaf in vijf jaar 11 hints. Jij zag er 2. [De eerste was al in week twee.]', 'De andere negen staan in je chat, met de datum, en wat hij schreef vlak nadat je ze miste. Die van')
# 9 getekend tweeluik
twopanel('BF', '08', ('paneel_bf_b.jpg', 'HIJ APPT ME OM 1 UUR<br>’S NACHTS, GEWOON<br>OM TE PRATEN.'), ('paneel_bf_a.jpg', 'DAARNA VRAAGT HIJ<br>WAT IK VAN ZIJN<br>DATE VIND.'))

# vaste Engelse teksten in de vormen
FIX = [('I’m sending you Ollie’s report.', 'Ik stuur je Ollies rapport.'), ('Ollie’s report', 'Ollies rapport'),
       ('.st span{background:#000;color:#fff;font-weight:800;font-size:50px', '.st span{background:#000;color:#fff;font-weight:800;font-size:44px')]
def fix(h):
    for a, b in FIX: h = h.replace(a, b)
    return h
gen.JOBS[:] = [(s_, n, fix(h), hh, sl) for s_, n, h, hh, sl in gen.JOBS]
NAMES = {'01_rapportpagina': 'BF2_rapportpagina', '02_lange-chat': 'BF2_langechat', '03_notitielijst': 'BF2_notes_veiligthuis',
         '07_foto-met-rapportkaart': 'BF2_fotokaart_hints', '08_getekend-tweeluik': 'BF2_tweeluik_1uur'}

from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        p = await b.new_page(viewport=dict(width=1080, height=1350), device_scale_factor=1)
        for k, h in J.items():
            f = f'{OUT}/{k}.html'; open(f, 'w').write(h)
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
            ov = await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth]")
            if ov != [1350, 1080]: print('LET OP', k, 'scroll', ov)
            await p.screenshot(path=f'{DEST}/{k}.png')
        await b.close()
    for f in glob.glob(f'{TMP}/NL/*.png'): os.remove(f)
    await gen.main()
    for f in sorted(glob.glob(f'{TMP}/NL/*.png')):
        n = os.path.basename(f)[:-4]
        for a, c in NAMES.items():
            if a in n:
                tail = n.split(a)[1]   # '' of '_k3'
                shutil.copy(f, f'{DEST}/{c}{tail}_NL_{D}.png')
asyncio.run(main())

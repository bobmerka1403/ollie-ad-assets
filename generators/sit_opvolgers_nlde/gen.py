# DE 21-12 en NL 21-12 "SIT opvolgers (5)": vijf statics per land voor één persoon (situationship, "wat zijn wij?").
# Opvolgers van de versleten winnaars, elk op een bewezen vorm:
#  A brief "Ben jij het probleem?"        <- sit3_winners_nlde (uitleg/gen_apology_warning_lock.py: apology)
#  B reddit-post "we zien wel"            <- sit3_winners_nlde (uitleg/genI_reddit.py: page)
#  C WhatsApp-chat + rapportkaart liefste <- sit_nlde (de_mix/gen.py: wa), nieuwe naam, profielplaatje, regels en haak
#  D compare-kaart rond de liefste-vondst <- sit_nlde compare (top10/out/c8.html)
#  E warning-lijst met de liefste-vondst  <- sit_nlde warning (uitleg/gen_apology_warning_lock.py: warning)
# 20-12: NL-excuusbrief "Zeven maanden aan appjes" zoals de UK-winnaar "Seven months of messages".
# Hersteld t.o.v. 17-12: overal acht maanden, verdeling 71/29 (NL-reddit 20-12: terug naar 61/39 zoals de UK-winnaar, tekst regel voor regel gelijk getrokken met de UK-winnaar), "Vote" in de Duitse post vertaald, natuurlijker Duits/Nederlands,
# "Vorschau gratis" / "Gratis preview" vet in elke slotregel. Geen regel "gedramatiseerd voorbeeld" (op verzoek van de eigenaar verwijderd). Geen datums of weekdagen met datum in beeld.
# Profielplaatjes zijn zelf getekende SVG-illustraties (geen foto, geen AI-beeld).
# Draaien: python3 gen.py [map voor html]  (schrijft jpg's naar ../../2026-12-21-de-nl-sit-opvolgers)
import html, os, sys, asyncio, io
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__)); GEN = os.path.dirname(HERE); REPO = os.path.dirname(GEN)
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out')
DEST = os.path.join(REPO, '2026-12-21-de-nl-sit-opvolgers')
os.makedirs(OUT, exist_ok=True); os.makedirs(DEST, exist_ok=True)

s = open(f'{GEN}/uitleg/genI_reddit.py').read()
rd = {}; exec(s.split('\nV = [')[0].replace("OUT = '/home/claude/pools1124/I'", f"OUT = '{OUT}'") + '\ndef page' + s.split('\ndef page')[1].split('\njobs = []')[0], rd)
src = open(f'{GEN}/uitleg/gen_apology_warning_lock.py').read().split('V = {}')[0]
aw = {}; exec(src.replace("OUT = '/home/claude/batch1109/v2'", f"OUT = '{OUT}/_unused'"), aw)
wsrc = open(f'{GEN}/de_mix/gen.py').read().split("\nADS = {")[0]
w = {}; exec(wsrc.replace("OUT = '/home/claude/de_mix'", f"OUT = '{OUT}/_unused2'"), w)
C8 = open(f'{GEN}/top10/out/c8.html').read()

# Ollie zoals op de site (zelfde tekening als sit_brandonfam_nlde/gen.py): witte bal, twee donkere ovale ogen, roze wangen, geen mond
OLCSS = (".ol{display:inline-flex;flex:none;border-radius:50%;background:#fff;border:2px solid #d9d2c6;align-items:center;justify-content:center;gap:16%;position:relative;vertical-align:middle}"
         ".ol i{width:13%;height:30%;border-radius:50%;background:#1d1a17;display:block;margin-top:-6%}"
         ".ol:before,.ol:after{content:'';position:absolute;bottom:26%;width:16%;height:10%;border-radius:50%;background:#f6a9b4}.ol:before{left:14%}.ol:after{right:14%}")
# DE compare ronde 3: rechterkolom herverdeeld (grote "10 von 10", grote conclusie), geen nieuwe inhoud
DECSS = (".r{padding:34px 30px 34px}.r .s{flex:none;justify-content:flex-start;border:none}"
         ".r .ct+.s{margin-top:40px;padding-bottom:40px;border-bottom:2px solid #2c2c2c}"
         ".r .ct+.s b{font-size:92px;letter-spacing:-.02em;white-space:nowrap}"
         ".r .ct+.s span{font-size:36px;line-height:1.28;margin-top:20px}"
         ".r .s:last-child{margin-top:auto;margin-bottom:auto}"
         ".r .s:last-child b{font-size:44px;letter-spacing:.01em}.r .s:last-child span{margin-top:16px;font-size:45px;line-height:1.24}")

def compare(hd, lt, rt, qs, stats, foot):   # zelfde bouw als sit_nlde/gen.py
    head = C8.split('<div class="hd">')[0]
    q = ''.join(f'<div class="q">{E(x)}</div>' for x in qs)
    st = ''.join(f'<div class="s"><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in stats)
    h = head + f'''<div class="hd">{E(hd)}</div>
<div class="cols"><div class="col l"><div class="ct">{E(lt)}</div>{q}</div>
<div class="col r"><div class="ct">{E(rt)}</div>{st}</div></div>
<div class="ft"><div class="wm"><i></i><span>What <b>Ollie</b> Thinks</span></div><span>{E(foot)}</span></div>'''
    return h.replace('.s b{font-size:64px', '.s b{font-size:58px').replace('.s span{font-size:32px;line-height:1.24', '.s span{font-size:29px;line-height:1.22')

def avatar(bg, hair, shirt, skin='#F1C9A5'):
    """Getekend profielplaatje (vlakke illustratie): man van voren, geen gezichtstrekken van een bestaand persoon."""
    top = f'<path d="M25 48 Q21 18 52 17 Q83 18 79 48 Q76 34 64 31 Q50 36 34 31 Q28 36 25 48 Z" fill="{hair}"/>'
    return f'''<svg viewBox="0 0 104 104" width="104" height="104"><rect width="104" height="104" fill="{bg}"/>
<path d="M8 104 Q10 78 36 74 L68 74 Q94 78 96 104 Z" fill="{shirt}"/>
<rect x="43" y="60" width="18" height="20" rx="8" fill="{skin}"/><path d="M43 72 Q52 80 61 72 L61 76 Q52 86 43 76 Z" fill="#000" opacity=".08"/>
<ellipse cx="52" cy="45" rx="23" ry="26" fill="{skin}"/>{top}
<circle cx="43" cy="48" r="2.6" fill="#2B2B2B"/><circle cx="61" cy="48" r="2.6" fill="#2B2B2B"/>
<path d="M44 58 Q52 65 60 58" fill="none" stroke="#2B2B2B" stroke-width="2.4" stroke-linecap="round"/></svg>'''

T = '21:14', '21:20', '21:21', '21:23'
L = {
 'DE': dict(
  ap=("Wir schulden deiner Situationship eine offizielle Entschuldigung",
      ["Du hast den Chat hochgeladen, um zu beweisen, dass alles an ihm liegt. Acht Monate Nachrichten.",
       "Ollie hat jede einzelne gelesen. Dann kam das Kapitel „Bist du das Problem?“"],
      "Ollies ehrliche Antwort war nicht die, mit der du gerechnet hast. Vorschau gratis.", "Sorry (not sorry),"),
  rd=("Ich hab 8 Monate „mal schauen, wo das hinführt“ auf einer Website namens whatolliethinks.com hochgeladen. Der Chat wusste längst, was wir sind.",
      ["Was wir laut Chat sind: eine Situationship. Keiner von uns hat es je so genannt. Er hat 4-mal „wir“ geschrieben. Jedes Mal ging es um einen Urlaub, den er nie gebucht hat.",
       "Wer mehr verliebt ist: 71 % ich, 29 % er.",
       "Ollies wichtigste Erkenntnis: Im Juni hab ich aufgehört zu fragen, was wir sind. Er hat das als „für sie passt das so“ verstanden.",
       "Dann stand da Wort für Wort die Nachricht, die ich ihm schicken soll. Ich hab sie abgeschickt. Am Freitag gehen wir essen."],
      "Ich hatte keine Ahnung, dass das alles in unserem Chat steht. Vorschau gratis. Schau sie dir an, wenn du die Wahrheit wirklich wissen willst.",
      "Dramatisiertes Beispiel. Dein Bericht basiert auf deinem eigenen Chat.", ('Abstimmen', 'Kommentieren', 'Teilen'), 'Vorschau gratis.'),
  chat=('Jannik', avatar('#8FC1B5', '#5A3B26', '#2F3E55'), 'Nachricht',
        '8 monate. was sind wir eigentlich? 🙃',
        [('them', 'na, lebst du noch? 😄', T[0]), ('me', 'ollie hat unseren chat gelesen', T[1]),
         ('card', 'Wann er am süßesten ist', 'Seine 10 süßesten Nachrichten kamen alle innerhalb von 24 Stunden, nachdem du auf Abstand gegangen bist.', 'Nähe gibt’s bei ihm erst, wenn du gehst.'),
         ('me', '10 von 10. zufall oder?', T[2]), ('them', 'hm. ist mir nie aufgefallen', T[3])]),
  # 20-12 ronde 2 (opvolger van 2026-11-27_SIT_DE_1_sweetest): rechterkolom alleen de bewezen bevinding in de exacte woorden
  # van de winnaar plus zijn conclusie; onbewezen bijbevindingen (23x mal schauen, 4x wir, 0x gefragt) eruit; linkerkolom
  # alleen zijn lieve berichten; Duitse zelfstandige naamwoorden met hoofdletter.
  cmp=('Er sagt „du fehlst mir“. Euer Chat zeigt, wann er das schreibt.', 'WAS ER SAGT', 'WAS DER CHAT ZEIGT',
       ['„du fehlst mir“', '„muss die ganze Zeit an dich denken“', '„hast du mich vergessen?“', '„du weißt doch, dass ich dich mag“'],
       [('10 von 10', 'Seine 10 süßesten Nachrichten kamen alle in den 24 Stunden, nachdem du auf Abstand gegangen bist.'),
        ('Ollies Antwort', 'Er ist nicht liebevoll. Er hat Angst, die Option zu verlieren.')], 'Vorschau gratis · ⭐ 4,7 Sterne'),
  wr=("WARNUNG", "Nebenwirkungen, wenn Ollie den Chat mit deiner Situationship liest:",
      ["Endlich wissen, was ihr seid",
       "Sehen, dass seine 10 süßesten Nachrichten alle innerhalb von 24 Stunden kamen, nachdem du auf Abstand gegangen bist",
       "Nachts um 3 nicht mehr seine Nachrichten durchlesen", "Genau wissen, was du ihm jetzt schreibst"],
      "Ollie liest jede Nachricht. „Mal schauen“ macht er nicht. Vorschau gratis.", 'Vorschau gratis.', 110)),
 'NL': dict(
  ap=("We zijn je situationship een officieel excuus verschuldigd",
      ["Je uploadde de chat om te bewijzen dat het allemaal aan hem lag. Zeven maanden aan appjes.",
       "Ollie las ze allemaal. En toen kwam het hoofdstuk “Ben jij het probleem?”"],
      "Ollies eerlijke antwoord was niet wat je had verwacht. Gratis preview.", "Sorry (not sorry),"),
  rd=("Ik heb 8 maanden “we zien wel waar het heen gaat” geüpload op een site die whatolliethinks.com heet. Blijkt dat de chat allang wist wat we zijn.",
      ["Wat we volgens de chat zijn: een situationship. Niemand heeft er ooit een naam aan gegeven. Hij gebruikte 4 keer “wij”. Alle vier over vakanties die hij nooit heeft geboekt.",
       "Wie er verliefder is: 61% ik, 39% hij.",
       "Ollies belangrijkste ontdekking: in juni ben ik gestopt met vragen wat we zijn, en hij vatte dat op als “ze vindt het wel prima zo”.",
       "Daarna precies het appje dat ik hem moest sturen. Ik heb het gestuurd. Vrijdag gaan we uit eten."],
      "Ik had geen idee dat dit allemaal in onze chat stond. Gratis preview. Check het echt even als je de waarheid wilt weten.",
      "Gedramatiseerd voorbeeld. Jouw rapport is gebaseerd op je eigen chat.", None, 'Gratis preview.'),
  chat=('Thijs', avatar('#F2B872', '#D9B45A', '#3C6E57'), 'Bericht',
        '8 maanden. wat zijn wij eigenlijk? 🙃',
        [('them', 'hee leef je nog? 😄', T[0]), ('me', 'ollie heeft onze chat gelezen', T[1]),
         ('card', 'Wanneer hij het liefst is', 'Zijn 10 liefste appjes kwamen allemaal binnen 24 uur nadat jij afstand nam.', 'Hij wordt pas lief als jij wegloopt.'),
         ('me', '10 van de 10. toeval zeker?', T[2]), ('them', 'hm. nooit bij stilgestaan', T[3]), ('them', 'maar ik meen ze wel', T[3])]),
  cmp=('Hij zegt “ik mis je”. Acht maanden chat laten zien wanneer.', 'WAT HIJ ZEGT', 'WAT DE CHAT LAAT ZIEN',
       ['“ik mis je”', '“we zien wel waar het heen gaat”', '“we moeten echt een keer samen weg”', '“je weet toch dat ik je leuk vind”'],
       [('Alle 10', 'liefste appjes kwamen binnen 24 uur nadat jij afstand nam'),
        ('23×', 'typte hij “we zien wel”. waarheen zei hij nooit'),
        ('4×', 'typte hij “wij”. elke keer over een tripje dat hij nooit boekte'),
        ('0×', 'begon hij er zelf over wat jullie zijn')], 'Gratis preview · ⭐ 4,7 sterren'),
  wr=("WAARSCHUWING", "Bijwerkingen als je Ollie de chat met je situationship laat lezen:",
      ["Eindelijk weten wat jullie zijn",
       "Zien dat zijn 10 liefste appjes allemaal kwamen binnen 24 uur nadat jij afstand nam",
       "Niet meer om 3 uur ’s nachts zijn appjes teruglezen", "Precies weten wat je hem nu moet appen"],
      "Ollie leest elk appje. Aan “we zien wel” doet hij niet. Gratis preview.", 'Gratis preview.', 74)),
}

def bold(h, phrase):
    a = E(phrase); assert h.count(a) == 1, (phrase, h.count(a))
    return h.replace(a, f'<b style="font-weight:700;color:#17181C;white-space:nowrap">{a}</b>')

J = {}
for cc, x in L.items():
    J[f'SIT_apology_problem_{cc}'] = aw['apology'](*x['ap'], 1350)
    t, ps, end, note, btn, fp = x['rd']
    rd['END'] = end; rd['NOTE'] = note
    h = rd['page'](t, ps)
    # 19-12 laat: de eigenaar wil geen regel "gedramatiseerd voorbeeld" in beeld; het lege element blijft staan als ankerpunt voor de meting
    a = f'<div class="n">{E(note)}</div>'; assert h.count(a) == 1; h = h.replace(a, '<div class="n"></div>')
    if btn:
        for a, b in zip(('Vote', 'Comment', 'Share'), btn):
            assert h.count(f'>{a}<') == 1; h = h.replace(f'>{a}<', f'>{b}<')
        h = h.replace('.f{display:flex;align-items:center;gap:40px;font-size:36px', '.f{display:flex;align-items:center;gap:26px;font-size:32px').replace('.ch{margin-left:auto;', '.ch{flex:none;margin-left:auto;')
    J[f'SIT_reddit_letssee_{cc}'] = bold(h, fp)
    name, av, ph, cap, rows = x['chat']
    hh = w['wa'](name, '@@', rows, caption=cap)
    assert hh.count('<div class="av">@@</div>') == 1 and hh.count('<div>Nachricht</div>') == 1
    hh = hh.replace('<div class="av">@@</div>', f'<div class="av" style="overflow:hidden;background:none">{av}</div>').replace('<div>Nachricht</div>', f'<div>{ph}</div>')
    J[f'SIT_chat_sweetest_v2_{cc}'] = hh
    cm = compare(*x['cmp']).replace('”. Acht', '”.<br>Acht')
    if cc == 'DE':
        # 20-12 ronde 3: kop "… wann er das schreibt." (regelafbreking na "mir“." en "zeigen,"), echte Ollie-mascotte in het
        # watermerk (witte bal, twee donkere ovale ogen, roze wangen, geen mond; zelfde tekening als sit_brandonfam_nlde),
        # rechterkolom herverdeeld: "10 von 10" en de conclusie groter, geen nieuwe claims.
        # 20-12 ronde 5: 'Acht Monate Chat zeigen' -> 'Euer Chat zeigt' (geen duur in beeld die de winnaar niet had)
        a = E('Er sagt „du fehlst mir“. Euer Chat zeigt, wann er das schreibt.'); assert cm.count(a) == 1
        cm = cm.replace(a, E('Er sagt „du fehlst mir“.') + '<br>' + E('Euer Chat zeigt,') + '<br>' + E('wann er das schreibt.'))
        cm = cm.replace('.hd{padding:60px 56px 36px;font-size:80px', '.hd{padding:58px 56px 34px;font-size:76px')
        a = '<div class="wm"><i></i>'; assert cm.count(a) == 1
        cm = cm.replace(a, '<div class="wm"><span class="ol" style="width:44px;height:44px"><i></i><i></i></span>')
        cm = cm.replace('</style>', OLCSS + DECSS + '</style>', 1)
        a = E('Er ist nicht liebevoll. Er hat Angst, die Option zu verlieren.'); assert cm.count(a) == 1
        cm = cm.replace(a, f'<mark style="background:#ffd84d;color:#111;padding:2px 8px;font-weight:800;box-decoration-break:clone;-webkit-box-decoration-break:clone">{a}</mark>')
        # 20-12 ronde 4: persoon benoemd in het label links ("WAS DEINE SITUATIONSHIP SAGT", twee regels); het label rechts
        # krijgt dezelfde hoogte zodat beide kolommen gelijk beginnen. Kop, bevinding en conclusie ongewijzigd.
        a = '<div class="ct">WAS ER SAGT</div>'; assert cm.count(a) == 1
        cm = cm.replace(a, '<div class="ct">WAS DEINE<br>SITUATIONSHIP SAGT</div>')
        cm = cm.replace('</style>', '.ct{line-height:1.3;min-height:2.6em}</style>', 1)
    J[f'SIT_compare_sweetest_{cc}'] = cm
    top, sub, items, note, fp, fs = x['wr']
    wr = aw['warning'](top, sub, items, note, 1350).replace('.t{font-size:110px', f'.t{{font-size:{fs}px').replace('.n{margin-top:34px;font-size:26px', '.n{margin-top:34px;font-size:28px')
    J[f'SIT_warning_sweetest_{cc}'] = bold(wr, fp)

# 20-12 ronde 4 (hook 20-12 aangepast: eigen invalshoek 'du fehlst mir alleen als ik stil ben', geen tweeling van memecover): DE reddit-post met alleen de bewezen bevinding en conclusie van 2026-11-27_SIT_DE_1_sweetest (woordelijk),
# zelfde look en bouw als SIT_reddit_letssee_DE. Geen duur, geen andere cijfers, geen andere rapportonderdelen.
# 20-12 ronde 5: kop gebouwd als de UK-reddit letssee ('I uploaded … to this website called whatolliethinks.com. Turns out …'), noemt de persoon,
# opent niet met het 'du fehlst mir'-citaat (dat doet de compare al); slotregel = die van SIT_reddit_letssee_DE (vertaling UK-winnaar), herhaalt de kop niet.
RS_T = 'Ich hab den Chat mit meiner Situationship bei einer Website namens whatolliethinks.com hochgeladen, weil ich dachte, ich bilde mir das alles nur ein. Hab ich nicht.'
RS_FIND = '„Seine 10 süßesten Nachrichten kamen alle in den 24 Stunden, nachdem du auf Abstand gegangen bist.“'
RS_CONC = '„Er ist nicht liebevoll. Er hat Angst, die Option zu verlieren.“'
RS_P = ['Sobald ich auf Abstand gehe, kommt plötzlich „muss die ganze Zeit an dich denken“.',
        'Bin ich wieder lieb und melde mich, kriege ich nur kurze, trockene Antworten.',
        'Ollie schreibt: ' + RS_FIND,
        'Und dann: ' + RS_CONC,
        'Dann stand da Wort für Wort die Nachricht, die ich ihm schicken soll.']   # 20-12 ronde 6: rapportonderdeel 'The exact text to send [naam] next', zonder cijfers
rd['END'] = 'Ich hatte keine Ahnung, dass das alles in unserem Chat steht. Vorschau gratis. Schau sie dir an, wenn du die Wahrheit wirklich wissen willst.'
rd['NOTE'] = 'x'
h = rd['page'](RS_T, RS_P)
assert h.count('<div class="n">x</div>') == 1; h = h.replace('<div class="n">x</div>', '<div class="n"></div>')
for a, b in zip(('Vote', 'Comment', 'Share'), ('Abstimmen', 'Kommentieren', 'Teilen')):
    assert h.count(f'>{a}<') == 1; h = h.replace(f'>{a}<', f'>{b}<')
h = h.replace('.f{display:flex;align-items:center;gap:40px;font-size:36px', '.f{display:flex;align-items:center;gap:26px;font-size:32px').replace('.ch{margin-left:auto;', '.ch{flex:none;margin-left:auto;')
h = h.replace('flex-direction:column;gap:28px;font-size:33px', 'flex-direction:column;gap:23px;font-size:33px', 1)   # ronde 6: extra regel past alleen met iets kleinere alinea-afstand
for ph in (RS_FIND, RS_CONC):   # vet zonder nowrap (lange zinnen moeten afbreken)
    a = E(ph); assert h.count(a) == 1; h = h.replace(a, f'<b style="font-weight:700;color:#17181C">{a}</b>')
J['SIT_reddit_sweetest_DE'] = bold(h, 'Vorschau gratis.')

from playwright.async_api import async_playwright
from PIL import Image
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        p = await b.new_page(viewport=dict(width=1080, height=1350), device_scale_factor=1)
        ONLY = [x for x in os.environ.get('ONLY', '').split(',') if x]
        for k, hh in J.items():
            if ONLY and k not in ONLY: continue
            f = f'{OUT}/{k}.html'; open(f, 'w').write(hh)
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
            ov = await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth]")
            if ov != [1350, 1080]: print('LET OP', k, 'scroll', ov)
            if 'reddit' in k:
                gap = await p.evaluate("document.querySelector('.f').getBoundingClientRect().top - document.querySelector('.n').getBoundingClientRect().bottom")
                fw = await p.evaluate("document.querySelector('.ch').getBoundingClientRect().left - [...document.querySelectorAll('.f span')].pop().getBoundingClientRect().right")
                print(k, 'ruimte boven de knoppen', round(gap), '| ruimte tussen Delen en chatknop', round(fw)); assert gap >= 30 and fw >= 30
            if 'chat' in k:
                gap = await p.evaluate("document.querySelector('.inp').getBoundingClientRect().top - document.querySelector('.th').lastElementChild.getBoundingClientRect().bottom")
                print(k, 'ruimte boven invoerbalk', round(gap)); assert gap >= 24
            if 'compare' in k:
                bad = await p.evaluate("[...document.querySelectorAll('.col')].map(c=>c.scrollHeight-c.clientHeight)")
                ft = await p.evaluate("document.querySelector('.ft').getBoundingClientRect().top - document.querySelector('.cols').getBoundingClientRect().bottom")
                ln = await p.evaluate("[...document.querySelectorAll('.s span')].map(e=>Math.round(e.getBoundingClientRect().height/parseFloat(getComputedStyle(e).lineHeight)))")
                print(k, 'overloop kolommen', bad, '| ruimte boven voetregel', round(ft), '| regels per vondst', ln); assert bad == [0, 0] and ft >= 10 and max(ln) <= (6 if k.endswith('_DE') else 3)
            if 'warning' in k or 'apology' in k:
                r = await p.evaluate("(()=>{const a=document.querySelector('.w').getBoundingClientRect();return [a.top,1350-a.bottom]})()")
                print(k, 'marge boven/onder', [round(v) for v in r]); assert min(r) >= 60
            png = await p.screenshot()
            Image.open(io.BytesIO(png)).convert('RGB').save(f'{DEST}/{k}.jpg', quality=95, subsampling=0)
        print('klaar', len(J))
        await b.close()
asyncio.run(main())

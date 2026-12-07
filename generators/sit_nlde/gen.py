# SIT statics 9-12 voor Nederland en Duitsland (pijnpunt situationship, "wat zijn wij eigenlijk").
# Nieuwe vormen (afgekeken van de best lopende NL/DE-ads van What Brandon Thinks, eigen teksten en eigen foto's):
#  - carrousel: omslagfoto met grote tekst, vier losse appjes, kaart van Ollie (6 kaarten per taal)
#  - foto met chat eroverheen (selfie)
#  - DE: "früher / heute" met gescheurde chatfragmenten (pijnpunt lange relatie, hoort niet in de SIT-set)
# Bewezen vormen: notitielijst, compare-kaart, reddit, brief, warning, kaart op kleurverloop, twee WhatsApp-chats.
# Foto's: 2026-12-09-sit/foto (zelf gegenereerd, geen beeld van een concurrent).
# Draaien: python3 gen.py [map voor html]  (schrijft png's naar ../../2026-12-09-sit)
import html, os, re, sys, asyncio
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__))
GEN = os.path.dirname(HERE)
REPO = os.path.dirname(GEN)
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out')
DEST = os.path.join(REPO, '2026-12-09-sit')
FOTO = os.path.join(DEST, 'foto')
os.makedirs(OUT, exist_ok=True); os.makedirs(DEST, exist_ok=True)
D = '2026-12-09'
J = {}

s = open(f'{GEN}/uitleg/genI_reddit.py').read()
rd = {}; exec(s.split('\nV = [')[0].replace("OUT = '/home/claude/pools1124/I'", f"OUT = '{OUT}'") + '\ndef page' + s.split('\ndef page')[1].split('\njobs = []')[0], rd)
src = open(f'{GEN}/uitleg/gen_apology_warning_lock.py').read().split('V = {}')[0]
aw = {}; exec(src.replace("OUT = '/home/claude/batch1109/v2'", f"OUT = '{OUT}/_unused'"), aw)
wsrc = open(f'{GEN}/de_mix/gen.py').read().split("\nADS = {")[0]
w = {}; exec(wsrc.replace("OUT = '/home/claude/de_mix'", f"OUT = '{OUT}/_unused2'"), w)
NOTES_CSS = re.search(r'CSS = """(.*?)"""', open(f'{GEN}/notes2/gen.py').read(), re.S).group(1)
C8 = open(f'{GEN}/top10/out/c8.html').read()

BASE = "*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden;font-family:'Inter','Noto Color Emoji',sans-serif}"
CHAT = """.c{background:#0b141a;border-radius:26px;padding:34px 30px 30px;display:flex;flex-direction:column;gap:16px}
.day{align-self:center;background:#182229;color:#8696a0;font-size:26px;padding:8px 22px;border-radius:12px;margin-bottom:6px}
.b{max-width:82%;padding:18px 24px 16px;border-radius:18px;color:#e9edef;font-size:44px;line-height:1.22;display:flex;gap:18px;align-items:flex-end;flex-wrap:wrap}
.b i{font-style:normal;font-size:24px;color:#8fa3ad;margin-left:auto;white-space:nowrap}
.me{align-self:flex-end;background:#005c4b}.th{align-self:flex-start;background:#202c33}"""

def bubbles(day, rows):
    h = f'<div class="day">{E(day)}</div>'
    for who, text, t in rows:
        tick = ' ✓✓' if who == 'me' else ''
        h += f'<div class="b {"me" if who == "me" else "th"}"><span>{E(text)}</span><i>{t}{tick}</i></div>'
    return h

def cover(photo, text):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}
body{{position:relative;background:#000}}img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 20%}}
.g{{position:absolute;left:0;right:0;bottom:0;height:62%;background:linear-gradient(180deg,rgba(0,0,0,0) 0%,rgba(0,0,0,.82) 42%,#000 78%)}}
.t{{position:absolute;left:60px;right:60px;bottom:96px;color:#fff;font-family:'Anton','Noto Color Emoji',sans-serif;font-size:112px;line-height:1.1;text-align:center;text-transform:uppercase;letter-spacing:.5px}}
.l{{position:absolute;left:120px;right:120px;bottom:60px;height:3px;background:rgba(255,255,255,.55)}}
</style></head><body><img src="file://{photo}"><div class="g"></div><div class="t">{text}</div><div class="l"></div></body></html>'''

def chatcard(cap, day, rows):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}
body{{background:#fff;display:flex;flex-direction:column;justify-content:center;padding:0 64px;gap:34px}}
.cap{{font-size:54px;line-height:1.2;font-weight:500;color:#111;letter-spacing:-.01em}}{CHAT}
</style></head><body><div class="cap">{E(cap)}</div><div class="c">{bubbles(day, rows)}</div></body></html>'''

def report(cap, sub, head, body, hl, foot, note):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}
body{{background:#fff;display:flex;flex-direction:column;justify-content:center;padding:0 64px;gap:34px}}
.cap{{font-size:54px;line-height:1.2;font-weight:500;color:#111;letter-spacing:-.01em}}
.r{{background:#fbf7ef;border:3px solid #efe6d6;border-radius:30px;padding:46px 48px 44px;box-shadow:0 10px 40px rgba(60,40,0,.10)}}
.who{{display:flex;align-items:center;gap:22px;padding-bottom:30px;border-bottom:2px solid #eadfcd;margin-bottom:34px}}
.av{{width:92px;height:92px;border-radius:50%;background:#111;display:flex;align-items:center;justify-content:center;gap:14px}}.av:before,.av:after{{content:"";width:13px;height:30px;border-radius:7px;background:#fff}}
.who b{{display:block;font-size:44px;color:#151515}}.who span{{font-size:30px;color:#7a7266}}
h1{{font-family:Georgia,'Times New Roman',serif;font-weight:700;font-size:74px;line-height:1.1;color:#151515;letter-spacing:-.01em;margin-bottom:30px}}
p{{font-size:40px;line-height:1.36;color:#2a2a2a}}p+p{{margin-top:26px}}mark{{background:#ffd95e;color:#151515;padding:2px 6px;border-radius:6px}}
.f{{display:flex;justify-content:space-between;align-items:center;font-size:30px;color:#6f675b;font-weight:600}}.n{{font-size:24px;color:#9a9388;font-weight:400}}
</style></head><body><div class="cap">{E(cap)}</div><div class="r"><div class="who"><div class="av"></div><div><b>Ollie</b><span>{E(sub)}</span></div></div>
<h1>{E(head)}</h1><p>{E(body)}</p><p><mark>{E(hl)}</mark></p></div><div class="f"><span>What <b style="color:#18b34a">Ollie</b> Thinks</span><span>{E(foot)}</span></div><div class="n">{E(note)}</div></body></html>'''

def photochat(photo, lines, name, ini, rows, sub):
    chips = ''.join(f'<div><span>{E(l)}</span></div>' for l in lines)
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}
body{{position:relative;background:#000}}img.bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 0%}}
.chips{{position:absolute;left:0;right:0;top:26px;text-align:center}}.chips div{{margin-bottom:-2px}}
.chips span{{display:inline-block;background:#fff;color:#111;font-weight:800;font-size:44px;line-height:1.1;padding:9px 20px 11px;border-radius:12px;letter-spacing:-.01em}}
.w{{position:absolute;left:200px;right:200px;top:716px;border-radius:26px;overflow:hidden;box-shadow:0 14px 50px rgba(0,0,0,.55)}}
.hd{{background:#1f2c34;display:flex;align-items:center;gap:18px;padding:18px 22px}}.hd .a{{width:60px;height:60px;border-radius:50%;background:#6b7c85;color:#fff;font-weight:700;font-size:30px;display:flex;align-items:center;justify-content:center}}
.hd b{{display:block;color:#e9edef;font-size:32px}}.hd span{{color:#8696a0;font-size:22px}}
.c{{background:#0b141a;padding:22px 20px 24px;display:flex;flex-direction:column;gap:11px}}
.b{{max-width:86%;padding:12px 16px 11px;border-radius:14px;color:#e9edef;font-size:31px;line-height:1.22;display:flex;gap:12px;align-items:flex-end;flex-wrap:wrap}}
.b i{{font-style:normal;font-size:18px;color:#8fa3ad;margin-left:auto;white-space:nowrap}}.me{{align-self:flex-end;background:#005c4b}}.th{{align-self:flex-start;background:#202c33}}
</style></head><body><img class="bg" src="file://{photo}"><div class="chips">{chips}</div>
<div class="w"><div class="hd"><div class="a">{ini}</div><div><b>{E(name)}</b><span>{E(sub)}</span></div></div><div class="c">{''.join(f'<div class="b {"me" if a == "me" else "th"}"><span>{E(t)}</span><i>{tm}{" ✓✓" if a == "me" else ""}</i></div>' for a, t, tm in rows)}</div></div></body></html>'''

def notes(date, title, items, end):
    li = ''.join(f'<li>{E(i)}</li>' for i in items)
    return f'<!doctype html><html style="--k:1;--p:1"><head><meta charset="utf-8"><style>{NOTES_CSS}</style></head><body><div class="d">{E(date)}</div><h1>{E(title)}</h1><ul>{li}</ul><div class="end" id="end">{E(end)}<span class="cur"></span></div></body></html>'

def compare(hd, lt, rt, qs, stats, foot):
    head = C8.split('<div class="hd">')[0]
    q = ''.join(f'<div class="q">{E(x)}</div>' for x in qs)
    st = ''.join(f'<div class="s"><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in stats)
    h = head + f'''<div class="hd">{E(hd)}</div>
<div class="cols"><div class="col l"><div class="ct">{E(lt)}</div>{q}</div>
<div class="col r"><div class="ct">{E(rt)}</div>{st}</div></div>
<div class="ft"><div class="wm"><i></i><span>What <b>Ollie</b> Thinks</span></div><span>{E(foot)}</span></div>'''
    return h.replace('.s b{font-size:64px', '.s b{font-size:58px').replace('.s span{font-size:32px;line-height:1.24', '.s span{font-size:29px;line-height:1.22')

def card(a, b):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}
body{{background:radial-gradient(90% 70% at 85% 80%,#FFC233 0%,#FF8A2A 38%,#FF4F4F 72%,#FF3D6E 100%);display:flex;align-items:center;justify-content:center}}
.t{{color:#fff;font-weight:800;font-size:68px;line-height:1.18;letter-spacing:-.02em;text-align:center;padding:0 90px;text-shadow:0 2px 14px rgba(160,40,0,.18)}}
.t p+p{{margin-top:86px}}
</style></head><body><div class="t"><p>{E(a)}</p><p>{E(b)}</p></div></body></html>'''

L = {
 'NL': dict(
  photo=f'{FOTO}/omslag_nl.png', cover='Wat mijn situationship deze maand appte ➡️',
  cards=[("ik vroeg het heel normaal 🙂", 'dinsdag', [('me', 'wat zijn wij eigenlijk', '22:14'), ('th', 'hoezo moet alles een naam hebben', '22:17'), ('me', 'omdat dit al 8 maanden duurt', '22:18'), ('th', 'precies, gaat toch goed zo', '22:23')]),
         ("na ons weekend weg kreeg ik dit 💀", 'zondag', [('th', 'was echt leuk dit weekend 😊', '20:41'), ('th', 'stuur je nog 47 euro voor de benzine?', '20:44'), ('me', 'serieus?', '20:47'), ('th', 'we zijn toch geen stel haha', '20:50')]),
         ("mijn zus trouwt in mei, dus ik vroeg hem mee", 'woensdag', [('me', 'wil je mee naar de bruiloft van mijn zus?', '19:06'), ('th', 'als wat', '19:07'), ('me', 'als... jij?', '19:08'), ('th', 'ik kijk wel even hoe het dan loopt', '19:19')]),
         ("9 dagen stil en toen dit, om half 2 's nachts", 'vrijdag', [('th', 'slaap je al', '01:22'), ('th', 'ik moest aan je denken', '01:23'), ('me', 'je hebt 9 dagen niks laten horen', '01:25'), ('th', 'ja druk. maar nu denk ik toch aan je', '01:26')])],
  rep=("dus ik gaf de hele chat aan Ollie en hij was niet mild 💀", 'las je hele chat. Dit vindt hij ervan.', 'Jij zit in een relatie. Hij zit in een chat.',
       'Ik heb alle 6.412 berichten gelezen. Hij schreef 23 keer “we zien wel”. Waarheen, zei hij nooit. Zijn liefste appjes komen steeds binnen een dag nadat jij afstand neemt.',
       'Dat is geen twijfel. Dat is een patroon.', 'Gratis preview · ⭐ 4,7 sterren', 'Gedramatiseerd voorbeeld. Jouw rapport is gebaseerd op je eigen chat.'),
  pc=(['we zijn “aan het daten”.', 'al 7 maanden.', 'ik liet een AI onze hele chat', 'lezen: wat zijn wij eigenlijk?'], 'Jesse', 'J',
      [('th', 'wat doe je', '23:41'), ('me', 'ik heb ollie onze chat laten lezen', '23:52'), ('me', 'in 7 maanden schreef jij 4 keer “wij”. alle 4 over tripjes die je nooit hebt geboekt', '23:52'), ('th', 'wie is ollie 😅 en wat zijn wij volgens hem', '23:53')], 'online'),
  notes=('23 november 2026 om 00:41', 'dingen die ik leerde toen een AI 8 maanden chat met mijn situationship las',
         ['hij schreef 23 keer "we zien wel". waarheen zei hij nooit', 'hij schreef 4 keer "wij" in 8 maanden. alle 4 over tripjes die hij nooit boekte',
          'zijn liefste appjes kwamen steeds binnen een dag nadat ik afstand nam', 'geen van ons heeft ooit gezegd wat we zijn. niet één keer',
          'de AI vroeg: "weet hij dat jij dit een relatie noemt?"'], 'wist hij niet. ik heb het hem zaterdag gevraagd'),
  cmp=('Hij zegt “we zien wel”. Acht maanden chat zeggen iets anders.', 'WAT HIJ ZEGT', 'WAT DE CHAT ZEGT',
       ['“we zien wel waar het heen gaat”', '“waarom moet het een naam hebben”', '“we moeten een keer weg samen”', '“je weet toch dat ik je leuk vind”'],
       [('23×', 'schreef hij “we zien wel”. waarheen zei hij nooit'), ('0×', 'zei een van jullie wat jullie zijn'), ('4×', 'schreef hij “wij”. steeds over tripjes die hij nooit boekte'),
        ('10 van 10', 'zijn liefste appjes kwamen binnen een dag nadat jij afstand nam')], 'Gratis preview · ⭐ 4,7 sterren'),
  rd=("Ik heb 8 maanden chat met mijn situationship geüpload op een website die whatolliethinks.com heet, omdat ik wilde weten wat wij nou zijn. Ik dacht dat ik het antwoord al wist.",
      ["Hoe vaak hij “we zien wel” schreef: 23 keer. Hoe vaak hij zei waarheen: 0.", "Hij schreef 4 keer “wij” in 8 maanden. Alle vier de keren ging het over een tripje dat hij nooit heeft geboekt.",
       "Zijn liefste appjes kwamen steeds binnen een dag nadat ik afstand nam. Tien van de tien keer.", "Ollies conclusie: ik zit in een relatie, hij zit in een chat. Dat deed pijn om te lezen.",
       "Ollies belangrijkste bevinding: hij is niet in de war. Hij vindt het goed zoals het is."],
      "Ik wist niet dat dit allemaal in onze chat stond. De preview is gratis, kijk er alsjeblieft naar als je echt de waarheid wilt weten.", "Gedramatiseerd voorbeeld. Jouw rapport is gebaseerd op je eigen chat.", None),
  ap=("We zijn je situationship een officieel excuus verschuldigd", ["Je uploadde de chat om eindelijk te weten wat jullie zijn. Acht maanden aan berichten.", "Ollie las ze allemaal. Toen kwam het hoofdstuk “Wat hij nooit hardop zegt”."],
      "23 keer “we zien wel”. Nul keer waarheen. De preview is gratis.", "Sorry (not sorry),"),
  wr=("WAARSCHUWING", "Bijwerkingen als je Ollie de chat met je situationship laat lezen:", ["Eindelijk weten wat jullie zijn", "Zien wat hij echt voelt", "Niet meer zijn appjes herlezen om 3 uur 's nachts",
      "Geen screenshots meer naar de groepsapp", "Precies weten wat je hem nu moet sturen"], "Ollie leest elk bericht. Aan “we zien wel” doet hij niet."),
  card=('hij zei "we zien wel waar het heen gaat" dus gaf ik een AI onze 6.000 berichten om te zien waar het heen gaat.', 'de AI zei: nergens, schat.'),
  cap="8 maanden “we zien wel” 😭", ph='Bericht',
  chats=[('wij', 'Sem', 'S', 'ik heb onze hele chat in een ai gezet', 'Wat Sem bedoelt met “wij”', '4 keer “wij” in 8 maanden. Alle 4 over tripjes die hij nooit boekte.', 'Hij plant geen toekomst. Hij plant uitstel.', 'dus wanneer gaan we nou naar lissabon', 'haha we zien wel', '22:31'),
         ('liefst', 'Bas', 'B', 'een ai heeft net 8 maanden van ons gelezen', 'Wanneer Bas het liefst is', '10 van zijn 10 liefste appjes kwamen binnen een dag nadat jij afstand nam.', 'Hij mist je niet. Hij merkt dat je weggaat.', 'klopt dat?', 'ik weet niet wat je wil horen', '23:08')]),
 'DE': dict(
  photo=f'{FOTO}/omslag_de.png', cover='Was meine Situationship diesen Monat so schreibt ➡️',
  cards=[("ich hab ganz normal gefragt 🙂", 'Dienstag', [('me', 'was sind wir eigentlich', '22:14'), ('th', 'warum braucht alles einen namen', '22:17'), ('me', 'weil das seit 8 monaten so läuft', '22:18'), ('th', 'eben, läuft doch', '22:23')]),
         ("nach unserem wochenende kam das 💀", 'Sonntag', [('th', 'war echt schön mit dir 😊', '20:41'), ('th', 'schickst du mir noch 47 euro fürs benzin?', '20:44'), ('me', 'dein ernst?', '20:47'), ('th', 'wir sind ja kein paar haha', '20:50')]),
         ("meine schwester heiratet im mai, also hab ich ihn gefragt", 'Mittwoch', [('me', 'kommst du mit zur hochzeit meiner schwester?', '19:06'), ('th', 'als was', '19:07'), ('me', 'als... du?', '19:08'), ('th', 'ich schau mal, wie es dann so läuft', '19:19')]),
         ("9 tage funkstille und dann das, um halb 2 nachts", 'Freitag', [('th', 'schläfst du schon', '01:22'), ('th', 'musste an dich denken', '01:23'), ('me', 'du hast dich 9 tage nicht gemeldet', '01:25'), ('th', 'ja stress. aber jetzt denk ich an dich', '01:26')])],
  rep=("also hab ich Ollie den ganzen Chat gegeben und er war nicht nett 💀", 'hat euren ganzen Chat gelesen. Das denkt er.', 'Du bist in einer Beziehung. Er ist in einem Chat.',
       'Ich habe alle 6.412 Nachrichten gelesen. Er hat 23-mal „mal schauen“ geschrieben. Wohin, hat er nie gesagt. Seine liebsten Nachrichten kommen immer innerhalb eines Tages, nachdem du auf Abstand gehst.',
       'Das ist kein Zweifel. Das ist ein Muster.', 'Kostenlose Vorschau · ⭐ 4,7 Sterne', 'Dramatisiertes Beispiel. Dein Bericht basiert auf deinem eigenen Chat.'),
  pc=(['wir „daten“.', 'seit 7 monaten.', 'ich hab eine KI unseren ganzen chat', 'lesen lassen: was sind wir eigentlich?'], 'Jonas', 'J',
      [('th', 'was machst du', '23:41'), ('me', 'hab ollie unseren chat lesen lassen', '23:52'), ('me', 'in 7 monaten hast du 4-mal „wir“ geschrieben. alle 4 über trips, die du nie gebucht hast', '23:52'), ('th', 'wer ist ollie 😅 und was sind wir laut ihm', '23:53')], 'online'),
  notes=('23. November 2026 um 00:41', 'dinge, die ich gelernt hab, als eine KI 8 monate chat mit meiner situationship gelesen hat',
         ['er hat 23-mal „mal schauen“ geschrieben. wohin, hat er nie gesagt', 'er hat in 8 monaten 4-mal „wir“ geschrieben. alle 4 über trips, die er nie gebucht hat',
          'seine liebsten nachrichten kamen immer innerhalb eines tages, nachdem ich auf abstand gegangen bin', 'keiner von uns hat je gesagt, was wir sind. nicht ein einziges mal',
          'die KI hat gefragt: „weiß er, dass du das eine beziehung nennst?“'], 'wusste er nicht. ich hab ihn am samstag gefragt'),
  cmp=('Er sagt „mal schauen“. Acht Monate Chat sagen etwas anderes.', 'WAS ER SAGT', 'WAS DER CHAT SAGT',
       ['„mal schauen, wo das hinführt“', '„warum braucht das einen namen“', '„wir sollten mal zusammen wegfahren“', '„du weißt doch, dass ich dich mag“'],
       [('23×', 'hat er „mal schauen“ geschrieben. wohin, hat er nie gesagt'), ('0×', 'hat einer von euch gesagt, was ihr seid'), ('4×', 'hat er „wir“ geschrieben. immer über trips, die er nie gebucht hat'),
        ('10 von 10', 'seine liebsten nachrichten kamen innerhalb eines tages, nachdem du auf abstand gegangen bist')], 'Kostenlose Vorschau · ⭐ 4,7 Sterne'),
  rd=("Ich habe 8 Monate Chat mit meiner Situationship auf diese Website namens whatolliethinks.com hochgeladen, weil ich wissen wollte, was wir eigentlich sind. Ich dachte, ich kenne die Antwort schon.",
      ["Wie oft er „mal schauen“ geschrieben hat: 23-mal. Wie oft er gesagt hat, wohin: 0.", "Er hat in 8 Monaten 4-mal „wir“ geschrieben. Alle vier Male ging es um einen Trip, den er nie gebucht hat.",
       "Seine liebsten Nachrichten kamen immer innerhalb eines Tages, nachdem ich auf Abstand gegangen bin. Zehn von zehn Malen.", "Ollies Fazit: Ich bin in einer Beziehung, er ist in einem Chat. Das zu lesen tat weh.",
       "Ollies wichtigste Erkenntnis: Er ist nicht verwirrt. Er findet es gut, so wie es ist."],
      "Ich hatte keine Ahnung, dass das alles in unserem Chat steckt. Die Vorschau ist kostenlos, schau sie dir an, wenn du wirklich die Wahrheit wissen willst.", "Dramatisiertes Beispiel. Dein Bericht basiert auf deinem eigenen Chat.", ('Kommentieren', 'Teilen')),
  ap=("Wir schulden deiner Situationship eine offizielle Entschuldigung", ["Du hast den Chat hochgeladen, um endlich zu wissen, was ihr seid. Acht Monate Nachrichten.", "Ollie hat sie alle gelesen. Dann kam das Kapitel „Was er nie laut sagt“."],
      "23-mal „mal schauen“. Null Mal wohin. Die Vorschau ist kostenlos.", "Sorry (nicht sorry),"),
  wr=("WARNUNG", "Nebenwirkungen, wenn Ollie den Chat mit deiner Situationship liest:", ["Endlich wissen, was ihr seid", "Sehen, was er wirklich fühlt", "Nicht mehr um 3 Uhr nachts seine Nachrichten lesen",
      "Keine Screenshots mehr im Gruppenchat", "Genau wissen, was du ihm jetzt schreibst"], "Ollie liest jede Nachricht. „Mal schauen“ macht er nicht."),
  card=('er meinte „mal schauen, wo das hinführt“, also hab ich einer KI unsere 6.000 nachrichten gegeben, um zu schauen, wo das hinführt.', 'die KI meinte: nirgendwohin, süße.'),
  cap="8 monate „mal schauen“ 😭", ph='Nachricht',
  chats=[('wir', 'Leon', 'L', 'ich hab unseren ganzen chat in eine ki gepackt', 'Was Leon mit „wir“ meint', '4-mal „wir“ in 8 Monaten. Alle 4 über Trips, die er nie gebucht hat.', 'Er plant keine Zukunft. Er plant Aufschub.', 'also wann fahren wir jetzt nach lissabon', 'haha mal schauen', '22:31'),
         ('liebsten', 'Max', 'M', 'eine ki hat gerade 8 monate von uns gelesen', 'Wann Max am liebsten ist', '10 seiner 10 liebsten Nachrichten kamen innerhalb eines Tages, nachdem du auf Abstand gegangen bist.', 'Er vermisst dich nicht. Er merkt, dass du gehst.', 'stimmt das?', 'ich weiß nicht, was du hören willst', '23:08')]),
}
NOTEKEYS = []
for cc, x in L.items():
    J[f'SIT_car1_omslag_{cc}_{D}'] = cover(x['photo'], E(x['cover']))
    for i, (cap, day, rows) in enumerate(x['cards']):
        J[f'SIT_car{i+2}_chat_{cc}_{D}'] = chatcard(cap, day, rows)
    J[f'SIT_car6_ollie_{cc}_{D}'] = report(*x['rep'])
    J[f'SIT_fotochat_{cc}_{D}'] = photochat(f'{FOTO}/selfie.png', *x['pc'])
    k = f'SIT_notes_{cc}_{D}'; NOTEKEYS.append(k); J[k] = notes(*x['notes'])
    J[f'SIT_compare_{cc}_{D}'] = compare(*x['cmp'])
    t, ps, end, note, btn = x['rd']
    rd['END'] = end; rd['NOTE'] = note
    h = rd['page'](t, ps)
    if btn:
        h = h.replace('>Comment<', f'>{btn[0]}<').replace('>Share<', f'>{btn[1]}<'); assert btn[0] in h
    J[f'SIT_reddit_{cc}_{D}'] = h.replace('font-size:46px', 'font-size:43px').replace('gap:28px;font-size:33px', 'gap:22px;font-size:31px')
    J[f'SIT_apology_{cc}_{D}'] = aw['apology'](*x['ap'], 1350)
    wr = aw['warning'](*x['wr'], 1350)
    J[f'SIT_warning_{cc}_{D}'] = wr.replace('.t{font-size:110px', '.t{font-size:74px') if cc == 'NL' else wr
    J[f'SIT_card_{cc}_{D}'] = card(*x['card'])
    for k, name, ini, op, hd, body, hl, q, a, t in x['chats']:
        hh = w['wa'](name, ini, [('me', op, t), ('card', hd, body, hl), ('me', q, t), ('them', a, t)], caption=x['cap'])
        if cc == 'NL':
            assert '<div>Nachricht</div>' in hh; hh = hh.replace('<div>Nachricht</div>', '<div>Bericht</div>')
        J[f'SIT_chat_{k}_{cc}_{D}'] = hh

# DE: früher / heute (pijnpunt lange relatie; los beeld, niet in de SIT-set)
TORN1 = 'polygon(0 0,100% 0,100% 86%,96% 92%,91% 87%,86% 94%,80% 88%,74% 95%,68% 89%,61% 94%,55% 88%,48% 95%,42% 89%,35% 94%,29% 88%,22% 95%,16% 89%,9% 94%,4% 88%,0 93%)'
TORN2 = 'polygon(0 9%,5% 3%,11% 9%,17% 2%,24% 8%,30% 3%,37% 9%,44% 2%,50% 8%,57% 3%,63% 9%,70% 2%,76% 8%,83% 3%,89% 9%,95% 3%,100% 8%,100% 100%,0 100%)'
J[f'LONG_frueher_heute_DE_{D}'] = f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE}
body{{background:#e6dfd4;padding:44px 56px 0;display:flex;flex-direction:column;align-items:center}}
.chips{{text-align:center;margin-bottom:26px}}.chips span{{display:inline-block;background:#111;color:#fff;font-weight:800;font-size:50px;line-height:1.1;padding:10px 22px 12px;border-radius:12px;margin-bottom:-2px}}
.fr{{width:100%;background:#efe7dc;padding:20px 34px 56px;filter:drop-shadow(0 6px 10px rgba(0,0,0,.18))}}.fr.b2{{padding:56px 34px 26px;margin-top:-6px}}
.in{{display:flex;flex-direction:column;gap:18px}}.day{{align-self:center;background:#fff;color:#222;font-weight:700;font-size:34px;padding:8px 26px;border-radius:14px}}
.bb{{max-width:84%;background:#fff;border-radius:22px;padding:18px 26px;font-size:44px;line-height:1.2;color:#111;display:flex;gap:20px;align-items:flex-end;flex-wrap:wrap;box-shadow:0 2px 3px rgba(0,0,0,.08)}}
.bb i{{font-style:normal;font-size:30px;color:#7c7c7c;margin-left:auto}}.bb.me{{align-self:flex-end;background:#d9fdd3}}.bb.th{{align-self:flex-start}}
.r{{width:100%;background:#fff;margin-top:24px;padding:28px 36px 32px;box-shadow:0 8px 26px rgba(0,0,0,.14)}}
.who{{display:flex;align-items:center;gap:16px;margin-bottom:18px;font-size:30px;font-weight:700;color:#333}}.av{{width:56px;height:56px;border-radius:50%;background:#111;display:flex;align-items:center;justify-content:center;gap:8px}}.av:before,.av:after{{content:"";width:8px;height:18px;border-radius:4px;background:#fff}}
.r p{{font-family:Georgia,serif;font-size:40px;line-height:1.28;color:#151515}}mark{{background:#ffd95e;padding:2px 4px}}
</style></head><body><div class="chips"><div><span>Früher: „Schlaf gut, mein Herz.“</span></div><div><span>Heute: „Nacht.“</span></div><div><span>Seit wann eigentlich?</span></div></div>
<div style="width:100%;clip-path:{TORN1}"><div class="fr"><div class="in"><div class="day">14. Februar 2024</div><div class="bb th"><span>Schlaf gut, mein Herz ❤️</span><i>23:12</i></div></div></div></div>
<div style="width:100%;clip-path:{TORN2}"><div class="fr b2"><div class="in"><div class="day">Heute</div><div class="bb th"><span>nacht</span><i>23:40</i></div><div class="bb me"><span>schlaf gut</span><i>23:41 ✓✓</i></div></div></div></div>
<div class="r"><div class="who"><div class="av"></div>Ollie, nach 5 Jahren WhatsApp</div><p>Lena, das letzte „mein Herz“ steht am 14. Februar 2024. An dem Tag gab es keinen Streit. Es gab einen neuen Job. <mark>Er hat nicht aufgehört, es zu meinen. Er hat aufgehört, es zu schreiben.</mark></p></div></body></html>'''

from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        p = await b.new_page(viewport=dict(width=1080, height=1350), device_scale_factor=1)
        for k, hh in J.items():
            f = f'{OUT}/{k}.html'; open(f, 'w').write(hh)
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
            if k in NOTEKEYS:
                kk, pp = 1, 1
                for i in range(40):
                    bot = await p.evaluate("document.getElementById('end').getBoundingClientRect().bottom")
                    if bot <= 1262: break
                    if pp > 0.62: pp -= 0.08
                    else: kk -= 0.02
                    await p.evaluate("([k,pp])=>{document.documentElement.style.setProperty('--k',k);document.documentElement.style.setProperty('--p',pp)}", [kk, pp])
                print(k, 'k', round(kk, 2), 'p', round(pp, 2), 'bottom', round(bot))
            ov = await p.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth]")
            if ov != [1350, 1080]: print('LET OP', k, 'scroll', ov)
            await p.screenshot(path=f'{DEST}/{k}.png')
        print('klaar', len(J))
        await b.close()
asyncio.run(main())

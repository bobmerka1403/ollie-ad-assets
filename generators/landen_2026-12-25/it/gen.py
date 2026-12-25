# Landen-reeks 25-12-2026, markt IT (Italiaans). Drie ads naar vorm van de top 3 van de bron in Italië,
# tekst zelf opnieuw geschreven (zie concurrenten/statics/brandon/bouwopdracht_landen.md).
#  1 compleanno : carrousel 9 kaarten (bron 2153346875568329, rang 15). Bron = chat met de AI; omgebouwd (regel 3):
#                 zij stuurt stukken uit haar rapport door aan een vriendin.
#  2 stampante  : carrousel 8 kaarten (bron 2735067363615951, rang 18). Linkvoorbeeld vervangen door schermafbeelding (regel 4).
#  3 calcetto   : één beeld, groepschat (bron 4154571201510134, rang 21). "Open de link" vervangen door schermafbeeldingen.
# Draaien: python3 gen.py   -> beelden + overzichten + tekst.md in landen/2026-12-25/IT/
import os, io, re, html, asyncio
from PIL import Image
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
DEST = os.path.join(REPO, 'landen', '2026-12-25', 'IT'); os.makedirs(DEST, exist_ok=True)
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
IMG = 'file://' + os.path.join(HERE, 'img')
E = lambda s: html.escape(s, quote=False)
def MK(s): return re.sub(r'\[\[(.+?)\]\]', r'<mark>\1</mark>', E(s))      # [[...]] = geel gemarkeerd
def PL(s): return re.sub(r'\[\[(.+?)\]\]', r'\1', s)

BASE = """*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:'Inter','Noto Color Emoji',sans-serif}
.ol{position:relative;display:inline-block;width:64px;height:64px;border-radius:50%;background:#fff;flex:none}
.ol:before,.ol:after{content:'';position:absolute;top:32%;width:13%;height:30%;border-radius:50%;background:#17181C}.ol:before{left:31%}.ol:after{right:31%}
.ol i{position:absolute;top:60%;width:17%;height:11%;border-radius:50%;background:#FFB3C7}.ol i:first-child{left:13%}.ol i:last-child{right:13%}
"""
OLLIE = '<span class="ol"><i></i><i></i></span>'
def doc(css, body): return f'<!doctype html><html><head><meta charset="utf-8"><style>{BASE}{css}</style></head><body>{body}</body></html>'

# ---------------- lichte chat (één op één) ----------------
LIGHT = """
body{background:#EFE7DE;position:relative}
.top{height:150px;background:#F7F7F7;border-bottom:2px solid #DADADA;display:flex;align-items:center;padding:0 30px;gap:24px}
.back{width:28px;height:28px;border-left:6px solid #0A7CFF;border-bottom:6px solid #0A7CFF;transform:rotate(45deg);margin:0 4px 0 14px}
.av{width:96px;height:96px;border-radius:50%;color:#fff;font-size:44px;font-weight:600;display:grid;place-items:center}
.nm{color:#111;font-size:42px;font-weight:600;line-height:1.15}.nm small{display:block;color:#6B7278;font-size:28px;font-weight:400;margin-top:2px}
.ics{margin-left:auto;display:flex;gap:44px;align-items:center;margin-right:14px}
.cam{width:50px;height:36px;border:5px solid #0A7CFF;border-radius:9px;position:relative}.cam:after{content:"";position:absolute;right:-24px;top:4px;border:9px solid transparent;border-right:14px solid #0A7CFF}
.tel{width:34px;height:34px;border:5px solid #0A7CFF;border-radius:50%}
.th{padding:20px 30px 0;display:flex;flex-direction:column;gap:9px}
.day{align-self:center;background:#fff;color:#5B6368;font-size:28px;padding:8px 24px;border-radius:14px;margin-bottom:8px}
.b{font-size:42px;line-height:1.27;padding:15px 22px 13px;border-radius:20px;max-width:800px;color:#111;box-shadow:0 1px 1px rgba(0,0,0,.13)}
.b i{font-style:normal;color:#6B7278;font-size:28px;margin-left:20px;float:right;margin-top:13px;white-space:nowrap}
.me{align-self:flex-end;background:#D9FDD3;border-top-right-radius:5px}
.me i:after,.fw>i:after,.rc>i:after{content:" ✓✓";color:#34A7E8;letter-spacing:-7px;padding-right:7px}
.th_{align-self:flex-start;background:#fff;border-top-left-radius:5px}
.sp{height:9px;flex:none}
.fw,.rc{align-self:flex-end;width:960px;background:#D9FDD3;border-radius:20px;border-top-right-radius:5px;padding:9px 9px 10px;box-shadow:0 1px 1px rgba(0,0,0,.13)}
.fl{font-size:28px;font-style:italic;color:#5B6368;padding:2px 12px 8px}
.fw .k{background:#0C0C0E;color:#fff;border-radius:14px;padding:26px 30px;font-size:39px;line-height:1.3;font-weight:500}
.fw .k b{display:block;color:#9A9CA4;font-size:28px;font-weight:700;letter-spacing:.08em;margin-bottom:10px}
mark{background:#FFE14D;color:#111;padding:1px 6px;border-radius:5px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.fw>i,.rc>i{font-style:normal;color:#6B7278;font-size:28px;display:block;text-align:right;padding:6px 10px 0}
.rc .k{background:#0C0C0E;color:#fff;border-radius:14px;padding:30px 30px 34px}
.rc .h{display:flex;align-items:center;gap:18px;font-size:30px;font-weight:600;color:#C9CBD2}
.rc .t{font-size:46px;line-height:1.14;font-weight:800;margin-top:22px;letter-spacing:-.01em}
.inp{position:absolute;left:0;right:0;bottom:0;height:118px;background:#F7F7F7;border-top:2px solid #DADADA;display:flex;gap:22px;align-items:center;padding:0 26px}
.inp u{font-size:60px;color:#0A7CFF;text-decoration:none;font-weight:300;line-height:1}
.inp div{flex:1;height:74px;border-radius:40px;background:#fff;border:2px solid #DADADA}
.inp span{width:74px;height:74px;border-radius:50%;background:#1DAA61;display:block}
"""

def light(name, initial, avbg, rows, fwlabel='Inoltrato'):
    h = ''
    for r in rows:
        k = r[0]
        if k in ('me', 'them'):
            h += f'<div class="b {"me" if k == "me" else "th_"}">{E(r[1])}<i>{r[2]}</i></div>'
        elif k == 'sp':
            h += '<div class="sp"></div>'
        elif k == 'day':
            h += f'<div class="day">{E(r[1])}</div>'
        elif k == 'fw':      # doorgestuurd zwart tekstblok uit het rapport
            h += f'<div class="fw"><div class="fl">↪ {fwlabel}</div><div class="k"><b>{E(r[4])}</b>{MK(r[1])}</div><i>{r[2]}</i></div>'
        elif k == 'rc':      # schermafbeelding van het rapport (regel 4)
            h += f'<div class="rc"><div class="k"><div class="h">{OLLIE}<span>{E(r[4])}</span></div><div class="t">{E(r[1])}</div></div><i>{r[2]}</i></div>'
    top = f'<div class="top"><div class="back"></div><div class="av" style="background:{avbg}">{E(initial)}</div><div class="nm">{E(name)}<small>online</small></div><div class="ics"><div class="cam"></div><div class="tel"></div></div></div>'
    return doc(LIGHT, top + f'<div class="th" id="th">{h}</div><div class="inp"><u>+</u><div></div><span></span></div>')

# ---------------- omslag met foto ----------------
def cover(lines, blue, swipe):
    css = f"""body{{background:#000 url('{IMG}/cover.jpg') center/cover;position:relative;color:#fff}}
.g{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.93) 0,rgba(0,0,0,.86) 300px,rgba(0,0,0,0) 470px,rgba(0,0,0,0) 1090px,rgba(0,0,0,.85) 1350px)}}
h1{{position:absolute;left:44px;right:44px;top:40px;font-family:'Anton',sans-serif;font-weight:400;font-size:67px;line-height:1.13;text-transform:uppercase;letter-spacing:.005em}}
h1 span{{display:block;white-space:nowrap}}h1 em{{font-style:normal;color:#4DA3FF;display:block}}
.s{{position:absolute;left:0;right:0;bottom:44px;text-align:center;font-size:32px;font-weight:600;letter-spacing:.02em}}"""
    return doc(css, '<div class="g"></div><h1>' + ''.join(f'<span>{E(l)}</span>' for l in lines) + f'<em>{E(blue)}</em></h1><div class="s">{E(swipe)}</div>')

# ---------------- slotkaart met labels ----------------
def labels(head, tags, domain):
    cols = ['#fff', '#2F8BFF', '#2A2C33']; fg = ['#111', '#fff', '#fff']; rot = [-4, 3, -2, 5, -3, 2, 4, -5, 3, -2, 2, -4]
    t = ''.join(f'<span style="background:{cols[i % 3]};color:{fg[i % 3]};transform:rotate({rot[i]}deg)">{E(x)}</span>' for i, x in enumerate(tags))
    css = """body{background:#000;color:#fff;padding:90px 50px 0;text-align:center}
h1{font-family:'Anton',sans-serif;font-weight:400;font-size:100px;line-height:1.1;text-transform:uppercase}
.t{margin-top:60px;display:flex;flex-wrap:wrap;gap:34px 22px;justify-content:center}
.t span{font-size:48px;font-weight:800;padding:20px 32px;border-radius:16px;display:inline-block}
.f{position:absolute;left:0;right:0;bottom:66px;display:flex;justify-content:center;align-items:center;gap:20px;font-size:40px;font-weight:700}"""
    return doc(css, f'<h1>{E(head)}</h1><div class="t" id="th">{t}</div><div class="f">{OLLIE}<span>{E(domain)}</span></div>')

# ---------------- donkere groepschat ----------------
def group(title, members, own, reacts, replies):
    css = f"""body{{background:#0B141A url('{IMG}/colline.jpg') center/cover;position:relative}}
.v{{position:absolute;inset:0;background:rgba(8,16,20,.38)}}
.top{{position:relative;height:176px;background:#1F2C34;display:flex;align-items:center;padding:0 30px;gap:26px}}
.back{{width:30px;height:30px;border-left:6px solid #E9EDEF;border-bottom:6px solid #E9EDEF;transform:rotate(45deg);margin:0 6px 0 14px}}
.ga{{width:112px;height:112px;border-radius:50%;background:linear-gradient(160deg,#3F8F4F,#1F5A30);display:grid;place-items:center;font-size:60px}}
.nm{{color:#E9EDEF;font-size:46px;font-weight:600;line-height:1.15}}.nm small{{display:block;color:#9FB0BA;font-size:30px;font-weight:400;margin-top:6px}}
.th{{position:relative;padding:44px 34px 0;display:flex;flex-direction:column}}
.me{{align-self:flex-end;background:#005C4B;color:#E9EDEF;border-radius:28px;border-top-right-radius:6px;padding:26px 32px 20px;font-size:52px;line-height:1.26;max-width:900px}}
.me i,.o i{{font-style:normal;font-size:30px;float:right;margin:22px 0 0 20px;white-space:nowrap}}
.me i{{color:#A9CFC6}}.me i:after{{content:" ✓✓";color:#53BDEB;letter-spacing:-7px;padding-right:7px}}
.re{{align-self:flex-end;margin:-18px 30px 0 0;background:#1F2C34;border:3px solid #0B141A;border-radius:40px;padding:8px 22px;font-size:36px;color:#C9D3D9;position:relative;display:flex;gap:8px;align-items:center}}
.re b{{font-size:30px;font-weight:500;margin-left:6px}}
.r{{display:flex;align-items:flex-end;gap:16px;margin-top:26px}}
.pa{{width:76px;height:76px;border-radius:50%;display:grid;place-items:center;color:#fff;font-size:34px;font-weight:700;flex:none}}
.o{{background:#202C33;color:#E9EDEF;border-radius:28px;border-top-left-radius:6px;padding:20px 30px 18px;font-size:50px;line-height:1.24;max-width:910px}}
.o b{{display:block;font-size:34px;font-weight:600;margin-bottom:6px}}.o i{{color:#9FB0BA}}"""
    top = f'<div class="top"><div class="back"></div><div class="ga">⚽</div><div class="nm">{E(title)}<small>{E(members)}</small></div></div>'
    h = f'<div class="me">{E(own[0])}<i>{own[1]}</i></div><div class="re">{reacts[0]}<b>{reacts[1]}</b></div>'
    for n, col, txt, t in replies:
        h += f'<div class="r"><div class="pa" style="background:{col}">{E(n[0])}</div><div class="o"><b style="color:{col}">{E(n)}</b>{E(txt)}<i>{t}</i></div></div>'
    return doc(css, '<div class="v"></div>' + top + f'<div class="th" id="th">{h}</div>')

# =====================================================================
# TEKST. Rij: (soort, Italiaans, tijd, Nederlands[, label]).  [[...]] = geel gemarkeerd.
# =====================================================================
RL = 'DAL TUO RAPPORTO'; RLN = 'UIT JE RAPPORT'
RT = 'Il rapporto di Ollie'

# ---------- AD 1: compleanno ----------
A1_COVER = (['Lui si scorda il mio compleanno.', 'Io carico la nostra chat su Ollie.', 'Volevo sapere una cosa sola:'], '«Sto esagerando?»', 'scorri per continuare →')
A1_COVER_NL = ['Hij vergeet mijn verjaardag.', 'Ik upload onze chat bij Ollie.', 'Ik wilde maar één ding weten:', '"Overdrijf ik?"', 'veeg om verder te gaan →']
A1 = [
 [('day', 'Oggi', '', 'Vandaag'),
  ('me', 'ieri davide si è scordato del mio compleanno', '22:47', 'gisteren is davide mijn verjaardag vergeten'),
  ('me', 'dimmi la verità: sto esagerando?', '22:47', 'zeg eerlijk: overdrijf ik?'),
  ('them', 'no amo. ma io sono di parte, lo sai', '22:48', 'nee lieverd. maar ik ben partijdig, dat weet je'),
  ('me', 'appunto. ho caricato tutta la nostra chat su ollie, l’ai che la legge e ti scrive un rapporto', '22:49', 'precies. ik heb onze hele chat bij ollie geüpload, de ai die hem leest en er een rapport over schrijft'),
  ('rc', 'Elena, il problema non è ieri', '22:49', 'Elena, gisteren is niet het probleem', RT)],
 [('fw', 'Ho letto tutti i 12.380 messaggi, tre anni e mezzo. No, non stai esagerando. [[Ma ieri non è la cosa che mi darebbe più fastidio.]]', '22:50', 'Ik heb alle 12.380 berichten gelezen, drieënhalf jaar. Nee, je overdrijft niet. [[Maar gisteren is niet wat mij het meest zou storen.]]', RL),
  ('them', 'in che senso', '22:51', 'hoe bedoel je'),
  ('fw', 'Torna indietro di un giorno. La sera prima del tuo compleanno lui ha attaccato briga perché ci avevi messo tre ore a rispondere: «si vede che per te non conto niente». Hai passato la serata a scusarti. [[Il giorno dopo ti ha scritto al mattino, a pranzo e la sera. Mai un «auguri».]]', '22:52', 'Ga een dag terug. De avond voor je verjaardag zocht hij ruzie omdat je drie uur over je antwoord had gedaan: "blijkbaar tel ik voor jou niet mee". Jij hebt de hele avond sorry gezegd. [[De dag erna schreef hij je ’s ochtends, tijdens de lunch en ’s avonds. Nooit een "gefeliciteerd".]]', RL)],
 [('me', 'lui dice che gli è passato di mente', '22:54', 'hij zegt dat het hem ontschoten is'),
  ('them', 'può capitare dai', '22:54', 'kan gebeuren toch'),
  ('me', 'eh. poi ollie va indietro di un anno', '22:55', 'tja. dan gaat ollie een jaar terug'),
  ('fw', 'Una dimenticanza capita. Ma torna indietro di dodici mesi. L’anno scorso, la sera prima del tuo compleanno, lite perché eri «fredda». Il giorno stesso: «buongiorno», «tutto ok?» e la foto del suo pranzo. [[Gli auguri sono arrivati alle 22:15, dopo che avevi postato la torta.]]', '22:56', 'Iets vergeten kan gebeuren. Maar ga twaalf maanden terug. Vorig jaar, de avond voor je verjaardag, ruzie omdat je "koel" deed. Op de dag zelf: "goedemorgen", "alles oké?" en een foto van zijn lunch. [[De felicitatie kwam om 22.15 uur, nadat jij de taart had gepost.]]', RL)],
 [('them', 'oddio la storia della torta. me l’ero scordata', '22:57', 'o god dat van die taart. was ik vergeten'),
  ('me', 'pure io. ollie no, legge tutto', '22:58', 'ik ook. ollie niet, die leest alles'),
  ('me', 'e non è finita', '22:58', 'en het is nog niet klaar'),
  ('fw', 'E non sono solo i compleanni. La sera della tua promozione eri a cena con i colleghi. Lui ti ha scritto tre volte che lo stavi ignorando. Poi, in fondo: «complimenti». [[Ti sei alzata da tavola per chiamarlo.]]', '22:59', 'En het zijn niet alleen de verjaardagen. Op de avond van je promotie zat je met collega’s te eten. Hij schreef je drie keer dat je hem negeerde. Daarna, helemaal aan het eind: "gefeliciteerd". [[Jij bent van tafel opgestaan om hem te bellen.]]', RL),
  ('them', 'quella sera c’ero anch’io. sei sparita mezz’ora', '23:00', 'die avond was ik er ook bij. je was een halfuur weg')],
 [('them', 'ma perché fa così', '23:01', 'maar waarom doet hij zo'),
  ('me', 'c’è scritto pure questo', '23:02', 'dat staat er ook in'),
  ('fw', 'I tuoi giorni importanti sono quelli in cui hai meno bisogno di lui. Sei circondata, sei felice, e non è merito suo. Questo lo spaventa. Allora litiga, [[tu gli corri dietro e lui torna al centro.]] Non credo lo faccia apposta. Credo sia paura.', '23:03', 'Jouw belangrijke dagen zijn de dagen waarop je hem het minst nodig hebt. Je hebt mensen om je heen, je bent blij, en dat komt niet door hem. Dat maakt hem bang. Dus maakt hij ruzie, [[jij rent achter hem aan en hij staat weer in het midden.]] Ik denk niet dat hij het expres doet. Ik denk dat het angst is.', RL),
  ('them', 'mi sono venuti i brividi', '23:04', 'ik krijg er kippenvel van')],
 [('me', 'intanto sta già organizzando un weekend per farsi perdonare', '23:05', 'ondertussen regelt hij al een weekend om het goed te maken'),
  ('them', 'ovvio', '23:05', 'tuurlijk'),
  ('fw', 'Certo che lo organizza. Ti ha promesso due volte Barcellona e una volta Vienna. Ho contato: nella chat non siete mai partiti. [[Salda il conto di oggi con un «il mese prossimo».]] E tu gli lasci pure la mancia.', '23:06', 'Natuurlijk regelt hij dat. Hij heeft je twee keer Barcelona beloofd en één keer Wenen. Ik heb geteld: in de chat zijn jullie nooit vertrokken. [[Hij betaalt de rekening van vandaag met een "volgende maand".]] En jij geeft hem nog fooi ook.', RL),
  ('them', 'la mancia. sto male', '23:07', 'de fooi. ik ga stuk')],
 [('them', 'e adesso cosa gli scrivi', '23:08', 'en wat schrijf je hem nu'),
  ('me', 'c’è un capitolo anche per quello', '23:09', 'daar is ook een hoofdstuk over'),
  ('fw', 'Non «tranquillo, non fa niente». L’hai scritto 187 volte e non era mai vero. Scrivigli questo: [[non voglio un weekend. Voglio che tu stia dalla mia parte nei giorni che sono miei.]]', '23:10', 'Niet "rustig maar, geeft niks". Dat heb je 187 keer geschreven en het was nooit waar. Schrijf hem dit: [[ik wil geen weekend. Ik wil dat je aan mijn kant staat op de dagen die van mij zijn.]]', RL),
  ('them', 'mandalo. adesso', '23:11', 'stuur het. nu'),
  ('me', 'inviato', '23:12', 'verstuurd'),
  ('them', 'domani carico la mia chat con luca', '23:12', 'morgen upload ik mijn chat met luca')],
]
A1_END = ('Cosa direbbe Ollie delle tue chat?', ['relazione', 'situationship', 'ex', 'crush', 'migliore amico', 'ci stiamo frequentando', 'a distanza', 'nuova storia', 'sposati', 'gruppo di amici', 'conviventi', 'è complicato'], 'whatolliethinks.com')
A1_END_NL = ('Wat zou Ollie van jouw chats zeggen?', ['relatie', 'situationship', 'ex', 'crush', 'beste vriend', 'we zijn aan het daten', 'lange afstand', 'nieuwe liefde', 'getrouwd', 'vriendengroep', 'samenwonend', 'het is ingewikkeld'], 'whatolliethinks.com')

# ---------- AD 2: stampante ----------
A2 = [
 [('day', 'Oggi', '', 'Vandaag'),
  ('them', 'la mia collega mi ha chiesto da quanto siamo sposati', '07:48', 'mijn collega vroeg hoe lang we al getrouwd zijn'),
  ('them', 'le ho detto che sei un amico. è scoppiata a ridere', '07:48', 'ik zei dat je een vriend bent. ze barstte in lachen uit'),
  ('me', 'buongiorno anche a te', '07:51', 'jij ook goedemorgen'),
  ('them', 'mi stampi i biglietti del traghetto? la mia stampante è morta', '07:52', 'print jij mijn tickets voor de veerboot? mijn printer is dood'),
  ('me', 'la tua stampante è morta da sei anni', '07:53', 'je printer is al zes jaar dood'),
  ('me', 'comunque, visto che siamo in tema: ho dato la nostra chat a ollie', '07:54', 'trouwens, nu we het er toch over hebben: ik heb onze chat aan ollie gegeven')],
 [('them', 'a chi', '07:55', 'aan wie'),
  ('me', 'un’ai. l’ha fatto mio cugino con la sua ragazza', '07:56', 'een ai. mijn neef heeft het met zijn vriendin gedaan'),
  ('me', 'esporti tutta la chat di whatsapp, nove anni. lui se la legge dall’inizio alla fine e scrive un rapporto su di noi', '07:56', 'je exporteert de hele whatsapp-chat, negen jaar. hij leest hem van begin tot eind en schrijft een rapport over ons'),
  ('them', 'un rapporto su cosa. siamo amici', '07:57', 'een rapport waarover. we zijn vrienden'),
  ('me', 'ti mando lo screen. leggi il titolo', '07:58', 'ik stuur je de screenshot. lees de titel')],
 [('rc', 'Nove anni, due indirizzi e la stampante più rotta di Bologna', '07:58', 'Negen jaar, twee adressen en de kapotste printer van Bologna', RT),
  ('them', 'sono in libreria, non posso adesso', '08:03', 'ik sta in de boekwinkel, kan nu niet'),
  ('me', 'tranquilla. ti giro solo due pezzi', '08:04', 'geen stress. ik stuur je alleen een paar stukjes door'),
  ('them', 'matte.', '08:04', 'matte.'),
  ('them', 'ok manda', '08:05', 'oké stuur maar')],
 [('fw', 'Lui la chiama «tesoro». Lei risponde in maiuscolo: «AMICO. A-MI-CO.» [[È successo 174 volte in nove anni.]] Non lo sta respingendo: gli ricorda il regolamento. E lui ogni volta lo firma con una faccina.', '08:07', 'Hij noemt haar "schat". Zij antwoordt in hoofdletters: "VRIEND. V-R-I-E-N-D." [[Dat is in negen jaar 174 keer gebeurd.]] Ze wijst hem niet af: ze herinnert hem aan het reglement. En hij tekent het elke keer met een smiley.', RL),
  ('them', 'non l’ho scritto 174 volte', '08:11', 'dat heb ik geen 174 keer geschreven'),
  ('me', 'le ha contate', '08:11', 'hij heeft ze geteld'),
  ('them', 'ok. lo sto leggendo dietro la cassa', '08:14', 'oké. ik lees het achter de kassa')],
 [('fw', 'Con i computer non è negata: manda avanti una libreria da sola. Eppure a marzo scrive: [[«non ci capisco niente di questo pdf, me lo stampi tu?»]] Chiedere compagnia le costa troppo. Chiedere una stampa no. Quella stampante «rotta» lo ha portato da lei 54 volte.', '08:19', 'Ze is niet slecht met computers: ze runt in haar eentje een boekwinkel. Toch schrijft ze in maart: [["ik snap niks van deze pdf, print jij hem even?"]] Om gezelschap vragen kost haar te veel. Om een printje vragen niet. Die "kapotte" printer heeft hem 54 keer naar haar toe gebracht.', RL),
  ('them', 'ma la stampante funziona?', '08:24', 'maar doet die printer het eigenlijk?'),
  ('me', 'boh. non l’ho più accesa', '08:25', 'geen idee. ik heb hem nooit meer aangezet')],
 [('fw', 'Lei non dice mai grazie. Gli lascia una teglia di lasagne davanti alla porta. A ottobre lui le scrive «tra amici non si fanno i conti». [[Lei risponde con una crostata.]] È l’unica moneta che accettano tutti e due.', '08:31', 'Zij zegt nooit dank je wel. Ze zet een schaal lasagne voor zijn deur. In oktober schrijft hij "vrienden rekenen niet af". [[Zij antwoordt met een jamtaart.]] Het is de enige munt die ze allebei aannemen.', RL),
  ('them', 'quella crostata era buona', '08:36', 'die taart was lekker'),
  ('me', 'buonissima', '08:36', 'heel lekker'),
  ('them', 'c’è dell’altro?', '08:38', 'is er nog meer?'),
  ('me', 'sì', '08:38', 'ja')],
 [('fw', 'Agosto di tre anni fa, dopo un matrimonio. Lui: «e se un giorno ci provassimo?» Lei: [[«con qualcuno in casa mi manca l’aria»]]. Lui, quattro minuti dopo: «vabbè, due indirizzi allora». Scommetto che quei due indirizzi fanno comodo anche a lui.', '08:41', 'Augustus drie jaar geleden, na een bruiloft. Hij: "en als we het ooit eens zouden proberen?" Zij: [["met iemand in huis krijg ik geen lucht"]]. Hij, vier minuten later: "nou ja, twee adressen dan". Ik wed dat die twee adressen hem ook goed uitkomen.', RL),
  ('me', 'non è vero', '08:44', 'dat is niet waar'),
  ('them', 'hai la casa in ordine da nove anni, matte', '08:46', 'je huis is al negen jaar opgeruimd, matte'),
  ('me', 'e che c’entra', '08:46', 'wat heeft dat ermee te maken'),
  ('them', 'entra un cliente', '08:47', 'er komt een klant binnen')],
 [('me', 'ila', '08:52', 'ila'),
  ('them', 'me li stampi sti biglietti o no', '08:55', 'print je die tickets nou of niet'),
  ('me', 'te li porto stasera. a che ora', '08:56', 'ik breng ze vanavond. hoe laat'),
  ('them', 'alle 8. cosa vuoi mangiare', '08:57', 'om 8 uur. wat wil je eten'),
  ('me', 'non mi hai risposto su agosto', '08:58', 'je hebt niet geantwoord over augustus'),
  ('them', 'polpette o pasta al forno', '08:59', 'gehaktballetjes of ovenpasta')],
]

# ---------- AD 3: calcetto ----------
A3 = dict(title='Scapoli vs Ammogliati ⚽', members='Simone, Fabio, Gigi, Tu',
          own=('👉 ho dato il gruppo a Ollie, un’AI. Si è letta undici anni di cavolate e ha scritto un rapporto completo su di noi. Vi giro gli screen 😂', '21:02'),
          reacts=('🔥😂❤️👏', '4'),
          replies=[('Simone', '#53BDEB', 'sei un genio 🔥', '21:05'),
                   ('Fabio', '#F7A440', '«parcheggio e arrivo», da 40 minuti. È Gigi 😂', '21:06'),
                   ('Gigi', '#E87DA8', '«Il mister del gruppo». Approvo 😂', '21:07')])
A3_NL = dict(title='Vrijgezellen tegen Getrouwden ⚽ (klassieke naam voor een amateurpotje)', members='Simone, Fabio, Gigi, Jij',
             own='👉 ik heb de groep aan Ollie gegeven, een AI. Die heeft elf jaar onzin gelezen en een volledig rapport over ons geschreven. Ik stuur jullie de screenshots 😂',
             replies=['je bent een genie 🔥', '"even parkeren en ik kom eraan", al 40 minuten. Dat is Gigi 😂', '"De trainer van de groep". Akkoord 😂'])

# ---------- tekst boven de ad / kop / beschrijving ----------
META = {
 1: dict(naam='compleanno', bron='library-ID 2153346875568329, rang 15 in Italië (BC-carrousel, 9 kaarten)',
         p='«Sto esagerando?» Le tue amiche dicono di no. Ma ti vogliono bene e conoscono solo la tua versione. Ollie è un’AI che legge tutta la chat e ne scrive un rapporto. A volte la risposta è no, a volte è sì: in ogni caso ti mostra i messaggi. L’anteprima è gratis. Tu cosa vorresti sapere?',
         pn='"Overdrijf ik?" Je vriendinnen zeggen van niet. Maar ze houden van je en kennen alleen jouw kant. Ollie is een AI die de hele chat leest en er een rapport over schrijft. Soms is het antwoord nee, soms ja: hoe dan ook laat hij je de berichten zien. De preview is gratis. Wat zou jij willen weten?',
         k='Sto esagerando? Ollie legge tutto', kn='Overdrijf ik? Ollie leest alles',
         d='Un rapporto onesto su tutta la vostra chat.', dn='Een eerlijk rapport over jullie hele chat.'),
 2: dict(naam='stampante', bron='library-ID 2735067363615951, rang 18 in Italië (RC-carrousel, 8 kaarten)',
         p='Hai un migliore amico. Chiunque vi veda insieme fa la stessa domanda, e voi ridete: «siamo solo amici». Può darsi. Ollie legge tutta la vostra chat e scrive chi cerca chi, e chi chiede un favore quando in realtà vuole compagnia. L’anteprima è gratis. Chi è il tuo «solo un amico»?',
         pn='Je hebt een beste vriend. Iedereen die jullie samen ziet stelt dezelfde vraag, en jullie lachen: "we zijn gewoon vrienden". Kan zijn. Ollie leest jullie hele chat en schrijft op wie wie opzoekt, en wie om een gunst vraagt terwijl hij eigenlijk gezelschap wil. De preview is gratis. Wie is jouw "gewoon een vriend"?',
         k='Tutti pensano che stiate insieme', kn='Iedereen denkt dat jullie samen zijn',
         d='Nove anni di messaggi, un rapporto onesto.', dn='Negen jaar berichten, één eerlijk rapport.'),
 3: dict(naam='calcetto', bron='library-ID 4154571201510134, rang 21 in Italië (één beeld, groepschat)',
         p='Undici anni di gruppo del calcetto. Ale ha caricato tutta la chat su Ollie. Risultato: un rapporto su di loro, e il gruppo non si è ancora ripreso.\n🏆 Chi è chi nel gruppo\n😂 Le battute di sempre, spiegate\n🍕 Le cene mai organizzate\nGigi è diventato «il mister». Chi è il mister del tuo gruppo?',
         pn='Elf jaar groepschat van het zaalvoetbal. Ale heeft de hele chat bij Ollie geüpload. Resultaat: een rapport over hen, en de groep is er nog niet van bekomen.\n🏆 Wie wie is in de groep\n😂 De vaste grappen, uitgelegd\n🍕 De etentjes die er nooit kwamen\nGigi werd "de trainer". Wie is de trainer van jouw groep?',
         k='Il gruppo del calcetto, letto tutto', kn='De voetbalgroep, helemaal gelezen',
         d='Undici anni di gruppo, zero pietà.', dn='Elf jaar groepschat, geen genade.'),
}

# =====================================================================
def build():
    ads = {1: [], 2: [], 3: []}   # lijst van (bestandsnaam, html)
    ads[1].append(('IT_1_compleanno_k01', cover(*A1_COVER)))
    for i, rows in enumerate(A1):
        ads[1].append((f'IT_1_compleanno_k{i + 2:02d}', light('Marti', 'M', 'linear-gradient(160deg,#F0A35E,#D9603F)', rows)))
    ads[1].append(('IT_1_compleanno_k09', labels(*A1_END)))
    for i, rows in enumerate(A2):
        ads[2].append((f'IT_2_stampante_k{i + 1:02d}', light('Ila', 'I', 'linear-gradient(160deg,#9B8CF2,#5C4BC9)', rows)))
    ads[3].append(('IT_3_calcetto', group(A3['title'], A3['members'], A3['own'], A3['reacts'], A3['replies'])))
    return ads

def rows_md(rows, me, them):
    o = []
    for r in rows:
        who = {'me': me, 'them': them, 'day': 'datumlabel', 'fw': f'{me} (doorgestuurd blok, kopje "{RL}" / "{RLN}"; geel = tussen **)', 'rc': f'{me} (schermafbeelding rapport, label "{RT}" / "Ollie\'s rapport")'}[r[0]]
        t = f' [{r[2]}]' if r[2] else ''
        b = lambda s: re.sub(r'\[\[(.+?)\]\]', r'**\1**', s)
        o.append(f'- {who}{t}: {b(r[1])}\n  - NL: {b(r[3])}')
    return '\n'.join(o)

def tekst_md():
    m = ['# Italië (IT): alle tekst in beeld, met Nederlandse vertaling (25-12-2026)', '',
         'Gemaakt met generators/landen_2026-12-25/it/gen.py. Vorm naar de top 3 van de bron in Italië; alle zinnen, namen en getallen zelf opnieuw geschreven. Vaste tekst in elke chatkop: naam van het contact en "online". Boven elk doorgestuurd blok staat "↪ Inoltrato" (NL: Doorgestuurd).', '']
    def meta(n):
        x = META[n]; w = len(x['p'].split())
        return [f'**Tekst boven de ad** ({w} woorden):', '', '> ' + x['p'].replace('\n', '\n> '), '', 'NL: ' + x['pn'].replace('\n', ' / '), '',
                f'**Kop:** {x["k"]}  ', f'NL: {x["kn"]}', '', f'**Beschrijving:** {x["d"]}  ', f'NL: {x["dn"]}', '']
    m += ['## Ad 1: IT_1_compleanno (carrousel, 9 kaarten)', '', f'Bron: {META[1]["bron"]}.', '',
          'Omgebouwd vanwege regel 3: in de bron vraagt zij het aan de AI en antwoordt die live. Hier appt zij (Elena) met haar vriendin Marti en stuurt ze stukken uit haar rapport door (zwarte blokken). De vragen van de bron komen nu van de vriendin of van haarzelf; inhoud en volgorde zijn gelijk. De rapporttitel staat als schermafbeelding in beeld (regel 4), niet als link.', '']
    m += ['### Kaart 1 (IT_1_compleanno_k01.jpg): foto-omslag', '']
    its = A1_COVER[0] + [A1_COVER[1], A1_COVER[2]]
    m += [f'- {a.upper() if i < 4 else a}\n  - NL: {b}' for i, (a, b) in enumerate(zip(its, A1_COVER_NL))] + ['']
    for i, rows in enumerate(A1):
        m += [f'### Kaart {i + 2} (IT_1_compleanno_k{i + 2:02d}.jpg): chat met Marti', '', rows_md(rows, 'Zij (Elena, groen)', 'Marti (wit)'), '']
    m += ['### Kaart 9 (IT_1_compleanno_k09.jpg): slotkaart met labels', '', f'- Kop: {A1_END[0].upper()}\n  - NL: {A1_END_NL[0]}']
    m += [f'- Label: {a}\n  - NL: {b}' for a, b in zip(A1_END[1], A1_END_NL[1])] + [f'- {A1_END[2]}', ''] + meta(1)
    m += ['## Ad 2: IT_2_stampante (carrousel, 8 kaarten)', '', f'Bron: {META[2]["bron"]}.', '',
          'Omgebouwd vanwege regel 4: het linkvoorbeeld is een doorgestuurde schermafbeelding van het rapport geworden. Omdat zij het rapport dus niet zelf kan openen, stuurt hij haar de stukken door en vraagt zij "is er nog meer?" in plaats van naar een pagina te verwijzen; de slotgrap gaat over "augustus" in plaats van over een paginanummer.', '']
    for i, rows in enumerate(A2):
        m += [f'### Kaart {i + 1} (IT_2_stampante_k{i + 1:02d}.jpg): chat met Ila', '', rows_md(rows, 'Hij (Matteo, groen)', 'Ila (wit)'), '']
    m += meta(2)
    m += ['## Ad 3: IT_3_calcetto (één beeld)', '', f'Bron: {META[3]["bron"]}.', '',
          'Omgebouwd vanwege regel 4: "open de link" is "ik stuur jullie de screenshots" geworden.', '', '### Beeld (IT_3_calcetto.jpg): groepschat', '',
          f'- Groepsnaam: {A3["title"]}\n  - NL: {A3_NL["title"]}', f'- Leden: {A3["members"]}\n  - NL: {A3_NL["members"]}',
          f'- Eigen bericht [{A3["own"][1]}]: {A3["own"][0]}\n  - NL: {A3_NL["own"]}', f'- Reacties onder het bericht: {A3["reacts"][0]} {A3["reacts"][1]}']
    m += [f'- {r[0]} [{r[3]}]: {r[2]}\n  - NL: {n}' for r, n in zip(A3['replies'], A3_NL['replies'])] + [''] + meta(3)
    open(os.path.join(DEST, 'tekst.md'), 'w').write('\n'.join(m))

async def main():
    ads = build()
    async with async_playwright() as pw:
        br = await pw.chromium.launch()
        for n, cards in ads.items():
            for nm, h in cards:
                p = await br.new_page(viewport=dict(width=1080, height=1350)); f = f'{OUT}/{nm}.html'; open(f, 'w').write(h)
                await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
                info = await p.evaluate("""(()=>{const t=document.getElementById('th');const b=t?Math.round(Math.max(...[...t.querySelectorAll('*')].map(e=>e.getBoundingClientRect().bottom))):0;
                  const r=Math.round(Math.max(...[...document.querySelectorAll('body *')].map(e=>e.getBoundingClientRect().right)));
                  const fs=Math.min(...[...document.querySelectorAll('body *')].filter(e=>[...e.childNodes].some(c=>c.nodeType==3&&c.textContent.trim())).map(e=>parseFloat(getComputedStyle(e).fontSize)));
                  const inp=document.querySelector('.inp');return [b,inp?Math.round(inp.getBoundingClientRect().top):1350,r,fs]})()""")
                Image.open(io.BytesIO(await p.screenshot())).convert('RGB').save(os.path.join(DEST, nm + '.jpg'), quality=92); await p.close()
                warn = ('  << TE HOOG' if info[0] > info[1] - 14 else '') + ('  << TE BREED' if info[2] > 1080 else '') + ('  << TEKST < 28px' if info[3] < 28 else '')
                print(nm, 'onderkant', info[0], 'van', info[1], 'kleinste tekst', info[3], warn)
        await br.close()
    for n, cards in ads.items():      # contactblad per ad
        pad = 10; im = Image.new('RGB', (pad + (432 + pad) * len(cards), 540 + 2 * pad), '#111')
        for i, (nm, _) in enumerate(cards):
            im.paste(Image.open(os.path.join(DEST, nm + '.jpg')).resize((432, 540), Image.LANCZOS), (pad + i * (432 + pad), pad))
        im.save(os.path.join(DEST, f'overzicht_{n}.jpg'), quality=88)
    tekst_md()
    for n in META: print('ad', n, 'tekst boven de ad:', len(META[n]['p'].split()), 'woorden; kop:', len(META[n]['k'].split()), 'woorden')

asyncio.run(main())

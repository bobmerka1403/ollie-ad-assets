# Landen-reeks 25-12-2026, markt IL (Israël, Hebreeuws, rechts naar links). Drie ads naar vorm van de top 3 statics
# van de bron in Israël (concurrenten/brandon-statics-IL-top3-2026-12-25/), tekst, namen en getallen zelf opnieuw geschreven.
#  1 mishpacha : één beeld, familie-groepschat (bron library-ID 3036881063358079). "Open de link" -> "ik stuur jullie schermafbeeldingen".
#  2 prida     : carrousel 7 kaarten, chat tussen twee exen (bron 1161155660001860). Linkvoorbeeld -> schermafbeelding van de
#                rapporttitel; zij opent niets zelf, hij stuurt alle stukken door.
#  3 lisbon    : carrousel 10 kaarten: foto-omslag, 6 rapportpagina's, 2 chatkaarten, slotkaart met labels (bron 2260651805329663).
#                Linkvoorbeeld -> schermafbeelding van de rapporttitel plus één doorgestuurd stuk.
# Foto's in img/ zijn gemaakt met Higgsfield generate_image (4:5, verzonnen volwassenen, geen tekst). Lettertype: Heebo (OFL, in fonts/).
# Draaien: python3 gen.py  -> landen/2026-12-25/IL/ (beelden, overzichten, tekst.md) en landen/per_land/Israel/ + "_teksten en overzichten".
import os, io, re, html, asyncio, shutil
from PIL import Image
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
DEST = os.path.join(REPO, 'landen', '2026-12-25', 'IL'); os.makedirs(DEST, exist_ok=True)
PL_DIR = os.path.join(REPO, 'landen', 'per_land', 'Israel'); os.makedirs(PL_DIR, exist_ok=True)
TO_DIR = os.path.join(REPO, 'landen', 'per_land', '_teksten en overzichten')
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
IMG = 'file://' + os.path.join(HERE, 'img'); FNT = 'file://' + os.path.join(HERE, 'fonts')
E = lambda s: html.escape(s, quote=False)
def MK(s): return re.sub(r'\[\[(.+?)\]\]', r'<mark>\1</mark>', E(s))      # [[...]] = geel gemarkeerd
def BD(s): return re.sub(r'\[\[(.+?)\]\]', r'**\1**', s)

FACES = ''.join(f"@font-face{{font-family:'HeeboL';font-weight:{w};src:url('{FNT}/heebo-latin-{w}-normal.woff2')}}"
                f"@font-face{{font-family:'HeeboH';font-weight:{w};src:url('{FNT}/heebo-hebrew-{w}-normal.woff2')}}" for w in (400, 500, 600, 700, 800, 900))
BASE = FACES + """*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;direction:rtl;font-family:'HeeboL','HeeboH','Noto Color Emoji',sans-serif}
.ol{position:relative;display:inline-block;width:64px;height:64px;border-radius:50%;background:#fff;flex:none}
.ol:before,.ol:after{content:'';position:absolute;top:32%;width:13%;height:30%;border-radius:50%;background:#17181C}.ol:before{left:31%}.ol:after{right:31%}
.ol i{position:absolute;top:60%;width:17%;height:11%;border-radius:50%;background:#FFB3C7;margin:0;float:none}.ol i:first-child{left:13%}.ol i:last-child{right:13%}
.bk{width:92px;height:92px;border-radius:50%;background:#fff;display:grid;place-items:center;box-shadow:0 1px 3px rgba(0,0,0,.14);flex:none}
.bk:before{content:'';width:24px;height:24px;border-right:6px solid #111;border-top:6px solid #111;transform:rotate(45deg);margin-right:10px}
.pill{margin-inline-start:auto;height:92px;border-radius:46px;background:#fff;display:flex;align-items:center;gap:40px;padding:0 34px;box-shadow:0 1px 3px rgba(0,0,0,.14)}
.pill svg{display:block;flex:none}
#th{zoom:/*Z*/1}
mark{background:#FFE14D;color:#111;padding:1px 6px;border-radius:5px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
"""
OLLIE = '<span class="ol"><i></i><i></i></span>'
ARR = '<svg width="30" height="26" viewBox="0 0 30 26" fill="#8A9197" style="display:inline-block;vertical-align:-3px;margin-left:10px"><path d="M13 1L1 12l12 11v-7c8 0 13 2 16 9-1-11-6-17-16-18z"/></svg>'
CAM = '<svg width="62" height="44" viewBox="0 0 62 44" fill="none" stroke="#111" stroke-width="5" stroke-linejoin="round"><rect x="3" y="5" width="36" height="34" rx="9"/><path d="M39 17l19-10v30l-19-10z"/></svg>'
TEL = '<svg width="46" height="46" viewBox="0 0 24 24" fill="none" stroke="#111" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 3.5h3.2l1.6 4.2-2.1 1.4a12 12 0 0 0 7.2 7.2l1.4-2.1 4.2 1.6V19a2 2 0 0 1-2.2 2A17.5 17.5 0 0 1 3 5.7 2 2 0 0 1 5 3.5z"/></svg>'
def doc(css, body): return f'<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>{BASE}{css}</style></head><body>{body}</body></html>'

# ---------------- lichte chat, één op één, rechts naar links: eigen berichten (groen) links, de ander (wit) rechts ----------------
LIGHT = """
body{background:#EFE7DE;position:relative}
.top{height:150px;display:flex;align-items:center;padding:0 30px;gap:22px}
.av{width:96px;height:96px;border-radius:50%;color:#fff;font-size:44px;font-weight:600;display:grid;place-items:center;flex:none}
.nm{color:#111;font-size:42px;font-weight:600;line-height:1.15}.nm small{display:block;color:#6B7278;font-size:28px;font-weight:400;margin-top:2px}
.th{padding:14px 30px 0;display:flex;flex-direction:column;gap:11px}
.day{align-self:center;background:#fff;color:#5B6368;font-size:28px;padding:8px 26px;border-radius:14px;margin-bottom:8px}
.b{font-size:42px;line-height:1.3;padding:15px 24px 13px;border-radius:22px;max-width:80%;color:#111;box-shadow:0 1px 1px rgba(0,0,0,.13)}
.b>i{font-style:normal;color:#6B7278;font-size:28px;margin-right:22px;float:left;margin-top:15px;white-space:nowrap;direction:ltr}
.me{align-self:flex-end;background:#D9FDD3;border-bottom-left-radius:5px}
.tk:before{content:"✓✓ ";color:#34A7E8;letter-spacing:-7px;margin-right:9px}
.th_{align-self:flex-start;background:#fff;border-bottom-right-radius:5px}
.fw,.rc{width:92%;border-radius:22px;padding:9px 9px 10px;box-shadow:0 1px 1px rgba(0,0,0,.13)}
.fw.me,.rc.me{align-self:flex-end;background:#D9FDD3;border-bottom-left-radius:5px}
.fw.th_,.rc.th_{align-self:flex-start;background:#fff;border-bottom-right-radius:5px}
.fl{font-size:28px;font-style:italic;color:#5B6368;padding:2px 12px 8px}
.fw .k{background:#0C0C0E;color:#fff;border-radius:14px;padding:26px 30px;font-size:39px;line-height:1.36;font-weight:500}
.fw .k>b{display:block;color:#9A9CA4;font-size:28px;font-weight:700;margin-bottom:10px}
.fw>i,.rc>i{font-style:normal;color:#6B7278;font-size:28px;display:block;text-align:left;padding:6px 10px 0;direction:ltr}
.rc .k{background:#0C0C0E;color:#fff;border-radius:14px;padding:30px 30px 36px}
.rc .h{display:flex;align-items:center;gap:18px;font-size:30px;font-weight:600;color:#C9CBD2}
.rc .t{font-size:47px;line-height:1.2;font-weight:800;margin-top:22px}
"""

def light(name, initial, avbg, rows):
    h = ''
    for r in rows:
        k = r[0]
        if k in ('me', 'them'):
            h += f'<div class="b {"me" if k == "me" else "th_"}">{E(r[1])}<i class="{"tk" if k == "me" else ""}">{r[2]}</i></div>'
        elif k == 'day':
            h += f'<div class="day">{E(r[1])}</div>'
        elif k in ('fwme', 'fwthem'):     # doorgestuurd zwart tekstblok uit het rapport
            c = 'me' if k == 'fwme' else 'th_'
            h += f'<div class="fw {c}"><div class="fl">{ARR}{FW}</div><div class="k"><b>{E(RL)}</b>{MK(r[1])}</div><i class="{"tk" if c == "me" else ""}">{r[2]}</i></div>'
        elif k in ('rcme', 'rcthem'):     # schermafbeelding van de rapporttitel (geen deellink)
            c = 'me' if k == 'rcme' else 'th_'
            h += f'<div class="rc {c}"><div class="k"><div class="h">{OLLIE}<span>{E(RT)}</span></div><div class="t">{E(r[1])}</div></div><i class="{"tk" if c == "me" else ""}">{r[2]}</i></div>'
    top = f'<div class="top"><div class="bk"></div><div class="av" style="background:{avbg}">{E(initial)}</div><div class="nm">{E(name)}<small>{E(ONLINE)}</small></div><div class="pill">{CAM}{TEL}</div></div>'
    return doc(LIGHT, top + f'<div class="th" id="th">{h}</div>')

# ---------------- foto-omslag ----------------
def cover(lines, blue, swipe):
    css = f"""body{{background:#000 url('{IMG}/cover.jpg') center/cover;position:relative;color:#fff}}
.g{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 0,rgba(0,0,0,0) 640px,rgba(4,8,18,.82) 880px,rgba(4,8,18,.97) 1350px)}}
h1{{position:absolute;left:40px;right:40px;bottom:132px;font-weight:900;font-size:92px;line-height:1.1;text-align:center}}
h1 span,h1 em{{display:block;white-space:nowrap}}h1 em{{font-style:normal;color:#5AA9FF}}
.s{{position:absolute;left:0;right:0;bottom:52px;text-align:center;font-size:32px;font-weight:700}}"""
    return doc(css, '<div class="g"></div><h1 id="th">' + ''.join(f'<span>{E(l)}</span>' for l in lines) + f'<em>{E(blue)}</em></h1><div class="s">{E(swipe)}</div>')

# ---------------- rapportpagina (zwart) ----------------
def page(title, parts):
    css = """body{background:#0D0D0F;color:#E6E6EA;padding:74px 62px 0}
h1{color:#fff;font-weight:800;font-size:66px;line-height:1.14;margin-bottom:8px}
p{font-size:38px;line-height:1.5;margin-top:32px}
.q{display:table;font-size:35px;line-height:1.3;padding:14px 26px;border-radius:22px;margin-top:16px;color:#111}
.q.h{background:#fff;border-bottom-right-radius:5px}.q.s{background:#D9FDD3;border-bottom-left-radius:5px;margin-right:auto}
.q+p{margin-top:34px}p+.q{margin-top:26px}"""
    h = f'<h1>{E(title)}</h1>'
    for kind, he, _ in parts:
        h += f'<p>{E(he)}</p>' if kind == 'p' else f'<div class="q {"h" if kind == "his" else "s"}">{E(he)}</div>'
    return doc(css, f'<div id="th">{h}</div>')

# ---------------- slotkaart met labels ----------------
def labels(head, blue, tags, domain):
    cols = ['#fff', '#2F8BFF', '#2A2C33']; fg = ['#111', '#fff', '#fff']; rot = [-4, 3, -2, 5, -3, 2, 4, -5, 3, -2, 2, -4]
    t = ''.join(f'<span style="background:{cols[i % 3]};color:{fg[i % 3]};transform:rotate({rot[i]}deg)">{E(x)}</span>' for i, (x, _) in enumerate(tags))
    css = """body{background:#000;color:#fff;padding:80px 50px 0;text-align:center;position:relative}
h1{font-weight:900;font-size:90px;line-height:1.12}h1 em{font-style:normal;color:#5AA9FF;display:block}
.t{margin-top:48px;display:flex;flex-wrap:wrap;gap:26px 20px;justify-content:center}
.t span{font-size:42px;font-weight:800;padding:15px 30px;border-radius:40px;display:inline-block}
.f{position:absolute;left:0;right:0;bottom:66px;display:flex;justify-content:center;align-items:center;gap:20px;font-size:40px;font-weight:700;direction:ltr}"""
    return doc(css, f'<h1>{E(head)}<em>{E(blue)}</em></h1><div class="t" id="th">{t}</div><div class="f">{OLLIE}<span>{E(domain)}</span></div>')

# ---------------- groepschat op foto (ad 1) ----------------
def group(a):
    css = f"""body{{background:#333 url('{IMG}/shkia.jpg') center/cover;position:relative}}
.v{{position:absolute;inset:0;background:rgba(255,255,255,.10)}}
.top{{position:relative;height:190px;display:flex;align-items:center;padding:0 30px;gap:24px;background:linear-gradient(180deg,rgba(255,255,255,.62),rgba(255,255,255,.34))}}
.ga{{width:108px;height:108px;border-radius:50%;background:linear-gradient(160deg,#F5C16C,#E0823C);display:grid;place-items:center;font-size:58px;flex:none}}
.nm{{color:#111;font-size:48px;font-weight:700;line-height:1.15}}.nm small{{display:block;color:#33383C;font-size:31px;font-weight:400;margin-top:4px}}
.th{{position:relative;padding:26px 30px 0;display:flex;flex-direction:column}}
.me{{align-self:flex-end;background:#1F4A3C;color:#F3F6F4;border-radius:30px;border-bottom-left-radius:6px;padding:26px 34px 20px;font-size:50px;line-height:1.3;max-width:880px;box-shadow:0 2px 4px rgba(0,0,0,.2)}}
.me i,.o i{{font-style:normal;font-size:30px;float:left;margin:24px 22px 0 0;white-space:nowrap;direction:ltr}}
.me i{{color:#B9D3CA}}.me i:before{{content:"✓✓ ";color:#63C5F2;letter-spacing:-7px;margin-right:9px}}
.re{{align-self:flex-end;margin:-16px 0 0 26px;background:#fff;border-radius:40px;padding:8px 22px;font-size:36px;color:#333;position:relative;display:flex;gap:8px;align-items:center;box-shadow:0 2px 4px rgba(0,0,0,.2);direction:ltr}}
.re b{{font-size:30px;font-weight:500;margin-right:8px}}
.r{{display:flex;align-items:flex-end;gap:16px;margin-top:30px}}
.pa{{width:80px;height:80px;border-radius:50%;display:grid;place-items:center;color:#fff;font-size:36px;font-weight:700;flex:none;border:3px solid rgba(255,255,255,.7)}}
.o{{background:#fff;color:#111;border-radius:30px;border-bottom-right-radius:6px;padding:20px 32px 18px;font-size:50px;line-height:1.28;max-width:860px;box-shadow:0 2px 4px rgba(0,0,0,.2)}}
.o b{{display:block;font-size:36px;font-weight:700;margin-bottom:4px}}.o i{{color:#6B7278}}"""
    top = f'<div class="top"><div class="bk"></div><div class="ga">{a["icon"]}</div><div class="nm">{E(a["title"])}<small>{E(a["members"])}</small></div><div class="pill">{CAM}</div></div>'
    h = f'<div class="me">{E(a["own"][0])}<i>{a["own"][1]}</i></div><div class="re"><b>{a["reacts"][1]}</b>{a["reacts"][0]}</div>'
    for n, col, txt, t, _ in a['replies']:
        h += f'<div class="r"><div class="pa" style="background:{col}">{E(n[0])}</div><div class="o"><b style="color:{col}">{E(n)}</b>{E(txt)}<i>{t}</i></div></div>'
    return doc(css, '<div class="v"></div>' + top + f'<div class="th" id="th">{h}</div>')

# =====================================================================
# TEKST. Rij: (soort, Hebreeuws, tijd, Nederlands).  [[...]] = geel gemarkeerd.
# =====================================================================
RL = 'מתוך הדוח שלך'; RLN = 'Uit je rapport'
RT = 'הדוח של Ollie'; RTN = 'Het rapport van Ollie'
FW = 'הועברה'; FWN = 'Doorgestuurd'
ONLINE = 'מחובר'; ONLINEN = 'online'
DAY = ('day', 'היום', '', 'Vandaag')

# ---------- AD 1: mishpacha (familiegroep) ----------
A1 = dict(icon='🏠', title='המשפוחה', members='דנה, תמר, עידן, אני',
          own=('👆 נתתי את קבוצת המשפחה ל־Ollie, זה AI. הוא קרא את כל ההודעות מ־2018 וכתב עלינו דוח שלם. שולח לכם צילומי מסך 😂', '20:14'),
          reacts=('🔥😂❤️👏', '3'),
          replies=[('תמר', '#1FA855', 'אבא אתה אלוף 😂', '20:17', 'papa je bent een held 😂'),
                   ('עידן', '#7A5AF8', '״שולח תמונות של השקיעה גם כשאף אחד לא ביקש״ 😂', '20:18', '"stuurt foto\'s van de zonsondergang, ook als niemand erom vroeg" 😂'),
                   ('דנה', '#E0662B', 'מקריאים את זה בארוחת שישי ❤️', '20:19', 'dit lezen we voor bij het vrijdagavondeten ❤️')])
A1_NL = dict(title='De familie (in spreektaal, "de fam")', members='Dana, Tamar, Idan, ik',
             own='👆 ik heb de familiegroep aan Ollie gegeven, dat is een AI. Hij heeft alle berichten sinds 2018 gelezen en een heel rapport over ons geschreven. Ik stuur jullie schermafbeeldingen 😂')

# ---------- AD 2: prida (twee exen) ----------
A2_TITLE = ('תשע פרידות, קפוצ׳ון אחד ו״תשכח ממני״ מספר 27', 'Negen breuken, één hoodie en "vergeet me maar" nummer 27')
A2 = [
 [DAY,
  ('me', 'מחקתי אותך מהאינסטגרם ומהטיקטוק, ויצאתי מהפלייליסט שלנו. בוואטסאפ אני חוסמת אותך עוד שנייה', '22:41', 'ik heb je verwijderd van instagram en tiktok, en ik ben uit onze playlist gestapt. op whatsapp blokkeer ik je over een seconde'),
  ('them', 'למה עוד שנייה', '22:42', 'waarom over een seconde'),
  ('me', 'שתספיק לקרוא את זה', '22:42', 'zodat je dit nog kunt lezen'),
  ('them', 'סבבה', '22:43', 'prima'),
  ('them', 'רגע, לפני שאת חוסמת. עשיתי משהו שלשום בלילה. העליתי את כל הצ׳אט שלנו ל־Ollie', '22:45', 'wacht, voor je blokkeert. ik heb eergisternacht iets gedaan. ik heb onze hele chat geüpload bij Ollie'),
  ('me', 'מה זה Ollie', '22:45', 'wat is Ollie')],
 [('them', 'AI. מייצאים את כל הצ׳אט מהוואטסאפ, שלוש שנים, והוא קורא כל הודעה וכותב דוח על מה שבאמת היה. רציתי לשמוע מישהו שלא מכיר אף אחד מאיתנו', '22:46', 'AI. je exporteert de hele chat uit whatsapp, drie jaar, en hij leest elk bericht en schrijft een rapport over wat er echt was. ik wilde iemand horen die geen van ons beiden kent'),
  ('me', 'ומה, יצא שאני הדרמטית', '22:47', 'en wat, kwam eruit dat ik de dramatische ben'),
  ('them', 'אני יצאתי יותר גרוע ממך', '22:47', 'ik kwam er slechter uit dan jij'),
  ('them', 'שולח לך צילום מסך של הכותרת', '22:48', 'ik stuur je een schermafbeelding van de titel'),
  ('rcthem', A2_TITLE[0], '22:48', A2_TITLE[1])],
 [('me', 'אני לא קוראת את זה', '22:49', 'ik ga dit niet lezen'),
  ('them', 'אז רק קטע אחד', '22:50', 'dan alleen één stukje'),
  ('fwthem', 'נפרדתם תשע פעמים. הפרידה הארוכה ביותר נמשכה שלושה שבועות. הקצרה ביותר, חמישים דקות. [[בכל תשע הפעמים, מי שכתב ראשון אחרי הפרידה לא כתב ״סליחה״. הוא כתב ״אכלת משהו?⁠״]]', '22:52', 'Jullie zijn negen keer uit elkaar gegaan. De langste breuk duurde drie weken. De kortste vijftig minuten. [[Alle negen keer schreef degene die na de breuk als eerste iets stuurde geen "sorry". Die schreef "heb je al iets gegeten?"]]'),
  ('me', 'החמישים דקות זה רק כי השארתי אצלך את הקפוצ׳ון', '22:55', 'die vijftig minuten was alleen omdat ik mijn hoodie bij jou had laten liggen')],
 [('me', 'טוב. תשלח עוד אחד', '23:04', 'oké. stuur er nog één'),
  ('fwthem', 'ב־14 ביולי היא כותבת לו: ״חשבתי עליך היום.״ הוא עונה: [[״מה קרה, נגמרו לך הסדרות?״]] ארבע דקות אחר כך היא כותבת ״סתם, עזוב״. הקריאה שלי: זה לא היה סתם, והוא ידע.', '23:06', 'Op 14 juli schrijft zij hem: "ik dacht vandaag aan je." Hij antwoordt: [["wat is er, zijn je series op?"]] Vier minuten later schrijft zij "laat maar, zomaar". Hoe ik het lees: het was niet zomaar, en hij wist dat.'),
  ('me', 'ידעת?', '23:07', 'wist je dat?'),
  ('them', 'ידעתי', '23:07', 'ik wist het'),
  ('me', 'אז למה ענית ככה', '23:08', 'waarom antwoordde je dan zo'),
  ('them', 'נלחצתי', '23:09', 'ik raakte in paniek')],
 [('fwthem', 'היא כתבה לו ״תשכח ממני״ 27 פעמים. ב־22 מהן, ההודעה הבאה בצ׳אט היא שלה. [[בממוצע אחרי שעה וארבעים.]] היא לא סוגרת את הדלת. היא משאירה סדק, לבדוק אם הוא בא.', '23:12', 'Zij schreef hem 27 keer "vergeet me maar". Bij 22 daarvan is het volgende bericht in de chat van haar. [[Gemiddeld na een uur en veertig minuten.]] Ze doet de deur niet dicht. Ze laat hem op een kier, om te zien of hij komt.'),
  ('me', 'זה לא נכון', '23:13', 'dat is niet waar'),
  ('me', 'טוב אולי קצת', '23:14', 'oké misschien een beetje'),
  ('me', 'ומה כתוב שם עליך', '23:14', 'en wat staat er over jou')],
 [('fwthem', 'הוא משחק את הרגוע, זה ש״לא עושה סיפור״. אבל בערב פורים, כשהיא יצאה עם חברות, הוא שלח [[״מי זה לידך בסטורי״]] חמש פעמים בין 00:40 ל־01:05. זה היה אח שלה.', '23:17', 'Hij speelt de kalme, degene die "er geen punt van maakt". Maar op de avond van Poerim, toen zij met vriendinnen uit was, stuurde hij vijf keer [["wie staat er naast je in je story"]] tussen 00:40 en 01:05. Het was haar broer.'),
  ('them', 'הוא לא דומה לך בכלל', '23:18', 'hij lijkt totaal niet op jou'),
  ('me', 'הוא בכיתה י״א', '23:18', 'hij zit in de vijfde klas (16 jaar)'),
  ('fwthem', 'ההימור שלי: אף אחד מכם לא רוצה שזה ייגמר, ואף אחד לא מוכן להיות הראשון שאומר את זה. [[בשלוש שנים, ״בוא נחזור״ לא נכתב אפילו פעם אחת.]] ״השארתי אצלך משהו״ נכתב 38 פעמים.', '23:23', 'Mijn gok: geen van jullie wil dat dit ophoudt, en geen van jullie wil de eerste zijn die het zegt. [[In drie jaar is "laten we weer samen zijn" niet één keer geschreven.]] "Ik heb iets bij je laten liggen" is 38 keer geschreven.')],
 [('me', 'אני באמת משאירה אצלך דברים', '23:25', 'ik laat echt dingen bij je liggen'),
  ('them', 'בכוונה', '23:25', 'expres'),
  ('me', 'ברור', '23:26', 'tuurlijk'),
  ('them', 'אז את חוסמת?', '23:40', 'dus ga je blokkeren?'),
  ('me', 'עוד שנייה', '23:40', 'over een seconde'),
  ('them', 'זה מה שכתבת לפני שעה', '23:41', 'dat schreef je een uur geleden ook'),
  ('me', 'אני באמצע לקרוא', '23:42', 'ik ben nog aan het lezen')],
]

# ---------- AD 3: lisbon (rapport over zeven jaar) ----------
A3_TITLE = ('שבע שנים, טיסה אחת לליסבון והשקר שחיכה עד שנחתת', 'Zeven jaar, één vlucht naar Lissabon en de leugen die wachtte tot je geland was')
A3_COVER = (['היא סיפרה שבגדה.', 'הוא ענה: ״גם אני״.', 'ואז Ollie קרא'], '7 שנים של הודעות', 'החליקו להמשך')
A3_COVER_NL = ['Zij vertelde dat ze was vreemdgegaan.', 'Hij antwoordde: "ik ook".', 'En toen las Ollie', '7 jaar aan berichten', 'veeg om verder te gaan']
A3_PAGES = [
 (A3_TITLE, [
  ('p', 'היי מאיה, כאן Ollie. קראתי את כל 16,480 ההודעות בינך לבין יונתן. שבע שנים, שמתחילות בשני סטודנטים בשנה א׳ שמתווכחים אם חומוס בשתים־עשרה בלילה נחשב ארוחת ערב.', 'Hoi Maya, Ollie hier. Ik heb alle 16.480 berichten tussen jou en Yonatan gelezen. Zeven jaar, die beginnen met twee eerstejaarsstudenten die ruziën of hummus om twaalf uur \'s nachts als avondeten telt.'),
  ('p', 'לא רק יצאתם. התבגרתם אחד על השני: תקופות מבחנים, עבודה ראשונה, דירה ראשונה. כמעט כל ״פעם ראשונה״ שלך קשורה בו.', 'Jullie hadden niet alleen verkering. Jullie zijn aan elkaar volwassen geworden: tentamenperiodes, eerste baan, eerste woning. Bijna elke "eerste keer" van jou is met hem verbonden.'),
  ('p', 'אם את תוהה למה זה עדיין לא מרגיש סגור: כדי לענות, אני צריך להחזיר אותך ללילה אחד בינואר 2025. את יודעת איזה.', 'Als je je afvraagt waarom het nog steeds niet afgesloten voelt: om dat te beantwoorden moet ik je terugbrengen naar één nacht in januari 2025. Je weet welke.')]),
 (('הלילה שבו ״התאזנתם״', 'De nacht waarin jullie "quitte kwamen te staan"'), [
  ('p', '19 בינואר 2025. סיפרת לו מה קרה עם עידו בסוף השבוע באילת. לא ייפית ולא ביקשת שיסלח. כתבת ״לא מגיע לי שתישאר איתי אחרי זה״. כתבת שאת יוצאת מהדירה.', '19 januari 2025. Je vertelde hem wat er met Ido was gebeurd in het weekend in Eilat. Je maakte het niet mooier en je vroeg niet om vergeving. Je schreef "ik verdien het niet dat je hierna bij me blijft". Je schreef dat je het huis uit ging.'),
  ('p', 'ארבע־עשרה דקות אחר כך, פתאום גם ליונתן היה וידוי. הקיץ שלפני. מישהי ממסיבת יום ההולדת של השותף שלו.', 'Veertien minuten later had Yonatan ineens ook een bekentenis. De zomer ervoor. Iemand van het verjaardagsfeest van zijn huisgenoot.'),
  ('his', 'אז אנחנו תיקו', 'dan staan we quitte'),
  ('his', 'אף אחד לא זז מפה', 'niemand gaat hier weg'),
  ('p', 'נשארת. תזכרי את ארבע־עשרה הדקות האלה. אני עוד חוזר אליהן.', 'Je bleef. Onthoud die veertien minuten. Ik kom er nog op terug.')]),
 (('תשעה־עשר חודשים של החזרים', 'Negentien maanden terugbetalen'), [
  ('p', 'ה״תיקו״ לא מחק את האשמה. הוא רק עצר אותה במקום.', 'Dat "quitte" wiste de schuld niet uit. Het zette haar alleen stil.'),
  ('p', 'מאותו ינואר את מחזירה לו כסף על הכול. כל ארוחה, כל מונית, קפה קר ב־14 שקל, בדרך כלל עוד באותו ערב. שבעים ושלוש פעמים. את מחזירה לו שעון שהוא קנה לך ליום ההולדת. את מציעה לוותר על יום השנה: ״בוא לא נעשה מזה עניין השנה״.', 'Sinds die januari betaal je hem voor alles terug. Elk etentje, elke taxi, een ijskoffie van 14 sjekel, meestal nog dezelfde avond. Drieënzeventig keer. Je geeft hem een horloge terug dat hij voor je verjaardag had gekocht. Je stelt voor de jaardag over te slaan: "laten we er dit jaar geen ding van maken".'),
  ('p', 'לא התרחקת. כל דבר טוב שהוא נתן לך הרגיש לך כמו עוד שורה בחוב שאין לך איך לסגור.', 'Je nam geen afstand. Alles wat hij je aan goeds gaf voelde als nog een regel op een schuld die je niet kunt aflossen.'),
  ('p', 'שני אנשים שבגדו זה בזה היו אמורים להרגיש שווים. את לא הרגשת ככה אפילו יום אחד. לאורך חמשת אלפים הודעות ניסיתי להבין למה. ואז הגעתי לספטמבר.', 'Twee mensen die elkaar hebben bedrogen zouden zich gelijk moeten voelen. Jij voelde dat geen dag. Vijfduizend berichten lang probeerde ik te begrijpen waarom. Toen kwam ik bij september.')]),
 (('ההודעה שגרמה לי לעצור', 'Het bericht waardoor ik stopte met lezen'), [
  ('p', '3 בספטמבר 2026. הרגע נחתת בליסבון, בלי כרטיס חזור. ב־22:37 יונתן כתב לך:', '3 september 2026. Je bent net geland in Lissabon, zonder retourticket. Om 22:37 schreef Yonatan je:'),
  ('his', 'יש משהו שלא סיפרתי לך', 'er is iets wat ik je niet heb verteld'),
  ('his', 'לא בגדתי בך. אף פעם', 'ik ben niet vreemdgegaan. nooit'),
  ('his', 'המצאתי את זה באותו לילה, רק שלא תלכי', 'ik heb het die nacht verzonnen, alleen zodat je niet weg zou gaan'),
  ('p', 'ואת ענית:', 'En jij antwoordde:'),
  ('hers', 'נראה לי שידעתי', 'volgens mij wist ik het'),
  ('p', 'הייתי חייב לגלול בחזרה לארבע־עשרה הדקות ההן. לא הייתה אף אחת. תשעה־עשר חודשים החזרת חוב לגבר שלא היית חייבת לו כלום.', 'Ik moest terugscrollen naar die veertien minuten. Er was niemand. Negentien maanden lang heb je een schuld afbetaald aan een man aan wie je niets verschuldigd was.')]),
 (('למה דווקא בלילה הזה', 'Waarom juist deze nacht'), [
  ('p', 'למה להתוודות אחרי תשעה־עשר חודשים, דווקא בלילה שבו את נוחתת 4,000 קילומטר משם?', 'Waarom na negentien maanden bekennen, juist in de nacht waarin jij 4.000 kilometer verderop landt?'),
  ('p', 'הוא כותב שהוא רצה להיות ישר איתך. ההימור שלי אחר: אמת ששומרים כמעט שנתיים ומשחררים בלילה שהיא עוזבת היא לא מתנה.', 'Hij schrijft dat hij eerlijk tegen je wilde zijn. Mijn gok is een andere: een waarheid die je bijna twee jaar bewaart en loslaat in de nacht dat zij vertrekt, is geen cadeau.'),
  ('p', 'בינואר 2025 השקר דאג שלא תלכי. בספטמבר 2026 האמת דאגה שלא תלכי בלב שקט. הוא הוריד מעצמו את החצי שלו באשמה, והשאיר לך את כולה ליד מסוע המזוודות.', 'In januari 2025 zorgde de leugen ervoor dat je niet wegging. In september 2026 zorgde de waarheid ervoor dat je niet met een gerust hart wegging. Hij haalde zijn helft van de schuld van zich af en liet jou met alles achter bij de bagageband.'),
  ('p', 'מה היה מוכיח שאני טועה? אם הוא היה מספר לך בכל לילה אחר. היו לו כמעט שש מאות כאלה.', 'Wat zou bewijzen dat ik het mis heb? Als hij het je op welke andere nacht dan ook had verteld. Hij had er bijna zeshonderd.')]),
 (('מה כן היה אמיתי, ומה הייתי עושה במקומך', 'Wat wél echt was, en wat ik in jouw plaats zou doen'), [
  ('p', 'יונתן הוא לא האיש הרע בסיפור הזה. שבע שנים הוא כתב לך ״הגעת?״ כמעט כל לילה. הוא נהג שלוש שעות כדי לחכות לך מחוץ לאולם ביום של הבחינה הכי חשובה שלך. הוא שיקר כי לאבד אותך הפחיד אותו יותר מהשקר.', 'Yonatan is niet de slechterik in dit verhaal. Zeven jaar lang schreef hij je bijna elke nacht "ben je thuis?". Hij reed drie uur om buiten de zaal op je te wachten op de dag van je belangrijkste examen. Hij loog omdat jou kwijtraken hem banger maakte dan de leugen.'),
  ('p', 'אבל את סיפרת לו את האמת בלילה הכי קשה שלך, והוא ענה לך בסיפור. זה ההבדל ביניכם, ועל זה כל הדוח הזה.', 'Maar jij vertelde hem de waarheid in je zwaarste nacht, en hij antwoordde je met een verhaal. Dat is het verschil tussen jullie, en daar gaat dit hele rapport over.'),
  ('p', 'את האשמה שהוא שלח איתך לליסבון את לא חייבת לסחוב. תניחי אותה, מאיה. כבר שילמת. שבעים ושלוש פעמים.', 'De schuld die hij met je meestuurde naar Lissabon hoef je niet te dragen. Leg haar neer, Maya. Je hebt al betaald. Drieënzeventig keer.')]),
]
A3_CHAT = [
 [DAY,
  ('me', 'היי יונתן', '19:12', 'hoi Yonatan'),
  ('me', 'נתתי ל־Ollie לקרוא את הצ׳אט שלנו. את כל השבע שנים', '19:13', 'ik heb Ollie onze chat laten lezen. alle zeven jaar'),
  ('rcme', A3_TITLE[0], '19:14', A3_TITLE[1]),
  ('me', 'מעבירה לך את הסוף', '19:14', 'ik stuur je het einde door')],
 [('fwme', 'אבל את סיפרת לו את האמת בלילה הכי קשה שלך, והוא ענה לך בסיפור. [[זה ההבדל ביניכם, ועל זה כל הדוח הזה.]]', '19:15', 'Maar jij vertelde hem de waarheid in je zwaarste nacht, en hij antwoordde je met een verhaal. [[Dat is het verschil tussen jullie, en daar gaat dit hele rapport over.]]'),
  ('them', 'מאיה', '19:21', 'Maya'),
  ('them', 'וואו', '19:22', 'wow'),
  ('them', 'קראתי את זה ארבע פעמים', '19:26', 'ik heb dit vier keer gelezen'),
  ('them', 'אפשר להתקשר? הפעם לדבר על זה באמת', '19:27', 'mag ik bellen? dit keer om er echt over te praten')],
]
A3_END = ('מה Ollie היה חושב', 'על הצ׳אטים שלכם?',
          [('💑 הזוגיות שלכם', 'jullie relatie'), ('🎉 קבוצת החברים', 'de vriendengroep'), ('🏠 קבוצת המשפחה', 'de familiegroep'), ('🫠 המשהו הלא מוגדר', 'dat ongedefinieerde iets (situationship)'),
           ('🥀 האקס שלכם', 'jullie ex'), ('👀 הקראש שלכם', 'jullie crush'), ('🫶 החבר הכי טוב', 'de beste vriend'), ('📱 שלב ההיכרות', 'de kennismakingsfase'),
           ('✈️ זוגיות מרחוק', 'relatie op afstand'), ('💍 נשואים', 'getrouwd'), ('🦋 הקשר החדש', 'de nieuwe relatie'), ('🌀 זה מסובך', 'het is ingewikkeld')],
          'whatolliethinks.com')
A3_END_NL = 'Wat zou Ollie vinden van jullie chats?'

# ---------- tekst boven de ad / kop / beschrijving ----------
META = {
 1: dict(p='אבא העלה את קבוצת הוואטסאפ של המשפחה ל־Ollie, בינה מלאכותית שקוראת את כל הצ׳אט וכותבת עליו דוח.\n\n😂 מי תמיד כותב ראשון ״שבת שלום״\n🍲 מי מופיע רק כשכתוב ״אוכל״\n❤️ מי מחזיק את כולם ביחד\n\nקודם צוחקים. אחר כך קצת מתרגשים. התצוגה המקדימה בחינם.\n\nמי זה אצלכם?',
         pn='Papa heeft de WhatsApp-groep van de familie geüpload bij Ollie, een AI die de hele chat leest en er een rapport over schrijft. / 😂 Wie altijd als eerste "sjabbat sjalom" schrijft / 🍲 Wie alleen opduikt als er "eten" staat / ❤️ Wie iedereen bij elkaar houdt / Eerst lach je. Daarna raakt het je een beetje. De preview is gratis. / Wie is dat bij jullie?',
         k='אבא נתן ל־Ollie את קבוצת המשפחה', kn='Papa gaf Ollie de familiegroep',
         d='כל הקבוצה, מההודעה הראשונה. 4.7 כוכבים.', dn='De hele groep, vanaf het eerste bericht. 4,7 sterren.'),
 2: dict(p='נפרדתם תשע פעמים ואתם עדיין מתכתבים. לכל אחד מכם יש גרסה משלו.\n\nOllie הוא AI שקורא את כל הצ׳אט שהעליתם, מההודעה הראשונה, וכותב דוח על מה שהיה: מי כתב ראשון אחרי כל פרידה, ומה אף אחד מכם לא אמר.\n\nהוא לא בצד של אף אחד. התצוגה המקדימה בחינם.\n\nמה הוא היה מוצא אצלכם?',
         pn='Jullie zijn negen keer uit elkaar gegaan en appen nog steeds. Ieder van jullie heeft een eigen versie. / Ollie is een AI die de hele chat leest die je hebt geüpload, vanaf het eerste bericht, en een rapport schrijft over wat er was: wie na elke breuk als eerste schreef, en wat geen van jullie zei. / Hij staat aan niemands kant. De preview is gratis. / Wat zou hij bij jullie vinden?',
         k='נפרדתם שוב. Ollie קרא הכול.', kn='Weer uit elkaar. Ollie las alles.',
         d='דוח ישר על כל הצ׳אט שלכם.', dn='Een eerlijk rapport over jullie hele chat.'),
 3: dict(p='שבע שנים זה בערך שש־עשרה אלף הודעות. חייתם אותן, אבל אף פעם לא קראתם אותן ברצף.\n\nOllie הוא AI שקורא את כל הצ׳אט שהעליתם, מוואטסאפ או מ־iMessage, וכותב דוח: איך זה התחיל, איפה זה השתנה, מה היה אמיתי.\n\nהתצוגה המקדימה בחינם, ואחריה תשלום אחד.\n\nמה הוא היה מוצא אצלכם?',
         pn='Zeven jaar is ongeveer zestienduizend berichten. Jullie hebben ze beleefd, maar nooit achter elkaar gelezen. / Ollie is een AI die de hele chat leest die je hebt geüpload, uit WhatsApp of iMessage, en een rapport schrijft: hoe het begon, waar het veranderde, wat echt was. / De preview is gratis, daarna één betaling. / Wat zou hij bij jullie vinden?',
         k='חייתם את זה. עכשיו Ollie קורא.', kn='Jullie beleefden het. Nu leest Ollie.',
         d='כל הודעה, מהראשונה עד האחרונה.', dn='Elk bericht, van het eerste tot het laatste.'),
}

# =====================================================================
def build():
    ads = {1: [], 2: [], 3: []}
    ads[1].append(('IL_1_mishpacha', group(A1)))
    for i, rows in enumerate(A2):
        ads[2].append((f'IL_2_prida_k{i + 1:02d}', light('עומר', 'ע', 'linear-gradient(160deg,#5EB6F0,#2F6FD9)', rows)))
    ads[3].append(('IL_3_lisbon_k01', cover(*A3_COVER)))
    for i, (t, parts) in enumerate(A3_PAGES):
        ads[3].append((f'IL_3_lisbon_k{i + 2:02d}', page(t[0], parts)))
    for i, rows in enumerate(A3_CHAT):
        ads[3].append((f'IL_3_lisbon_k{i + 8:02d}', light('יונתן', 'י', 'linear-gradient(160deg,#F0A35E,#D9603F)', rows)))
    ads[3].append(('IL_3_lisbon_k10', labels(A3_END[0], A3_END[1], A3_END[2], A3_END[3])))
    return ads

def per_land_name(n, i, total): return f'Ad {n}.jpg' if total == 1 else f'Ad {n} - kaart {i + 1:02d}.jpg'

def rows_md(rows, me, them):
    o = []
    for r in rows:
        who = {'me': me, 'them': them, 'day': 'datumlabel',
               'fwme': f'{me}: doorgestuurd blok (label "{FW}" / "{FWN}", kopje "{RL}" / "{RLN}"; geel = tussen **)',
               'fwthem': f'{them}: doorgestuurd blok (label "{FW}" / "{FWN}", kopje "{RL}" / "{RLN}"; geel = tussen **)',
               'rcme': f'{me}: schermafbeelding van de rapporttitel (label "{RT}" / "{RTN}")',
               'rcthem': f'{them}: schermafbeelding van de rapporttitel (label "{RT}" / "{RTN}")'}[r[0]]
        t = f' [{r[2]}]' if r[2] else ''
        o.append(f'- {who}{t}: {BD(r[1])}\n  - NL: {BD(r[3])}')
    return '\n'.join(o)

def tekst_md():
    m = ['# Israël (IL, Hebreeuws): alle tekst in beeld, met Nederlandse vertaling (25-12-2026)', '',
         '**Let op: de Hebreeuwse tekst is niet door een moedertaalspreker nagelezen.** Laat hem nalezen vóór livegang (spreektaal, spelling zonder klinkertekens, de grappen).', '',
         'Gemaakt met generators/landen_2026-12-25/il/gen.py. Vorm, idee en pointe naar de top 3 statics van What Brandon Thinks in Israël (concurrenten/brandon-statics-IL-top3-2026-12-25/); alle zinnen, namen en getallen zelf opnieuw geschreven. Hebreeuws loopt van rechts naar links: eigen berichten (groen, met blauwe vinkjes links van de tijd) staan links, berichten van de ander (wit) rechts, de tijd staat links onderin de ballon. '
         f'Vaste tekst in elke één-op-één-chatkop: naam van het contact en "{ONLINE}" (NL: {ONLINEN}). Niets in Meta gezet.', '',
         'Bestanden: landen/per_land/Israel/ ("Ad 1.jpg", "Ad 2 - kaart 01.jpg" t/m 07, "Ad 3 - kaart 01.jpg" t/m 10); dezelfde beelden met technische namen in landen/2026-12-25/IL/.', '']
    def meta(n):
        x = META[n]; w = len(x['p'].split())
        return [f'**Tekst boven de ad** ({w} woorden):', '', '> ' + x['p'].replace('\n', '\n> '), '', 'NL: ' + x['pn'], '',
                f'**Kop:** {x["k"]}  ', f'NL: {x["kn"]}', '', f'**Beschrijving:** {x["d"]}  ', f'NL: {x["dn"]}', '']
    def anders(items): return ['**Wat anders is dan de bron:**', ''] + [f'- {x}' for x in items] + ['']
    # ---- ad 1
    m += ['## Ad 1: familiegroep (één beeld)', '', 'Bestand: "Ad 1.jpg" (IL_1_mishpacha.jpg). Bron: library-ID 3036881063358079 (één beeld, familie-groepschat op een foto van een zonsondergang), actief sinds 29-11-2026.', '',
          '### Beeld: groepschat', '',
          f'- Groepsnaam: {A1["title"]} {A1["icon"]}\n  - NL: {A1_NL["title"]}', f'- Leden: {A1["members"]}\n  - NL: {A1_NL["members"]}',
          f'- Eigen bericht (donkergroen, links) [{A1["own"][1]}]: {A1["own"][0]}\n  - NL: {A1_NL["own"]}', f'- Reacties onder het bericht: {A1["reacts"][0]} {A1["reacts"][1]}']
    m += [f'- {r[0]} [{r[3]}]: {r[2]}\n  - NL: {r[4]}' for r in A1['replies']] + [''] + meta(1)
    m += anders(['Product heet Ollie; nergens de naam van de bron.',
                 'In de bron staat "open de link". Ollie heeft geen deellink: hier staat "ik stuur jullie schermafbeeldingen".',
                 'In de bron deelt de moeder de groep; hier de vader (mannelijke werkwoordsvorm, de kinderen zeggen "papa").',
                 'Eigen namen (Dana, Tamar, Idan), eigen groepsnaam, ander jaartal (2018), andere tijden, 3 reacties in plaats van 4.',
                 'De drie antwoorden zijn nieuw geschreven met dezelfde rol: kind vindt het geweldig; kind citeert een zin uit het rapport over de ouder (hier: zonsondergangfoto\'s, wat ook bij de achtergrondfoto past); derde maakt er een familiegewoonte van (hier: voorlezen bij het vrijdagavondeten in plaats van een feestdag, zodat het niet aan een datum vastzit).',
                 'Achtergrondfoto opnieuw gemaakt met Higgsfield (zonsondergang boven zee, geen mensen). Profielfoto\'s zijn gekleurde rondjes met de eerste letter in plaats van foto\'s van mensen.',
                 'Tekst boven de ad: zelfde opbouw (wie deed het, drie regels met emoji, "eerst grappig, dan raakt het", slotvraag), eigen voorbeelden; "gratis preview" toegevoegd.'])
    # ---- ad 2
    m += ['## Ad 2: twee exen (carrousel, 7 kaarten)', '', 'Bestanden: "Ad 2 - kaart 01.jpg" t/m "Ad 2 - kaart 07.jpg" (IL_2_prida_k01 t/m k07). Bron: library-ID 1161155660001860 (carrousel, 7 kaarten, lichte chat tussen twee exen), actief sinds 29-11-2026.', '',
          'Contact in de chatkop: עומר (Omer). Zij (groen) is de eigenaar van de telefoon.', '']
    for i, rows in enumerate(A2):
        m += [f'### Kaart {i + 1} (Ad 2 - kaart {i + 1:02d}.jpg)', '', rows_md(rows, 'Zij (groen, links)', 'Omer (wit, rechts)'), '']
    m += meta(2)
    m += anders(['Product heet Ollie; nergens de naam van de bron.',
                 'Linkvoorbeeld van het gedeelde rapport vervangen door een schermafbeelding van de rapporttitel (zwarte kaart met Ollie-icoon en "הדוח של Ollie"); geen webadres als los bericht.',
                 'In de bron opent zij de link en stuurt zij zelf ook stukken terug. Ollie heeft geen deellink, dus hier stuurt hij alle vijf de stukken door (zwarte blokken met "הועברה" en "מתוך הדוח שלך"). Daarom zegt zij "stuur er nog één" in plaats van "oké ik heb hem geopend", vraagt zij "wist je dat?" en "wat staat er over jou", en leest zij aan het eind wat hij heeft doorgestuurd. Volgorde van de vijf rapportstukken en de slotgrap ("ik ben nog aan het lezen") zijn gelijk.',
                 'Eigen getallen: 9 breuken (bron 7), drie jaar (tweeënhalf), langste breuk drie weken (elf dagen), kortste 50 minuten (40), "vergeet me maar" 27 keer waarvan 22 keer zij daarna (23 en 19), gemiddeld 1 uur 40 (1 uur 20), 38 keer "iets laten liggen" (31), 5 berichten tussen 00:40 en 01:05 (4 tussen 01:00 en 01:20).',
                 'Eigen details: hoodie in plaats van oplader; "heb je al iets gegeten?" in plaats van "ben je thuisgekomen?"; "zijn je series op?" in plaats van de streamingdienst bij naam; Poerim in plaats van oudejaarsavond; haar broer uit de vijfde klas in plaats van een neef van 17; playlist in plaats van de muziekdienst bij naam; "vergeet me maar" in plaats van "schrijf me niet meer"; de deur "op een kier" in plaats van "open gelaten".',
                 'Geen merknaam of logo van de berichtenapp in beeld; de chat lijkt in vorm en kleur op WhatsApp.',
                 'Tekst boven de ad is ingekort tot onder de 60 woorden (de bron is veel langer en belooft dat je de AI daarna vragen kunt stellen; dat kan Ollie niet en staat er dus niet).'])
    # ---- ad 3
    m += ['## Ad 3: zeven jaar (carrousel, 10 kaarten)', '', 'Bestanden: "Ad 3 - kaart 01.jpg" t/m "Ad 3 - kaart 10.jpg" (IL_3_lisbon_k01 t/m k10). Bron: library-ID 2260651805329663 (carrousel, 10 kaarten: foto-omslag, zes zwarte rapportpagina\'s, twee chatkaarten, slotkaart met labels), actief sinds 29-11-2026.', '',
          '### Kaart 1 (Ad 3 - kaart 01.jpg): foto-omslag', '']
    its = A3_COVER[0] + [A3_COVER[1], A3_COVER[2]]
    m += [f'- {a}{" (blauw)" if i == 3 else ""}\n  - NL: {b}' for i, (a, b) in enumerate(zip(its, A3_COVER_NL))] + ['']
    for i, (t, parts) in enumerate(A3_PAGES):
        m += [f'### Kaart {i + 2} (Ad 3 - kaart {i + 2:02d}.jpg): rapportpagina', '', f'- Kop: {t[0]}\n  - NL: {t[1]}']
        lab = {'p': 'Tekst', 'his': 'Ballon van hem (wit)', 'hers': 'Ballon van haar (groen)'}
        m += [f'- {lab[k]}: {he}\n  - NL: {nl}' for k, he, nl in parts] + ['']
    for i, rows in enumerate(A3_CHAT):
        m += [f'### Kaart {i + 8} (Ad 3 - kaart {i + 8:02d}.jpg): chat met Yonatan (contact in de chatkop: יונתן)', '', rows_md(rows, 'Zij (Maya, groen, links)', 'Yonatan (wit, rechts)'), '']
    m += ['### Kaart 10 (Ad 3 - kaart 10.jpg): slotkaart met labels', '', f'- Kop: {A3_END[0]} {A3_END[1]} (tweede regel blauw)\n  - NL: {A3_END_NL}']
    m += [f'- Label: {a}\n  - NL: {b}' for a, b in A3_END[2]] + [f'- {A3_END[3]} (met Ollie-icoon)', ''] + meta(3)
    m += anders(['Product heet Ollie; nergens de naam van de bron.',
                 'Kaart 8: linkvoorbeeld met webadres vervangen door een schermafbeelding van de rapporttitel, plus "ik stuur je het einde door". Kaart 9: bovenaan één doorgestuurd stuk uit het rapport (dat ontbreekt in de bron), zodat zijn "ik heb dit vier keer gelezen" klopt zonder dat hij een link kan openen.',
                 'Kaart 2: de bron zegt "je vroeg mij waarom". Ollie heeft geen vraagfunctie; hier staat "als je je afvraagt waarom".',
                 'Kaart 3: "je probeerde weg te gaan" is "je schreef dat je het huis uit ging" geworden, omdat Ollie alleen kan weten wat in de chat staat.',
                 'Eigen namen (Maya, Yonatan, Ido), eigen plaatsen (Eilat, Lissabon in plaats van het meer en Berlijn), eigen datums (19 januari 2025 en 3 september 2026; beide liggen in het verleden en zitten niet aan een startdag vast).',
                 'Eigen getallen: 7 jaar (bron 6), 16.480 berichten (14.212), 14 minuten (11), 73 terugbetalingen (61), ijskoffie 14 sjekel (16), 19 maanden (20), 5.000 berichten (4.000), 22:37 (21:52), 4.000 km (3.000), bijna 600 nachten (600; 19-1-2025 tot 3-9-2026 is 592 dagen), vier keer gelezen (drie).',
                 'Eigen details: eerstejaarsstudenten en hummus om middernacht in plaats van scholieren en falafel; taxi in plaats van tank benzine; horloge in plaats van ketting; verjaardagsfeest van zijn huisgenoot in plaats van het feest van zijn broer; wachten buiten de examenzaal in plaats van de parkeerplaats van het ziekenhuis; "ben je thuis?" in plaats van "heb je gegeten?"; bagageband in plaats van de gate.',
                 'Omslagfoto opnieuw gemaakt met Higgsfield (verzonnen volwassen stel op een strand in de schemering). Profielfoto in de chat is een gekleurd rondje met de eerste letter.',
                 'Slotkaart: twaalf labels zoals in de bron, deels andere ("beste vriend", "het is ingewikkeld" in plaats van "werkgroep" en "bestie"); webadres van Ollie met Ollie-icoon.',
                 'Tekst boven de ad is ingekort tot onder de 60 woorden; de zin over "66 miljard gelezen berichten" en de uploadmogelijkheden via andere apps zijn weggelaten (Ollie: WhatsApp of iMessage).'])
    m += ['## Wat een moedertaalspreker moet nakijken', '',
          '- Spreektaal in de chats (onder andere "סבבה", "נלחצתי", "אני באמצע לקרוא", "המשפוחה").',
          '- De woordgrap "תיקו" (gelijkspel, quitte) en de kop "הלילה שבו ״התאזנתם״".',
          '- "המשהו הלא מוגדר" als woord voor situationship en "שלב ההיכרות" voor de talking stage.',
          '- Aanspreekvorm: de rapportpagina\'s spreken één vrouw aan; de tekst boven de ad gebruikt de meervoudsvorm (אתם), net als de bron.', '']
    s = '\n'.join(m)
    open(os.path.join(DEST, 'tekst.md'), 'w').write(s)
    open(os.path.join(TO_DIR, 'Israel - tekst.md'), 'w').write(s)

async def main():
    ads = build()
    grp = {nm: (2 if n == 2 else ('3p' if 2 <= int(nm[-2:]) <= 7 else '3c' if int(nm[-2:]) in (8, 9) else nm)) if n > 1 else nm for n, cards in ads.items() for nm, _ in cards}
    JS = """(()=>{const t=document.getElementById('th');const rs=[...t.querySelectorAll('*')].map(e=>e.getBoundingClientRect());const b=Math.round(Math.max(...rs.map(r=>r.bottom)));
      const all=[...document.querySelectorAll('body *')].map(e=>e.getBoundingClientRect());const r=Math.round(Math.max(...all.map(e=>e.right)));const l=Math.round(Math.min(...all.map(e=>e.left)));
      const fs=Math.min(...[...document.querySelectorAll('body *')].filter(e=>[...e.childNodes].some(c=>c.nodeType==3&&c.textContent.trim())).map(e=>parseFloat(getComputedStyle(e).fontSize)));
      return [b,r,l,fs,Math.round(t.getBoundingClientRect().top)]})()"""
    async with async_playwright() as pw:
        br = await pw.chromium.launch()
        async def shot(nm, h, z, save):
            p = await br.new_page(viewport=dict(width=1080, height=1350)); f = f'{OUT}/{nm}.html'; open(f, 'w').write(h.replace('/*Z*/1', f'{z:.3f}'))
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
            info = await p.evaluate(JS)
            if save: Image.open(io.BytesIO(await p.screenshot())).convert('RGB').save(os.path.join(DEST, nm + '.jpg'), quality=92)
            await p.close(); return info
        zoom = {}
        for n, cards in ads.items():      # ronde 1: meten; zoom per groep zo dat de volste kaart tot ongeveer 1290 komt (hooguit 1,25)
            for nm, h in cards:
                if grp[nm] == nm: zoom[nm] = 1; continue
                i = await shot(nm, h, 1, False); z = (1290 - i[4]) / (i[0] - i[4])
                zoom[grp[nm]] = min(zoom.get(grp[nm], 1.25), z)
        allc = [c for cards in ads.values() for c in cards]
        for g in set(grp.values()):       # tekst loopt anders door bij zoom: verkleinen tot de volste kaart past
            while zoom[g] > 1 and max([(await shot(nm, h, zoom[g], False))[0] for nm, h in allc if grp[nm] == g]) > 1296: zoom[g] -= 0.02
        for n, cards in ads.items():
            for nm, h in cards:
                z = max(1, zoom[grp[nm]]); info = await shot(nm, h, z, True)
                warn = ('  << TE HOOG' if info[0] > 1350 - 30 else '') + ('  << TE BREED' if info[1] > 1080 or info[2] < 0 else '') + ('  << TEKST < 28px' if info[3] < 28 else '')
                print(nm, f'zoom {z:.2f}', 'onderkant', info[0], 'links', info[2], 'rechts', info[1], 'kleinste tekst', info[3], warn)
        await br.close()
    sheets = []
    for n, cards in ads.items():      # contactblad per ad, kaart 1 rechts (leesrichting van de markt is rechts naar links? nee: Meta toont kaart 1 eerst) -> kaart 1 links
        pad = 10; im = Image.new('RGB', (pad + (432 + pad) * len(cards), 540 + 2 * pad), '#111')
        for i, (nm, _) in enumerate(cards):
            src = os.path.join(DEST, nm + '.jpg')
            im.paste(Image.open(src).resize((432, 540), Image.LANCZOS), (pad + i * (432 + pad), pad))
            shutil.copyfile(src, os.path.join(PL_DIR, per_land_name(n, i, len(cards))))
        im.save(os.path.join(DEST, f'overzicht_{n}.jpg'), quality=88); sheets.append(im)
        im.save(os.path.join(TO_DIR, f'Israel - Ad {n} overzicht.jpg'), quality=88)
    W = max(s.width for s in sheets); al = Image.new('RGB', (W, sum(s.height for s in sheets)), '#111'); y = 0
    for s in sheets: al.paste(s, (0, y)); y += s.height
    al.save(os.path.join(DEST, 'overzicht_IL_alle3.jpg'), quality=86)
    tekst_md()
    for n in META: print('ad', n, 'tekst boven de ad:', len(META[n]['p'].split()), 'woorden; kop:', len(META[n]['k'].split()), 'woorden')

asyncio.run(main())

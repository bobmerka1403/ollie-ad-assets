import json, os, html
OUT = '/home/claude/batch1109/v2'
os.makedirs(OUT, exist_ok=True)
E = html.escape
LOGO = '<div class="lg"><span class="f"><i></i><i></i></span>What <b>Ollie</b> Thinks</div>'
LOGO_CSS = ".lg{display:flex;align-items:center;gap:14px;font-size:34px;font-weight:800;letter-spacing:-.02em}.lg b{color:#1FA855}.f{width:52px;height:52px;border-radius:50%;background:#fff;box-shadow:0 4px 14px rgba(0,0,0,.14);display:flex;gap:9px;align-items:center;justify-content:center}.f i{width:7px;height:15px;border-radius:5px;background:#17181C}"

def doc(css, body, h):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:{h}px;font-family:'Inter','Noto Color Emoji',sans-serif;color:#17181C}}
body{{display:flex;flex-direction:column;justify-content:center}}.w{{width:100%}}
{LOGO_CSS}{css}</style></head><body>{body}</body></html>"""

# ---------- APOLOGY ----------
def apology(head, ps, bold, sign, h):
    tall = h > 1500
    css = f"""body{{background:radial-gradient(120% 80% at 50% 40%,#ECE6EE 0%,#DCCBDD 55%,#C9AFCB 100%)}}
.w{{padding:0 {110 if tall else 100}px}}.em{{font-size:{150 if tall else 120}px;line-height:1}}
h1{{font-size:{84 if tall else 74}px;font-weight:800;letter-spacing:-.03em;line-height:1.06;margin-top:{50 if tall else 30}px;text-align:center;text-wrap:balance}}
.b{{margin-top:{44 if tall else 30}px;display:flex;flex-direction:column;gap:{28 if tall else 20}px;font-size:{37 if tall else 33}px;line-height:1.32;color:#2B2C31}}
.k{{font-weight:700;color:#17181C}}.s{{margin-top:{36 if tall else 24}px;font-size:{37 if tall else 33}px;color:#2B2C31}}.lg{{margin-top:{40 if tall else 24}px}}"""
    body = ''.join(f'<p>{E(p)}</p>' for p in ps)
    return doc(css, f'<div class="w"><div class="em">😔</div><h1>{E(head)}</h1><div class="b">{body}<p class="k">{E(bold)}</p></div><div class="s">{E(sign)}</div>{LOGO}</div>', h)

# ---------- WARNING ----------
def warning(top, sub, items, note, h):
    css = """body{background:#F4F1EA}.w{padding:0 80px}
.box{border:6px solid #17181C;background:#fff;padding:54px 56px}
.t{font-size:110px;font-weight:900;letter-spacing:-.02em;display:flex;align-items:center;gap:22px}
.t span{display:inline-grid;place-items:center;width:96px;height:86px;background:#FFD400;clip-path:polygon(50% 0,100% 100%,0 100%);font-size:52px;padding-top:22px}
.s{font-size:40px;font-weight:700;margin-top:18px;border-bottom:4px solid #17181C;padding-bottom:26px;line-height:1.2}
ul{list-style:none;margin-top:36px;display:flex;flex-direction:column;gap:26px;font-size:42px;line-height:1.25}
li:before{content:"•  "}.n{margin-top:34px;font-size:26px;color:#55575F;border-top:2px solid #ddd;padding-top:22px}.lg{margin-top:56px}"""
    li = ''.join(f'<li>{x}</li>' for x in items)
    return doc(css, f'<div class="w"><div class="box"><div class="t"><span>!</span>{E(top)}</div><div class="s">{E(sub)}</div><ul>{li}</ul><div class="n">{E(note)}</div></div>{LOGO}</div>', h)

# ---------- SEARCH ----------
def search(q, sugg, k1, k2, h):
    css = """body{background:#fff}.w{padding:0 70px}
.bar{border:2px solid #DADCE0;border-radius:44px;padding:30px 40px;font-size:40px;display:flex;align-items:center;gap:24px;box-shadow:0 4px 18px rgba(0,0,0,.08)}
.cur{width:3px;height:44px;background:#17181C;margin-left:-18px}
.mg{width:34px;height:34px;border:4px solid #9AA0A6;border-radius:50%;position:relative;flex:none}.mg:after{content:"";position:absolute;width:16px;height:4px;background:#9AA0A6;right:-14px;bottom:-6px;transform:rotate(45deg)}
.sg{margin-top:8px;border-radius:0 0 30px 30px;box-shadow:0 10px 24px rgba(0,0,0,.08);padding:16px 0}
.sg div{display:flex;align-items:center;gap:26px;padding:22px 40px;font-size:36px;color:#3C4043}.sg b{color:#17181C}
.k{margin-top:80px;font-size:72px;font-weight:800;letter-spacing:-.02em;line-height:1.1}.k2{font-size:32px;color:#55575F;margin-top:18px}.lg{margin-top:70px}"""
    s = ''.join(f'<div><span class="mg"></span><span>{a}<b>{b}</b></span></div>' for a, b in sugg)
    return doc(css, f'<div class="w"><div class="bar"><span class="mg"></span>{E(q)}<span class="cur"></span></div><div class="sg">{s}</div><div class="k">{k1}</div><div class="k2">{E(k2)}</div>{LOGO}</div>', h)

# ---------- LOCKSCREEN ----------
def lock(time, date, who, ago, msg, ollie, h):
    css = """body{background:linear-gradient(180deg,#2B2F4A 0%,#5B4A6E 60%,#8A6A7E 100%);color:#fff}.w{padding:0 60px;text-align:center}
.time{font-size:190px;font-weight:300;letter-spacing:-.04em;line-height:1}.date{font-size:38px;opacity:.85;margin-top:8px}
.ns{margin-top:90px;display:flex;flex-direction:column;gap:20px;text-align:left}
.n{background:rgba(255,255,255,.18);border-radius:34px;padding:28px 32px;display:flex;gap:24px;align-items:flex-start}
.ic{width:70px;height:70px;border-radius:16px;flex:none;display:grid;place-items:center;font-size:40px}
.h{font-size:34px;font-weight:700;display:flex;justify-content:space-between}.h span{font-weight:400;opacity:.7}
.b{font-size:40px;margin-top:6px;line-height:1.3}.lg{justify-content:center;margin-top:90px;color:#fff}.lg b{color:#5BE38D}"""
    return doc(css, f"""<div class="w"><div class="time">{time}</div><div class="date">{E(date)}</div><div class="ns">
<div class="n"><div class="ic" style="background:#25D366">💬</div><div style="flex:1"><div class="h">{E(who)}<span>{E(ago)}</span></div><div class="b">{E(msg)}</div></div></div>
<div class="n"><div class="ic" style="background:#fff"><span class="f" style="box-shadow:none;width:58px;height:58px"><i></i><i></i></span></div><div style="flex:1"><div class="h">Ollie<span>now</span></div><div class="b">{E(ollie)}</div></div></div>
</div>{LOGO}</div>""", h)

V = {}  # key -> (fn, args)
# --- UK apology (v1 exists = control) ---
V['C1_apology_en_ex'] = (apology, ["We owe your ex a formal apology",
  ["Ollie read the whole chat.", "Every “hope you’re well”. Every 2am “you up?”. Every “I’ve changed”.",
   "Customers keep telling us the same thing afterwards: they finally stopped waiting for a reply that was never coming.",
   "We’re not going to make him nicer."],
  "To make it up to you: the preview is free. You only pay if you want the full report.", "Sorry (not sorry),"])
V['C1_apology_en_situ'] = (apology, ["We owe every situationship a formal apology",
  ["Ollie has been reading the chats.", "Seven months of “let’s see where it goes”. He counted where it went.",
   "Customers keep telling us the same thing: they finally know what they are. Some realised they were waiting for someone who wasn’t.",
   "We’re not going to make him nicer."],
  "To make it up to you: the preview is free. You only pay if you want the full report.", "We hope you can forgive us,"])
# --- DE apology ---
V['C1_apology_de_ex'] = (apology, ["Wir schulden deinem Ex eine offizielle Entschuldigung",
  ["Ollie hat den ganzen Chat gelesen.", "Jedes „Hoffe, dir geht’s gut“. Jedes „Bist du wach?“ um 2 Uhr. Jedes „Ich hab mich verändert“.",
   "Kunden sagen uns danach immer wieder dasselbe: Sie haben endlich aufgehört, auf eine Antwort zu warten, die nie kommen würde.",
   "Netter machen wir ihn trotzdem nicht."],
  "Als Wiedergutmachung: Die Vorschau ist kostenlos. Du zahlst nur, wenn du den ganzen Bericht willst.", "Sorry (nicht sorry),"])
V['C1_apology_de_situ'] = (apology, ["Wir schulden jeder Situationship eine offizielle Entschuldigung",
  ["Ollie hat die Chats gelesen.", "Sieben Monate „mal sehen, wohin es führt“. Er hat nachgezählt, wohin es geführt hat.",
   "Kunden sagen uns immer wieder dasselbe: Sie wissen endlich, was sie sind. Manche haben gemerkt, dass sie auf jemanden gewartet haben, der nicht wartet.",
   "Netter machen wir ihn trotzdem nicht."],
  "Als Wiedergutmachung: Die Vorschau ist kostenlos. Du zahlst nur, wenn du den ganzen Bericht willst.", "Wir hoffen, ihr verzeiht uns,"])
# --- warning ---
NOTE_EN = "Ollie reads every message. He does not do “it’s complicated”."
NOTE_DE = "Ollie liest jede Nachricht. „Es ist kompliziert“ gibt es bei ihm nicht."
V['C2_warning_en_ex'] = (warning, ["WARNING", "Side effects of letting Ollie read the chat with your ex:",
  ["Seeing the pattern you kept missing", "No more rereading at 3am", "Muting “hey stranger” without replying", "Actually closing the chat", "Sleeping through the night again"], NOTE_EN])
V['C2_warning_en_me'] = (warning, ["WARNING", "Side effects of asking Ollie “am I the problem?”:",
  ["An honest answer (it might be yes)", "Seeing your own texts the way he saw them", "Knowing what to say sorry for", "Knowing what not to", "Never wondering again"], NOTE_EN])
V['C2_warning_de_v1'] = (warning, ["WARNUNG", "Mögliche Nebenwirkungen, wenn Ollie deinen Chat liest:",
  ["Endlich wissen, woran du bist", "Kein Nachlesen mehr um 3 Uhr nachts", "Seine Nummer löschen", "Merken, dass es nie an dir lag<br>(oder doch)", "Deine Abende zurückbekommen"], NOTE_DE])
V['C2_warning_de_ex'] = (warning, ["WARNUNG", "Nebenwirkungen, wenn Ollie den Chat mit deinem Ex liest:",
  ["Das Muster sehen, das du immer übersehen hast", "Kein Nachlesen mehr um 3 Uhr nachts", "„Na, lange nicht gehört“ stummschalten", "Den Chat endlich schließen", "Wieder durchschlafen"], NOTE_DE])
V['C2_warning_de_me'] = (warning, ["WARNUNG", "Nebenwirkungen, wenn du Ollie fragst: „Liegt es an mir?“",
  ["Eine ehrliche Antwort (vielleicht ja)", "Deine Nachrichten so sehen, wie er sie gesehen hat", "Wissen, wofür du dich entschuldigen solltest", "Und wofür nicht", "Nie wieder grübeln"], NOTE_DE])
# --- search ---
K2 = "Ollie reads every message and tells you what he actually sees."
V['C3_search_en_reply'] = (search, ["why does he reply after 2 days",
  [("why does he reply after 2 days ", "but still watches my stories"), ("why does he reply after 2 days ", "and act normal"), ("is he ", "losing interest or just busy"), ("why are his texts ", "getting shorter"), ("how to stop ", "checking if he replied")],
  "Google doesn’t know him.<br>Your chat does.", K2])
V['C3_search_en_what'] = (search, ["what are we after 7 months",
  [("what are we after 7 months ", "of talking"), ("how to ask ", "what are we without scaring him"), ("is a situationship ", "a relationship"), ("he says ", "“let’s see where it goes”"), ("how long is ", "too long for a talking stage")],
  "Stop asking Google.<br>Ask the chat.", K2])
# --- lockscreen ---
V['C4_lock_en_haha'] = (lock, ["11:52", "Thursday 13 November", "Him", "yesterday", "haha yeah",
  "He used to write paragraphs. Now it’s “haha yeah”. I found the week it changed."])
V['C4_lock_en_ex'] = (lock, ["2:13", "Sunday 16 November", "Ex", "now", "hey stranger 👀",
  "That’s the third “hey stranger” since you broke up. Want to see the pattern?"])

jobs = []
for k, (fn, args) in V.items():
    for tag, h in (('4x5', 1350), ('9x16', 1920)):
        p = f'{OUT}/_{k}_{tag}.html'
        open(p, 'w').write(fn(*args, h))
        jobs.append(dict(html=p, png=f'{OUT}/{k}_{tag}.png', w=1080, h=h))
json.dump(jobs, open(f'{OUT}/jobs.json', 'w'))
print(len(jobs))

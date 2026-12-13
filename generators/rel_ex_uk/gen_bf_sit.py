# UK BF2 "gewoon vrienden" en UK SIT4 "geen label" (13-12-2026): de twee overige pijnpunten in dezelfde vormen als gen.py.
# Hergebruikt de vormen uit gen.py (import) en voegt vier vormen toe: zoek in je chat, gemarkeerde zin in chat,
# foto met tekststroken en rapportkaart, kop met gemarkeerde kaart.
# Regels: alleen wat in een chat te zien of te tellen is; geen "wie is meer verliefd" in beste-vriend-ads;
# geen logo, knop of voettekst in beeld; geen merknamen behalve WhatsApp en onze eigen site.
# Versie 13-12 middag: elke ad volgt de tekst en de bevinding van een winnende ad van Brandon (zelfde betekenis, eigen namen en cijfers)
# of gebruikt een eigen best verkopende bevinding. Volledige teksten van Brandon: claude/brandon-skeletten-2026-12-13.md.
#   BF  01 rapportpagina (vorm EN 198, verhaal NL 3 groene trui)  02 lange chat (EN 40 spare tyre)  03 notitielijst (EN 199)
#       04 tekstkaart (EN 192)  05 tekstkaart (EN 2)  06 threads-post (vorm EN 226, inhoud EN 199 en EN 40)
#       07 foto met rapportkaart (vorm EN 32, bevinding: onze hints)  08 getekend tweeluik (EN 156)  09 zoek in je chat (vorm EN 173, zin EN 199)
#   SIT 01 rapportpagina donker (EN 223)  02 tekstkaart (EN 242)  03 gemarkeerde zin (EN 145)  04 zoek in je chat (EN 173)  05 threads-post (EN 226)
#       06 getekend tweeluik (bevinding: onze hints)  07 foto met rapportkaart (EN 32)  08 kop met oordeelkaart (NL 33)  09 cartoon (EN 136)
# Draaien: python3 gen_bf_sit.py
import os, sys, asyncio
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen
from gen import E, HL, OL, OLCSS, TICK, WA, add, img, wa_head, chat_rows, report, notes, gradient, threads, twopanel, paper
gen.SETS['BF'] = 'UK-BF2_gewoon-vrienden'; gen.SETS['SIT'] = 'UK-SIT4_geen-label'
SETS = gen.SETS
for k in ('BF', 'SIT'): os.makedirs(os.path.join(gen.DEST, SETS[k]), exist_ok=True)
gen.JOBS.clear()   # de REL- en EX-ads uit gen.py niet opnieuw renderen

# ---------- vorm: zoek in je chat ----------
def search(s, nn, clock, query, strips, who, rows, sub, card):
    add(s, f'{s}_{SETS[s]}_{nn}_zoek-in-je-chat', '''body{background:#fff;color:#111}.sb{height:96px;display:flex;align-items:flex-end;justify-content:space-between;padding:0 64px 6px;font-weight:700;font-size:38px}.sb span{font-size:30px;letter-spacing:6px}
.se{margin:26px 44px 0;display:flex;align-items:center;gap:24px}.se div{flex:1;height:92px;border-radius:46px;border:2px solid #d5d5d5;display:flex;align-items:center;padding:0 34px;font-size:40px}.se div:before{content:'⌕';font-size:54px;color:#777;margin-right:16px}.se b{font-size:52px;font-weight:400}
.st{display:flex;flex-direction:column;align-items:center;margin:26px 0 10px}.st span{background:#000;color:#fff;font-weight:800;font-size:44px;line-height:1.15;padding:10px 22px 14px;border-radius:8px;margin-top:-4px;white-space:nowrap}
.r{margin:0 44px;padding:14px 0 16px;border-bottom:2px solid #e9e9e9}.r b{font-size:36px;display:flex;justify-content:space-between}.r b em{font-style:normal;font-weight:400;color:#888;font-size:30px}.r p{font-size:35px;color:#777;margin-top:2px}.r p strong{color:#111}
.cd{position:absolute;left:44px;right:44px;bottom:44px;background:#f7f2ea;border-radius:26px;padding:30px 36px 32px;box-shadow:0 10px 34px rgba(0,0,0,.22)}.cd small{display:flex;align-items:center;gap:14px;font-size:28px;font-weight:700;margin-bottom:16px}.cd small div span{font-weight:400;color:#8c8377;display:block;font-size:24px}
.cd p{font-family:Gara,serif;font-size:52px;line-height:1.16;color:#1d1a17}.cd mark{background:#ffe066;padding:0 4px;box-decoration-break:clone;-webkit-box-decoration-break:clone}.cd .f{font-family:Inter,sans-serif;font-weight:700;font-size:30px;margin-top:18px}''' + OLCSS,
        f'<div class="sb">{clock}<span>●●● ▮</span></div><div class="se"><div>{E(query)}</div><b>✕</b></div><div class="st">' + ''.join(f'<span>{E(x)}</span>' for x in strips) + '</div>'
        + ''.join(f'<div class="r"><b>{who}<em>{r[0]}</em></b><p>{E(r[3]) if len(r) > 3 else ""}<strong>{E(r[1])}</strong>{E(r[2])}</p></div>' for r in rows)
        + f'<div class="cd"><small>{OL(52)}<div>Ollie<span>{E(sub)}</span></div></small><p>{HL(E(card))}</p><div class="f">Tap Learn more. Ollie reads your whole chat.</div></div>')

# ---------- vorm: gemarkeerde zin in chat met vriendin ----------
def hlchat(s, nn, who, av, clock, out1, page, p1, big, p2, reply, out2, t):
    add(s, f'{s}_{SETS[s]}_{nn}_gemarkeerde-zin', WA + OLCSS + '''.cd{align-self:flex-end;width:800px;background:#d9fdd3;border-radius:26px;padding:10px;box-shadow:0 2px 3px rgba(0,0,0,.14)}
.cd .pg{background:#f7f2ea;border-radius:18px;padding:34px 36px 30px;color:#1d1a17}.cd small{display:flex;align-items:center;gap:12px;font-size:24px;font-weight:700;letter-spacing:.08em;color:#8c8377;margin-bottom:18px}
.cd p{font-size:30px;line-height:1.3;margin-bottom:10px}.cd .big{font-weight:800;font-size:46px;line-height:1.14;margin-bottom:16px}.m{font-size:40px}.c{gap:16px;padding-top:24px}.cd .big mark{background:#ffe066;color:#111;padding:2px 6px;box-decoration-break:clone;-webkit-box-decoration-break:clone}.cd>i{font-style:normal;font-size:26px;color:#667781;display:flex;justify-content:flex-end;gap:6px;align-items:center;padding:8px 10px 2px}''',
        wa_head(who, av, clock) + f'<div class="c"><div class="m out">{E(out1)}<i>{t[0]} {TICK}</i></div>'
        f'<div class="cd"><div class="pg"><small>{OL(40)}{E(page)}</small><p>{E(p1)}</p><div class="big"><mark>{E(big)}</mark></div><p>{E(p2)}</p></div><i>{t[1]} {TICK}</i></div>'
        f'<div class="m in">{E(reply)}<i>{t[2]}</i></div><div class="m out">{E(out2)}<i>{t[3]} {TICK}</i></div></div>')

# ---------- vorm: foto met tekststroken en rapportkaart die wegvaagt ----------
def photocard(s, nn, photo, strips, top, sub, quote, fade):
    add(s, f'{s}_{SETS[s]}_{nn}_foto-met-rapportkaart', f'''body{{background:#000}}.bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.st{{position:absolute;left:0;right:0;top:{top}px;display:flex;flex-direction:column;align-items:center}}.st span{{background:#000;color:#fff;font-weight:800;font-size:50px;line-height:1.15;padding:10px 24px 14px;border-radius:8px;margin-top:-4px;white-space:nowrap}}
.cd{{position:absolute;left:60px;right:60px;bottom:56px;height:430px;overflow:hidden;background:#f7f2ea;border-radius:28px;padding:30px 38px 0;box-shadow:0 14px 40px rgba(0,0,0,.5)}}
.cd small{{display:flex;align-items:center;gap:14px;font-size:28px;font-weight:700;margin-bottom:16px;color:#1d1a17}}.cd small div span{{font-weight:400;color:#8c8377;display:block;font-size:24px}}
.cd p{{font-family:Gara,serif;font-size:47px;line-height:1.17;color:#1d1a17;margin-bottom:14px}}.cd mark{{background:#ffe066;padding:0 4px;box-decoration-break:clone;-webkit-box-decoration-break:clone}}
.cd:after{{content:'';position:absolute;left:0;right:0;bottom:0;height:150px;background:linear-gradient(180deg,rgba(247,242,234,0),#f7f2ea 78%)}}''' + OLCSS,
        f'<img class="bg" src="{img(photo)}"><div class="st">' + ''.join(f'<span>{E(x)}</span>' for x in strips) + '</div>'
        f'<div class="cd"><small>{OL(52)}<div>Ollie<span>{E(sub)}</span></div></small><p>{HL(E(quote))}</p><p>{E(fade)}</p></div>')

# ---------- vorm: kop met oordeelkaart en telling (NL 33) ----------
def verdict(s, nn, head, lines, figtitle, rows, close):
    add(s, f'{s}_{SETS[s]}_{nn}_kop-met-oordeelkaart', '''body{background:#f1ebe0;color:#1d1a17}.w{position:absolute;left:84px;right:84px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;gap:44px}
h1{font-weight:800;font-size:50px;line-height:1.16;letter-spacing:-.01em}
.cd{background:#fff;border-radius:30px;padding:44px 54px 46px;box-shadow:0 18px 50px rgba(60,40,10,.18)}
.lb{text-align:center;font-family:Gara,serif;font-size:36px;color:#5d564c;margin-bottom:8px}.ru{width:120px;height:2px;background:#1d1a17;margin:0 auto 34px;position:relative}.ru:after{content:'';position:absolute;left:54px;top:-5px;width:12px;height:12px;border-radius:50%;background:#1d1a17}
.v{font-family:Gara,serif;font-weight:500;font-size:84px;line-height:1.05;letter-spacing:-.012em;margin-bottom:26px}.v mark{background:#ffe066;padding:0 6px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.by{display:flex;align-items:center;gap:14px;font-size:30px;color:#5d564c;margin-bottom:34px}
.fg{font-size:22px;letter-spacing:.16em;color:#8c8377;border-top:2px solid #e6dfd2;padding-top:22px}.ft{font-family:Gara,serif;font-size:38px;margin:6px 0 12px}
.rw{display:flex;justify-content:space-between;font-weight:700;font-size:36px;padding:12px 0;border-bottom:2px solid #e6dfd2}.rw.b{border-bottom:8px solid #1d1a17}
.cl{font-weight:800;font-size:38px;margin-top:28px}''' + OLCSS,
        f'<div class="w"><h1>{E(head)}</h1><div class="cd"><div class="lb">The verdict</div><div class="ru"></div><div class="v">{HL(E(lines))}</div><div class="by">{OL(48)}Ollie</div>'
        f'<div class="fg">FIG. 1</div><div class="ft">{E(figtitle)}</div>' + ''.join(f'<div class="rw{" b" if i == len(rows) - 1 else ""}"><span>{E(k)}</span><span>{v}</span></div>' for i, (k, v) in enumerate(rows))
        + f'<div class="cl">{E(close)}</div></div></div>')

MIST = ('#e9eff3', '#17202a', '#77848f', '#17202a', '#ffd48a', '#d9fdd3', '#fff')
NIGHT = ('#151517', '#f2f0ec', '#a39d93', '#f2f0ec', '#ffd48a', '#d9fdd3', '#fff')

# =====================================================================================
# SET 3  UK BF2 "gewoon vrienden": zij is al jaren beste vrienden met hem en vraagt zich af of het meer is
# =====================================================================================
# 01: vorm van Brandons rapportpagina (EN 198), verhaal van zijn Nederlandse lange chat over de groene trui (NL 3)
report('BF', '01', MIST, ('cover_bf.jpg', ['i had an AI read 5 years of', 'messages with my guy best friend']),
    'Ella & Josh · five years of messages', 'Five Years and 184 Times “Not a Date”',
    ['Hi Ella, it’s Ollie. I’ve read all 43,870 messages between you and Josh. Five years, from a seminar group chat to your mum asking, again, when you two are getting married.',
     'You asked me one thing: is it just me? I’ll be straight with you. But first, look at what I found.'],
    [('I.', 'What I read', ['You two have a house rule: it’s “not a date”. The sushi on 3 May wasn’t one. The theme park wasn’t one. [The weekend in Cornwall was “just easier in one car”.]',
        'Between you, you’ve said it 184 times. In five years I found exactly one evening either of you called a date. It wasn’t with each other.']),
     ('II.', 'The text that stopped me', ['6 September, 7:02 pm:',
        ('me', 'Ella', 'housemates are away all weekend. got the place to myself'),
        ('he', 'Josh', 'cancelling five-a-side. what are we watching'),
        'He sent that at 7:04. A man who is “just a friend” does not drop five-a-side in two minutes.']),
     ('III.', 'What you two really are', ['You tell him about every date. The guy from the app, the one from sales, the physio. [That isn’t you being open with him. You’re timing his reply.]',
        'On 11 November you asked if he minded you seeing someone. He wrote: “course not, have fun”. My guess: he’d sooner be the friend on your sofa than risk not being asked round at all.']),
     ('IV.', 'What I’d do if I were you', ['Next time he asks you round for a film, don’t ask if it’s a date. You both know what you’ll say.',
        '[You’ve said “not a date” 184 times. Call it one. Just once.] And wear the navy jumper. He asked.'])],
    ('Josh', 'av_bf.jpg', '23:18', '23:09', [('Ella.', '23:13'), ('I’ve read it twice. the five-a-side thing', '23:15'), ('film at mine friday? wear the navy jumper', '23:17')]))

# 02: Brandons Engelse lange chat beste vriend (EN 40)
LONG = [('d', 'Today'), ('in', 'I stood outside the cinema for an hour', '22:40'), ('in', 'it’s fine', '22:41'), ('out', 'I nodded off after work. I’m so sorry', '08:55'),
 ('in', 'no honestly it’s fine. I’ll leave you alone', '09:44'), ('out', 'don’t do that thing you do', '09:45'), ('in', 'what thing', '09:45'),
 ('out', 'ok. I put our whole chat into Ollie last week and it’s got a name for it', '09:46'), ('in', 'what’s Ollie', '09:47'),
 ('out', 'an AI. my cousin used it on her and her boyfriend. you give it the whole WhatsApp chat, all seven years, and it writes a report on the pair of you', '09:48'),
 ('in', 'we’re not a pair', '09:48'), ('out', 'I know we’re not', '09:48'),
 ('lk', 'Seven Years, One Plan B and the Couple Everyone Sees But Them', '09:49'),
 ('q', ['He drops his own plans before she even asks, waits an hour outside and says “it’s fine”. Then he quietly keeps count of what it cost him.', 'On 19 November he said it himself: [“when everyone else is busy, I’m your trusty plan B.”]'], '09:50'),
 ('in', 'I said that one time. I was annoyed', '09:53'), ('out', 'four times. it’s all in there', '09:53'), ('in', 'fine I’m reading it', '10:02'),
 ('q', ['To her, a time is a rough idea. She sends [“ringing you in 10”] and vanishes into a family crisis or falls asleep on the sofa.', 'She assumes he will wait, because he always has.'], '10:06'),
 ('out', 'ok fair', '10:07'), ('out', 'very fair actually', '10:07'),
 ('q', ['When he needs her he never says it. He calls once, leaves nothing, and waits to see if she works it out.', 'In June she gave him the answer in capitals: [“JUST MESSAGE ME”.]'], '10:11'),
 ('out', 'JUST MESSAGE ME', '10:12'), ('in', 'I know', '10:12'), ('in', 'are you on page 4 yet', '10:19'), ('out', 'yes', '10:19'),
 ('q', ['Everyone you meet thinks you’re a couple. You both insist you’re like brother and sister.', 'My guess: that line keeps you both safe. [You can’t break up if you never get together.]'], '10:20'),
 ('out', 'do you think it’s right', '10:31'), ('in', 'do you', '10:31'), ('out', 'I asked you first', '10:32'), ('in', 'I’ve got a call at 11', '10:36'), ('out', 'that’s not an answer', '10:36'),
 ('in', 'the café at 6', '10:38'), ('out', 'ok', '10:38'), ('in', 'you’ll actually turn up', '10:39'), ('out', 'I’ll set two alarms', '10:39')]
add('BF', f'BF_{SETS["BF"]}_02_lange-chat', WA + OLCSS + 'body{overflow:visible}', wa_head('Sam', 'av_sam.jpg') + f'<div class="c">{chat_rows(LONG)}</div>', h=None, slices=7)

# 03: Brandons notitielijst guy friend (EN 199)
notes('BF', '03', '11 December 2026 at 00:52', 'things i found out when i let an ai read 5 years of texts with my guy friend',
    ['he texts “home safe?” every single time i go out', 'he’s had “a bad feeling” about every boyfriend i’ve had', 'he’s called me “trouble” 203 times',
     'when i got a boyfriend he went silent for 11 days', 'the ai asked me: “so which of you is going to say it first?”'], 'turns out it’s me. i’m seeing him friday')
# 04: Brandons tekstkaart (EN 192)
gradient('BF', '04', 'radial-gradient(120% 90% at 85% 75%,#5ce1c6 0%,#2f8bff 48%,#5b3df0 100%)',
    'update: i showed him<br>what the AI said<br>about our 7,000<br>“just friends” messages.', 'he’s been typing<br>for 14 minutes now.')
# 05: Brandons tekstkaart op rang 2 (EN 2)
gradient('BF', '05', 'radial-gradient(120% 90% at 20% 80%,#ffd166 0%,#ff7a59 45%,#ff3d77 100%)',
    'he says we’re “just<br>friends” so I had<br>an AI read all 7,000<br>messages for a<br>second opinion.', 'the AI said:<br>girl.')
# 06: vorm van Brandons threads-post (EN 226); regels uit zijn notitielijst (EN 199) en zijn lange chat (EN 40)
threads('BF', '06', '8:52', 'ella.hartley', 'av_ella.jpg', 'best friends for 5 years. everyone thinks we’re together.<br>i asked ollie to read all of it and tell me what we are.<br>this is what came back 👇',
    'What you two are', 'A COUPLE', '(everyone else can see)', ['He texts “home safe?” every time you go out.', 'He’s had “a bad feeling” about every boyfriend.', 'When you got one, he went silent for 11 days.'],
    'You can’t break up if you never get together.', (1204, 131, 88),
    [('ella.hartley', 'av_ella.jpg', '3h', '“if you never get together” 💀 that one got me', 203)])
# 07: vorm van Brandons chat met stroken en vervagende kaart (EN 32); bevinding: onze best verkopende (hints gegeven en gezien)
photocard('BF', '07', 'mood_bf.jpg', ['he says we’re “just friends”.', 'so I had an AI read all 5 years.'], 640, 'read 5 years of their WhatsApp',
    'He dropped 11 hints in five years. You caught 2. [The first one was in week two.]', 'The other nine are in your chat, with the date, and what he wrote straight after you missed each one. The one from')
# 08: Brandons getekende carrousel beste vriend (EN 156), omgezet naar haar kant
twopanel('BF', '08', ('paneel_bf_b.jpg', 'HE TEXTS ME AT 1AM<br>JUST TO TALK.'), ('paneel_bf_a.jpg', 'THEN HE ASKS WHAT<br>I THINK OF HIS DATE.'))
# 09: vorm van Brandons zoek-ad (EN 173); zoekwoord uit zijn notitielijst (EN 199)
search('BF', '09', '23:26', 'home safe', ['Open your chat with him.', 'Search “home safe”.'], 'Josh',
    [('06/12/26', 'home safe', '?'), ('28/11/26', 'home safe', ' trouble?'), ('21/11/26', 'home safe', '? x'), ('14/11/26', 'home safe', '?', 'oi. ')], 'read 5 years of their WhatsApp',
    '“Home safe?” after a big night is a good friend. [“Home safe?” every single time you go out is a man who waits up.]')

# =====================================================================================
# SET 4  UK SIT4 "geen label": acht maanden, hij wil er geen naam aan geven
# =====================================================================================
# 01: Brandons rapportpagina situationship (EN 223)
report('SIT', '01', NIGHT, ('cover_sit.jpg', ['i had an AI read 8 months of', 'messages with the guy i’m seeing']),
    'Chloe & Ryan · eight months of messages', 'Eight Months of “Let’s See How the Week Goes”',
    ['Hi Chloe, it’s Ollie. I’ve read all 5,902 messages between you and Ryan. Eight months, from his first “is it weird I’m still thinking about that curry” to Sunday night’s “let’s see how the week goes”.',
     'You asked me one thing: is he actually into you, or are you just convenient? I’ll tell you. But first let me show you who makes the plans.'],
    [('I.', 'What I read', ['A man who is great company at 11 at night and gone by morning. Good morning messages, a pet name, and plenty of “haha stop”.',
        'And then there’s you, arranging things. The brewery. The gig. His sister’s birthday present. Nearly every plan started with you. He came to all of them. The only one he arranged himself was a Saturday in August, and you spent it helping him move flat.']),
     ('II.', 'The text that stopped me', ['19 October, 10:52 pm:',
        ('me', 'Chloe', 'I’m not asking for a label. I just want you to plan something with me without me having to ask.'),
        'Twelve minutes later:',
        ('he', 'Ryan', 'you know I’m into you babe. work’s mad at the minute, let’s see how the week goes'),
        'I stopped reading for a minute there.']),
     ('III.', 'What you two really are', ['Ryan isn’t lying. He does like you. [He likes you best when you’re doing all the work.]',
        'Think of a road trip where you’re the only one who drives. The moment you ease off, the car stops, and he calls that “being busy”.']),
     ('IV.', 'What I’d do if I were you', ['Don’t suggest anything this week. Leave the diary empty and see who fills it.',
        '[You’re not asking for a lot. You’re asking to be picked without having to arrange it yourself.] Someone who wants you will manage to find a Saturday.'])],
    ('Ryan', 'av_sit.jpg', '23:04', '22:58', [('chloe', '23:01'), ('you’re not just convenient. you’re my favourite person ❤️', '23:03')]))
# 02: Brandons tekstkaart (EN 242)
gradient('SIT', '02', 'radial-gradient(120% 90% at 15% 80%,#ffb347 0%,#ff5e8a 45%,#8a3ffc 100%)',
    'he’s 41. he “doesn’t<br>really do labels”.<br>he owns a label maker.<br><br>so I had an AI read<br>all eight months.', 'the AI said:<br>Chloe. no.')
# 03: Brandons gemarkeerde zin in chat met vriendin (EN 145)
hlchat('SIT', '03', 'Jess 💅', 'av_jess.jpg', '20:37', 'he’s cancelled again. so I had Ollie read the lot', 'OLLIE’S REPORT · PAGE 2',
    'You keep asking what he’s confused about. I’ve read it twice.', 'Ryan isn’t confused about you. He’s comfortable. People who are confused lie awake.', 'Ryan sleeps fine.',
    'hun you’re a RECLINER', 'I’m 34 and I’m furniture', ('20:31', '20:32', '20:34', '20:35'))
# 04: Brandons zoek-ad (EN 173)
search('SIT', '04', '22:41', 'see how it goes', ['Open your chat with him.', 'Search “see how it goes”.'], 'Ryan',
    [('12/11/26', 'see how it goes', '', 'idk, '), ('30/10/26', 'see how it goes', '. mad busy rn', 'let’s '), ('14/06/26', 'see how it goes', ' after the stag do', 'we’ll '), ('08/02/26', 'see how it goes', ' after payday', 'let’s ')],
    'read 2 years of their WhatsApp', '“See how it goes” about dinner is a tired man. [“See how it goes” about next year is a man who already knows how it goes.]')
# 05: Brandons threads-post (EN 226)
threads('SIT', '05', '9:07', 'chloe.dav', 'av_chloe.jpg', 'not together. texting every day for 8 months.<br>i asked ollie to read all of it and tell me what this is.<br>this is what came back 👇',
    'What you two are', 'BOYFRIEND', '(on work experience)', ['He texts when his plane lands.', 'He knows your boss by name.', 'He does the full job. He just hasn’t got the title.'],
    'Nobody gets taken on without asking.', (370, 41, 26),
    [('chloe.dav', 'av_chloe.jpg', '2h', '“work experience” 💀 that one hurt', 74)])
# 06: vorm van Brandons getekende carrousel; bevinding: onze best verkopende (hints gegeven en gezien)
twopanel('SIT', '06', ('paneel_sit_b.jpg', 'I DROPPED 9 HINTS<br>ABOUT WHAT WE ARE.'), ('paneel_sit_a.jpg', 'HE CAUGHT 1.<br>HE REPLIED “HAHA”.'))
# 07: Brandons chat met stroken en vervagende kaart (EN 32), hier op een foto
photocard('SIT', '07', 'mood_sit.jpg', ['Eight months of “good morning”.', 'So I asked what we are.', 'He said: “haha why suddenly”.'], 84, 'read 8 months of their WhatsApp',
    '“haha why suddenly” isn’t a no. [It’s a man looking after an arrangement that suits him very nicely.]', 'Which way he’ll go is in what he sent you over the next three days, and I’ve marked the two messages that')
# 08: Brandons kop met oordeelkaart (NL 33)
verdict('SIT', '08', 'Ollie read 2 years of messages between Chloe and Ryan.', 'He never said no. He never said yes either. [That’s an answer as well.]',
    'What Ryan said when it was about the two of you', [('“yes”', 0), ('“no”', 0), ('“we’ll see”', 31)], 'You already knew.')
# 09: Brandons cartoon (EN 136)
add('SIT', f'SIT_{SETS["SIT"]}_09_cartoon', 'body{background:#f4f1ea}img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}', f'<img src="{img("cartoon_sit3.jpg")}">')

if __name__ == "__main__": asyncio.run(gen.main())

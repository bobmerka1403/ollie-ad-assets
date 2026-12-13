# UK BF2 "gewoon vrienden" en UK SIT4 "geen label" (13-12-2026): de twee overige pijnpunten in dezelfde vormen als gen.py.
# Hergebruikt de vormen uit gen.py (import) en voegt vier vormen toe: zoek in je chat, gemarkeerde zin in chat,
# foto met tekststroken en rapportkaart, kop met gemarkeerde kaart.
# Regels: alleen wat in een chat te zien of te tellen is; geen "wie is meer verliefd" in beste-vriend-ads;
# geen logo, knop of voettekst in beeld; geen merknamen behalve WhatsApp en onze eigen site.
#   BF  01 rapportpagina (EN 198/125)  02 lange chat (EN 74)  03 notitielijst (EN 199)  04 tekstkaart (EN 192)  05 threads-post (EN 254)
#       06 foto met rapportkaart  07 getekend tweeluik  08 gemarkeerde zin (EN 145)  09 zoek in je chat (EN 173)  10 papier: friendship MOT (EN 166)
#   SIT 01 rapportpagina donker (EN 223)  02 tekstkaart (EN 242)  03 gemarkeerde zin (EN 145)  04 zoek in je chat (EN 173)  05 threads-post (EN 254)
#       06 getekend tweeluik  07 foto met rapportkaart  08 kop met gemarkeerde kaart  09 papier: situationship MOT (EN 166)  10 cartoon (EN 161)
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

# ---------- vorm: kop met gemarkeerde kaart ----------
def headcard(s, nn, head, sub, ps):
    add(s, f'{s}_{SETS[s]}_{nn}_kop-met-kaart', '''body{background:#141416}.w{position:absolute;left:80px;right:80px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;gap:64px}
h1{font-family:Gara,serif;font-weight:500;font-size:104px;line-height:1.03;letter-spacing:-.015em;color:#f4f1ea;text-align:center}
.cd{background:#f7f2ea;border-radius:30px;padding:40px 46px 34px;transform:rotate(-1.4deg);box-shadow:0 24px 60px rgba(0,0,0,.6)}
.cd small{display:flex;align-items:center;gap:16px;font-size:30px;font-weight:700;margin-bottom:22px;color:#1d1a17}.cd small div span{font-weight:400;color:#8c8377;display:block;font-size:25px}
.cd p{font-size:45px;line-height:1.34;color:#1d1a17;margin-bottom:22px}.cd mark{background:#ffe066;padding:2px 5px;font-weight:700;box-decoration-break:clone;-webkit-box-decoration-break:clone}''' + OLCSS,
        f'<div class="w"><h1>{head}</h1><div class="cd"><small>{OL(58)}<div>Ollie<span>{E(sub)}</span></div></small>' + ''.join(f'<p>{HL(E(p))}</p>' for p in ps) + '</div></div>')

MIST = ('#e9eff3', '#17202a', '#77848f', '#17202a', '#ffd48a', '#d9fdd3', '#fff')
NIGHT = ('#151517', '#f2f0ec', '#a39d93', '#f2f0ec', '#ffd48a', '#d9fdd3', '#fff')

# =====================================================================================
# SET 3  UK BF2 "gewoon vrienden": zij is al jaren beste vrienden met hem en vraagt zich af of het meer is
# Vaste cijfers: Ella & Josh, zes jaar, 52.318 berichten, "home safe?" 318 keer, "it's not a date" 212 keer, 11 dagen stil
# =====================================================================================
report('BF', '01', MIST, ('cover_bf.jpg', ['i had an AI read 6 years of', 'messages with my best friend']),
    'Ella & Josh · six years of messages', 'Six Years of “Home Safe?”',
    ['Hi Ella, it’s Ollie. I’ve read all 52,318 messages between you and Josh. Six years, from a seminar group chat to “tea, one sugar, I know”.',
     'You asked me one thing: is it just me? I’ll be honest with you. But first, look at what I found.'],
    [('I.', 'What I read', ['Two people who tell each other everything. Bad dates, worse bosses, your nan’s operation. He has sent you “home safe?” 318 times, and he has answered your reply every single time, whatever the hour.',
        'And whenever you two make a plan, one of you adds: “it’s not a date”. 212 times in six years. Nobody keeps saying that about something that isn’t one.']),
     ('II.', 'The text that stopped me', ['14 March, 00:31, after Priya’s wedding:',
        ('he', 'Josh', 'you looked unreal tonight. don’t tell anyone I said that'),
        ('me', 'Ella', 'who would I tell. you’re who I tell'),
        'Nine minutes of nothing. Then he sent: “home safe?”. That one wasn’t about the taxi.']),
     ('III.', 'What you two really are', ['It isn’t just you, Ella. [When you started seeing someone last spring, he went quiet for eleven days. His longest silence in six years.]',
        'He came back the day you wrote “well that’s over”. Within four minutes. Friends don’t keep count like that. This chat has been keeping count for six years.']),
     ('IV.', 'What I’d do if I were you', ['Don’t ask him “what are we”. He’ll make a joke, you’ll both laugh, and that will be another year.',
        '[Next time he says “it’s not a date”, say: “what if it was?”] Then put your phone down and let him have his nine minutes.'])],
    ('Josh', 'av_bf.jpg', '23:18', '23:09', [('El.', '23:13'), ('212 times??', '23:14'), ('ok. what if it was', '23:17')]))

LONG = [('d', 'Today'), ('in', 'you coming to dan’s thing saturday', '19:02'), ('out', 'depends. is it a date', '19:03'), ('in', 'it’s not a date', '19:03'),
 ('out', 'that’s the 212th time one of us has said that', '19:04'), ('in', 'what', '19:04'), ('out', 'I put our whole chat into Ollie last night', '19:05'), ('in', 'who’s ollie', '19:05'),
 ('out', 'It’s an AI. You upload the whole WhatsApp chat, it reads every message and writes a report about the two of you', '19:06'), ('in', 'why would you do that to us', '19:07'),
 ('lk', 'Six Years, One Green Jumper and 212 Times “It’s Not a Date”', '19:07'), ('in', 'I’m not reading that', '19:08'),
 ('q', ['In six years these two have said “it’s not a date” 212 times. [Nobody keeps saying that about something that isn’t one.]', 'He has asked “home safe?” 318 times, and answered her reply every time, whatever the hour.'], '19:09'),
 ('in', 'that’s just manners', '19:10'),
 ('q', ['On 2 November she wore a green jumper. He wrote: “that jumper is a problem”. [He has brought up the green jumper nine times since.]', 'She has told him four times she was wearing it. Each time he replied within a minute.'], '19:11'),
 ('in', 'it’s a good jumper', '19:12'), ('out', 'nine times josh', '19:12'),
 ('q', ['When she started seeing someone last spring, he went quiet for eleven days. His longest silence in six years.', '[He came back the day she wrote “well that’s over”. Within four minutes.]'], '19:14'),
 ('in', 'I was busy', '19:15'), ('out', 'for eleven days?', '19:15'),
 ('in', 'ok I’ve read it', '19:26'), ('in', 'all of it', '19:26'), ('out', 'and', '19:27'),
 ('in', 'film at mine friday?', '19:29'), ('out', 'is that a date', '19:29'), ('in', 'no', '19:30'), ('in', 'wear the green jumper though', '19:30')]
add('BF', f'BF_{SETS["BF"]}_02_lange-chat', WA + OLCSS + 'body{overflow:visible}', wa_head('Josh', 'av_bf.jpg') + f'<div class="c">{chat_rows(LONG)}</div>', h=None, slices=7)

notes('BF', '03', '10 December 2026 at 00:42', 'things i found out when i let an ai read 6 years of texts with my guy best friend',
    ['he’s sent “home safe?” 318 times', 'he’s had something to say about every guy i’ve mentioned. all 7. none of it nice', 'he’s called me “menace” 203 times',
     'when i started seeing someone he went quiet for 11 days', 'the ai asked me: “which of you two is going to blink first?”'], 'we’re getting food on thursday. i’m not calling it a date')
gradient('BF', '04', 'radial-gradient(120% 90% at 85% 75%,#5ce1c6 0%,#2f8bff 48%,#5b3df0 100%)',
    'update: i showed my<br>“just a friend” what<br>the AI wrote about<br>our 7,000 messages.', 'he’s been<br>“typing…” for<br>14 minutes.')
threads('BF', '05', '8:52', 'ella.hartley', 'av_ella.jpg', 'best friends for 6 years. everyone asks if we’re together.<br>i asked ollie to read all of it and tell me what we are.<br>this is what came back 👇',
    'What you two are', 'JUST FRIENDS', '(on paper)', ['You both say it to everyone.', 'Then he texts “home safe?” after every night out.', 'In six years he has not missed one.'], 'Friends don’t keep that kind of record.', (1204, 131, 88),
    [('ella.hartley', 'av_ella.jpg', '3h', 'sent it to him. he replied “on paper??”', 203)])
photocard('BF', '06', 'mood_bf.jpg', ['he says we’re just friends.', 'this is him at 11pm because I texted “ill”.'], 640, 'read 6 years of their WhatsApp',
    'You wrote “ill” at 22:14. He wrote “on my way” at 22:15. [That is not how fast a friend replies.]', 'I went through all six years of his reply times. When it’s you, the average is under two minutes, and it has been since the first')
twopanel('BF', '07', ('paneel_bf_a.jpg', 'HIM TO EVERYONE:<br>“WE’RE JUST FRIENDS.”'), ('paneel_bf_b.jpg', 'HIM TO ME:<br>“HOME SAFE?” 318 TIMES.'))
hlchat('BF', '08', 'Meg 🫶', 'av_meg.jpg', '21:14', 'he says we’re just friends. so I had Ollie read the whole chat', 'OLLIE’S REPORT · PAGE 3',
    'You asked if you’re imagining it. I counted instead.', 'You two have said “it’s not a date” 212 times. Nobody keeps saying that about something that isn’t one.', 'People don’t deny what nobody suspects.',
    'babe. that’s not a friendship that’s a SLOW BURN', 'six years of slow 😭', ('21:08', '21:09', '21:11', '21:12'))
search('BF', '09', '23:26', 'home safe', ['Open your chat with your best friend.', 'Search “home safe”.'], 'Josh',
    [('06/12/26', 'home safe', '?'), ('29/11/26', 'home safe', ' menace?'), ('21/11/26', 'home safe', '? x'), ('14/11/26', 'home safe', '?', 'oi. ')], 'read 6 years of their WhatsApp',
    '“Home safe?” once is a good friend. [318 times, awake for every answer, is something else.]')
paper('BF', '10', 'papier-friendship-mot', 'FRIENDSHIP MOT', [('PARTIES', 'Ella & Josh'), ('FIRST REGISTERED', '2020'), ('MILEAGE', '6 years of WhatsApp, read in full'), ('TESTER', 'Ollie')],
    'FAIL', 'not a friendship', 'Reasons for failure',
    ['“It’s not a date” stated 212 times. Vehicle is clearly a date.', '“Home safe?” sent 318 times. Exceeds the limit for a friendship.', 'One party went silent for 11 days when the other started seeing someone.',
     'Nickname “menace” issued 203 times. Not standard on a friendship.'], 'Dangerous defects: <span>none. One honest sentence overdue.</span>',
    ('TESTER’S NOTE', 'This does not pass as a friendship. [It would pass first time as something else.] Retest after one honest conversation.  O.'))

# =====================================================================================
# SET 4  UK SIT4 "geen label": acht maanden, hij wil er geen naam aan geven
# Vaste cijfers: Chloe & Ryan, acht maanden, 5.902 berichten, "play it by ear" 31 keer, nooit een plan verder dan 4 dagen, "what are we" 3 keer
# =====================================================================================
report('SIT', '01', NIGHT, ('cover_sit.jpg', ['i had an AI read 8 months of', 'messages with my situationship']),
    'Chloe & Ryan · eight months of messages', 'Eight Months of “Let’s Play It by Ear”',
    ['Hi Chloe, it’s Ollie. I’ve read all 5,902 messages between you and Ryan. Eight months, starting with “you left your scarf at mine”.',
     'You asked me what you two are. I’ll be honest with you. But first, look at what I found.'],
    [('I.', 'What I read', ['A lot that’s lovely. “Morning trouble” most days. He asks how your interview went. He knows your sister’s name and how you take your coffee.',
        'And every time you ask about anything further away than Friday, the same words come back: “let’s play it by ear”. 31 times in eight months.']),
     ('II.', 'The text that stopped me', ['6 October, 9:14 pm:',
        ('me', 'Chloe', 'my sister’s wedding is in June. would you come with me?'),
        ('he', 'Ryan', 'ah june’s ages away. let’s play it by ear x'),
        'Eleven minutes later he sent: “you about tonight?”. June was too far. Tonight was fine.']),
     ('III.', 'What you two really are', ['Ryan isn’t confused, Chloe. [He makes plans up to four days ahead and not one day further. I checked all eight months.]',
        'That isn’t a man who can’t decide. That’s a man who has decided this is the right amount.']),
     ('IV.', 'What I’d do if I were you', ['Don’t ask “what are we”. You’ve asked three times. Each time he answered with a plan for that same night, and you let it go.',
        '[Ask him one question with a date in it. If the answer is “play it by ear”, you have your label.]'])],
    ('Ryan', 'av_sit.jpg', '22:31', '22:20', [('wow ok', '22:26'), ('31 times is mad', '22:27'), ('can I ring you', '22:30')]))

gradient('SIT', '02', 'radial-gradient(120% 90% at 15% 80%,#ffb347 0%,#ff5e8a 45%,#8a3ffc 100%)',
    'my situationship said<br>“we don’t need a label”<br>so I gave an AI all<br>8 months of our<br>messages to find one.', 'the AI said:<br>Chloe. no.')
hlchat('SIT', '03', 'Jess 💅', 'av_jess.jpg', '20:37', 'he says he’s “not ready for a label”. so I had Ollie read the whole chat', 'OLLIE’S REPORT · PAGE 3',
    'You asked if he’s unsure about you. He isn’t.', 'He plans up to four days ahead, never five. For eight months. That’s not unsure. That’s settled in.', 'You’re where he comes to be comfortable.',
    'hun. you’re not his girlfriend you’re his SOFA', 'eight months of being furniture 😭', ('20:31', '20:32', '20:34', '20:35'))
search('SIT', '04', '22:58', 'play it by ear', ['Open your chat with your situationship.', 'Search “play it by ear”.'], 'Ryan',
    [('06/10/26', 'play it by ear', ' x', 'june’s ages away. let’s '), ('19/09/26', 'play it by ear', '', 'dunno yet, '), ('30/08/26', 'play it by ear', ' yeah?', 'let’s '), ('11/08/26', 'play it by ear', '', 'we’ll ')],
    'read 8 months of their WhatsApp', '“Play it by ear” about Saturday is a relaxed man. [“Play it by ear” about June is a man who isn’t coming.]')
threads('SIT', '05', '7:44', 'chloe.dav', 'av_chloe.jpg', '8 months. no label. he says “why ruin a good thing”.<br>i asked ollie to read all of it and tell me what we are.<br>this is what came back 👇',
    'What you two are', 'A COUPLE', '(he hasn’t been told)', ['“Morning trouble” most days.', 'He asks how your interview went.', 'He has never made a plan more than four days ahead.'],
    'You’re in a relationship. He’s on a rolling contract.', (648, 77, 43),
    [('chloe.dav', 'av_chloe.jpg', '3h', 'sent him this. he replied “lol”. so that’s the label', 119)])
twopanel('SIT', '06', ('paneel_sit_b.jpg', 'I DROPPED 9 HINTS<br>ABOUT WHAT WE ARE.'), ('paneel_sit_a.jpg', 'HE CAUGHT 1.<br>HE REPLIED “HAHA”.'))
photocard('SIT', '07', 'mood_sit.jpg', ['he said “let’s not put a label on it”.', 'so I had an AI read 8 months of us.'], 84, 'read 8 months of their WhatsApp',
    'You’ve asked him what this is three times. Each time he answered with a plan for that same night. [He isn’t avoiding the question. That is his answer.]', 'I looked at every plan in the chat. The furthest ahead he has ever')
headcard('SIT', '08', 'Eight months of “let’s play it by ear”.', 'read 8 months of their WhatsApp',
    ['A probation period is six months. You’re on month eight.', '[No contract, no title, full hours. That’s not a talking stage. That’s an unpaid internship.]'])
paper('SIT', '09', 'papier-situationship-mot', 'SITUATIONSHIP MOT', [('PARTIES', 'Chloe & Ryan'), ('FIRST REGISTERED', 'never'), ('MILEAGE', '8 months of WhatsApp, read in full'), ('TESTER', 'Ollie')],
    'FAIL', 'no registration document', 'Reasons for failure',
    ['“Play it by ear” used 31 times. Steering not connected to anything.', 'No plan found more than 4 days ahead in 8 months.', '“What are we” raised 3 times. Answered with a plan for that night, 3 times.',
     '“Morning trouble” sent most days. Working well. That’s the confusing part.'], 'Dangerous defects: <span>one driver thinks this is a relationship.</span>',
    ('TESTER’S NOTE', 'He isn’t undecided. [Eight months of four-day plans is a decision.] Ask one question with a date in it. Retest after.  O.'), var='.pp h1{font-size:60px}')
add('SIT', f'SIT_{SETS["SIT"]}_10_cartoon', 'body{background:#f4f1ea}img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}', f'<img src="{img("cartoon_sit.jpg")}">')

if __name__ == "__main__": asyncio.run(gen.main())

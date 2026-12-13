# Voorbeeld-chats (13-12-2026): 32 beelden van een gesprek waarin iemand het rapport van Ollie doorstuurt en de ander reageert.
# Doel (Ivar 13-12): klanten laten zien van wat voor gesprek ze een screenshot kunnen maken. Het zijn zelfgemaakte voorbeelden,
# geen echte klantgesprekken: niet gebruiken als klantreacties of reviews.
# Vier uiterlijken: wa (WhatsApp licht), wad (WhatsApp donker), im (iMessage licht), imd (iMessage donker); 1-op-1 en groepen.
# Draaien: python3 gen.py   (png's naar ../../2026-12-13-voorbeeld-chats/)
import os, sys, asyncio, html, base64
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(REPO, 'generators', 'rel_ex_uk'))
import gen as G
from playwright.async_api import async_playwright
E = html.escape
DEST = os.path.join(REPO, '2026-12-13-voorbeeld-chats'); os.makedirs(DEST, exist_ok=True)
FOTO = os.path.join(REPO, '2026-12-13-rel-ex-uk', 'foto')

TH = {
 'wa':  dict(bg='#efe7dd', hd='#f6f6f6', hc='#111', sub='#667781', inb='#fff', outb='#d9fdd3', tx='#111', tm='#667781', day='#fff', dayc='#54656f', line='#e2e2e2'),
 'wad': dict(bg='#0b141a', hd='#1f2c34', hc='#e9edef', sub='#8696a0', inb='#202c33', outb='#005c4b', tx='#e9edef', tm='#9fb0b8', day='#182229', dayc='#8696a0', line='#1f2c34'),
 'im':  dict(bg='#fff', hd='#f7f7f7', hc='#111', sub='#8e8e93', inb='#e9e9eb', outb='#0a84ff', tx='#111', tm='#8e8e93', day='transparent', dayc='#8e8e93', line='#e3e3e3'),
 'imd': dict(bg='#000', hd='#161616', hc='#fff', sub='#8e8e93', inb='#262629', outb='#0a84ff', tx='#fff', tm='#8e8e93', day='transparent', dayc='#8e8e93', line='#222'),
}
LINKFOTO = 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(DEST, 'ollie_linkfoto.jpg'), 'rb').read()).decode()   # standaardfoto bij de link
NAMEC = ['#e26a4a', '#3b8fd9', '#8a5bd6', '#2fa36b', '#d9478a', '#c2901b']
AVC = ['#f2b8a0', '#a8c8f0', '#c9b6f2', '#a9dcc0', '#f3b3cf', '#ecd28a', '#b9d3c2', '#d6c1ae']

PROF = os.path.join(DEST, 'profielfotos')   # <chatnummer>_<naam>.jpg; groepsfoto = <chatnummer>_groep.jpg
CUR = {'nn': '', 'title': '', 'group': False}
def avatar(name, av, d, i=0):
    key = 'groep' if (CUR['group'] and name == CUR['title']) else ''.join(c for c in name.split(' ')[0].lower() if c.isalpha())
    pf = os.path.join(PROF, f"{CUR['nn']}_{key}.jpg")
    if os.path.exists(pf): return f'<img src="data:image/jpeg;base64,{base64.b64encode(open(pf, "rb").read()).decode()}" style="width:{d}px;height:{d}px;border-radius:50%;object-fit:cover;flex:none">'
    if av: return f'<img src="data:image/jpeg;base64,{base64.b64encode(open(os.path.join(FOTO, av), "rb").read()).decode()}" style="width:{d}px;height:{d}px;border-radius:50%;object-fit:cover;flex:none">'
    ini = ''.join(c for c in name if c.isalpha())[:1].upper()
    return f'<span style="width:{d}px;height:{d}px;border-radius:50%;background:{AVC[i % len(AVC)]};color:#3a342c;font-weight:700;font-size:{int(d*.42)}px;display:inline-flex;align-items:center;justify-content:center;flex:none">{ini}</span>'

def render(theme, title, sub, av, rows, clock='21:14', group=None):
    t = TH[theme]; im = theme.startswith('im'); dark = theme in ('wad', 'imd')
    names = {n: i for i, n in enumerate(group or [])}
    css = G.BASE + G.OLCSS + f'''html,body{{height:auto}}body{{background:{t['bg']};color:{t['tx']};overflow:visible;padding-bottom:46px}}
.sb{{height:84px;display:flex;align-items:flex-end;justify-content:space-between;padding:0 58px 4px;font-weight:700;font-size:34px;background:{t['hd']};color:{t['hc']}}}.sb span{{font-size:26px;letter-spacing:5px}}
.hd{{background:{t['hd']};color:{t['hc']};border-bottom:2px solid {t['line']};display:flex;align-items:center;gap:22px;padding:14px 40px 20px}}
.hd .bk{{font-size:56px;font-weight:400;color:{'#0a84ff' if im else t['hc']};margin-right:2px;line-height:1}}.hd b{{font-size:38px;display:block}}.hd small{{font-size:26px;color:{t['sub']};display:block;margin-top:2px}}
.hd .ic{{margin-left:auto;font-size:40px;color:{'#0a84ff' if im else t['hc']};letter-spacing:26px;opacity:.9}}
.hd.c{{flex-direction:column;gap:8px;padding:8px 40px 16px;position:relative}}.hd.c .bk{{position:absolute;left:40px;top:26px}}.hd.c .ic{{position:absolute;right:26px;top:34px}}.hd.c b{{font-size:28px;font-weight:500}}
.c{{display:flex;flex-direction:column;gap:{14 if im else 12}px;padding:26px 30px 0}}
.day{{align-self:center;background:{t['day']};color:{t['dayc']};font-size:{24 if im else 26}px;padding:8px 22px;border-radius:14px;margin:4px 0 8px;{'' if im else 'box-shadow:0 1px 1px rgba(0,0,0,.12);'}}}
.m{{max-width:800px;font-size:39px;line-height:1.28;padding:{'18px 26px 20px' if im else '14px 20px 14px 22px'};border-radius:{36 if im else 22}px;position:relative;word-wrap:break-word}}
.in{{align-self:flex-start;background:{t['inb']}}}.out{{align-self:flex-end;background:{t['outb']};color:{'#fff' if im or theme == 'wad' else t['tx']}}}
.m i{{font-style:normal;font-size:24px;color:{t['tm']};float:right;margin:14px 0 -4px 18px;display:inline-flex;gap:6px;align-items:center}}.out i{{color:{'#cfe9df' if theme == 'wad' else t['tm']}}}
.m .nm{{display:block;font-size:27px;font-weight:700;margin-bottom:2px}}
.g{{display:flex;align-items:flex-end;gap:12px;align-self:flex-start}}.g .m{{max-width:740px}}
.gn{{font-size:24px;color:{t['sub']};margin:6px 0 -8px 84px}}
.lk{{align-self:flex-end;width:760px;background:{t['outb'] if not im else t['inb']};border-radius:{30 if im else 22}px;padding:{0 if im else 8}px;overflow:hidden}}
.lk .p{{background:#141416;border-radius:{0 if im else 16}px;padding:34px 34px 38px;color:#fff}}.lk .p small{{display:flex;align-items:center;gap:12px;font-size:25px;font-weight:700;margin-bottom:16px}}
.lk .ph{{display:block;width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:{0 if im else 16}px}}
.lk .f{{padding:16px 22px 16px;color:{t['tx'] if im else ('#fff' if theme == 'wad' else t['tx'])}}}.lk .f b{{font-size:33px;line-height:1.22;display:block;margin-bottom:4px}}.lk .f span{{font-size:26px;opacity:.6}}
.dl{{align-self:flex-end;font-size:23px;color:{t['tm']};margin:-6px 12px 0 0}}'''
    if im:
        head = f'<div class="hd c"><span class="bk">‹</span>{avatar(title, av, 104) if not group else "<div style=\"display:flex;gap:6px\">" + "".join(avatar(n, None, 78, i) for i, n in enumerate(group[:3])) + "</div>"}<b>{E(title)} ›</b><span class="ic">▢</span></div>'
    else:
        head = f'<div class="hd"><span class="bk">‹</span>{avatar(title, av, 92)}<div><b>{E(title)}</b><small>{E(sub)}</small></div><span class="ic">▢☏</span></div>'
    out = []
    rows = [r for i, r in enumerate(rows) if not (r[0] == 'dl' and rows[i - 1][0] != 'out')]   # 'Delivered' alleen onder een eigen bericht
    for r in rows:
        k = r[0]
        if k == 'd': out.append(f'<div class="day">{E(r[1])}</div>')
        elif k == 'out':
            tm = '' if im else f'<i>{r[2]} {G.TICK}</i>'
            out.append(f'<div class="m out">{E(r[1])}{tm}</div>')
        elif k == 'in':
            who, txt, tm = r[1], r[2], r[3]
            tmh = '' if im else f'<i>{tm}</i>'
            if group:
                i = names.get(who, 0)
                if im: out.append(f'<div class="gn">{E(who)}</div><div class="g">{avatar(who, None, 62, i)}<div class="m in">{E(txt)}</div></div>')
                else: out.append(f'<div class="g">{avatar(who, None, 62, i)}<div class="m in"><span class="nm" style="color:{NAMEC[i % len(NAMEC)]}">{E(who)}</span>{E(txt)}{tmh}</div></div>')
            else: out.append(f'<div class="m in">{E(txt)}{tmh}</div>')
        elif k == 'lk':
            tm = '' if im else f'<span style="float:right;font-size:24px;opacity:.7;display:inline-flex;gap:6px;align-items:center">{r[2]} {G.TICK}</span>'
            out.append(f'<div class="lk"><img class="ph" src="{LINKFOTO}"><div class="f"><b>{E(r[1])}</b><span>whatolliethinks.com</span>{tm}</div></div>')
        elif k == 'lkin':
            out.append(f'<div class="lk" style="align-self:flex-start;background:{t["inb"]}"><img class="ph" src="{LINKFOTO}"><div class="f" style="color:{t["tx"]}"><b>{E(r[1])}</b><span>whatolliethinks.com</span><span style="float:right;font-size:24px">{r[2]}</span></div></div>')
        elif k == 'dl': out.append('<div class="dl">Delivered</div>')
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body><div class="sb">{clock}<span>●●● ▮</span></div>{head}<div class="c">{"".join(out)}</div></body></html>'

C = []   # (bestandsnaam, html)
def chat(nn, slug, theme, title, rows, sub='online', av=None, clock='21:14', group=None):
    if group and not theme.startswith('im'): sub = ', '.join(group) + ', You'
    CUR.update(nn=nn, title=title, group=bool(group))
    C.append((f'chat_{nn}_{theme}_{slug}', render(theme, title, sub, av, rows, clock, group)))

# ---------------- de 32 gesprekken ----------------
chat('01', 'relatie_vaatwasser', 'wa', 'Rob ❤️', [('d', 'Today'), ('out', 'I need you to read this. All of it.', '21:02'),
 ('lk', 'Eleven Years, One Dishwasher and the Row You Keep Having Instead of the Real One', '21:02'),
 ('in', 0, 'is this one of those AI things', '21:04'), ('out', 'just read it', '21:04'), ('in', 0, 'I’ve read it', '21:19'), ('in', 0, 'the dishwasher bit is unfair', '21:19'),
 ('in', 0, 'accurate. but unfair', '21:20'), ('out', 'page 3', '21:20'), ('in', 0, 'ok I’m coming downstairs', '21:26')], av='av_rob.jpg', clock='21:26')
chat('02', 'situationship_vriendin', 'imd', 'Meg', [('d', 'Today 23:11'), ('out', 'ok I NEED to show you this'), ('lk', 'Eight Months of “Let’s Not Put a Label on It”'),
 ('in', 0, 'STOP', ''), ('in', 0, '“he plans up to thursday and not a day further” 💀', ''), ('in', 0, 'are you sending it to him', ''), ('out', 'already did'),
 ('in', 0, 'AND???', ''), ('out', 'he’s been typing for 9 minutes'), ('dl',)], av='av_meg.jpg', clock='23:20')
chat('03', 'vriendinnen_spa', 'wa', 'The Girls 🥂', [('d', 'Today'), ('lk', 'Four Women, One Cancelled Spa Day and a Group Chat That Never Sleeps', '19:40'),
 ('out', 'I had an AI read our chat and I’m crying', '19:40'), ('in', 'Zoe', 'STOPPP', '19:41'), ('in', 'Priya', 'omg', '19:41'), ('in', 'Hannah', 'why does it know I never reply', '19:44'),
 ('in', 'Zoe', '“Hannah reads everything and answers nothing” is so accurate it’s scary', '19:45'), ('in', 'Hannah', 'I’m leaving this group', '19:45'),
 ('in', 'Priya', 'you won’t. it says that too', '19:46')], group=['Zoe', 'Priya', 'Hannah'], clock='19:46')
chat('04', 'moeder_gegeten', 'im', 'Mum', [('d', 'Today 18:03'), ('out', 'mum I put our whole chat into an AI'), ('in', 0, 'Why', ''), ('lk', 'Nine Years of “Have You Eaten”'),
 ('in', 0, 'I am not reading that', ''), ('d', 'Today 18:41'), ('in', 0, 'I have read it.', ''), ('in', 0, 'I do not ask that often.', ''), ('out', '614 times mum'), ('in', 0, 'Well have you', '')], clock='18:42')
chat('05', 'bestevriend_geen-date', 'wad', 'Josh', [('d', 'Today'), ('lk', 'Five Years and 184 Times “Not a Date”', '22:10'), ('in', 0, 'what is this', '22:12'),
 ('out', 'read page 2', '22:12'), ('in', 0, 'we said that 184 times??', '22:21'), ('out', 'it counted', '22:21'), ('in', 0, 'ok', '22:24'), ('in', 0, 'film at mine friday', '22:24'),
 ('out', 'is that a date', '22:25'), ('in', 0, '…what if it was', '22:31')], av='av_bf.jpg', clock='22:31')
chat('06', 'ex_uit-het-niets', 'wa', 'Liv 🌸', [('d', 'Today'), ('out', 'he says it came out of nowhere. so I had Ollie read all 3 years', '08:12'), ('lk', 'It Didn’t Start in July', '08:12'),
 ('in', 0, 'BABE', '08:20'), ('in', 0, '“you can stop looking for the one thing you got wrong” I’m sobbing on the bus', '08:21'), ('out', 'I’ve read it nine times', '08:22'),
 ('in', 0, 'proud of you. now delete his number', '08:22'), ('out', 'page 4 says that too', '08:23')], av='av_liv.jpg', clock='08:23')
chat('07', 'mannengroep_voetbal', 'imd', 'lads ⚽', [('d', 'Today 20:02'), ('lk', 'Six Lads, One Group Chat and Ten Years of “Who’s Driving”'), ('out', 'did the ollie thing on our chat 😭'),
 ('in', 'Kev', 'HAHAHA', ''), ('in', 'Tom', 'I’m dying', ''), ('in', 'Dan', '“Dan has said he’s coming 212 times and turned up to 31”', ''), ('in', 'Dan', 'slander', ''),
 ('in', 'Kev', 'it’s maths mate', '')], group=['Kev', 'Tom', 'Dan'], clock='20:09')
chat('08', 'relatie_hij-stuurt', 'wa', 'Mark', [('d', 'Today'), ('in', 0, 'Did the AI thing on our chat while you were at your mum’s', '16:31'),
 ('lkin', 'Fourteen Years of “Leave It With Me”', '16:31'), ('out', 'you did WHAT', '16:33'), ('in', 0, 'Read page 3. I had no idea', '16:33'),
 ('out', 'I’m sat in the car park', '16:52'), ('in', 0, 'Tea’s on. And I’ve booked the dentist', '16:53'), ('out', 'who are you', '16:53')], av='av_rob2.jpg', clock='16:53')
chat('09', 'zus_jurk', 'im', 'Ellie', [('d', 'Today 13:27'), ('out', 'I put our chat in that AI'), ('lk', 'Two Sisters, One Borrowed Dress and a Decade of “Did You Take My…”'),
 ('in', 0, 'I never took the green dress', ''), ('out', 'page 2 has the date'), ('in', 0, '…', ''), ('in', 0, 'ok I took the green dress', ''), ('out', 'THANK YOU'), ('dl',)], av='av_ella.jpg', clock='13:35')
chat('10', 'situationship_hij', 'wad', 'Ryan', [('d', 'Today'), ('lk', 'Eight Months of “Let’s See How the Week Goes”', '22:58'), ('in', 0, 'who wrote this', '23:06'),
 ('out', 'an AI. it read all 8 months', '23:06'), ('in', 0, 'it’s a bit harsh', '23:07'), ('out', 'it’s a list of things you said', '23:07'), ('in', 0, 'that’s fair', '23:11'),
 ('in', 0, 'can we talk tomorrow. properly', '23:11'), ('out', '8pm', '23:12')], av='av_sit.jpg', clock='23:12')
chat('11', 'familie_duimpje', 'wa', 'Family 🏡', [('d', 'Today'), ('lk', 'One Mum, Three Kids and a Dad Who Replies With a Thumbs Up', '12:15'), ('in', 'Mum', 'What is this', '12:18'),
 ('in', 'Sam', 'DAD 💀', '12:19'), ('in', 'Dad', '👍', '12:24'), ('in', 'Sam', 'HE DID IT AGAIN', '12:24'), ('in', 'Mum', 'It says I send 9 weather updates a week. That is not true.', '12:30'),
 ('out', 'it’s 11 mum', '12:30')], group=['Mum', 'Sam', 'Dad'], clock='12:30')
chat('12', 'werkcrush_email', 'im', 'Jess', [('d', 'Today 12:48'), ('lk', 'Six Months of “Did You See My Email”'), ('out', 'read this immediately'), ('in', 0, 'HAHAHA', ''),
 ('in', 0, 'amy that man emails you just to say hi', ''), ('out', 'what do I do'), ('in', 0, 'reply to the email 👀', ''), ('dl',)], av='av_jess.jpg', clock='12:55')
chat('13', 'lange-afstand_vlucht', 'wa', 'Leo ✈️', [('d', 'Today'), ('lk', 'Eleven Months, Two Time Zones and One Goodnight Every Night', '07:05'), ('in', 0, 'you put us in an AI?', '07:31'),
 ('out', 'read the last page', '07:31'), ('in', 0, '“he has never once gone to sleep first”', '07:40'), ('in', 0, 'that’s because I wait for yours', '07:40'), ('out', 'I KNOW. it says that', '07:41'),
 ('in', 0, 'looking at flights', '07:44')], av='av_sam.jpg', clock='07:44')
chat('14', 'ex_hope-youre-good', 'imd', 'Soph', [('d', 'Today 00:16'), ('out', 'he texted “hope you’re good” again. so I asked Ollie'), ('lk', '“Hope You’re Good”, Every Six Weeks'),
 ('in', 0, 'NO', ''), ('in', 0, 'tell me you didn’t reply', ''), ('out', 'I didn’t. page 5 told me not to'), ('in', 0, 'I love page 5', ''), ('dl',)], av='av_soph.jpg', clock='00:21')
chat('15', 'huisgenoten_vuilnis', 'wa', 'Flat 4B 🏠', [('d', 'Today'), ('lk', 'Four Housemates and One Bin Rota Nobody Has Ever Followed', '18:20'), ('in', 'Kat', 'who told it about the bins', '18:22'),
 ('in', 'Mo', '“Mo has said I’ll do it later 96 times” I feel attacked', '18:25'), ('in', 'Kat', 'later when, Mo', '18:25'), ('in', 'Mo', 'later', '18:26'),
 ('out', 'it predicted that reply. page 2', '18:26')], group=['Kat', 'Mo', 'Isla'], clock='18:26')
chat('16', 'vader_drive-safe', 'im', 'Dad', [('d', 'Today 17:10'), ('lk', 'Twenty Words a Week, and Every One of Them Counts'), ('out', 'dad I had an AI read our texts'), ('in', 0, 'Ok', ''),
 ('in', 0, 'What did it say', ''), ('out', 'that you say “drive safe” every single time'), ('in', 0, 'Well do', ''), ('out', '😭'), ('dl',)], clock='17:14')
chat('17', 'vriendin_voicenotes', 'wad', 'Beth', [('d', 'Today'), ('lk', 'Twelve Years, Two Cities and “Omg Yes” in Under a Minute', '20:44'), ('in', 0, 'what does that mean', '20:50'),
 ('out', 'it says you reply “omg yes” 40 seconds after I send a 9 minute voice note', '20:51'), ('in', 0, '…that’s efficiency', '20:51'), ('out', '😂', '20:52'),
 ('in', 0, 'love you. ring me sunday. properly', '20:53')], av='av_beth.jpg', clock='20:53')
chat('18', 'relatie_whatever-you-fancy', 'wa', 'Callum', [('d', 'Today'), ('out', 'don’t be mad', '17:48'), ('lk', 'Three Years of “Whatever You Fancy”', '17:48'), ('in', 0, 'what’s that', '17:50'),
 ('out', 'an AI read our chat. it’s mostly about dinner', '17:50'), ('in', 0, '“he has picked the restaurant 4 times in 3 years”', '17:58'), ('in', 0, 'ok that’s fair. I’m choosing tonight', '17:58'),
 ('out', 'where', '17:59'), ('in', 0, 'whatever you fancy', '17:59'), ('out', 'CALLUM', '17:59')], clock='17:59')
chat('19', 'vrijgezellen_villa', 'imd', 'hen do 👰', [('d', 'Today 21:33'), ('lk', 'Nine Women, One Hen Do and 2,300 Messages About a Villa'), ('in', 'Lauren', 'I’m removing myself from my own hen do', ''),
 ('in', 'Priya', 'the villa section 😭', ''), ('in', 'Em', '“Em has voted in zero polls”', ''), ('in', 'Em', 'I was busy', ''), ('in', 'Lauren', 'for five months??', ''),
 ('out', 'it has a whole page on the polls')], group=['Lauren', 'Priya', 'Em'], clock='21:39')
chat('20', 'situationship_good-morning', 'wa', 'Hannah', [('d', 'Today'), ('out', 'ok be honest with me', '13:02'), ('lk', 'Six Months of “Good Morning” and Nothing After Lunch', '13:02'), ('in', 0, 'oh babe', '13:10'),
 ('in', 0, '“he’s there before 9 and gone by noon”', '13:10'), ('in', 0, 'that’s not a boyfriend that’s a paper round', '13:11'), ('out', '😭😭', '13:11'), ('out', 'I’m asking him tonight', '13:12'),
 ('in', 0, 'good. I’m on standby', '13:12')], clock='13:12')
chat('21', 'relatie_24-jaar', 'im', 'Dave', [('d', 'Today 15:20'), ('lk', 'Twenty-Four Years and the Couple You Forgot to Be'), ('in', 0, 'Read it in the van.', ''), ('in', 0, 'Didn’t think there’d be much left to find after 24 years.', ''),
 ('in', 0, 'Booked the Lakes for the 14th. Just us.', ''), ('out', 'Dave you legend'), ('out', 'who’s having the dog'), ('in', 0, 'Sorted.', '')], clock='15:48')
chat('22', 'bestevriend_hij-vertelt', 'wad', 'Ciaran', [('d', 'Today'), ('out', 'mate. ran my chat with Aoife through that AI', '19:02'), ('lk', 'Four Years of “You’re Like a Brother to Me”', '19:02'), ('in', 0, 'and', '19:05'),
 ('out', 'page 3. “she has asked your opinion on every man except one”', '19:05'), ('in', 0, 'which one', '19:06'), ('out', 'me you eejit', '19:06'), ('in', 0, 'oh', '19:06'), ('in', 0, 'OH', '19:07'),
 ('in', 0, 'tell her today', '19:07')], clock='19:07')
chat('23', 'relatie_baby', 'wa', 'Sam', [('d', 'Today'), ('lk', 'Our Messages Since the Baby: Nappies, Naps and One “I Miss You”', '21:40'), ('in', 0, 'one??', '21:44'), ('out', 'one. 3 March. 02:14', '21:44'),
 ('in', 0, 'I meant it', '21:45'), ('out', 'I know. it says I never replied', '21:45'), ('in', 0, 'you’d fallen asleep mid text', '21:46'), ('out', 'can we get a babysitter', '21:46'),
 ('in', 0, 'already messaging my mum', '21:47')], clock='21:47')
chat('24', 'studievrienden_reunie', 'im', 'uni lot 🎓', [('d', 'Today 19:15'), ('lk', 'Seven Friends, Six Cities and the Reunion That Has Been “Soon” Since 2022'), ('in', 'Tom', 'it called us out', ''),
 ('in', 'Ana', '“the word soon appears 143 times”', ''), ('in', 'Jay', 'right. dates. now', ''), ('in', 'Ana', '14 March?', ''), ('in', 'Tom', 'can’t', ''), ('in', 'Jay', 'IT SAID YOU’D SAY THAT', '')],
 group=['Tom', 'Ana', 'Jay'], clock='19:22')
chat('25', 'ex_sorry', 'wad', 'Mia', [('d', 'Today'), ('out', 'day 40. had Ollie read the whole chat before I delete it', '22:30'), ('lk', 'Two Years, and the Apologies Only Went One Way', '22:30'), ('in', 0, 'send me page 2', '22:34'),
 ('in', 0, '“you said sorry 212 times. he said it 9”', '22:39'), ('in', 0, 'I could have told you that for free', '22:39'), ('out', 'you did. repeatedly', '22:40'), ('in', 0, 'and yet 💅', '22:40')], clock='22:40')
chat('26', 'bestevriend_cafe', 'wa', 'Tom', [('d', 'Today'), ('lk', 'Seven Years, One Plan B and the Couple Everyone Sees But Them', '10:02'), ('in', 0, '“everyone sees” who’s everyone', '10:09'),
 ('out', 'your mum. my mum. the man at the café', '10:09'), ('in', 0, 'the café man doesn’t count', '10:10'), ('out', 'he asked if we wanted our usual table', '10:10'), ('in', 0, '…', '10:14'),
 ('in', 0, 'café at 6?', '10:14'), ('out', 'ok', '10:15')], av='av_sam.jpg', clock='10:15')
chat('27', 'praatfase_tandarts', 'im', 'Bea', [('d', 'Today 22:04'), ('lk', 'Five Weeks of Talking and He Remembers Your Dentist Appointment'), ('in', 0, 'wait this is GOOD', ''), ('in', 0, 'he asked how the dentist went', ''),
 ('in', 0, 'men do not ask about dentists for fun', ''), ('out', 'so I should text him'), ('in', 0, 'like a normal person. yes', ''), ('dl',)], av='av_chloe.jpg', clock='22:09')
chat('28', 'boekenclub_wijn', 'wad', 'Book Club 📚', [('d', 'Today'), ('lk', 'Eight Women, One Book Club and Four Books Actually Finished', '20:15'), ('in', 'Sue', 'Four seems high', '20:17'),
 ('in', 'Jan', '“the word wine appears 1,204 times. the word chapter, 12”', '20:19'), ('in', 'Sue', '12 seems high', '20:19'), ('in', 'Carol', 'I have never been so seen', '20:21'),
 ('out', 'next month we’re reading the report', '20:22')], group=['Sue', 'Jan', 'Carol'], clock='20:22')
chat('29', 'broers_voetbal', 'wa', 'Jack', [('d', 'Today'), ('lk', 'Two Brothers and a Chat That Is 80% Football Scores', '18:05'), ('in', 0, 'what’s the other 20', '18:09'),
 ('out', '“you alright?” “yeah you?” “yeah”', '18:09'), ('in', 0, 'sounds right', '18:10'), ('out', 'it says that’s how we say I love you', '18:10'), ('in', 0, 'bit much', '18:11'),
 ('in', 0, '…you alright though?', '18:13'), ('out', 'yeah. you?', '18:13'), ('in', 0, 'yeah', '18:13')], clock='18:13')
chat('30', 'relatie_appt-eerst', 'im', 'Ben', [('d', 'Today 09:12'), ('lk', 'Two Years In and He Still Says Good Morning First'), ('in', 0, 'do I', ''), ('out', 'nearly every day. it checked'), ('in', 0, 'go on then, show your friends', ''),
 ('out', 'already in the group chat'), ('in', 0, 'of course it is', ''), ('dl',)], clock='09:15')
chat('31', 'werkvriendin_greg', 'wad', 'Nadia (work wife)', [('d', 'Today'), ('lk', 'Three Years of Desk Gossip and 480 “Are You Seeing This”', '11:42'), ('in', 0, '480???', '11:43'), ('out', 'it’s mostly about Greg', '11:43'),
 ('in', 0, 'it’s ALWAYS Greg', '11:43'), ('in', 0, 'lunch?', '11:44'), ('out', 'it says we’ve said that 311 times too', '11:44')], clock='11:44')
chat('32', 'oma_love-nan', 'wa', 'Nan 🌷', [('d', 'Today'), ('lk', 'Four Years of Texts With Nan, Signed “Love Nan” Every Time', '14:20'), ('in', 0, 'What is an A I. Love Nan', '14:31'),
 ('out', 'it read our messages nan. it says you sign every single one', '14:32'), ('in', 0, 'Well how else would you know its me. Love Nan', '14:36'), ('out', '😭 never change', '14:36'),
 ('in', 0, 'I shant. Love Nan', '14:40')], clock='14:40')

async def main():
    only = set(sys.argv[1:])
    for f in os.listdir(DEST):
        if f.startswith('chat_') and f.endswith('.png') and (not only or f.split('_')[1] in only): os.remove(os.path.join(DEST, f))
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 900})
        for name, h in C:
            if only and name.split('_')[1] not in only: continue
            await pg.set_content(h); await pg.wait_for_timeout(120)
            await pg.screenshot(path=os.path.join(DEST, name + '.png'), full_page=True)
        await b.close()
    print(len(C), 'chats')

if __name__ == '__main__': asyncio.run(main())

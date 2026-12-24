# Statics-agent run 8 (25-12-2026): 20 statics op basis van wat onze winnaars gemeen hebben
# (claude/beste-ads-roas-2026-12-24.md): één scherpe bewering over hem of over haar eigen rol die tegen haar gevoel ingaat,
# in de vier vormen die bij ons wonnen of dichtbij zaten: (a) vergelijkkaart, (b) donkere chat met Ollie-kaart,
# (c) korte brief, (d) tekstkaart op kleurverloop. Engelse basisversie. Geen AI-beeld. Geen datums met weekdag.
# Draaien: python3 gen.py
import os, json, asyncio, io, html
from PIL import Image, ImageDraw, ImageFont
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); GEN = os.path.dirname(HERE); REPO = os.path.dirname(GEN)
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
DIRN = '2026-12-25-beweringen20'; DEST = os.path.join(REPO, DIRN); os.makedirs(DEST, exist_ok=True)
dm = {}; exec(open(os.path.join(GEN, 'de_mix', 'gen.py')).read().split('\nNOTES = BASE')[0].replace("OUT = '/home/claude/de_mix'", f"OUT = '{OUT}/_u'"), dm)
aw = {}; exec(open(os.path.join(GEN, 'uitleg', 'gen_apology_warning_lock.py')).read().split('V = {}')[0].replace("OUT = '/home/claude/batch1109/v2'", f"OUT = '{OUT}/_u'"), aw)
C8 = open(os.path.join(GEN, 'top10', 'out', 'c8.html')).read()

def chat(cap, name, opener, title, text, hl, follow, reply, t='22:41', me_last=False):
    rows = [('me', opener, t), ('card', title, text, hl)]
    rows += [('them', reply, t), ('me', follow, t)] if me_last else [('me', follow, t), ('them', reply, t)]
    return dm['wa'](name, name[0], rows, caption=cap).replace('<div>Nachricht</div>', '<div>Message</div>')

def compare(head, lh, quotes, stats):
    c = C8
    def sub(a, b):
        nonlocal c
        hit = [v for v in (a, html.escape(a, quote=False), a.replace("'", "&#x27;")) if v in c]; assert hit, a
        for v in hit: c = c.replace(v, b)
    sub('He says “just friends”. Six years of chat disagree.', html.escape(head, quote=False))
    sub('WHAT HE SAYS', lh)
    for a, b in zip(["“we're just friends”", '“i text everyone like this”', "“you're like a sister to me”", "“i'm happy for you two”"], quotes): sub(a, html.escape(b, quote=False))
    old = [('<b>3 min</b>', 'his median reply time. for six years'), ('<b>41×</b>', 'he called you “my person”'), ('<b>½</b>', 'his messages dropped by half every time you dated someone'), ('<b>9 of 10</b>', 'hints he dropped that you never noticed')]
    for (ob, ot), (nb, nt) in zip(old, stats): sub(ob, f'<b>{html.escape(nb, quote=False)}</b>'); sub(ot, html.escape(nt, quote=False))
    c = c.replace('.wm i{width:40px;height:40px;border-radius:50%;background:#111;', '.wm i{width:44px;height:44px;border-radius:50%;background:#fff;box-shadow:0 3px 10px rgba(0,0,0,.18);').replace('border-radius:3px;background:#fff}', 'border-radius:3px;background:#17181C}')
    return c.replace('.hd{padding:60px 56px 36px;font-size:80px', '.hd{padding:56px 56px 32px;font-size:%dpx' % (80 if len(head) < 62 else 66))

def letter(head, ps, bold): return aw['apology'](head, ps, bold, 'Sorry (not sorry),', 1350)

def card(p1, p2, bg):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1350px;overflow:hidden;font-family:'Inter','Noto Color Emoji',sans-serif}}
body{{background:{bg};display:flex;align-items:center;justify-content:center}}
.t{{color:#fff;font-weight:800;font-size:68px;line-height:1.2;letter-spacing:-.02em;text-align:center;padding:0 100px;text-shadow:0 2px 14px rgba(0,0,0,.18)}}
.t p+p{{margin-top:80px}}</style></head><body><div class="t"><p>{html.escape(p1, quote=False)}</p><p>{html.escape(p2, quote=False)}</p></div></body></html>'''

A = {}
def add(n, key, person, form, bron, h, lines): A[f'{n:02d}_{key}'] = dict(person=person, form=form, bron=bron, html=h, lines=lines)

# ---- (b) chat met Ollie-kaart ----
B = [
 (1, 'SIT_chat_we', 'situationship', 'The conversation you two are having without saying it',
  '8 months in and he changes the subject every time. still a situationship 💀', 'Jake', 'ok i put our whole chat into an ai',
  'The word he dodges', 'You wrote “we” 23 times. 21 times he answered with a joke within two messages.', 'He isn’t confused. He hears it every time.',
  '21 out of 23?? explain', 'ok… i didn’t realise i do that. sorry', False),
 (2, 'SIT_chat_noworries', 'situationship', 'The sentence she uses when she’s given up asking',
  'i keep texting my situationship “no worries!” 🙃', 'Ben', 'so i let an ai read our whole chat',
  'What “no worries” does', 'You said “no worries!” 19 times. After each one, his next plan took twice as long.', 'He doesn’t read it as chill. He reads it as permission.',
  'permission??', 'ok that’s fair. i thought you were fine with it', False),
 (3, 'TALK_chat_plans', 'talking stage', 'Who goes dry?',
  '5 weeks of dating and he goes quiet every few days 😭', 'Tom', 'don’t be mad. i gave our chat to an ai',
  'Where he stalls', '8 of his 9 silences started within an hour of you suggesting a day.', 'He likes the chat. Plans are where he stalls.',
  'so it’s not random??', 'no… i panic when it gets real. let me fix that', False),
 (4, 'TALK_chat_haha', 'talking stage', 'What his texts really mean',
  'the guy i’m dating replies “haha” and i never know what it means 💀', 'Sam', 'ok i put our whole chat into an ai',
  'What his “haha” means', '31 of his 38 “haha”-only replies were the last message that night.', 'It isn’t laughing. It’s leaving.',
  'explain yourself', 'haha', False),
 (5, 'PULL_chat_before', 'hij trekt zich terug', 'The affection curve',
  'he’s pulling away and i thought this was the end 😭', 'Dan', 'i let an ai read our whole chat',
  'He’s done this before', 'February: 19 quiet days. August: 22. Both times he came back the same way.', 'You’re on day 17.',
  'you do this every 6 months??', '…i didn’t know it was a pattern. i’m not going anywhere', False),
 (6, 'MAR_chat_itsfine', 'lange relatie', 'The sentence she uses when she’s given up asking',
  '11 years married and i tell my husband “it’s fine” every week 🙃', 'Rob', 'i gave our whole chat to an ai. read this',
  'The sentence you use now', '“It’s fine, don’t worry about it.” 43 times since June. Before June, you asked.', 'He thinks the problem went away.',
  'did you think it went away?', 'honestly? yes. i thought we were good', False),
 (7, 'LDR_chat_visits', 'lange afstand', 'The affection curve',
  '2 years long distance. we keep saying it’ll be fine once we live in the same city 🥲', 'Luke', 'ok i put our whole chat into an ai',
  'Your affection curve', 'It drops within 3 days of all 9 visits. It peaks when the next one is furthest away.', 'You two are best at missing each other.',
  'all 9 visits??', '…i feel that too. we should talk about it', False),
 (8, 'CRUSH_chat_joke', 'crush', 'What you do brilliantly (and what nobody tells you you get wrong)',
  '3 months texting my crush and i keep it light. that’s attractive right 💀', 'Meg', 'ok i put my chat with him into an ai',
  'When he gets serious', 'He opened up 5 times. You replied with a joke within a minute, 5 times.', 'He hasn’t tried since week 9.',
  'i know. i know', 'GIRL', True),
]
for n, key, person, bron, cap, name, op, ti, tx, hl, fo, re_, ml in B:
    add(n, key, person, 'chat met Ollie-kaart', bron, chat(cap, name, op, ti, tx, hl, fo, re_, me_last=ml),
        [cap, name, op, ti, tx, hl] + ([re_, fo] if ml else [fo, re_]))

# ---- (a) vergelijkkaart ----
CMP = [
 (9, 'SIT_compare_upperhand', 'situationship', 'Who has the upper hand: you or him?', 'Your situationship doesn’t have the upper hand. You never used yours.', 'WHAT YOU SAY',
  ['“he decides when we meet”', '“i can’t push him”', '“he’d leave”', '“he’s in control”'],
  [('11 of 11', 'conditions you set that he met within a day'), ('0', 'conditions you ever set about a label'), ('6×', 'you held firm. he came round every time'), ('64%', 'upper hand: you')]),
 (10, 'SIT_compare_planning', 'situationship', 'What his texts really mean', 'Your situationship says he’s bad at planning. The chat says he’s precise.', 'WHAT HE SAYS',
  ['“let’s do something soon”', '“i’m so busy”', '“you pick”', '“i’m bad at this”'],
  [('0', 'plans he made more than a day ahead'), ('17', 'same-day invites. all after 9pm'), ('9 of 9', 'weekend plans were yours'), ('3 weeks', 'how far ahead he plans. for other people')]),
 (11, 'PULL_compare_repeating', 'hij trekt zich terug', 'What he tried to tell you', 'He’s pulling away? He didn’t go quiet. He stopped repeating himself.', 'WHAT HE SAYS',
  ['“i’m just busy”', '“it’s nothing”', '“do what you want”', '“all good”'],
  [('14', 'hints he dropped. you saw 2'), ('11×', 'he raised the same subject'), ('4 months', 'he asked before he stopped'), ('9 March', 'his last hint')]),
 (12, 'BF_compare_onegirl', 'beste vriend', 'Other names in your chat', 'Your best friend knows every guy you dated. Name one girl he mentioned.', 'WHAT HE SAYS',
  ['“tell me everything”', '“nothing to report”', '“he sounds nice”', '“i’m happy for you”'],
  [('14', 'names you told him about'), ('0', 'girls he mentioned. in six years'), ('3 words', 'his average reply when you’re seeing someone'), ('4 days', 'how long he goes quiet after each one')]),
 (13, 'REL_compare_differentway', 'lange relatie', 'How you each show it', 'Your boyfriend stopped saying “I love you”. He says it a different way now.', 'WHAT YOU READ',
  ['“did you eat?”', '“i’ll pick you up”', '“text me when you’re home”', '“ok.”'],
  [('64×', 'always on days you said you were tired'), ('31×', 'and you never once asked'), ('100%', 'of your nights out since 2022'), ('27×', 'only ever after you thank him')]),
]
for n, key, person, bron, head, lh, q, st in CMP:
    add(n, key, person, 'vergelijkkaart', bron, compare(head, lh, q, st), [head, lh] + q + ['WHAT THE CHAT SAYS'] + [x for s in st for x in s] + ['What Ollie Thinks', 'Free preview · ⭐ 4.7 stars'])

# ---- (c) korte brief ----
LET = [
 (14, 'SIT_letter_feb9', 'situationship', 'The moment things started to change between you', 'You think your situationship cooled off in March',
  ['You’ve replayed that argument for months. Eight months of messages say it wasn’t the argument.',
   'Ollie read every one. The chapter is called “The moment things started to change between you”. The date in it is 9 February.'],
  'It’s the day you sent one sentence. The preview is free.'),
 (15, 'EX_letter_nineweeks', 'ex', 'The affection curve', 'You don’t miss your ex. You miss nine weeks in 2023',
  ['Three years of messages. You remember all of it as good.',
   'Ollie read every one and drew the affection curve. It’s high for nine weeks. Then it isn’t.'],
  'The next chapter is “The moment things started to change between you”. The preview is free.'),
 (16, 'MAR_letter_loveyou', 'lange relatie', 'The first “I love you”', 'You and your husband say “love you” every day',
  ['Twelve years of messages. Ollie read every one.',
   'Since month 14, every “love you” comes after logistics. Bins, pick-ups, “home by 7”. It closes the chat. It never opens it.'],
  'Ollie found the last one that did. The preview is free.'),
]
for n, key, person, bron, head, ps, bold in LET:
    add(n, key, person, 'korte brief', bron, letter(head, ps, bold), ['😔', head] + ps + [bold, 'Sorry (not sorry),', 'What Ollie Thinks'])

# ---- (d) tekstkaart ----
CARD = [
 (17, 'TALK_card_toomuch', 'talking stage', 'Are you the problem?', 'i thought i scared off the guy i’m dating by being too much. so i gave an AI our whole chat.',
  'it found the messages he actually went quiet after. they weren’t my long ones.', 'radial-gradient(90% 70% at 85% 80%,#FFC233 0%,#FF8A2A 38%,#FF4F4F 72%,#FF3D6E 100%)'),
 (18, 'EFFORT_card_fourtimes', 'ik doe al het werk', 'What you do brilliantly (and what nobody tells you you get wrong)', 'i told an AI my boyfriend never plans anything. it read all 9,000 of our messages.',
  'he tried four times. it showed me what i replied.', 'radial-gradient(90% 70% at 15% 85%,#5BE3C1 0%,#2FA8D8 40%,#4B5BE0 78%,#6C3BD8 100%)'),
 (19, 'MAR_card_31fights', 'lange relatie', 'What you’re really fighting about', 'my husband and i have had the same fight 31 times. i thought it was about the dishes.',
  'an AI read our chat. 27 of them started after the same four words. mine.', 'radial-gradient(90% 70% at 80% 20%,#FF7EB6 0%,#E0457B 42%,#8E2A8C 78%,#4A1E6E 100%)'),
 (20, 'BF_card_wentfirst', 'beste vriend', 'Who’s more in love', 'i asked an AI if my best friend likes me. it read six years of our chat.',
  'the love meter says i went first.', 'radial-gradient(90% 70% at 20% 20%,#FFD36B 0%,#F59A3C 40%,#D8553B 75%,#8E2F4A 100%)'),
]
for n, key, person, bron, p1, p2, bg in CARD:
    add(n, key, person, 'tekstkaart', bron, card(p1, p2, bg), [p1, p2])

async def main():
    async with async_playwright() as pw:
        br = await pw.chromium.launch()
        for nm, v in A.items():
            p = await br.new_page(viewport=dict(width=1080, height=1350)); f = f'{OUT}/{nm}.html'; open(f, 'w').write(v['html'])
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(250)
            sh = await p.evaluate("[document.documentElement.scrollHeight,document.documentElement.scrollWidth]")
            extra = ''
            if v['form'] == 'chat met Ollie-kaart':
                r = await p.evaluate("(()=>{const a=[...document.querySelectorAll('.th > *')].pop().getBoundingClientRect().bottom;const b=document.querySelector('.inp').getBoundingClientRect().top;return [Math.round(a),Math.round(b)]})()")
                extra = f'laatste bel/invoer {r}' + (' OVERLAP' if r[0] > r[1] - 10 else '')
            if v['form'] == 'vergelijkkaart':
                r = await p.evaluate("(()=>{const a=document.querySelector('.cols').getBoundingClientRect().bottom;const b=document.querySelector('.ft').getBoundingClientRect().top;return [Math.round(a),Math.round(b)]})()")
                extra = f'kolommen/voet {r}' + (' OVERLAP' if r[0] > r[1] - 6 else '')
            Image.open(io.BytesIO(await p.screenshot())).convert('RGB').save(os.path.join(DEST, nm + '.jpg'), quality=92); await p.close()
            print(nm, sh, extra)
        await br.close()
    json.dump({k: dict(person=v['person'], form=v['form'], rapportonderdeel=v['bron'], lines=v['lines'], words=len(' '.join(v['lines']).split())) for k, v in A.items()}, open(os.path.join(HERE, 'tekst.json'), 'w'), ensure_ascii=False, indent=1)
    ks = sorted(A); f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30)
    for s in range(0, 20, 5):
        w, h, pad, top = 540, 675, 12, 50; im = Image.new('RGB', (pad + (w + pad) * 5, top + h + pad), '#111'); d = ImageDraw.Draw(im)
        for i, k in enumerate(ks[s:s + 5]):
            x = pad + i * (w + pad); im.paste(Image.open(os.path.join(DEST, k + '.jpg')).resize((w, h), Image.LANCZOS), (x, top)); d.text((x + 4, 8), f"{int(k[:2])}. {A[k]['person']}", font=f, fill='#FFE14D')
        im.save(os.path.join(DEST, f'overzicht_{s // 5 + 1}.jpg'), quality=88)
asyncio.run(main())

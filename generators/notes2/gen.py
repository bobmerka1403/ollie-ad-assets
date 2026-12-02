import html, json
E_ = html.escape
CSS = """*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:'Inter','Noto Color Emoji',sans-serif}
body{background:#fff;color:#1c1c1e;padding:calc(150px*var(--p)) 96px 0}
.d{text-align:center;color:#9A9AA0;font-size:32px;margin-bottom:26px}
h1{font-size:calc(74px*var(--k));line-height:1.14;font-weight:800;letter-spacing:-.02em;margin-bottom:calc(54px*var(--k))}
li{list-style:none;font-size:calc(45px*var(--k));line-height:1.34;margin-bottom:calc(20px*var(--k));padding-left:44px;position:relative}
li:before{content:"-";position:absolute;left:0}
.end{font-size:calc(45px*var(--k));line-height:1.34;margin-top:calc(50px*var(--k))}
.cur{display:inline-block;width:5px;height:calc(50px*var(--k));background:#E5A800;vertical-align:-8px;margin-left:3px}
"""
ADS = {
 '2_justfriends': ('24 November 2026 at 01:12',
  'things i found out when i let an ai read 4 years of chat with the guy who says we\'re "just friends"',
  ['he replies fastest on the days i mention another guy',
   'every time i got a boyfriend his texts got shorter. every time it ended they doubled',
   'he asks "did you get home safe" after every date. never after a night out with the girls',
   'he says "we should" about things couples do and "you should" about everything else',
   'the ai said: "he\'s been telling you for years. you filed it under friendship"'],
  'i asked him straight. he said "finally"'),
 '3_talking': ('26 November 2026 at 23:07',
  "things i found out when i let an ai read 3 weeks of texts with the guy i'm talking to",
  ["he asked me 34 follow-up questions. the ai said: bored men don't ask follow-up questions",
   'he has never ended a conversation. his last text always has a question in it',
   'he asks about my day before i ask about his. 19 days out of 21',
   "he remembers things i only said once. my interview. my sister's name",
   'the ai\'s verdict: "he isn\'t playing it cool. he\'s terrified of scaring you off"'],
  'so now i have to text him back like a normal person 😭'),
 '4_situationship': ('25 November 2026 at 02:34',
  'things i found out when i let an ai read 5 months of chat with my situationship',
  ['he said "let\'s see where it goes" 21 times. he has never once said where',
   'at 11pm he replies in 40 seconds. at 2pm it takes him 6 hours',
   'his 10 sweetest texts all came within a day of me pulling away',
   'the ai said he gives me exactly enough to keep me here. not one message more',
   'then it wrote one line: "he doesn\'t want a girlfriend. he wants a girlfriend\'s attention with a stranger\'s commitment"'],
  'my best friend wants it framed. i want my 5 months back'),
 '5_ex_wellsee': ('23 November 2026 at 01:58',
  'things i found out when i let an ai read 3 years of chat with my ex',
  ['he said "i love you" 47 times. he said "we\'ll see" 68 times',
   'the first "i love you" came from him. the last one came from me',
   'i said "it\'s okay" 41 times. it wasn\'t okay',
   'the ai found the week it really ended. it was 4 months before he said it',
   'the line i keep rereading: "you weren\'t too much. you were the only one trying"'],
  "i sent him the numbers. he's been typing for a while"),
 '6_ex_problem': ('27 November 2026 at 00:19',
  'things i found out when i let an ai read the chat with my ex to prove he was the problem',
  ['he replied to me in 4 minutes. i took 52',
   'he said "i miss you" 14 times. i said it twice. i said "busy" 84 times',
   'the ai called his reply time "a golden retriever at the door with a tennis ball"',
   "who's the problem: 80% me, 20% him. his 20% was for being too patient",
   'the last line of the report: "now text him an actual apology. no emojis"'],
  'i did. he replied in 4 minutes'),
 '7_pullingaway': ('26 November 2026 at 00:52',
  'things i found out when i let an ai read 3 years of chat with my boyfriend',
  ['the ai found the day it changed. a monday. his first day at the new job',
   "before that week his texts were 11 words long. now they're 3. mine are still 9",
   'we used to say goodnight every night. in april he stopped. i kept going on my own',
   'he hearts my serious messages and writes full sentences for the memes',
   'it counted every way he said "later". 212 times. the ai said: "it wasn\'t you. it was the word later"'],
  "i'm not mad. i'm just done asking"),
 '8_effort': ('27 November 2026 at 23:41',
  'things i found out when i let an ai read 4 years of chat with my boyfriend',
  ["my texts are 4 times longer than his. the ai said he texts like he's charged per word",
   'after every fight i said sorry first. 31 times to his 3',
   'he said "it\'s fine" 212 times. the ai says that means "ask me again"',
   'he asked "did you eat?" 1,206 times. turns out that\'s how he says "i miss you"',
   "i expected a cold guy and a clingy me. the ai saw one person who can't say it and one who can't hear it"],
  "ok. this time i'm telling him what i want 🤍"),
}
for slug,(date,title,items,end) in ADS.items():
    li=''.join(f'<li>{E_(i)}</li>' for i in items)
    h=f'<!doctype html><html style="--k:1;--p:1"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="d">{E_(date)}</div><h1>{E_(title)}</h1><ul>{li}</ul><div class="end" id="end">{E_(end)}<span class="cur"></span></div></body></html>'
    open(f'out/{slug}.html','w').write(h)
json.dump(list(ADS),open('slugs.json','w'))

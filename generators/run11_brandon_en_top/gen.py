# Statics-agent run 11 (25-12-2026, 09:43): Brandons sterkste Engelse static (2723518671414201, sinds 14-11, vier uitzetrondes
# overleefd, rang 3 van 1.310 op vertoningen, tweede versie 1465947203270116 sinds 4-12) als eigen concept voor de UK.
# Concept: praatfase x "bored men don't ask follow-up questions / he isn't playing it cool" x drie looks.
#  1 imsg     donkere iMessage met vriendin + rapportkaart: 1-op-1 Brandon 2723518671414201; zelfde tekst als 2026-11-25_M_talking (UK EUR 8, geen geld gekregen)
#  2 reddit   reddit-post (enige look die in de UK won): tekst van TALK_reddit_3weeks_UK_2026-12-06, zonder de regel "Dramatised example"
#  3 wastrip  lichte WhatsApp met notitiestrook: vorm van Brandon 1627958101626689 (EN, "Mum"), 1138256832122188 (DE), 1117812824218608 (NL), alle sinds 14-11
import os, asyncio, html, json
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); GEN = os.path.dirname(HERE); REPO = os.path.dirname(GEN)
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
DEST = os.path.join(REPO, '2026-12-26-uk-talk-boredmen')
E = lambda s: html.escape(s, quote=False)
D = '2026-12-26'
im = {}; exec(  # kaartkop: schoon afgekapt zoals bij Brandon
open(f'{GEN}/imsg_mix/gen.py').read().split('\nADS = {')[0].replace("OUT = '/home/claude/imsg_mix'", f"OUT = '{OUT}/_u'").replace('border-radius:0 0 40px 40px;padding:0 38px 28px;margin-top:-6px', 'border-radius:40px;padding:26px 38px 28px;margin-top:44px'), im)
s = open(f'{GEN}/uitleg/genI_reddit.py').read()
rd = {}; exec(s.split('\nV = [')[0].replace("OUT = '/home/claude/pools1124/I'", f"OUT = '{OUT}'") + '\ndef page' + s.split('\ndef page')[1].split('\njobs = []')[0], rd)
rd['NOTE'] = ''

T = {}
# 1
c_h, c_p, c_hl = 'Is he actually interested?', "Short answer: yes, and he's bad at hiding it. He asked you a follow-up question 34 times in three weeks. Bored men do not ask follow-up questions.", "He isn't playing it cool. He's terrified of scaring you off."
T[f'TALK_imsg_boredmen_UK_{D}'] = dict(html=im['imsg']('Mia', 'M', [('card', c_h, c_p, c_hl), ('gap',), ('them', 'WAIT. THIS IS GOOD NEWS'), ('them', 'why do you sound sad??'), ('gap',),
    ('me', 'because now i have to text him back like a normal person', '😂'), ('dl', 'Delivered')]),
    lines=['Mia', c_h, c_p, c_hl, 'WAIT. THIS IS GOOD NEWS', 'why do you sound sad??', 'because now i have to text him back like a normal person', 'Delivered'])
# 2
r_t = "I’ve been talking to a guy for 3 weeks and couldn’t tell if he actually likes me, so I uploaded our whole chat to this website called whatolliethinks.com. Turns out the chat already knew."
r_p = ["What we are, according to the chat: talking. How into each other we are: 71 me, 84 him. I did not see that coming.",
       "He asked me 34 follow-up questions in 3 weeks. Ollie’s note: bored men don’t ask follow-up questions.",
       "The hints he dropped: 9. The hints I caught: 1.",
       "Ollie’s #1 finding: he isn’t playing it cool. He’s scared of coming on too strong.",
       "Then the exact text to send him next. I sent it. We’re getting drinks on Thursday."]
T[f'TALK_reddit_boredmen_UK_{D}'] = dict(html=rd['page'](r_t, r_p), lines=[r_t] + r_p + [rd['END'], 'Vote', 'Comment', 'Share'])
# 3
CAP = ['34 follow-up questions in 3 weeks.', 'and you still can’t tell if he likes you 💀']
CH = [('them', 'wait how did the interview go??', '21:02'), ('me', 'good i think! i find out friday', '21:09'),
      ('them', 'what did they ask? did the scary one show up', '21:10'), ('them', 'also did your sister get the flat in the end', '21:10')]
N1, N2, N3 = "Ollie’s report, after reading all 3 weeks", "He asked you a follow-up question 34 times in three weeks. Bored men do not ask follow-up questions.", "He isn’t playing it cool. He’s terrified of scaring you off."
def wastrip():
    b = ''.join(f'<div class="b {k}">{E(t)}<i>{tm}</i></div>' for k, t, tm in CH)
    cap = ''.join(f'<div><span>{E(c)}</span></div>' for c in CAP)
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1350px;overflow:hidden;font-family:Inter,'Noto Color Emoji',sans-serif}}
body{{background:#EFE7DC;position:relative}}
.sb{{height:86px;background:#F6F5F3;display:flex;align-items:flex-end;justify-content:space-between;padding:0 62px 10px;font-size:34px;font-weight:600;color:#111}}
.sb .r{{display:flex;gap:12px;align-items:center}}.sig{{display:flex;gap:4px;align-items:flex-end}}.sig i{{width:7px;background:#111;border-radius:2px;display:block}}
.bat{{width:52px;height:25px;border:3px solid #111;border-radius:8px;position:relative}}.bat:before{{content:"";position:absolute;left:3px;top:3px;bottom:3px;width:26px;background:#111;border-radius:3px}}
.top{{height:132px;background:#F6F5F3;display:flex;align-items:center;padding:0 40px;gap:24px;border-bottom:2px solid #E2DFDA}}
.back{{width:26px;height:26px;border-left:5px solid #111;border-bottom:5px solid #111;transform:rotate(45deg);margin:0 10px 0 14px}}
.av{{width:92px;height:92px;border-radius:50%;background:linear-gradient(#9AA7B1,#6C7A85);color:#fff;font-size:42px;font-weight:600;display:grid;place-items:center}}
.nm{{font-size:40px;font-weight:600;color:#111;line-height:1.1}}.nm small{{display:block;font-size:27px;font-weight:400;color:#6B6F73;margin-top:5px}}
.ics{{margin-left:auto;display:flex;gap:44px;align-items:center}}.cam{{width:46px;height:33px;border:4px solid #111;border-radius:9px;position:relative}}.cam:after{{content:"";position:absolute;right:-19px;top:3px;border:9px solid transparent;border-right:14px solid #111}}
.ph{{width:34px;height:34px;border:4px solid #111;border-radius:50% 50% 50% 8px;transform:rotate(-45deg);margin-right:8px}}
.cap{{text-align:center;margin-top:30px;display:flex;flex-direction:column;gap:8px;align-items:center}}.cap span{{background:#111;color:#fff;font-size:40px;font-weight:800;padding:8px 22px;border-radius:12px;display:inline-block}}
.th{{padding:22px 44px 0;display:flex;flex-direction:column;gap:16px}}
.b{{font-size:42px;line-height:1.28;padding:18px 26px 16px;border-radius:24px;max-width:800px;color:#111;box-shadow:0 2px 3px rgba(0,0,0,.10)}}
.b i{{font-style:normal;color:#7C8085;font-size:25px;margin-left:18px;float:right;margin-top:19px}}
.them{{align-self:flex-start;background:#fff;border-top-left-radius:6px}}.me{{align-self:flex-end;background:#D9FDD3;border-top-right-radius:6px}}.me i:after{{content:" ✓✓";color:#34B7F1;letter-spacing:-6px}}
.note{{position:absolute;left:0;right:0;bottom:0;background:#fff;padding:36px 56px 54px;box-shadow:0 -6px 24px rgba(0,0,0,.10)}}
.who{{display:flex;align-items:center;gap:18px;font-size:29px;font-weight:700;color:#111;margin-bottom:14px}}
.ol{{width:62px;height:62px;border-radius:50%;background:#fff;border:3px solid #E4DDD3;position:relative;flex:none}}
.ol:before,.ol:after{{content:"";position:absolute;top:17px;width:8px;height:16px;border-radius:50%;background:#2B2622}}.ol:before{{left:19px}}.ol:after{{right:19px}}
.ol b{{position:absolute;top:35px;width:11px;height:7px;border-radius:50%;background:#F7B6C2}}.ol b:first-child{{left:9px}}.ol b:last-child{{right:9px}}
.note p{{font-size:37px;line-height:1.36;color:#1b1b1b}}
.note .hl{{margin-top:16px;font-size:50px;font-weight:700;line-height:1.3}}.note mark{{background:#FFE14D;color:#111;padding:3px 8px;-webkit-box-decoration-break:clone;box-decoration-break:clone}}
</style></head><body>
<div class="sb"><span>21:14</span><span class="r"><span class="sig"><i style="height:10px"></i><i style="height:15px"></i><i style="height:20px"></i><i style="height:25px"></i></span><span class="bat"></span></span></div>
<div class="top"><div class="back"></div><div class="av">H</div><div class="nm">Harry<small>online</small></div><div class="ics"><div class="cam"></div><svg width="44" height="44" viewBox="0 0 24 24" style="margin-left:14px"><path d="M6.6 2.5 9.4 2l1.7 4.6-2.2 1.6c.9 2.3 2.6 4 4.9 4.9l1.6-2.2L20 12.6l-.5 2.8c-.3 1.6-1.7 2.7-3.3 2.6C9.5 17.5 4.5 12.500 4 5.800c-.1-1.600 1-3 2.600-3.300z" fill="none" stroke="#111" stroke-width="1.9" stroke-linejoin="round" transform="translate(0,2)"/></svg></div></div>
<div class="cap">{cap}</div><div class="th">{b}</div>
<div class="note"><div class="who"><span class="ol"><b></b><b></b></span>{E(N1)}</div><p>{E(N2)}</p><p class="hl"><mark>{E(N3)}</mark></p></div></body></html>'''
T[f'TALK_wastrip_boredmen_UK_{D}'] = dict(html=wastrip(), lines=CAP + ['21:14', 'Harry', 'online'] + [f'{t} ({tm})' for _, t, tm in CH] + [N1, N2, N3])

async def main():
    async with async_playwright() as pw:
        br = await pw.chromium.launch(); p = await br.new_page(viewport={'width': 1080, 'height': 1350})
        for k, v in T.items():
            f = f'{OUT}/{k}.html'; open(f, 'w').write(v['html'])
            await p.goto('file://' + f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
            await p.screenshot(path=f'{DEST}/{k}.jpg', type='jpeg', quality=93)
        await br.close()
    json.dump({k: v['lines'] for k, v in T.items()}, open(f'{HERE}/tekst.json', 'w'), ensure_ascii=False, indent=1)
asyncio.run(main())

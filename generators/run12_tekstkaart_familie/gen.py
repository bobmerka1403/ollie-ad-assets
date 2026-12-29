# Run 12 (statics-agent, 29-12-2026): tekstkaart-familie, varianten op de US-winnaar SIT_static_1_overthink_US_2026-12-25
# (Shopify 22-28-12: EUR 140 uitgave, 14 orders, 1,70). Zelfde kaart (kleurverloop, letter, maat) als generators/en_beste4_2026-12-27 (SIT_overthink).
# Bronnen (Ad Library What Brandon Thinks, bekeken 29-12-2026 via Chrome):
#  STAT   3065537507136614 (loopt sinds 24-10 met herstarts; EU 27.040 + VK 68.762 op 27-12)  "I mean statistically..."
#  SEL    1143873125190653 (4-12, variantengolf S4)  "bad at texting" -> "selectively."
#  MARCH  1885926672844608 (4-12, variantengolf S4)  "i never said that" -> "march 3rd, 11:42pm."  (Duitse versie bij ons: EX_tekstkaart_detektiv_DE)
#  OVERTHINK 968547689310664 (loopt sinds 25-10 met herstarts)  -> NL 1-op-1 van onze US-winnaar
import os, asyncio
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(H)); DEST=f'{R}/2026-12-30-tekstkaart-familie'; D='2026-12-30'
B="*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden;font-family:Inter,'Noto Color Emoji',sans-serif}"
BG="background:radial-gradient(ellipse 62% 46% at 104% 66%,#ffca3a 0%,rgba(255,190,50,.85) 30%,rgba(255,160,40,0) 100%),linear-gradient(180deg,#ff2d55 0%,#ff4d3d 34%,#ff7a22 66%,#ff8a14 100%)"
def card(*paras, fs=70, lh=84):
    ps=''.join('<p>'+'<br>'.join(p)+'</p>' for p in paras)
    return f'''<!doctype html><meta charset=utf8><style>{B}body{{{BG};display:flex;align-items:center;justify-content:center;text-align:center;color:#fff;font-weight:700;font-size:{fs}px;line-height:{lh}px;letter-spacing:-1.2px}}p+p{{margin-top:{lh}px}}</style><div>{ps}</div>'''
J={
 # Engels (US en UK)
 'REL_tekstkaart_statistically_EN':card(['I mean statistically','if I upload our whole','chat somebody is','getting exposed,','and it’s not','gonna be me']),
 'TALK_tekstkaart_selectively_EN':card(['he said “i’m just','bad at texting” so','I gave an AI detective','all 6,000 messages for','a second opinion.'],['the detective','said: selectively.'],fs=66,lh=80),
 'EX_tekstkaart_march3rd_EN':card(['my ex said “i never','said that” so I gave','an AI detective 4 years','of messages for','a second opinion.'],['the detective','said: march 3rd, 11:42pm.'],fs=66,lh=80),
 # Nederlands
 'SIT_tekstkaart_overthinken_NL':card(['meiden overthinken','niet meer.','we uploaden de hele','chat en laten een kleine AI','die Ollie heet','het voor ons overthinken']),
 'EX_tekstkaart_3maart_NL':card(['mijn ex zei “dat heb ik','nooit gezegd” dus gaf ik','een AI-detective 4 jaar','aan berichten voor','een second opinion.'],['de detective','zei: 3 maart, 23:42.'],fs=66,lh=80),
 'REL_tekstkaart_statistisch_NL':card(['ik bedoel, statistisch','gezien wordt er iemand','exposed als ik onze','hele chat upload,','en dat ben ik niet']),
}
TXT={k:' / '.join(' '.join(p) for p in [x.split('<br>') for x in v.split('<div>')[1].replace('</div>','').replace('<p>','').split('</p>') if x]) for k,v in J.items()}
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(); p=await b.new_page(viewport=dict(width=1080,height=1350))
        for k,h in J.items():
            await p.set_content(h); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(250)
            box=await p.evaluate("(()=>{const r=document.querySelector('div').getBoundingClientRect();return [Math.round(r.left),Math.round(r.right),Math.round(r.top),Math.round(r.bottom)]})()")
            print(k,box,'|',TXT[k])
            await p.screenshot(path=f'{DEST}/{k}_{D}.png')
        await b.close()
if __name__=='__main__': asyncio.run(main())

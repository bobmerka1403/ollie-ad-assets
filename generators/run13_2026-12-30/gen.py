# Statics-agent run 13 (30-12-2026, 09:43). Twee concepten, niets in Meta.
# A. NL landtest tekstkaart (4): de vier "moeders" van Brandons tekstkaart, 1-op-1 naar het Nederlands.
#    Bronnen (Ad Library, bereik EU+VK gemeten 30-12 nacht, claude/static-sets-verbeterd-na-brandon-2026-12-30.md):
#    overthink 968547689310664 (182.370) = onze US-winnaar SIT_static_1_overthink_US (EUR 181, Meta 1,74 over 7d);
#    exposed 3065537507136614 (148.085); bro 28925197997179926 (137.663); update 29712460548394429 (16.862).
#    Zelfde kaart als generators/code_agent_2026-12-31 (FR/DE/US, live 31-12). 4:5 en 9:16.
# B. US goed-nieuws-chat (4): vorm van Brandon 2723518671414201 (sinds 14-11, 446.173 bereik op 29-12; variantengolf 4-12:
#    1931917674903027, 1154859990787047, 2599956447149505, bekeken 30-12 via Chrome). Inhoud: onze eigen bewezen bevindingen,
#    in eigen woorden (niet Brandons teksten): moeder = onze TALK_goednieuws_boredmen (27-12), sweetest = DE-winnaar,
#    just friends = NL-winnaar vergelijkkaart, problem = UK-winnaar korte brief (antwoord achtergehouden).
import os, sys, asyncio, html, json
from playwright.async_api import async_playwright
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); GEN=os.path.dirname(HERE); REPO=os.path.dirname(GEN)
DA=f'{REPO}/2027-01-01-nl-tekstkaart'; DB=f'{REPO}/2027-01-01-us-goednieuws'; D='2027-01-01'
def card(ps,H):
    return f'''<!doctype html><meta charset=utf8><style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:{H}px;overflow:hidden;font-family:Inter,sans-serif}}body{{background:radial-gradient(ellipse 62% 46% at 104% 66%,#ffca3a 0%,rgba(255,190,50,.85) 30%,rgba(255,160,40,0) 100%),linear-gradient(180deg,#ff2d55 0%,#ff4d3d 34%,#ff7a22 66%,#ff8a14 100%);display:flex;align-items:center;justify-content:center;text-align:center;color:#fff;font-weight:700;font-size:70px;line-height:84px;letter-spacing:-1.2px;white-space:nowrap;padding-bottom:{200 if H==1920 else 0}px}}p+p{{margin-top:84px}}</style><div>'''+''.join(f'<p>{x}</p>' for x in ps)+'</div>'
A={
 'SIT_tekstkaart_overthink_NL':['meiden overthinken<br>niet meer.<br>we uploaden de hele<br>chat en laten een<br>kleine AI die Ollie heet<br>het voor ons overthinken'],
 'SIT_tekstkaart_exposed_NL':['ik bedoel, statistisch<br>gezien valt er iemand<br>door de mand als ik<br>onze hele chat upload.<br>en dat ben ik niet'],
 'BF_tekstkaart_bro_NL':['hij zei “we zijn gewoon<br>vrienden”, dus gaf ik<br>een AI-detective alle<br>9.000 berichten voor<br>een second opinion.','de detective<br>zei: bro.'],
 'BF_tekstkaart_update_NL':['update: ik heb hem<br>gestuurd wat de<br>AI-detective schreef<br>over onze 9.000<br>“gewoon vrienden”-<br>berichten.','hij is al 11 minuten<br>aan het typen.'],
}
im={}; exec(open(f'{GEN}/imsg_mix/gen.py').read().split('\nADS = {')[0].replace("OUT = '/home/claude/imsg_mix'", f"OUT = '{HERE}/out/_u'").replace('border-radius:0 0 40px 40px;padding:0 38px 28px;margin-top:-6px','border-radius:40px;padding:26px 38px 28px;margin-top:44px'), im)
B={
 'TALK_imsg_goednieuws_US':('Bea','B',[('card','Is he actually interested?',"Short answer: yes, and he's bad at hiding it. He asked you a follow-up question 31 times in three weeks. Bored men do not ask follow-up questions.","He isn't playing it cool. He's terrified of scaring you off."),('gap',),('them','OK BUT THIS IS GOOD NEWS'),('them','why do you sound sad'),('gap',),('me','because now i have to text him back like a normal person','😂'),('dl','Delivered')]),
 'SIT_imsg_sweetest_US':('Jade','J',[('card','His sweetest messages',"His 10 sweetest messages all came in the 24 hours after you pulled away.","He isn't affectionate. He's afraid of losing the option."),('gap',),('them','ALL TEN??'),('them','“the option” 💀'),('gap',),('me','i scrolled up to check. it’s all ten'),('dl','Delivered'),('ty',)]),
 'BF_imsg_justfriends_US':('Maya','M',[('card','Is he really just a friend?',"He says “we're just friends”. He has replied within 3 minutes for six years and called you “my person” 41 times.","That isn't how he texts everyone. It's how he texts you."),('gap',),('them','I KNEW IT'),('them','“my person” 41 TIMES??'),('gap',),('me','he literally told me “i text everyone like this”'),('dl','Delivered'),('ty',)]),
 'SIT_imsg_problem_US':('Tess','T',[('card','Are you the problem?',"You uploaded seven months of messages to prove it was all his fault. Ollie read every one.","Ollie's honest answer wasn't the one you expected."),('gap',),('them','WAIT'),('them','what did it say??'),('gap',),('me','i’m not telling you'),('dl','Delivered'),('ty',)]),
}
async def main():
    os.makedirs(f'{HERE}/out',exist_ok=True)
    async with async_playwright() as pw:
        b=await pw.chromium.launch()
        for H,t in((1350,'4x5'),(1920,'9x16')):
            p=await b.new_page(viewport=dict(width=1080,height=H))
            for k,ps in A.items():
                await p.set_content(card(ps,H)); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(120)
                r=await p.evaluate("(()=>{const r=document.querySelector('div').getBoundingClientRect();return [r.left,r.right,r.top,r.bottom].map(Math.round)})()")
                ok=r[0]>=80 and r[1]<=1000 and (H==1350 or (r[2]>=270 and r[3]<=1250))
                print(k,t,r,'' if ok else '<<< BUITEN MARGE'); await p.screenshot(path=f'{DA}/{k}_{D}_{t}.png')
        p=await b.new_page(viewport=dict(width=1080,height=1350))
        for k,(n,i,rows) in B.items():
            f=f'{HERE}/out/{k}.html'; open(f,'w').write(im['imsg'](n,i,rows))
            await p.goto('file://'+f); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(300)
            bot=await p.evaluate("Math.round(Math.max(...[...document.querySelectorAll('.th > *')].map(e=>e.getBoundingClientRect().bottom)))")
            print(k,'onderkant',bot,'' if bot<=1310 else '<<< TE LANG'); await p.screenshot(path=f'{DB}/{k}_{D}.png')
        await b.close()
    for dst,keys,suf,name in((DA,list(A),'_4x5','overzicht_NL_tekstkaart'),(DB,list(B),'','overzicht_US_goednieuws')):
        Z=Image.new('RGB',(4*500+20,645),'#ddd')
        for i,k in enumerate(keys): Z.paste(Image.open(f'{dst}/{k}_{D}{suf}.png').convert('RGB').resize((480,600)),(20+i*500,20))
        Z.save(f'{dst}/{name}.jpg',quality=92)
    T={k:' / '.join(x.replace('<br>',' ') for x in v) for k,v in A.items()}
    T.update({k:' | '.join(' — '.join(r[1:]) for r in rows if r[0] in('card','them','me','dl')) for k,(n,i,rows) in B.items()})
    json.dump(T,open(f'{HERE}/tekst.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__': asyncio.run(main())

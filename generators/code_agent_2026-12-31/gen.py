import os,glob,asyncio
from playwright.async_api import async_playwright
from PIL import Image
O='/home/claude/v5/'
S={
'1_FR_tekstkaart':{
 '01_overthink':['les filles ne se<br>prennent plus la tête.<br>on envoie toute la conv<br>et on laisse une petite<br>IA nommée Ollie se<br>prendre la tête<br>pour nous'],
 '02_exposed':['statistiquement,<br>si j’envoie toute<br>notre conv, quelqu’un<br>va se faire griller.<br>et ce sera pas moi'],
 '03_madame':['mon mari a dit<br>« non non, tout va bien »<br>alors j’ai donné nos<br>31 000 messages à un<br>détective IA pour avoir<br>un deuxième avis.','le détective<br>a dit : madame.'],
 '04_update':['update : je lui ai envoyé<br>ce que le détective IA a<br>écrit sur nos 9 000<br>messages de<br>« juste amis ».','ça fait 11 minutes<br>qu’il écrit.']},
'2_DE_tekstkaart':{
 '01_overthink':['frauen zerdenken<br>nichts mehr.<br>wir laden den ganzen<br>chat hoch und eine<br>kleine KI namens Ollie<br>zerdenkt ihn für uns'],
 '02_exposed':['rein statistisch fliegt<br>jemand auf, wenn ich<br>unseren ganzen chat<br>hochlade. und ich<br>bin’s bestimmt nicht'],
 '03_bro':['er meinte „wir sind nur<br>freunde“, also hab ich<br>einem KI-detektiv alle<br>9.000 nachrichten<br>gegeben, für eine<br>zweite meinung.','der detektiv<br>meinte: bro.'],
 '04_update':['update: ich hab ihm<br>geschickt, was der<br>KI-detektiv über unsere<br>9.000 „nur freunde“-<br>nachrichten<br>geschrieben hat.','er tippt seit<br>11 minuten.']},
'3_US_tekstkaart':{
 '01_exposed':['I mean statistically<br>if I upload our whole<br>chat somebody is<br>getting exposed, and<br>it’s not gonna be me'],
 '02_bro':['he said “we’re just<br>friends” so i gave<br>an AI detective all<br>9,000 messages for<br>a second opinion.','the detective<br>said: bro.'],
 '03_update':['update: i sent him what<br>the AI detective wrote<br>about our 9,000<br>“just friends” messages.','he’s been typing<br>for 11 minutes.'],
 '04_overthink-40plus':['women over 40 don’t<br>overthink anymore.<br>we upload the whole<br>chat and let a little<br>AI named Ollie<br>overthink it for us'],
 '05_overthink-zus':['my sister doesn’t<br>overthink anymore.<br>she uploads the whole<br>chat and lets a little<br>AI named Ollie<br>overthink it for her'],
 '06_overthink-groepsapp':['the girls’ group chat<br>doesn’t overthink<br>anymore. we upload the<br>whole chat and let a<br>little AI named Ollie<br>overthink it for us']}}
S['4_UK_tekstkaart_reserve']={'01_overthink':['girls don’t<br>overthink anymore.<br>we upload the whole<br>chat and let a little<br>AI named Ollie<br>overthink it for us'],'02_exposed':S['3_US_tekstkaart']['01_exposed'],'03_bro':S['3_US_tekstkaart']['02_bro'],'04_update':S['3_US_tekstkaart']['03_update']}
def page(ps,H):
    return f'''<!doctype html><meta charset=utf8><style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:{H}px;overflow:hidden;font-family:Inter,sans-serif}}body{{background:radial-gradient(ellipse 62% 46% at 104% 66%,#ffca3a 0%,rgba(255,190,50,.85) 30%,rgba(255,160,40,0) 100%),linear-gradient(180deg,#ff2d55 0%,#ff4d3d 34%,#ff7a22 66%,#ff8a14 100%);display:flex;align-items:center;justify-content:center;text-align:center;color:#fff;font-weight:700;font-size:70px;line-height:84px;letter-spacing:-1.2px;white-space:nowrap;padding-bottom:{200 if H==1920 else 0}px}}p+p{{margin-top:84px}}</style><div>'''+''.join(f'<p>{x}</p>' for x in ps)+'</div>'
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome')
        for H,t in((1350,'4x5'),(1920,'9x16')):
            p=await b.new_page(viewport=dict(width=1080,height=H))
            for s,c in S.items():
                os.makedirs(O+s,exist_ok=True)
                for k,ps in c.items():
                    await p.set_content(page(ps,H));await p.evaluate('document.fonts.ready');await p.wait_for_timeout(80)
                    r=await p.evaluate("(()=>{const r=document.querySelector('div').getBoundingClientRect();return [r.left,r.right,r.top,r.bottom].map(Math.round)})()")
                    ok=r[0]>=80 and r[1]<=1000 and (H==1350 or (r[2]>=270 and r[3]<=1250))
                    print(s[:4],k,t,r,'' if ok else '<<<');await p.screenshot(path=f'{O}{s}/{k}_{t}.png')
        await b.close()
asyncio.run(main())
for s in S:
    f=sorted(glob.glob(O+s+'/*4x5.png'));n=len(f);w=n if n<6 else 3;Z=Image.new('RGB',(w*500+20+(360 if n<6 else 0),((n+w-1)//w)*625+20),'#ddd')
    for i,x in enumerate(f):Z.paste(Image.open(x).convert('RGB').resize((480,600)),(20+i%w*500,20+i//w*625))
    if n<6:Z.paste(Image.open(f[0].replace('4x5','9x16')).convert('RGB').resize((337,600)),(20+w*500,20))
    Z.save(O+'overzicht_'+s+'.jpg',quality=93)

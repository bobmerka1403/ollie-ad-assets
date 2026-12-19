#!/usr/bin/env python3
"""Ad-register: contactbladen per vorm opnieuw maken uit ads_register.json.

    python3 register/make_sheets.py

Schrijft register/sheets/<vorm>_<n>.jpg: per vorm de beelden van de ads (elk 480 px breed), met ad-naam,
uitgave, bestellingen, ROAS en oordeel, gesorteerd van best naar slechtst, hooguit 8 per blad.
Voor video's wordt de thumbnail uit de repo gebruikt, anders het beeld op 1 seconde (ffmpeg nodig).
Nodig: Pillow en het lettertype DejaVu Sans.
"""
import datetime,json,os,re,subprocess,shutil,tempfile
from PIL import Image,ImageDraw,ImageFont
HERE=os.path.dirname(os.path.abspath(__file__))
R=os.path.dirname(HERE)+'/';OUT=HERE+'/sheets/'
FR=tempfile.mkdtemp(prefix='ad_register_frames_')
shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT)
reg=json.load(open(HERE+'/ads_register.json',encoding='utf-8'))
STAND=max([str(r.get('results_date') or '') for r in reg] or [''])
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17);FB=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17);FH=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30)
rank={'winner':0,'near':1,'loser':2,'te weinig data':3}
def key(r):
    ro=r['creative_roas'] if r.get('creative_roas') not in ('',None) else r['shopify_roas']
    ro=ro if isinstance(ro,(int,float)) else -1
    return (rank.get(r['verdict'],3),-ro,-float(r['spend'] or 0))
def tile_img(r):
    p=r['image_path']
    if p=='bron niet gevonden' or not os.path.exists(R+p):
        im=Image.new('RGB',(480,600),(225,225,225));d=ImageDraw.Draw(im);d.text((90,280),'beeld niet in de repo',fill=(90,90,90),font=FB);return im
    if p.endswith('.mp4'):
        th=p[:-4]+'_thumb.jpg'
        if os.path.exists(R+th): src=R+th
        else:
            src=FR+'/'+re.sub(r'\W','_',p)+'.jpg'
            if not os.path.exists(src): subprocess.run(['ffmpeg','-y','-v','0','-ss','1','-i',R+p,'-frames:v','1',src])
        im=Image.open(src).convert('RGB')
    else: im=Image.open(R+p).convert('RGB')
    w=480;h=round(im.height*w/im.width)
    return im.resize((w,h),Image.LANCZOS)
def eur(x): return ('€%.0f'%float(x)).replace('.',',')
groups={}
for r in reg: groups.setdefault(r['format'],[]).append(r)
index=[]
for fmt,L in sorted(groups.items()):
    L.sort(key=key)
    slug=re.sub(r'[^a-z0-9]+','-',fmt.lower()).strip('-')
    n=(len(L)+7)//8
    for s in range(n):
        part=L[s*8:(s+1)*8]
        tiles=[tile_img(r) for r in part]
        th=max(t.height for t in tiles);LH=112;cols=min(4,len(part)) if len(part)>4 else len(part);cols=max(cols,2);rows_=(len(part)+cols-1)//cols
        W=cols*500+20;H=60+rows_*(th+LH+16)
        sh=Image.new('RGB',(W,H),'white');d=ImageDraw.Draw(sh)
        d.text((20,14),f'{fmt}  ·  blad {s+1} van {n}  ·  gesorteerd van best naar slechtst  ·  stand {STAND}',fill='black',font=FH if W>1200 else FB)
        for i,(r,t) in enumerate(zip(part,tiles)):
            x=20+(i%cols)*500;y=60+(i//cols)*(th+LH+16)
            sh.paste(t,(x,y));d.rectangle([x,y,x+479,y+t.height-1],outline=(180,180,180))
            ty=y+th+4
            nm=r['ad_name'];nm=nm if len(nm)<=46 else nm[:45]+'…'
            d.text((x,ty),nm,fill='black',font=FB)
            ro=r['shopify_roas']
            ros=('ROAS %.2f'%ro).replace('.',',') if isinstance(ro,(int,float)) else 'ROAS -'
            d.text((x,ty+22),f"{r['country']} · {eur(r['spend'])} · {r['shopify_orders']} best. · {ros}" + (' (dun)' if 'dun' in str(r['roas_note']) and float(r['spend'] or 0)>0 else ''),fill='black',font=F)
            col={'winner':(0,130,60),'near':(190,120,0),'loser':(190,30,30)}.get(r['verdict'],(110,110,110))
            vt=r['verdict']
            if r['verdict_basis']!='ad': vt+=(' · creative: %s, %s best., %.2f'%(eur(r['creative_spend']),r['creative_orders'],r['creative_roas'])).replace('.',',')
            d.text((x,ty+44),vt,fill=col,font=FB)
            st=r['status_today'];extra=' · video %ss'%r['video_length_s'] if r.get('video_length_s') else ''
            d.text((x,ty+66),(st+extra)[:52],fill=(90,90,90),font=F)
            if r['verdict_basis']!='ad': d.text((x,ty+88),'gedeelde UTM: cijfers per ad niet te scheiden',fill=(90,90,90),font=F)
            elif r['media_type'].startswith('carrousel'): d.text((x,ty+88),'carrousel: kaart 1 van 8',fill=(90,90,90),font=F)
            elif r['media_type']=='video': d.text((x,ty+88),'videobeeld (thumbnail of beeld op 1 s)',fill=(90,90,90),font=F)
        fn=f'{slug}_{s+1}.jpg';sh.save(OUT+fn,quality=84,optimize=True)
        index.append((fmt,fn,len(part),W,H))
shutil.rmtree(FR,ignore_errors=True)
print(f'{len(index)} bladen geschreven naar {OUT}')

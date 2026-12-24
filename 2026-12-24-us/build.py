import re,subprocess,sys
from PIL import Image
R='/home/claude/bobmerka1403/ollie-ad-assets/';O='/home/claude/ollie-ad-assets/2026-12-24-us/'
src=open(R+'generators/uitleg/genI_reddit.py').read()
g={};exec(src.split('jobs = []')[0],g)
t,ps=[(t,p) for s,t,p in g['V'] if s=='situ'][0]
ps=[p.replace('holidays he never booked','vacations he never booked').replace('We’re having dinner on Friday.','We’re having dinner.') for p in ps]
h=g['page'](t,ps); h=re.sub(r'<div class="n">.*?</div>','',h); assert 'Dramatised' not in h
open('reddit.html','w').write(h)
subprocess.run(['google-chrome','--headless','--no-sandbox','--hide-scrollbars','--window-size=1080,1350','--virtual-time-budget=1500','--screenshot=/home/claude/us/reddit.png','file:///home/claude/us/reddit.html'],check=True,stderr=subprocess.DEVNULL)
S={'SIT_apology_problem':R+'2026-12-04-uitleg/2026-11-25_L_situ.png','SIT_reddit_letssee':'reddit.png','SIT_chat_sweetest':R+'2026-11-27-situationship/US_1_sweetest.jpg','BF_chat_names':R+'2026-11-26-bestfriend/2026-11-26_BF_US_3_names.jpg'}
T=255
for n,p in S.items():
  im=Image.open(p).convert('RGB');assert im.size==(1080,1350),im.size
  o=Image.new('RGB',(1080,1920))
  import numpy as np, cv2
  a=np.asarray(im).astype(np.float32)
  def strip(r,h):
    m=cv2.GaussianBlur(r.mean(0)[None],(0,0),40,borderType=cv2.BORDER_REPLICATE); x=np.repeat(m,h,0)
    if 'apology' in n: x=x+np.random.default_rng(1).normal(0,.7,x.shape)
    return Image.fromarray(np.clip(x,0,255).round().astype('uint8'))
  o.paste(strip(a[:12],T),(0,0)); o.paste(im,(0,T)); o.paste(strip(a[-12:],1920-1350-T),(0,T+1350))
  o.save(O+n+'_US_916_2026-12-24.png')
import glob
c=Image.new('RGB',(4*480,850),'white')
for i,f in enumerate(sorted(glob.glob(O+'*.png'))): c.paste(Image.open(f).resize((470,836)),(i*480,0))
c.save('sheet.png')

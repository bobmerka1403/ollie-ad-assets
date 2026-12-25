# meet_lader.py <framemap> [o]: y-bereik (in het ladervenster, 0 = y 216) van het geel opgelichte bericht per frame 313..403.
# Zonder 'o': origineel (png, frame f = bestand f+1). Met 'o': onze render (jpg 1080 breed). Met 'tabel': print de HIF-tabel voor ad.html.
import sys,cv2,numpy as np
d=sys.argv[1];mode=sys.argv[2] if len(sys.argv)>2 else ''
out={}
for f in range(313,404):
    if mode=='o':
        try: im=cv2.resize(cv2.imread(f'{d}/{f:04d}.jpg'),(360,640),interpolation=cv2.INTER_AREA)
        except Exception: continue
    else: im=cv2.imread(f'{d}/{f+1:04d}.png')
    im=im.astype(int)[216:405];b,g,r=im[...,0],im[...,1],im[...,2];m=(r>215)&(g>185)&(b<140)
    rows=np.where(m[:,36:330].sum(1)>14)[0];gs=[]
    for y in rows:
        if gs and y-gs[-1][1]<=2:gs[-1][1]=int(y)
        else:gs.append([int(y),int(y)])
    gs=[g_ for g_ in gs if g_[1]-g_[0]>12]
    if gs:out[f]=gs[0]
if mode=='tabel':
    t={}
    for f,(a,b_) in out.items():
        c=(a+b_)/2
        if b_>=175 and b_-a<36:c=a+19
        elif a<=27 and b_-a<36:c=b_-19
        t[f]=round(c)
    print('const HIF={'+','.join(f'{f}:{c}' for f,c in t.items())+'};')
else:
    for f,g_ in out.items():print(f,g_)

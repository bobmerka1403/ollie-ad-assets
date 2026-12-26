# vergelijkt per frame (313-403) de gele vlakken van onze lader met Brandons lader: overlap en verschil
import cv2,sys,numpy as np
nr=sys.argv[1]
def m(i):
    i=i[216:400].astype(int);k=((i[...,2]>200)&(i[...,1]>165)&(i[...,0]<110)).astype(np.uint8);return cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((7,7),np.uint8))
for f in range(313,404):
    a=m(cv2.resize(cv2.imread(f'/tmp/gen/DE/t{nr}/{f:04d}.jpg'),(360,640),interpolation=cv2.INTER_AREA));b=m(cv2.imread(f'/tmp/gen/DE/o{nr}/fr/{f+1:04d}.png'))
    d=int((a!=b).sum())
    if d>900:
        ya=np.where(a.any(1))[0];yb=np.where(b.any(1))[0];print(f,d,'ons',(ya.min(),ya.max(),int(a.sum())) if len(ya) else None,'orig',(yb.min(),yb.max(),int(b.sum())) if len(yb) else None)

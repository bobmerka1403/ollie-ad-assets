# geel.py <fr dir> <y> <f0> <f1> [png|jpg schaal] : breedte van geel op rij y per frame (origineel png 360 breed, of onze jpg 1080 breed)
import sys,cv2,numpy as np
d,y,f0,f1=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);ours=len(sys.argv)>5
r=[]
for f in range(f0,f1+1):
    im=cv2.imread(f'{d}/{f:04d}.jpg' if ours else f'{d}/{f+1:04d}.png')
    if ours: im=cv2.resize(im,(360,640),interpolation=cv2.INTER_AREA)
    row=im[y].astype(int);m=(row[:,2]>200)&(row[:,1]>170)&(row[:,0]<150);xs=np.where(m)[0]
    r.append((f,int(xs.min()) if len(xs) else -1,int(xs.max()) if len(xs) else -1))
print(r)

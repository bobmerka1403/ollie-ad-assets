# tear.py <raw.png> <src-map>: maakt couple_orig.jpg (880 breed) en couple.jpg (met scheur door het midden, zoals op Brandons foto)
import sys,cv2,numpy as np
im=cv2.imread(sys.argv[1]);W=880;H=round(W*im.shape[0]/im.shape[1]);im=cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA)
cv2.imwrite(sys.argv[2]+'/couple_orig.jpg',im,[1,92])
rng=np.random.default_rng(11)
ys=np.arange(0,H+1,6);x=503.0;xs=[]
for y in ys:
    x+=rng.normal(0.25,2.6);xs.append(x)
xs=np.interp(np.arange(H),ys,xs)+rng.normal(0,.5,H)
out=im.copy()
# rechterhelft 3 px omlaag (de helften passen net niet)
sh=np.roll(im,3,axis=0)
for y in range(H):
    c=int(xs[y]);out[y,c:]=sh[y,c:]
ov=out.astype(np.float32)
wd=np.clip(2.2+np.cumsum(rng.normal(0,.35,H))*.25,1.2,4.5)
for y in range(H):
    c=xs[y];w=wd[y]
    for xx in range(int(c-w-3),int(c+w+4)):
        d=abs(xx-c)
        a=1.0 if d<=w else max(0,1-(d-w)/1.5)
        ov[y,xx]=ov[y,xx]*(1-a)+np.array([238,240,242])*a
    for k in range(1,5):  # schaduwrand rechts
        xx=int(c+w+1+k);ov[y,xx]*=(0.80+0.05*k)
cv2.imwrite(sys.argv[2]+'/couple.jpg',np.clip(ov,0,255).astype(np.uint8),[1,92])

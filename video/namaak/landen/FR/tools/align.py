# align.py <onze map> <fr-map> : verticale afwijking van de laadchat per frame (positief = onze staat te laag)
import sys,cv2,numpy as np
o,b=sys.argv[1:3]
import glob
def g(i,x0,x1):
    i=i.astype(int);m=i.min(2);yl=(i[...,2]>190)&(i[...,0]<150);t=((m>120)&~yl)|((i.max(2)<70)&(np.roll(yl,3,1)))
    return t[222:392,x0:x1].sum(1).astype(float)
for f in [315,318,322,326,330,334,338,341,345,349,353,357,361,365,368,372,376,380,384,388,392,396,401]:
    A=cv2.resize(cv2.imread(f'{o}/{f:04d}.jpg'),(360,640),interpolation=cv2.INTER_AREA);B=cv2.imread(f'{b}/{f+1:04d}.png')
    r=[]
    for x0,x1 in((38,330),):
        a=cv2.resize(g(A,x0,x1).reshape(-1,1),(1,680),interpolation=cv2.INTER_LINEAR).ravel();c=cv2.resize(g(B,x0,x1).reshape(-1,1),(1,680),interpolation=cv2.INTER_LINEAR).ravel()
        best=max(range(-60,61),key=lambda d:np.corrcoef(a[80+d:600+d],c[80:600])[0,1]);r.append((best/4,round(np.corrcoef(a[80+best:600+best],c[80:600])[0,1],2)))
    print(f,r,end=' ')
print()

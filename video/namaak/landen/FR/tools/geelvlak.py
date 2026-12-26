# geelvlak.py <onze map> <fr-map> : vergelijkt per laadframe welk bericht geel oplicht
import sys,cv2,numpy as np
o,b=sys.argv[1:3];bad=[]
def g(i):
    i=i[220:400].astype(int);m=(i[...,2]>200)&(i[...,1]>180)&(i[...,0]<120);r=m[:,34:326].sum(1);y=[k for k in range(180) if 18<r[k]<285]
    rows=[k for k in y if m[k,34:326].sum()>=18]
    side='L' if m[:,36:46].sum()>m[:,314:324].sum() else 'R'
    return (min(rows)+220,max(rows)+220,side) if len(rows)>9 else None
for f in range(313,404):
    A=g(cv2.resize(cv2.imread(f'{o}/{f:04d}.jpg'),(360,640),interpolation=cv2.INTER_AREA));B=g(cv2.imread(f'{b}/{f+1:04d}.png'))
    if (A is None)!=(B is None) or (A and B and (A[2]!=B[2] or abs(A[0]-B[0])>9 and abs(A[1]-B[1])>9)):bad.append((f,A,B))
print(len(bad),bad)

# lader.py <nr> : vergelijkt per frame (313-403) welke regel geel is; onze frames in /tmp/gen/IN/t<nr>
import sys,cv2,numpy as np
n=sys.argv[1]
def y(i):
    i=i[216:405].astype(int);m=(i[...,2]>225)&(i[...,1]>200)&(i[...,0]<90)
    r=np.where((m[:,30:330].sum(1)>18))[0];cnt=m.sum(1)
    b=[k for k in range(189) if 14<m[k,30:330].sum()<290]
    return (min(b),max(b)) if len(b)>8 else None
bad=[]
for f in range(313,404):
    o=y(cv2.resize(cv2.imread(f'/tmp/gen/IN/t{n}/{f:04d}.jpg'),(360,640),interpolation=cv2.INTER_AREA));c=y(cv2.imread(f'/tmp/gen/IN/o{n}/fr/{f+1:04d}.png'))
    if (o is None)!=(c is None) or (o and (abs(o[0]-c[0])>6 or abs(o[1]-c[1])>6)):bad.append((f,o,c))
print(n,len(bad),bad)

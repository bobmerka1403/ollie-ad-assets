# scan.py <orig fr dir> : y van de gele scanlijn per frame (312..403) in het origineel
import sys,cv2,numpy as np
d=sys.argv[1];out=[]
for f in range(312,404):
    im=cv2.imread(f'{d}/{f+1:04d}.png').astype(int)[216:405]
    b,g,r=im[...,0],im[...,1],im[...,2]
    m=((r>215)&(g>185)&(b<140))
    # scanlijn = rij waar geel over bijna de hele breedte loopt
    cnt=m[:,20:340].sum(1); y=int(cnt.argmax()); out.append((f,216+y,int(cnt.max())))
print(out)

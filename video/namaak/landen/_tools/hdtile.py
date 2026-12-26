# hdtile.py out.png hd-map f1,f2,.. [y0 y1 (in 360-maat)] [kolommen] [schaal] : leestegels uit het HD-origineel
import sys,cv2,numpy as np
a=sys.argv;out,d,fs=a[1],a[2],[int(x) for x in a[3].split(',')]
y0,y1=(int(a[4])*2,int(a[5])*2) if len(a)>5 else (0,1280);c=int(a[6]) if len(a)>6 else len(fs);s=float(a[7]) if len(a)>7 else 1
r=[]
for f in fs:
    i=cv2.resize(cv2.imread(f'{d}/{f+1:04d}.jpg')[y0:y1],None,fx=s,fy=s);cv2.putText(i,str(f),(6,22),0,.7,(0,0,255),2);r.append(i)
while len(r)%c:r.append(np.zeros_like(r[0]))
cv2.imwrite(out,np.vstack([np.hstack(r[i:i+c]) for i in range(0,len(r),c)]))

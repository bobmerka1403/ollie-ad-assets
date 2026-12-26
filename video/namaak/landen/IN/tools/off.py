# off.py uit.png  nr clip A B pad ... : officier-uitsneden naast Brandon (band A 218/188, band B 244/151), frame 60 en 290
import sys,cv2,numpy as np
N='/home/claude/ollie-ad-assets/video/namaak/';a=sys.argv;cols=[]
for k in range(2,len(a),5):
    n,clip,A,B,pad=a[k:k+5];c=cv2.VideoCapture(N+clip);v=[]
    while 1:
        ok,f=c.read()
        if not ok:break
        if int(pad):f=cv2.copyMakeBorder(f,0,0,int(pad),0,cv2.BORDER_REFLECT_101)
        v.append(f)
    col=[]
    for fr,t,C,h,y0 in((60,48,A,188,218),(290,79,B,151,244)):
        x,y,w=map(int,C.split(','));hh=round(w*h/360);im=v[min(t,len(v)-1)][y:y+hh,x:x+w]
        if im.shape[0]<hh or im.shape[1]<w:print('BUITEN BEELD',n,clip,im.shape,hh,w)
        col+=[cv2.resize(im,(360,h),interpolation=cv2.INTER_AREA),cv2.imread(f'/tmp/gen/IN/o{n}/fr/{fr+1:04d}.png')[y0:y0+h]]
    i=np.vstack(col);cv2.putText(i,n+' '+clip[-16:],(4,12),0,.4,(0,255,255),1);cols.append(i)
cv2.imwrite(a[1],np.hstack(cols))

# off.py : proefplaat officier-uitsnedes (boven Brandon A/B, onder de onze); regels: nr clip Axyw Bxyw pad
import cv2,numpy as np,sys
N='/home/claude/ollie-ad-assets/video/namaak/';out=[]
for l in open(sys.argv[1]):
    if not l.strip():continue
    nr,c,a,b,pad=l.split();v=cv2.VideoCapture(N+c);cols=[]
    for f,box,y,h,t in((60,a,218,203,48),(290,b,244,151,79)):
        v.set(1,t);k,im=v.read();P=int(pad)
        if P:im=cv2.copyMakeBorder(im,0,0,P,0,cv2.BORDER_REFLECT_101)
        x,yy,w=map(int,box.split(','));cr=im[yy:yy+round(w*h/360),x:x+w]
        if cr.shape[1]!=w or cr.shape[0]!=round(w*h/360):print(nr,'buiten beeld',im.shape,cr.shape)
        B=cv2.imread(f'/tmp/gen/TH/o{nr}/fr/{f+1:04d}.png')[y:y+h];cols.append(np.vstack([np.pad(B,((0,203-h),(0,0),(0,0))),np.pad(cv2.resize(cr,(360,h),interpolation=cv2.INTER_AREA),((0,203-h),(0,0),(0,0)))]))
    im=np.hstack(cols);cv2.putText(im,nr,(5,20),0,.7,(0,0,255),2);out.append(im)
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(out[i:i+4]) for i in range(0,len(out),4)]))

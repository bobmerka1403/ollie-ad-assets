import cv2,numpy as np,sys
R=lambda i:cv2.imread(f'/home/claude/namaak/v5/ref/f/{i+1:04d}.jpg')
def sheet(o,fr,c,crop=(76,440,20,340),s=1.0):
    y0,y1,x0,x1=crop;t=[]
    for i in fr:
        a=cv2.resize(R(i)[y0:y1,x0:x1],None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC);cv2.putText(a,str(i),(3,10),0,.4,(0,0,255),1);t.append(cv2.copyMakeBorder(a,1,1,1,1,0,value=(0,0,255)))
    while len(t)%c:t.append(t[0]*0)
    cv2.imwrite(o,np.vstack([np.hstack(t[k:k+c]) for k in range(0,len(t),c)]),[1,93])

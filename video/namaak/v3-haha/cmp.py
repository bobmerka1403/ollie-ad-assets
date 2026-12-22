import cv2,numpy as np,sys
fr=[int(x) for x in sys.argv[2].split(',')];d=sys.argv[3] if len(sys.argv)>3 else '/home/claude/namaak/v5/t';c=[]
for i in fr:
    a=cv2.imread(f'/home/claude/namaak/v5/ref/f/{i+1:04d}.jpg');b=cv2.imread(f'{d}/{i:04d}.png',-1)
    b=cv2.resize(b,(360,640),interpolation=cv2.INTER_AREA).astype(float);al=b[...,3:]/255;b=(b[...,:3]*al+np.array([150,140,125])*(1-al)).astype(np.uint8) if b.shape[2]==4 else b
    s=np.hstack([a,b])[78:420];cv2.putText(s,str(i),(2,10),0,.4,(0,0,255),1);c.append(cv2.resize(s,None,fx=1.25,fy=1.25,interpolation=cv2.INTER_CUBIC))
while len(c)%3:c.append(c[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(c[k:k+3]) for k in range(0,len(c),3)]))

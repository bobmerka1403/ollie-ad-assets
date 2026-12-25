import cv2,sys,numpy as np
# tile.py dir out scale cols f1,f2.. [y0 y1]
d,out,sc,cols=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]);fs=[int(x) for x in sys.argv[5].split(',')]
y0,y1=(int(sys.argv[6]),int(sys.argv[7])) if len(sys.argv)>7 else (0,640)
ims=[]
for f in fs:
    im=cv2.imread(f'{d}/{f+1:04d}.png')[y0:y1]
    im=cv2.resize(im,None,fx=sc,fy=sc,interpolation=cv2.INTER_CUBIC)
    cv2.putText(im,str(f),(4,16),0,.5,(0,0,255),2);ims.append(im)
while len(ims)%cols:ims.append(np.zeros_like(ims[0]))
rows=[np.hstack(ims[i:i+cols]) for i in range(0,len(ims),cols)]
cv2.imwrite(out,np.vstack(rows))

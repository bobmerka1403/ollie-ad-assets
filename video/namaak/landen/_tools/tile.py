import sys,cv2,numpy as np
# tile.py out scale frdir f1,f2,... [y0 y1] [cols]
out,sc,d=sys.argv[1],float(sys.argv[2]),sys.argv[3]; fs=[int(x) for x in sys.argv[4].split(',')]
y0,y1=(int(sys.argv[5]),int(sys.argv[6])) if len(sys.argv)>6 else (0,640)
cols=int(sys.argv[7]) if len(sys.argv)>7 else len(fs)
ims=[]
for f in fs:
    im=cv2.imread(f'{d}/{f+1:04d}.png')[y0:y1]
    im=cv2.resize(im,None,fx=sc,fy=sc,interpolation=cv2.INTER_CUBIC)
    cv2.putText(im,str(f),(4,16),0,.5,(0,0,255),2); ims.append(im)
while len(ims)%cols: ims.append(np.zeros_like(ims[0]))
rows=[np.hstack(ims[i:i+cols]) for i in range(0,len(ims),cols)]
cv2.imwrite(out,np.vstack(rows))

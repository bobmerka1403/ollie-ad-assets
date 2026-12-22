import cv2,numpy as np,sys
out=sys.argv[1]; y0,y1,cols=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); idx=[int(x) for x in sys.argv[5:]]
ims=[]
for i in idx:
    im=cv2.imread(f'/home/claude/namaak/v1/f30/{i+1:04d}.jpg')[y0:y1].copy()
    cv2.putText(im,f'{i}',(2,12),cv2.FONT_HERSHEY_SIMPLEX,0.4,(0,0,255),1)
    ims.append(im)
while len(ims)%cols: ims.append(np.zeros_like(ims[0]))
cv2.imwrite(out,np.vstack([np.hstack(ims[r:r+cols]) for r in range(0,len(ims),cols)]))

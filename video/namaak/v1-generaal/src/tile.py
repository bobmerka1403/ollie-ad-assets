import cv2,numpy as np,sys
out=sys.argv[1]; idx=[int(x) for x in sys.argv[2:]]
ims=[]
for i in idx:
    im=cv2.imread(f'/home/claude/namaak/v1/f30/{i+1:04d}.jpg')
    cv2.putText(im,f'{i} {i/30:.2f}',(3,14),cv2.FONT_HERSHEY_SIMPLEX,0.45,(0,0,255),1)
    ims.append(im)
cv2.imwrite(out,np.hstack(ims))

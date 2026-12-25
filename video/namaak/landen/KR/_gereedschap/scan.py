import cv2,numpy as np,sys
od=sys.argv[1];out=[]
for f in range(312,404):
    im=cv2.imread(f'{od}/{f+1:04d}.png').astype(int)[216:420]
    m=(im[:,:,2]>190)&(im[:,:,1]>160)&(im[:,:,0]<140)
    r=m[:,200:338].sum(axis=1)  # rechterhelft: daar staat geen gele bubbel
    y=int(r.argmax());out.append([f,y+216 if r[y]>60 else None])
print(out)

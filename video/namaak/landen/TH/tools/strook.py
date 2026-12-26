# strook.py <nr> <uit.png> : 12 momenten uit het EINDbestand (vergelijking: links Brandon, rechts Ollie)
import cv2,sys,glob,numpy as np
n=sys.argv[1];v=cv2.VideoCapture(glob.glob(f'{sys.path[0]}/../vergelijking/TH_{n}_*.mp4')[0]);t=int(v.get(7))
F=[60,150,250,290,351,395,462,509,556,603,640,t-8] if t<800 else [60,200,290,351,462,509,556,603,652,690,725,845]
r=[]
for f in F:
    v.set(1,f);k,i=v.read();i=cv2.resize(i,(432,384),interpolation=cv2.INTER_AREA);cv2.putText(i,str(f),(4,16),0,.5,(0,0,255),2);r.append(i)
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(r[k:k+4]) for k in range(0,12,4)]));print(t,'beelden')

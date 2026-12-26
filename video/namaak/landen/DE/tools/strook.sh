#!/bin/bash
# strook.sh <nr> f1,f2,.. : beelden uit het EINDBESTAND, boven Ollie en onder Brandon
python3 - "$@" <<'P'
import sys,glob,cv2,numpy as np
n=sys.argv[1];F=[int(x) for x in sys.argv[2].split(',')]
v=[glob.glob(f'/home/claude/ollie-ad-assets/video/namaak/landen/DE/definitief/DE_{n}_*.mp4')[0],glob.glob(f'/home/claude/gen3/sd/DE/DE_{n}_*.mp4')[0]];R=[]
for p in v:
    c=cv2.VideoCapture(p);i=0;d={}
    while 1:
        k,g=c.read()
        if not k:break
        if i in F:d[i]=cv2.resize(g,(216,384),interpolation=cv2.INTER_AREA)
        i+=1
    print(p.split('/')[-1],i,'beelden');R.append(np.hstack([d[f] for f in F]))
cv2.imwrite(f'/tmp/gen/DE/k/s{n}.png',np.vstack(R))
P

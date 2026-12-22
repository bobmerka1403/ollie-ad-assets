import cv2, numpy as np, glob, sys
fs=sorted(glob.glob(sys.argv[1]+'/f*.jpg'))
prev=None; d=[]
for f in fs:
    im=cv2.imread(f); g=cv2.resize(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),(90,160)).astype(float)
    d.append(0 if prev is None else float(np.abs(g-prev).mean())); prev=g
d=np.array(d)
cuts=[i for i in range(1,len(d)) if d[i]>18]
print('cuts(frame idx 1-based):',[c+1 for c in cuts])
print('events>6:',[(i+1,round(d[i],1)) for i in range(len(d)) if d[i]>6])
# contact sheets: every 10th frame
sel=list(range(0,len(fs),10))
tiles=[]
for i in sel:
    im=cv2.resize(cv2.imread(fs[i]),(180,320)); cv2.putText(im,f'{i+1} {i/30:.1f}s',(4,16),cv2.FONT_HERSHEY_SIMPLEX,0.45,(0,255,255),1); tiles.append(im)
per=32
for s in range(0,len(tiles),per):
    ch=tiles[s:s+per]
    while len(ch)%8: ch.append(np.zeros_like(tiles[0]))
    rows=[np.hstack(ch[r:r+8]) for r in range(0,len(ch),8)]
    cv2.imwrite(f'{sys.argv[1]}_sheet{s//per}.jpg',np.vstack(rows))

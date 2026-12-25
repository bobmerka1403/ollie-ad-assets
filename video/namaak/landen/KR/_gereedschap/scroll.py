import cv2,numpy as np,sys
od,strip,PER=sys.argv[1],sys.argv[2],int(sys.argv[3])
S=cv2.imread(strip,0)[:, 28:332].astype(np.float32)
res=[]
for f in range(313,404):
    im=cv2.imread(f'{od}/{f+1:04d}.png',0)[236:380,28:332].astype(np.float32)
    im=np.clip(im,0,120)  # demp highlight
    r=cv2.matchTemplate(np.clip(S,0,120),im,cv2.TM_CCOEFF_NORMED)[:,0]
    y=int(r[:PER+40].argmax()); res.append((f,y-20,round(float(r[y]),2)))
# window top = 216, crop begon op 236 -> o = y-20
prev=None;out=[]
for f,o,c in res:
    o%=PER
    out.append((f,o,c))
print(out)

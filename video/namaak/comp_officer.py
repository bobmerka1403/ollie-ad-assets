# python3 comp_officer.py <clip.mp4> <frdir> ax,ay,aw  bx,by,bw  [yA hA yB hB [padL]]
# Zet de officier-clip in de gerenderde frames: scene A (frame 0-129) en scene B (269-311).
# Zachte telefooncamera-look: verkleinen, lichte blur, bewegingsonscherpte, korrel (regel Ivar 22/23-12).
import cv2,numpy as np,sys
clip,fr=sys.argv[1],sys.argv[2]; A=[int(x) for x in sys.argv[3].split(',')]; B=[int(x) for x in sys.argv[4].split(',')]
yA,hA,yB,hB=[int(x) for x in sys.argv[5:9]] if len(sys.argv)>8 else (218,203,245,150)
PADL=int(sys.argv[9]) if len(sys.argv)>9 else 0  # optioneel: beeld links spiegelend verbreden (px) als het hoofd te ver links staat
c=cv2.VideoCapture(clip);v=[]
while 1:
    k,f=c.read()
    if not k:break
    if PADL:f=cv2.copyMakeBorder(f,0,0,PADL,0,cv2.BORDER_REFLECT_101)
    v.append(f)
rng=np.random.default_rng(7)
def at(t):
    t=min(max(t,0),len(v)-1);i=int(t);a=t-i;j=min(i+1,len(v)-1);return v[i] if a<.05 else cv2.addWeighted(v[i],1-a,v[j],a,0)
def soft(im,h):
    w=540;hh=round(w*h/360)
    s=cv2.resize(im,(w,hh),interpolation=cv2.INTER_AREA); s=cv2.GaussianBlur(s,(0,0),.6)
    s=cv2.convertScaleAbs(s,alpha=.97,beta=2)
    n=rng.normal(0,3.2,(hh,w,1)).astype(np.float32); s=np.clip(s.astype(np.float32)+n,0,255).astype(np.uint8)
    return cv2.resize(s,(1080,h*3),interpolation=cv2.INTER_CUBIC)
def put(f,im,y0,h):
    p=f'{fr}/{f:04d}.jpg';F=cv2.imread(p);F[y0*3:(y0+h)*3]=soft(im,h);cv2.imwrite(p,F,[1,94])
def crop(im,b,h):
    x,y,w=b;hh=round(w*h/360);return im[y:y+hh,x:x+w]
for f in range(130):
    t=f*.8; im=cv2.addWeighted(at(t),.6,at(t-.8),.4,0)
    put(f,crop(im,A,hA),yA,hA)
for f in range(269,312):
    t=62+(f-269)*.8; im=cv2.addWeighted(at(t),.6,at(t-.8),.4,0)
    put(f,crop(im,B,hB),yB,hB)
print('ok',len(v))

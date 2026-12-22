import cv2,numpy as np
c=cv2.VideoCapture('out/grim_clip.mp4');v=[]
while 1:
    k,f=c.read()
    if not k:break
    v.append(f)
def lab(x):return cv2.cvtColor(x,cv2.COLOR_BGR2LAB).astype(np.float32)
CA=(6,8,1112,627);CB=(92,180,850,354)
crop=lambda f,b:f[b[1]:b[1]+b[3],b[0]:b[0]+b[2]]
def params(ref,ours):
    o=lab(ref).reshape(-1,3);m=lab(ours).reshape(-1,3)
    return o.mean(0),o.std(0),m.mean(0),m.std(0)
pa=params(cv2.imread('ref/f/0061.jpg')[222:415],crop(v[20],CA))
print([x.round(1) for x in pa])
def grade(im):
    l=lab(im);mo,so,mm,sm=pa;k=np.clip(so/sm,.8,1.15)
    l=(l-mm)*k+mm; l[...,0]+=(mo[0]-mm[0])*.8
    s=np.clip((l[...,0]-8)/45,0,1)[...,None]; l[...,1:]=128+(l[...,1:]-128)*(.3+.7*s); l[...,1]+=1.2+.3*s[...,0]; l[...,2]+=2*s[...,0]
    l[...,0]=np.clip(l[...,0],0,255)
    return cv2.cvtColor(np.clip(l,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)
H,W=v[0].shape[:2]
g=[cv2.cvtColor(f[60:560,180:640],cv2.COLOR_BGR2GRAY).astype(np.float32) for f in v]
win=cv2.createHanningWindow((460,500),cv2.CV_32F)
def shift(i,j):
    (dx,dy),_=cv2.phaseCorrelate(g[i],g[j],win);return dx,dy
print('sprong 46-61',shift(46,61),'41-43',shift(41,43))
# keep the eye open where the clip blinks a second time (src 89-102)
m=np.zeros((H,W),np.float32);cv2.ellipse(m,(468,268),(50,26),0,0,360,1,-1);m=cv2.GaussianBlur(m,(0,0),8)[...,None]
v=[f.copy() for f in v]
for i in range(88,104):
    dx,dy=shift(87,i);p=cv2.warpAffine(v[87],np.float32([[1,0,dx],[0,1,dy]]),(W,H),flags=cv2.INTER_LINEAR)
    v[i]=(v[i]*(1-m)+p*m).astype(np.uint8)
BL={0:43,1:45,2:46,3:61,4:63,5:65,6:67,7:69}
def srcA(f):
    if f<52:return f*.8
    if f<60:return BL[f-52]
    return 69+(f-59)*.73
def srcB(f):
    k=f-286
    if k<0:return 27+(f-269)*.8
    if k<5:return [43,46,62,65,68][k]
    return 69+(k-4)*.72
def at(t):
    t=min(t,len(v)-1);i=int(t);a=t-i;j=min(i+1,len(v)-1);return v[i] if a<.05 else cv2.addWeighted(v[i],1-a,v[j],a,0)
J=shift(46,61)
def comp(im,k):
    # k = frames since the join; ease the head offset out over 45 frames
    if k<0:return im
    t=min(1,k/45);w=1-t*t*(3-2*t)
    return cv2.warpAffine(im,np.float32([[1,0,-J[0]*w],[0,1,-J[1]*w]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def put(f,im,y0,h):
    p=f'fr/{f:04d}.jpg';F=cv2.imread(p);b=cv2.resize(im,(1080,h*3),interpolation=cv2.INTER_CUBIC)
    bl=cv2.GaussianBlur(b,(0,0),2);b=cv2.addWeighted(b,1.35,bl,-.35,0)
    F[y0*3:(y0+h)*3]=b;cv2.imwrite(p,F,[1,95])
for f in range(130):put(f,grade(crop(comp(at(srcA(f)),f-55),CA)),218,203)
for f in range(269,313):put(f,grade(crop(comp(at(srcB(f)),f-288),CB)),245,150)

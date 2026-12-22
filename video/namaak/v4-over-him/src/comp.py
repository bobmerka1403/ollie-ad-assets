import cv2,numpy as np
c=cv2.VideoCapture('out/off_clip.mp4');v=[]
while 1:
    k,f=c.read()
    if not k:break
    v.append(f)
lab=lambda x:cv2.cvtColor(x,cv2.COLOR_BGR2LAB).astype(np.float32)
CA=(0,0,1280,665);CB=(0,70,1050,455)
SH=lambda im,dx:cv2.warpAffine(im,np.float32([[1,0,dx],[0,1,0]]),(im.shape[1],im.shape[0]),borderMode=cv2.BORDER_REPLICATE)
crop=lambda f,b:f[b[1]:b[1]+b[3],b[0]:b[0]+b[2]]
ref=lab(cv2.imread('ref/f/0061.jpg')[216:403]).reshape(-1,3);our=lab(crop(SH(v[45],-170),CA)).reshape(-1,3)
mo,so,mm,sm=ref.mean(0),ref.std(0),our.mean(0),our.std(0);print(mo,so,mm,sm)
def grade(im):
    l=lab(im);k=np.clip(so/sm,.8,1.6)
    l[...,0]=(l[...,0]-mm[0])*k[0]+mo[0]
    # purple coat (low b) -> push toward magenta, more saturated
    pu=np.clip((122-l[...,2])/12,0,1)
    l[...,1]+=pu*10; l[...,2]+=pu*6
    sk=np.clip((l[...,0]-70)/50,0,1)
    l[...,1]+=sk*6; l[...,2]+=sk*17; l[...,0]+=sk*8
    l[...,0]=np.where(l[...,0]<34,l[...,0]*np.clip(l[...,0]/34,0,1)**1.3,l[...,0])
    l[...,1]=128+(l[...,1]-128)*1.15; l[...,2]=128+(l[...,2]-128)*1.1
    s=np.clip((l[...,0]-10)/40,0,1); l[...,1]=128+(l[...,1]-128)*(.3+.7*s); l[...,2]=128+(l[...,2]-128)*(.3+.7*s)
    return cv2.cvtColor(np.clip(l,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)
def at(t):
    t=min(max(t,0),len(v)-1);i=int(t);a=t-i;j=min(i+1,len(v)-1);return v[i] if a<.05 else cv2.addWeighted(v[i],1-a,v[j],a,0)
def put(f,im,y0,h):
    p=f'fr/{f:04d}.jpg';F=cv2.imread(p);b=cv2.resize(im,(1080,h*3),interpolation=cv2.INTER_CUBIC)
    # soft fade at the bottom edge like the original
    g=np.ones((h*3,1,1),np.float32);g[-36:,0,0]=np.linspace(1,0,36)
    F[y0*3:(y0+h)*3]=(b*g).astype(np.uint8);cv2.imwrite(p,F,[1,95])
for f in range(130):
    z=1+f/129*.02;W=int(1280/z);H=int(665/z)
    put(f,grade(crop(SH(at(float(np.interp(f,[0,50,62,129],[0,12,38,62]))),-170),((1280-W)//2,0,W,H))),216,187)
for f in range(269,312):put(f,grade(crop(SH(at(40+(f-269)*.45),-60),CB)),225,156)

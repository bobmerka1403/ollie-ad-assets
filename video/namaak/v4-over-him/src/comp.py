import cv2,numpy as np
c=cv2.VideoCapture('out/off_clip2.mp4');v=[]
while 1:
    k,f=c.read()
    if not k:break
    v.append(f)
def grade(im):
    l=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(np.float32)
    # darker, less brown background; face and coat untouched
    bg=np.clip((70-l[...,0])/30,0,1)*np.clip((140-l[...,1])/6,0,1)
    l[...,0]*=1-.35*bg; l[...,2]=128+(l[...,2]-128)*(1-.5*bg)
    l[...,0]=np.clip((l[...,0]-128)*1.06+130,0,255)
    return cv2.cvtColor(np.clip(l,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)
def at(t):
    t=min(max(t,0),len(v)-1);i=int(t);a=t-i;j=min(i+1,len(v)-1);return v[i] if a<.05 else cv2.addWeighted(v[i],1-a,v[j],a,0)
def put(f,im,y0,h):
    p=f'fr/{f:04d}.jpg';F=cv2.imread(p);b=cv2.resize(im,(1080,h*3),interpolation=cv2.INTER_AREA)
    g=np.ones((h*3,1,1),np.float32);g[-30:,0,0]=np.linspace(1,0,30)
    F[y0*3:(y0+h)*3]=(b*g).astype(np.uint8);cv2.imwrite(p,F,[1,95])
SH=lambda im,dx:cv2.warpAffine(im,np.float32([[1,0,dx],[0,1,0]]),(1280,720),borderMode=cv2.BORDER_REPLICATE)
for f in range(130):
    z=1+f/129*.02;W=int(1280/z);H=int(665/z)
    t=float(np.interp(f,[0,50,62,129],[0,36,61,110]))
    put(f,grade(SH(at(t),107)[0:H,(1280-W)//2:(1280-W)//2+W]),216,187)
for f in range(269,312):
    put(f,grade(at(62+(f-269)*.45)[45:500,8:1058]),225,156)

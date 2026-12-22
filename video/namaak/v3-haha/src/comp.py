import cv2,numpy as np,sys,subprocess
W,H=1080,1920
raw=cv2.imread('bg_raw.png');k=1530/540
crop=raw[int(4*k):int(926*k),int(10*k):int(10*k)+int(922*k*9/16)]
im=cv2.resize(crop,(W,H),interpolation=cv2.INTER_AREA)
sx=W/(922*9/16);P=lambda x,y:(int((x-10)*sx),int((y-4)*sx))
VP=np.array(P(262,712),float)
# grade to the original
ref=np.stack([cv2.imread(f'ref/f/{i:04d}.jpg') for i in (300,1100,1900)]);
def st(x):
    l=cv2.cvtColor(x,cv2.COLOR_BGR2LAB).astype(np.float32).reshape(-1,3);return l.mean(0),l.std(0)
r=np.concatenate([f[425:,:] for f in ref]);rs=np.concatenate([f[:80,:] for f in ref])
yh=int(VP[1]);ml,sl=st(im[int(H*.67):]);mo,so=st(r);ms,_=st(im[:240]);mr,_=st(rs)
L=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(np.float32)
g=np.clip((np.arange(H)-H*.15)/(H*.55),0,1)[:,None,None]
low=(L-ml)*np.clip(so/sl,.75,1.1)+mo; top=(L-ms)*np.array([.75,.6,.6])+mr
L=top*(1-g)+low*g;L[...,2]+=2.2;L[...,1]+=1.2;im=cv2.cvtColor(np.clip(L,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)
# sky without drops + separate drop layer
q=cv2.resize(cv2.GaussianBlur(cv2.resize(im,(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),9),(W,H),interpolation=cv2.INTER_CUBIC)
m=np.clip((np.arange(H)-H*.60)/(H*.05),0,1).astype(np.float32)[:,None,None]
sky=(q*(1-m)+im*m).astype(np.uint8)
hp=im.astype(np.float32)-cv2.GaussianBlur(im,(0,0),14).astype(np.float32);hp=hp[:int(H*.60)];hp[np.abs(hp).max(2)<3]=0
drop=cv2.copyMakeBorder(hp,0,H-hp.shape[0],0,0,cv2.BORDER_REFLECT)
# truck stays put
x0,y0=P(258,668);x1,y1=P(306,730)
mask=np.zeros((H,W),np.uint8);mask[y0:y1,x0:x1]=255
plate=cv2.inpaint(sky,mask,9,cv2.INPAINT_TELEA)
tm=np.zeros((H,W),np.float32);a=P(264.5,677);b=P(299,722);cv2.rectangle(tm,a,b,1,-1);tm=cv2.GaussianBlur(tm,(0,0),4)[...,None]
rng=np.random.default_rng(3)
fog=cv2.GaussianBlur(rng.random((300,1200)).astype(np.float32),(0,0),22);fog=(fog-fog.min())/(fog.max()-fog.min());fog=cv2.resize(fog,(2400,600))
def zoom(s,dx,dy,img=plate):
    M=np.float32([[s,0,VP[0]*(1-s)+dx],[0,s,VP[1]*(1-s)+dy]]);return cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def seg(img,a,b,w):cv2.line(img,tuple(int(v*4) for v in a),tuple(int(v*4) for v in b),1.0,w,cv2.LINE_AA,2)
S=2.3;C=33;NL=3
KEY=[(-1,(107,640),(360,527)),(0,(0,620),(360,373)),(1,(0,413),(240,153)),(2,(-60,230),(60,-60))]
def wiper(f):
    p=f%42.13
    if p>41:p-=42.13
    if -1.3<=p<=1.6:t=p
    elif 23.4<=p<=26.3:t=25-p
    else:return None
    t=max(-1,min(2,t));i=int(np.floor(t));i=min(i,1);u=t-i
    A=KEY[i+1];B=KEY[i+2];return [np.array(A[j])*(1-u)+np.array(B[j])*u for j in(1,2)]
def bg(f):
    jx=2.4*np.sin(f*.061)+1.5*np.sin(f*.173+1)+.7*np.sin(f*.61);jy=2.6*np.sin(f*.083+2)+1.6*np.sin(f*.21)+1.0*np.sin(f*.77)
    acc=np.zeros((H,W,3),np.float32);tot=0
    for n in range(NL):
        p=((f/C)+n/NL)%1;w=np.sin(np.pi*p)**2;s=1/(1-p*(1-1/S));acc=cv2.scaleAdd(zoom(s,jx,jy).astype(np.float32),float(w),acc);tot+=w
    o=acc/tot
    # lane dashes
    lay=np.zeros((H//2,W//2),np.float32)
    for tx,ty,wd,al in((W*.66,H*1.02,13,.6),(-W*.28,H*1.02,12,.42)):
        d=np.array([tx,ty])-VP
        for i in range(12):
            z0=.9+i*1.9-(f*.125)%1.9;z1=z0+.27
            if z1<.8:continue
            z0=max(z0,.72);a=(VP+d/z0)/2;b_=(VP+d/z1)/2;c=np.zeros_like(lay)
            wa,wb=wd/z0/2,wd/z1/2
            poly=np.array([[a[0]-wa,a[1]],[a[0]+wa,a[1]],[b_[0]+wb,b_[1]],[b_[0]-wb,b_[1]]])
            cv2.fillConvexPoly(c,np.int32(poly*16),float(al*np.clip(1.3-z1/9,0,1)),cv2.LINE_AA,4);lay=np.maximum(lay,c)
    lay=cv2.resize(cv2.GaussianBlur(lay,(0,0),1.3),(W,H))[...,None];sh=np.float32([[1,0,jx],[0,1,jy]])
    o=o*(1-lay)+np.array([188,190,188],np.float32)*lay
    # truck
    T=cv2.warpAffine(im,np.float32([[1,0,jx+1.5*np.sin(f*.03)],[0,1,jy+.8*np.sin(f*.5)]]),(W,H));M=cv2.warpAffine(tm,sh,(W,H))[...,None];o=o*(1-M)+T*M
    # spray
    y=int(VP[1]);band=np.exp(-((np.arange(H)-y-18)/78.)**2).astype(np.float32)[:,None];xs=int(f*7)%1300;fo=fog[int(150+60*np.sin(f*.02)):][:300,xs:xs+W]
    if fo.shape[1]<W:fo=cv2.resize(fo,(W,300))
    fo=cv2.resize(fo,(W,H))*band*(.42+.12*np.sin(f*.017));fo=fo[...,None];o=o*(1-fo)+np.array([158,150,142],np.float32)*fo
    # drops refresh after each wipe
    c=f/21.065;ci=int(c);age=c-ci;r=np.random.default_rng(ci+7);d=drop
    if r.random()<.5:d=d[:,::-1]
    d=np.roll(d,(int(r.integers(-260,260)),int(r.integers(-400,400))),(0,1));o=o+d*(.8+1.7*age)
    w=wiper(f)
    if w is not None:
        wl=np.zeros((H//2,W//2),np.float32);a,b=w;a=a*1.5;b=b*1.5;v=b-a;cv2.line(wl,tuple(np.int32((a-v*.6))),tuple(np.int32((b+v*.6))),1.0,36,cv2.LINE_AA);wl=cv2.resize(cv2.GaussianBlur(wl,(0,0),6),(W,H))[...,None];o=o*(1-wl)+np.array([14,13,12],np.float32)*wl
    return np.clip(o+rng.normal(0,1.6,(H//2,W//2,1)).repeat(2,0).repeat(2,1),0,255).astype(np.uint8)
def full(f):
    b=bg(f);c=cv2.imread(f'ch/{f:04d}.png',-1);y1=1420;al=c[:y1,:,3:].astype(np.float32)/255
    b[:y1]=(b[:y1]*(1-al)+c[:y1,:,:3]*al).astype(np.uint8);return b   # playwright png is straight alpha
if __name__=='__main__':
    if sys.argv[1]=='t':
        for i in map(int,sys.argv[2].split(',')):cv2.imwrite(f't/x{i}.jpg',cv2.resize(full(i),(360,640),interpolation=cv2.INTER_AREA))
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]);p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -c:v libx264 -preset veryfast -crf 15 -pix_fmt yuv420p {sys.argv[4]}'.split(),stdin=subprocess.PIPE)
        for f in range(a,b):p.stdin.write(full(f).tobytes())
        p.stdin.close();p.wait()

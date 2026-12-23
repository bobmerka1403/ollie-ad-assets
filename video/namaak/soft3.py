import cv2,numpy as np,sys,subprocess,json
src,dst,spec=sys.argv[1],sys.argv[2],json.loads(sys.argv[3])   # spec: [[from,to,overlay.png],...]
cap=cv2.VideoCapture(src);W,H=1080,1920
masks=[]
for a,b,ov in spec:
    al=cv2.imread(ov,cv2.IMREAD_UNCHANGED)[...,3]
    al=cv2.dilate(al,np.ones((9,9),np.uint8));al=cv2.GaussianBlur(al,(0,0),2).astype(np.float32)/255
    masks.append((a,b,al[...,None]))
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-i',src,'-map','0:v','-map','1:a','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-c:a','copy',dst],stdin=subprocess.PIPE)
rng=np.random.default_rng(1);i=0;prev=None
while True:
    ok,f=cap.read()
    if not ok:break
    m=next((x for x in masks if x[0]<=i<=x[1]),None)
    if m is not None:
        s=cv2.resize(f,(540,960),interpolation=cv2.INTER_LINEAR);s=cv2.GaussianBlur(s,(0,0),0.9).astype(np.float32)
        if prev is not None and prev[0]==m[0]:s=0.75*s+0.25*prev[1]      # light temporal blend inside one scene
        prev=(m[0],s.copy())
        g=s.mean(2,keepdims=True);s=g+(s-g)*0.92;s=(s-128)*0.94+128+8
        s=np.clip(s+rng.normal(0,1.6,s.shape),0,255).astype(np.uint8)
        u=cv2.resize(s,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
        u=np.clip(u+rng.normal(0,1.5,(H,W,1)),0,255)
        f=(u*(1-m[2])+f.astype(np.float32)*m[2]).astype(np.uint8)
    else:prev=None
    ff.stdin.write(f.tobytes());i+=1
ff.stdin.close();ff.wait();print(dst,i)

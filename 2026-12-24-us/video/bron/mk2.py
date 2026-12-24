import subprocess,json,os,sys,numpy as np,cv2,re
os.chdir('/home/claude/mom'); src=dict(l.split() for l in open('jobs.txt')); d=sys.argv[1]; f=src[d]; out=os.path.basename(f)[:-4]+'-us.mp4'
W,H=1080,1920;FS=W*H*3//2;Y=W*H
fr={int(x[:4]) for x in os.listdir(f'n_{d}')}
def yuv(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-pix_fmt','yuv420p','-f','rawvideo','-'],capture_output=True,check=True).stdout,np.uint8)
dec=subprocess.Popen(['ffmpeg','-v','error','-i',f,'-f','rawvideo','-pix_fmt','yuv420p','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','yuv420p','-s',f'{W}x{H}','-r','30','-i','-','-i',f,'-map','0:v','-map','1:a','-c:a','copy','-c:v','libx264','-preset','veryfast','-crf','16','-movflags','+faststart',out],stdin=subprocess.PIPE,stderr=subprocess.DEVNULL)
n=0;area=[]
while True:
  b=dec.stdout.read(FS)
  if len(b)<FS:break
  if n in fr:
    o=np.frombuffer(b,np.uint8);q=yuv(f'n_{d}/{n:04d}.png')
    df=cv2.absdiff(o[:Y].reshape(H,W),q[:Y].reshape(H,W)); m=cv2.erode((df>60).astype(np.uint8),np.ones((3,3)))
    ys,xs=np.where(m); area.append((n,int(m.sum()),(int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())) if len(ys) else None))
    b=q.tobytes()
  enc.stdin.write(b);n+=1
enc.stdin.close();enc.wait()
hs=[(a[0],a[2]) for a in area if a[2] and a[2][3]-a[2][1]>130]
print(d,n,'beelden; vervangen',len(area),'; zonder verschil',sum(a[2] is None for a in area),'; hoogte>130px:',len(hs),hs[:6],hs[-2:],flush=True)

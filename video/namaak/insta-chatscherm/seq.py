import subprocess,sys,glob
from PIL import Image,ImageDraw
# seq.py id uit f0-f1:stap ...
id,out=sys.argv[1:3];f=glob.glob(f'/mnt/user-data/uploads/Ads*/{id}/video-1.mp4')[0]
rows=[]
for a in sys.argv[3:]:
    r,st=a.split(':');x,y=map(int,r.split('-'));rows.append(list(range(x,y,int(st))))
w,h=124,220;S=Image.new('RGB',(w*max(map(len,rows)),(h+12)*len(rows)),'white');d=ImageDraw.Draw(S)
need=sorted({n for r in rows for n in r});e='+'.join(f'eq(n\\,{n})' for n in need)
raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf',f"select='{e}',scale={w}:{h}",'-vsync','0','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
fr={n:Image.frombytes('RGB',(w,h),raw[i*w*h*3:(i+1)*w*h*3]) for i,n in enumerate(need)}
for j,r in enumerate(rows):
    for i,n in enumerate(r): S.paste(fr[n],(i*w,j*(h+12)+12));d.text((i*w+2,j*(h+12)),str(n),fill='red')
S.save(out)

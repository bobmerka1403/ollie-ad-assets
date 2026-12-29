# python3 vgl.py <origineel.mp4> <framemap> <uit.png> f1,f2,...
import sys,subprocess
from PIL import Image,ImageDraw
o,d,u,F=sys.argv[1:5];F=[int(x) for x in F.split(',')];n=len(F);W=175;H=311
c=8;s=Image.new('RGB',(c*(2*W+12),((n+c-1)//c)*(H+16)),'white');dr=ImageDraw.Draw(s)
sel='+'.join(f'eq(n\\,{f})' for f in F)
raw=subprocess.run(['ffmpeg','-v','error','-i',o,'-vf',f"select='{sel}',scale={W}:{H}",'-vsync','0','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
for i,f in enumerate(F):
    x=i%c*(2*W+12);y=i//c*(H+16)+13
    s.paste(Image.frombytes('RGB',(W,H),raw[i*W*H*3:(i+1)*W*H*3]),(x,y));s.paste(Image.open(f'{d}/{f:04d}.jpg').resize((W,H)),(x+W+1,y));dr.text((x,y-13),str(f),fill='red')
s.save(u)

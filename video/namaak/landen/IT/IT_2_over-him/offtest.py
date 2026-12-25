# offtest.py A B out : snelle proef van de uitsnede (boven de onze, onder Brandon), band A f60 en band B f290
import cv2,numpy as np,sys
S=sys.argv[4]
A=[int(x) for x in sys.argv[1].split(',')];B=[int(x) for x in sys.argv[2].split(',')]
c=cv2.VideoCapture('/home/claude/ollie-ad-assets/video/namaak/v4-over-him/out/off_clip2.mp4');v=[]
while 1:
    k,f=c.read()
    if not k:break
    v.append(f)
def grid(im,h):
    im=cv2.resize(im,(1080,h*3),interpolation=cv2.INTER_AREA)
    for x in range(0,360,20): cv2.line(im,(x*3,0),(x*3,h*3),(0,255,255),1);cv2.putText(im,str(x),(x*3+2,12),0,.4,(0,255,255),1)
    for y in range(0,h,20): cv2.line(im,(0,y*3),(1080,y*3),(0,255,255),1)
    return im
rows=[]
for f,t,b,y0,h in((60,48,A,218,189),(290,79,B,244,152)):
    x,y,w=b;hh=round(w*h/360);print(f,'crop',x,y,w,hh,'fits',x+w<=1280 and y+hh<=720 and x>=0 and y>=0)
    rows.append(grid(v[t][y:y+hh,x:x+w],h))
    rows.append(grid(cv2.convertScaleAbs(cv2.imread(f'{S}/a2/o2/fr/{f+1:04d}.png')[y0:y0+h],alpha=1.3),h))
cv2.imwrite(sys.argv[3],cv2.resize(np.vstack(rows),None,fx=.8,fy=.8))

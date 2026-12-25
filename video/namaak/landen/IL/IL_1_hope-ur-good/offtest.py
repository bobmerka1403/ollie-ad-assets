# offtest.py <clip.mp4> <orig-fr> <A x,y,w> <B x,y,w> <yA> <hA> <yB> <hB> <out.png>: snelle proef van de officier-uitsnede
# (per band: boven de onze, onder Brandon, met raster), band A op f30/60/100 en band B op f275/290/305
import cv2,numpy as np,sys
clip,O=sys.argv[1],sys.argv[2];A=[int(x) for x in sys.argv[3].split(',')];B=[int(x) for x in sys.argv[4].split(',')]
yA,hA,yB,hB=[int(x) for x in sys.argv[5:9]]
c=cv2.VideoCapture(clip);v=[]
while 1:
    k,f=c.read()
    if not k:break
    v.append(f)
def grid(im,h):
    im=cv2.resize(im,(720,h*2),interpolation=cv2.INTER_AREA)
    for x in range(0,360,20): cv2.line(im,(x*2,0),(x*2,h*2),(0,255,255),1);cv2.putText(im,str(x),(x*2+2,12),0,.4,(0,255,255),1)
    for y in range(0,h,20): cv2.line(im,(0,y*2),(720,y*2),(0,255,255),1)
    return im
rows=[]
for fs,b,y0,h in(((30,60,100),A,yA,hA),((275,290,305),B,yB,hB)):
    x,y,w=b;hh=round(w*h/360);print('crop',x,y,w,hh,'past' if (x+w<=v[0].shape[1] and y+hh<=v[0].shape[0] and x>=0 and y>=0) else 'PAST NIET')
    t=lambda f:int(round(f*.8 if f<130 else 62+(f-269)*.8))
    rows.append(np.hstack([grid(v[t(f)][y:y+hh,x:x+w],h) for f in fs]))
    rows.append(np.hstack([grid(cv2.convertScaleAbs(cv2.imread(f'{O}/{f+1:04d}.png')[y0:y0+h],alpha=1.3),h) for f in fs]))
cv2.imwrite(sys.argv[9],cv2.resize(np.vstack(rows),None,fx=.75,fy=.75))

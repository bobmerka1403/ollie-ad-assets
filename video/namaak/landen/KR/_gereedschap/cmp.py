import cv2,sys,numpy as np
# cmp.py origdir ourdir out f1,f2,.. [y0 y1]  -> boven de onze, onder Brandon
o,u,out=sys.argv[1:4];fs=[int(x) for x in sys.argv[4].split(',')]
y0,y1=(int(sys.argv[5]),int(sys.argv[6])) if len(sys.argv)>6 else (0,640)
top=[];bot=[]
for f in fs:
    a=cv2.imread(f'{u}/{f:04d}.jpg');a=cv2.resize(a,(720,1280),interpolation=cv2.INTER_AREA)[y0*2:y1*2]
    b=cv2.imread(f'{o}/{f+1:04d}.png');b=cv2.resize(b,(720,1280),interpolation=cv2.INTER_CUBIC)[y0*2:y1*2]
    cv2.putText(a,str(f),(4,22),0,.7,(0,0,255),2);top.append(a);bot.append(b)
cv2.imwrite(out,np.vstack([np.hstack(top),np.hstack(bot)]))

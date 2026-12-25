# cmp.py <ours_dir(jpg 3x, named by frame)> <orig_fr_dir> f1,f2,.. out.png  -> boven de onze, onder Brandon
import sys,cv2,numpy as np
o,b,fs,out=sys.argv[1],sys.argv[2],[int(x) for x in sys.argv[3].split(',')],sys.argv[4]
sc=float(sys.argv[5]) if len(sys.argv)>5 else 1.0
top=[];bot=[]
for f in fs:
    a=cv2.resize(cv2.imread(f'{o}/{f:04d}.jpg'),(int(360*sc),int(640*sc)),interpolation=cv2.INTER_AREA)
    c=cv2.resize(cv2.imread(f'{b}/{f+1:04d}.png'),(int(360*sc),int(640*sc)),interpolation=cv2.INTER_CUBIC)
    cv2.putText(a,str(f),(4,16),0,.5,(0,0,255),2);top.append(a);bot.append(c)
cv2.imwrite(out,np.vstack([np.hstack(top),np.hstack(bot)]))

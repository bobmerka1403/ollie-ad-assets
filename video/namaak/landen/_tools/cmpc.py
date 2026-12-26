# cmpc.py ours orig frames out y0 y1 scale : uitsnede, per frame links de onze, rechts Brandon
import sys,cv2,numpy as np
o,b,fs,out,y0,y1,sc=sys.argv[1],sys.argv[2],[int(x) for x in sys.argv[3].split(',')],sys.argv[4],int(sys.argv[5]),int(sys.argv[6]),float(sys.argv[7])
cols=[]
for f in fs:
    a=cv2.resize(cv2.imread(f'{o}/{f:04d}.jpg'),(360,640),interpolation=cv2.INTER_AREA)[y0:y1]
    c=cv2.imread(f'{b}/{f+1:04d}.png')[y0:y1]
    r=np.vstack([a,c]);r=cv2.resize(r,None,fx=sc,fy=sc,interpolation=cv2.INTER_CUBIC);cv2.putText(r,str(f),(4,16),0,.5,(0,0,255),2);cols.append(r)
cv2.imwrite(out,np.hstack(cols))

# meet_lader.py <framemap> <orig|ours> : per frame scanlijn-y, gele bellen en toppen van linker bellen (360-maat)
import sys,cv2,numpy as np
F,kind=sys.argv[1],sys.argv[2]
def load(f):
    if kind=='orig': return cv2.imread(f'{F}/{f+1:04d}.png')
    return cv2.resize(cv2.imread(f'{F}/{f:04d}.jpg'),(360,640),interpolation=cv2.INTER_AREA)
def runs(mask,minlen):
    ys=np.where(mask)[0];out=[]
    if len(ys):
        s=p=ys[0]
        for v in ys[1:]:
            if v!=p+1: out.append((s,p)); s=v
            p=v
        out.append((s,p))
    return [(int(a)+216,int(b)+216) for a,b in out if b-a>=minlen]
for f in range(312,404):
    im=load(f).astype(int)[216:404]
    b,g,r=im[...,0],im[...,1],im[...,2]
    m=((r>190)&(g>150)&(b<150)&(r-b>90))
    cnt=m[:,24:336].sum(1); y=int(cnt.argmax())
    sc=y+216 if cnt[y]>180 else None
    hi=runs(m[:,34:44].sum(1)>=8,9) if kind=='orig' else runs(m[:,31:38].sum(1)>=6,9)
    gray=im.sum(2)/3; col=gray[:,33:39].mean(1); bg=gray[:,6:16].mean(1)
    tops=[a for a,b_ in runs((col-bg>9)&(col<120),14)]
    print(f,sc,hi,tops)

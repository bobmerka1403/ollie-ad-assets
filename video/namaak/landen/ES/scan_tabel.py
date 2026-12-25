# Meet per frame (312-403) de hoogte van de gele scanlijn in de lader op Brandons origineel en zet de tabel in ad.html.
# python3 scan_tabel.py <map met frames van het origineel (0001.png = frame 0)> <ad.html>
import cv2,numpy as np,sys,re
d,p=sys.argv[1],sys.argv[2];t=[]
for f in range(312,404):
    im=cv2.imread(f'{d}/{f+1:04d}.png')[216:410].astype(int)
    b,g,r=im[...,0],im[...,1],im[...,2]
    c=((r-b>70)&(r>120)&(g>95))[:,30:330].sum(axis=1);i=int(c.argmax())
    t.append(i+216 if c[i]>150 else (t[-1] if t else 393))
s=open(p,encoding='utf-8').read()
a="const sy=kf(f,SC)-216;"
if a in s: s=s.replace(a,"const sy=SCY[cl(f,312,403)-312]-216;").replace("const SC=[","const SCY=["+",".join(map(str,t))+"];\nconst SC=[")
else: s=re.sub(r"const SCY=\[[^\]]*\];","const SCY=["+",".join(map(str,t))+"];",s)
open(p,'w',encoding='utf-8').write(s);print(t[:8],len(t))

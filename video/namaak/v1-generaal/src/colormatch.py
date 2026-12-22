import cv2,numpy as np
src=cv2.imread('/home/claude/namaak/v1/f30/0065.jpg')[218:400]   # original band (minus fade)
g=cv2.imread('/home/claude/namaak/v1/out/general_raw.png')
H,W=g.shape[:2]
# framing: zoom 1.06, shift so face sits like original (face x ~0.40 vs ours 0.45)
z=1.1; cw=int(W/z); ch=int(cw/1.875); x0=int(W*0.453-cw*0.39); x0=max(0,min(W-cw,x0)); y0=0
crop=g[y0:y0+ch,x0:x0+cw]; crop=cv2.resize(crop,(2048,int(2048/1.875)),interpolation=cv2.INTER_LANCZOS4)
def stats(im):
    l=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(np.float32).reshape(-1,3);return l.mean(0),l.std(0)
ms,ss=stats(src); mt,st=stats(crop)
lab=cv2.cvtColor(crop,cv2.COLOR_BGR2LAB).astype(np.float32)
lab=(lab-mt)/st*ss+ms
out=cv2.cvtColor(np.clip(lab,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)
cv2.imwrite('/home/claude/namaak/v1/src/general.jpg',out,[cv2.IMWRITE_JPEG_QUALITY,95])
print('orig LAB mean/std',ms.round(1),ss.round(1)); print('ours before',mt.round(1),st.round(1)); print('ours after',*[x.round(1) for x in stats(out)])
a=cv2.resize(src,(720,int(720*src.shape[0]/360))); b=cv2.resize(out,(720,a.shape[0]))
cv2.imwrite('/home/claude/namaak/v1/out/kleurvergelijk_generaal.jpg',np.hstack([a,b]))

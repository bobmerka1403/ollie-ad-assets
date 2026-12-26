# eerste scenes NL (frame 60): hook + bestaande goedgekeurde officier. Uitsnedes = die van IT.
import re,subprocess,os,cv2,numpy as np
N='/home/claude/ollie-ad-assets/video/namaak';W='/tmp/nl1';os.makedirs(W,exist_ok=True)
SIT='Ik die m’n privacy,<br>m’n waardigheid en het vertrouwen<br>van m’n scharrel inlever om<br>8 maanden mixed signals<br>te laten vertalen'
V=[('3_toxic-man','IT_3_toxic-man','v2-traded-privacy/out/grim_clip.mp4',(0,73,1000),218,203,0,'Ik die 187.412 privéberichten<br>met m’n vriendin exporteer om<br>van een AI te horen dat ik<br>degene ben die toxic is'),
('2_over-him','IT_2_over-him','v4-over-him/out/off_clip2.mp4',(194,62,1000),218,189,0,'Ik die m’n privacy,<br>m’n waardigheid en 2 jaar doen<br>alsof ik over hem heen ben<br>inlever voor 6 pagina’s over<br>waarom het uitging'),
('7_fights-man','IT_7_fights-man','v2-traded-privacy/out/grim_clip.mp4',(26,80,1000),218,203,40,'Ik die m’n privacy,<br>m’n waardigheid en het vertrouwen<br>van m’n vriendin inlever voor<br>6 pagina’s over onze relatie'),
('6_soon','IT_6_soon','_officers-2026-12-25/officer_nr6.mp4',(107,108,857),218,195,0,SIT),
('5_fridge-space','IT_5_fridge-space','_officers-2026-12-25/officer_nr5.mp4',(4,14,993),218,203,0,SIT)]
rng=np.random.default_rng(7);out=[]
for n,src,clip,(x,y,w),yA,hA,pad,hook in V:
    s=open(f'{N}/landen/IT/{src}/src/ad.html').read()
    s=re.sub(r'(id="hook">).*?(</div>)',lambda m:m[1]+hook+m[2],s,count=1,flags=re.S)
    if hook.count('<br>')==4 and n[0]!='2': s=s.replace('</style>','#hook{margin-top:-26.3px}</style>',1)
    p=f'{N}/landen/IT/{src}/src/_nl_tmp.html';open(p,'w').write(s)
    subprocess.run(['node',f'{N}/render.js',p,f'{W}/{n}','60,61'],check=True);os.remove(p)
    c=cv2.VideoCapture(f'{N}/{clip}');v=[]
    while 1:
        k,f=c.read()
        if not k:break
        v.append(cv2.copyMakeBorder(f,0,0,pad,0,cv2.BORDER_REFLECT_101) if pad else f)
    im=v[20];hh=round(w*hA/360);im=im[y:y+hh,x:x+w]
    h2=round(540*hA/360);q=cv2.GaussianBlur(cv2.resize(im,(540,h2),interpolation=cv2.INTER_AREA),(0,0),.6)
    q=np.clip(q*.97+2+rng.normal(0,3.2,(h2,540,1)),0,255).astype(np.uint8)
    F=cv2.imread(f'{W}/{n}/0060.jpg');F[yA*3:(yA+hA)*3]=cv2.resize(q,(1080,hA*3),interpolation=cv2.INTER_CUBIC)
    cv2.imwrite(f'{W}/NL_{n}_eerste-scene.jpg',F,[1,93]);out.append(cv2.resize(F[200:1400],(720,800)))
out=[np.pad(o,((6,6),(6,6),(0,0)),constant_values=255) for o in out];out.append(np.full_like(out[0],255))
cv2.imwrite(f'{W}/NL_eerste-scenes_overzicht.jpg',np.vstack([np.hstack(out[i:i+2]) for i in(0,2,4)]))

import cv2,numpy as np
s=cv2.imread('/home/claude/namaak/v4/ref/f/0060.jpg')[222:415]
g=cv2.imread('/home/claude/namaak/v4/out/officer_raw.png')
# desaturate the blue coat, keep skin
lab=cv2.cvtColor(g,cv2.COLOR_BGR2LAB).astype(np.float32)
bl=np.clip((124-lab[...,2])/14,0,1); lab[...,2]+=(127-lab[...,2])*bl*.95; lab[...,1]+=(128-lab[...,1])*bl*.9
def st(l): l=l.reshape(-1,3);return l.mean(0),l.std(0)
o=cv2.cvtColor(s,cv2.COLOR_BGR2LAB).astype(np.float32)
mo,so=st(o);mg,sg=st(lab);print('orig',mo,so,'\nraw',mg,sg)
k=np.clip(so/sg,.8,1.7);lab=(lab-mg)*k+mo;lab[...,0]*=1.1
s_=np.clip(lab[...,0]/45,0,1)[...,None] #shadow
lab[...,1:]=128+(lab[...,1:]-128)*(.25+.75*s_)
r=cv2.cvtColor(np.clip(lab,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)
cv2.imwrite('officer.jpg',r,[1,94]);

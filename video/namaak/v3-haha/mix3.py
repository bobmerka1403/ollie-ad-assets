import subprocess,numpy as np,soundfile as sf,librosa,sys
from asr import words
SR=48000
nov,_=sf.read('aud/nov_al.wav',dtype='float32');voc,_=sf.read('aud/voc.wav',dtype='float32');N=len(nov);vm=voc[:N].mean(1)
# (take, eerste woorden om te zoeken, aantal woorden, start in origineel)
S=[('A2',0,1,.30),('A2',1,6,1.08),('A2',7,3,3.0),('A2',10,1,3.94),('A2',11,3,4.50),('A2',14,8,5.31),('A2',22,2,6.98),('A2',24,3,7.85),
('B1',0,5,9.29),('B1',5,4,10.10),('B1',9,3,10.96),('B1',12,3,12.10),('B1',15,5,13.05),('B1',20,6,13.98),('B1',26,7,15.18),
('B1',33,6,16.57),('B1',39,3,18.0),('B1',42,4,18.73),('B1',46,13,19.55),('B1',59,2,21.60),('B1',61,7,22.55),
('D2',0,2,34.13),('D2',2,4,35.28),('D2',6,5,36.50),('D2',11,6,43.10),('D2',17,5,45.44),('D2',22,3,46.60),('D2',25,2,47.27),('D2',27,2,47.95),('D2',29,6,48.75),
('D2',35,5,49.77),('D2',40,4,50.84),('D2',44,3,51.88),('D2',47,3,52.50),('D2',50,4,53.12),('D2',54,3,53.96),
('F?',3,3,54.77),('F?',6,6,56.15),('F?',12,3,57.27),('F?',15,3,58.72),('F?',18,6,59.68),('F?',24,1,60.88),('F?',25,7,61.40),
('R?',0,7,25.05),('R?',7,4,26.98),('R?',11,3,28.75),('R?',14,6,30.20),('R?',20,5,31.95),('R?',25,11,37.52),('R?',36,5,40.10),('R?',41,6,41.25)]
F,R=sys.argv[1],sys.argv[2];C={}
def get(t):
    if t not in C:
        y,_=sf.read(f'tk/{t}.wav',dtype='float32');w,_=words(f'tk/{t}.wav');r=librosa.feature.rms(y=y,frame_length=960,hop_length=240)[0];C[t]=(y,w,librosa.amplitude_to_db(r,ref=np.percentile(r,98)))
    return C[t]
rows=[]
for t,i,c,t0 in S:
    t=t.replace('F?',F).replace('R?',R);y,w,e=get(t)
    def cut(j):
        if j<=0:return 0.
        if j>=len(w):return len(y)/SR
        x=w[j][1];a=max(0,int((x-.24)*200));b=int((x+.07)*200);return (a+int(e[a:b].argmin()))/200
    a,b=cut(i),cut(i+c);z=y[int(a*SR):int(b*SR)];ee=e[int(a*200):int(b*200)];v=np.where(ee>-36)[0]
    z=z[max(0,v[0]*240-480):min(len(z),v[-1]*240+2400)];rows.append([t0,z,' '.join(q[0] for q in w[i:i+c]),t])
rows.sort(key=lambda r:r[0]);out=np.zeros(N,'f4');cur=0;T=[]
g={'n':[], 'r':[]}
act=lambda x:(lambda r:np.sqrt((r[r>r.max()*.15]**2).mean()))(librosa.feature.rms(y=x,frame_length=960,hop_length=240)[0])
for i,(t0,z,t,k) in enumerate(rows):
    st=max(t0-.01,cur-.03);nx=rows[i+1][0] if i+1<len(rows) else 63.6
    room=nx+.05-st;need=len(z)/SR-.03;tp=min(1.15,max(1.,need/room));T.append(tp)
    if tp>1.005:
        sf.write('aud/_i.wav',z,SR,subtype='FLOAT');subprocess.run(['ffmpeg','-v','error','-y','-i','aud/_i.wav','-af',f'rubberband=tempo={tp:.4f}:pitchq=quality','-c:a','pcm_f32le','aud/_o.wav'],check=True);z,_=sf.read('aud/_o.wav',dtype='float32')
    z=z.copy();z[:240]*=np.linspace(0,1,240);z[-960:]*=np.linspace(1,0,960)
    s=int(st*SR);tgt=act(vm[s:s+len(z)]);rows[i]+= [st,tgt/act(z)];rows[i][1]=z;cur=st+len(z)/SR
    print(f'{st:6.2f} (doel {t0:5.2f}, {st-t0:+.2f}) tot {cur:5.2f} x{tp:.2f} {k} {t}')
# volume per opname gelijk houden: mediaan per stem, zin mag 2 dB afwijken
for grp in ('R','n'):
    G=[r for r in rows if (r[3][0]=='R')==(grp=='R')];m=np.median([20*np.log10(r[5]) for r in G])
    for r in G:
        d=np.clip(20*np.log10(r[5])-m,-2,2)+m;s=int(r[4]*SR);out[s:s+len(r[1])]+=(r[1]*10**(d/20))[:N-s]
print('versneld: gemiddeld %.2f max %.2f, ongewijzigd %d van %d'%(np.mean(T),max(T),sum(t<1.005 for t in T),len(T)))
sf.write('aud/stem3.wav',out,SR);sf.write('aud/_m.wav',nov+out[:,None],SR,subtype='FLOAT')
subprocess.run('ffmpeg -v error -y -i aud/_m.wav -af alimiter=limit=0.89:attack=3:release=60:level=false:latency=true -c:a pcm_s24le aud/mix3.wav',shell=True,check=True)

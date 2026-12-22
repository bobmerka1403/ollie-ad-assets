import subprocess,numpy as np,soundfile as sf,librosa,sys
from asr import words
SR=48000
nov,_=sf.read('aud/nov_al.wav',dtype='float32');voc,_=sf.read('aud/voc.wav',dtype='float32');N=len(nov);vm=voc[:N].mean(1)
# per bestand: (aantal woorden nieuw, start zin in origineel [woordherkenning], uiterste eind)
P={0:[(1,.32),(2,.96),(3,2.16-.16),(3,2.96),(1,3.92),(2,4.48),(1,4.88),(8,5.28),(2,6.96),(3,7.84)],
1:[(5,9.28),(4,10.16),(2,10.96),(1,11.68),(3,12.08),(5,13.04),(6,14.00),(7,15.20)],
2:[(1,16.64),(5,16.96),(3,18.00),(4,18.72),(5,19.52),(8,20.32),(2,21.68),(3,22.56),(4,23.12)],
3:[(2,34.16),(1,35.28),(3,35.68),(5,36.48)],
4:[(1,43.20),(5,43.60),(5,45.44),(3,46.64),(2,47.28),(2,48.00),(6,48.72),(5,49.76),(4,50.88),(3,51.92)],
5:[(3,52.56),(4,53.12),(3,54.00),(1,54.80),(2,55.04),(6,56.08),(3,57.36),(3,58.72),(4,59.68),(2,60.40),(1,60.88),(5,61.36),(2,62.24)],
6:[(2,24.96),(5,25.84),(3,26.96),(2,27.76),(3,28.72),(1,29.60),(4,30.16),(3,30.88),(2,31.92),(3,32.72)],
7:[(12,None),(5,40.08),(3,41.20),(3,41.84)],8:[(12,37.52)]}
def env(y):
    r=librosa.feature.rms(y=y,frame_length=960,hop_length=240)[0];return librosa.amplitude_to_db(r,ref=np.percentile(r,98))
ev=librosa.amplitude_to_db(librosa.feature.rms(y=vm,frame_length=960,hop_length=240)[0],ref=np.percentile(np.abs(vm),99.5))
allst=sorted(t for v in P.values() for _,t in v if t)+[63.2]
def onset(e,t,lo=.16,hi=.10):
    """stilste punt net voor het woord"""
    a=max(0,int((t-lo)*200));b=max(a+1,int((t+hi)*200));return (a+int(e[a:b].argmin()))/200
rows=[]
for k,ph in P.items():
    y,_=sf.read(f'aud/N{k}.wav',dtype='float32');w,_=words(f'aud/n{k}.wav');e=env(y);assert sum(c for c,_ in ph)==len(w),(k,sum(c for c,_ in ph),len(w))
    s=0;S=[]
    for c,_ in ph:S.append(s);s+=c
    cut=[0]+[onset(e,w[i][1],.22,.06) for i in S[1:]]+[len(y)/SR]
    for j,(c,t0) in enumerate(ph):
        if t0 is None:continue
        x=y[int(cut[j]*SR):int(cut[j+1]*SR)];ee=env(x);v=np.where(ee>-34)[0];x=x[max(0,v[0]*240-360):min(len(x),v[-1]*240+720)]
        ee=env(x);q=ee<-32;keep=np.ones(len(x),bool);i=0          # pauzes binnen een zin inkorten tot 60 ms
        while i<len(q):
            if q[i]:
                z=i
                while z<len(q) and q[z]:z+=1
                if (z-i)*.005>.09:keep[int((i+6)*240):int((z-6)*240)]=False
                i=z
            else:i+=1
        x=x[keep];nx=min(t for t in allst if t>t0+.01)
        a=onset(ev,t0,.14,.05) if t0>.4 else .10;b=onset(ev,nx,.14,.05);vv=np.where(ev[int(a*200):int(b*200)]>-30)[0]
        st=a+vv[0]/200-.005;en=a+vv[-1]/200+.02
        rows.append([st,en,b,x,' '.join(q[0] for q in w[S[j]:S[j]+c]),k])
rows.sort(key=lambda r:r[0]);out=np.zeros(N,'f4');T=[]
def act(x):
    r=librosa.feature.rms(y=x,frame_length=960,hop_length=240)[0];r=r[r>r.max()*.15];return np.sqrt((r**2).mean())
cur=0
for i,(st,en,b,x,t,k) in enumerate(rows):
    st=max(st,cur+.01);nx=rows[i+1][0] if i+1<len(rows) else 63.3
    need=len(x)/SR;r=need/(en-st);tp=min(max(r,.88),1.3);room=nx+.05-st
    if need/tp>room:tp=need/room
    T.append(tp)
    sf.write('aud/_i.wav',x,SR,subtype='FLOAT');subprocess.run(['ffmpeg','-v','error','-y','-i','aud/_i.wav','-af',f'rubberband=tempo={tp:.4f}:formant=preserved:pitchq=quality:window=short,acompressor=threshold=-20dB:ratio=3:attack=4:release=80','-c:a','pcm_f32le','aud/_o.wav'],check=True)
    z,_=sf.read('aud/_o.wav',dtype='float32');z=z if z.ndim==1 else z.mean(1);z[:144]*=np.linspace(0,1,144);z[-480:]*=np.linspace(1,0,480)
    z*=act(vm[int(st*SR):int(en*SR)])/act(z);s=int(st*SR);out[s:s+len(z)]+=z[:N-s];cur=st+len(z)/SR
    print(f'{st:6.2f} tot {cur:5.2f} (orig {en:5.2f}) x{tp:.2f}  {t}')
print('tempo mediaan',np.median(T),'max',max(T))
mix=nov+out[:,None];sf.write('aud/_m.wav',mix,SR,subtype='FLOAT')
subprocess.run('ffmpeg -v error -y -i aud/_m.wav -af alimiter=limit=0.94:attack=2:release=40:level=false:latency=true -c:a pcm_s24le aud/mix.wav',shell=True,check=True)
sf.write('aud/stem_nieuw.wav',out,SR)

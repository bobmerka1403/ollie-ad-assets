import subprocess,numpy as np,soundfile as sf,librosa,os,re
from asr import words
SR=48000
def load(p,o):
    subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-ac','2','-ar',str(SR),'-c:a','pcm_f32le',o],check=True);return sf.read(o,dtype='float32')[0]
org=load('brandon_audio.m4a','aud/org.wav');nov=load('nov.mp3','aud/nov.wav');voc=load('voc.mp3','aud/voc.wav')
def lag(a,b):
    n=SR*20;a=a[SR*20:SR*20+n].mean(1);b=b[SR*20:SR*20+n].mean(1);c=np.fft.irfft(np.fft.rfft(a,2*n)*np.conj(np.fft.rfft(b,2*n)));k=int(c.argmax());return k-2*n if k>n else k
def shift(x,k,n):
    y=np.zeros((n,2),'f4');s=max(0,-k);d=max(0,k);m=min(len(x)-s,n-d);y[d:d+m]=x[s:s+m];return y
kn,kv=lag(org,nov),lag(org,voc);print('verschuiving nov/voc',kn,kv,'samples')
N=len(org);nov=shift(nov,kn,N);voc=shift(voc,kv,N)
# (bestand, aantal woorden, start, eind in origineel)
Li=[(0,5,.12,2.74),(0,3,2.92,3.52),(0,1,3.90,4.24),(0,3,4.50,5.10),(0,8,5.24,6.80),(0,5,6.94,8.62),
(1,5,9.22,10.04),(1,4,10.10,10.86),(1,3,10.94,11.94),(1,3,12.02,12.86),(1,11,12.98,15.04),(1,7,15.14,16.50),
(2,6,16.60,17.90),(2,3,17.96,18.60),(2,16,18.68,21.52),(2,8,21.64,23.96),
(3,2,34.16,35.02),(3,4,35.26,36.38),(3,5,36.46,37.30),
(4,6,43.16,44.60),(4,5,45.40,46.52),(4,5,46.60,47.80),(4,2,47.98,48.56),(4,7,48.70,49.60),(4,5,49.74,50.66),(4,7,50.84,52.40),
(5,7,52.52,53.76),(5,3,53.98,54.58),(5,3,54.78,55.44),(5,6,56.06,57.0),(5,3,57.32,58.0),(5,3,58.70,59.5),(5,6,59.66,60.7),(5,8,60.86,62.5),
(6,7,24.90,26.64),(6,4,26.94,28.44),(6,3,28.70,29.76),(6,6,30.14,31.66),(6,5,31.90,33.46),
(7,11,37.50,39.80),(7,5,40.06,40.86),(7,6,41.18,42.36)]
W={}
def env(y):return librosa.amplitude_to_db(librosa.feature.rms(y=y,frame_length=960,hop_length=240)[0],ref=np.max)
out=np.zeros(N,'f4');idx={};used=0;rows=[]
gr={k:[] for k in range(8)}
for l in Li:gr[l[0]].append(l)
def rms(x):
    x=x[np.abs(x)>1e-4];return np.sqrt((x**2).mean()) if len(x) else 0
for k,ls in gr.items():
    y,_=sf.read(f'aud/N{k}.wav',dtype='float32');w,_=words(f'aud/n{k}.wav');e=env(y)
    # samengestelde woorden gelijk trekken
    cnt=[l[1] for l in ls]
    if k==0:cnt[0]=5      # 'haha' los gecontroleerd
    if k==3:cnt=[2,4,5]
    if k==6:cnt=[7,5,4,7,5]
    if k==7:cnt=[11,5,6]
    if k==1:cnt=[5,4,3,3,11,7]
    if k==0:cnt=[6,3,1,3,8,5] if len(w)==26 else [6,3,1,3,8,5]
    if k==4:cnt=[6,5,5-0,2,6,5,7]
    if k==5:cnt=[7,3,3,6,3,3,6,8]
    if k==7:cnt=[12-1+1,5,6]
    if k==4:cnt=[6,5,5,2,6,5,7]
    tot=sum(cnt);print('bestand',k,'woorden',len(w),'verwacht',tot)
    s=0;st=[]
    for c in cnt:st.append(min(s,len(w)-1));s+=c
    cuts=[0]
    for a in st[1:]:
        t0=w[a][1];i0=int((t0-.45)*200);i1=int((t0+.12)*200);seg=e[max(0,i0):i1];cuts.append((max(0,i0)+int(seg.argmin()))/200)
    cuts.append(len(y)/SR)
    for j,l in enumerate(ls):
        a,b=cuts[j],cuts[j+1];x=y[int(a*SR):int(b*SR)];ee=env(x);v=np.where(ee>-38)[0];p=max(0,v[0]*240-480);q=min(len(x),v[-1]*240+1400);x=x[p:q]
        ta,tb=l[2],l[3];r=(len(x)/SR)/(tb-ta);rows.append((ta,tb,r,' '.join(z[0] for z in w[st[j]:(st[j+1] if j+1<len(st) else None)]),x,k))
rows.sort(key=lambda r:r[0])
for i,(ta,tb,r,t,x,k) in enumerate(rows):
    nxt=rows[i+1][0] if i+1<len(rows) else 63.5
    room=nxt-.03-ta;need=len(x)/SR
    tempo=max(1.0,min(r,1.42)) if r>1 else max(.92,r)
    if need/tempo>room:tempo=need/room
    print(f'{ta:6.2f}-{tb:5.2f} tempo {tempo:.2f} (nodig {r:.2f})  {t}')
    sf.write('aud/_i.wav',x,SR,subtype='FLOAT');subprocess.run(['ffmpeg','-v','error','-y','-i','aud/_i.wav','-af',f'rubberband=tempo={tempo:.4f}:formant=preserved:pitchq=quality','-c:a','pcm_f32le','aud/_o.wav'],check=True)
    z,_=sf.read('aud/_o.wav',dtype='float32');z=z if z.ndim==1 else z.mean(1)
    f=240;z[:f]*=np.linspace(0,1,f);z[-960:]*=np.linspace(1,0,960)
    ref=rms(voc[int(ta*SR):int(tb*SR)].mean(1));g=ref/rms(z);z=np.clip(z*g,-.95,.95);s=int(ta*SR);out[s:s+len(z)]+=z[:N-s]
mix=nov+out[:,None];pk=np.abs(mix).max();print('piek',pk,'orig',np.abs(org).max())
if pk>.98:
    from scipy.signal import lfilter
    mix=np.tanh(mix/.98*1.0)*.98 if pk<1.3 else mix/pk*.98
sf.write('aud/stem_nieuw.wav',out,SR);sf.write('aud/mix.wav',mix,SR,subtype='PCM_24')
sf.write('aud/nov_al.wav',nov,SR)

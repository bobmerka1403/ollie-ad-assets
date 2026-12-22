import sys,numpy as np,soundfile as sf,librosa,subprocess
from asr import words
from spk import emb,L
y0,s0=sf.read('voc16.wav');T=[(a,b) for n,a,b in L if n[:2]!='BR'];R=np.mean([emb(y0[int(a*s0):int(b*s0)]) for a,b in T if b-a>.8],0);R/=np.linalg.norm(R)
def feat(y,sr):
    f=librosa.pyin(y,fmin=60,fmax=350,sr=sr,frame_length=1024)[0];f=f[~np.isnan(f)];return np.median(f),12*np.log2(np.percentile(f,90)/np.percentile(f,10))
print('ORIG verteller f0/spreiding',feat(np.concatenate([y0[int(a*s0):int(b*s0)] for a,b in T]),s0))
for p in sys.argv[1:]:
    y,sr=librosa.load(p,sr=16000);w,t=words(p)
    e=librosa.amplitude_to_db(librosa.feature.rms(y=y,hop_length=160,frame_length=640)[0],ref=np.max);v=(e>-35).mean()*len(y)/sr
    f=feat(y,sr);print(p.split('/')[-1],f'duur {len(y)/sr:.1f} spreektijd {v:.1f} woorden/s {len(w)/v:.2f} f0 {f[0]:.0f} spreiding {f[1]:.1f} lijkt {R@emb(y.astype("float64")):.2f} | {t}')

from score import *
import subprocess,json,sys
SR=48000
nov,_=sf.read('aud/nov_al.wav',dtype='float32');voc,_=sf.read('aud/voc.wav',dtype='float32');N=len(nov);vm=voc[:N].mean(1)
TK={p.split('/')[-1][:-4]:(p,i,n) for p,i,n in eval(open('takes.txt').read())+[('tk/B1.wav',8,13),('tk4/22.wav',29,3)]}
CH=json.load(open(sys.argv[1]));CH={int(k):v for k,v in CH.items()}
S={t:split(*TK[t]) for t in set(CH.values())};O=orig()
act=lambda x:(lambda r:np.sqrt((r[r>r.max()*.15]**2).mean()))(librosa.feature.rms(y=x,frame_length=960,hop_length=240)[0])
rows=[];cur=0
for k in range(len(M)):
    q=S[CH[k]];z=q[k] if k in q else q[{46:47,47:46}[k]];t0=M[k][0];st=max(t0-.01,cur-.04);room=END[k]+.04-st;need=len(z)/SR-.04;tp=min(1.12,max(1,need/room))
    if tp>1.01:
        sf.write('aud/_i.wav',z,SR,subtype='FLOAT');subprocess.run(['ffmpeg','-v','error','-y','-i','aud/_i.wav','-af',f'rubberband=tempo={tp:.4f}:pitchq=quality','-c:a','pcm_f32le','aud/_o.wav'],check=True);z,_=sf.read('aud/_o.wav',dtype='float32')
    z=z.copy();z[:240]*=np.linspace(0,1,240);z[-960:]*=np.linspace(1,0,960)
    s=int(st*SR);rows.append([k,st,z,act(vm[s:s+len(z)])/act(z),tp]);cur=st+len(z)/SR
    j=judge(z,k,O);print(f"{st:6.2f} {st-t0:+.2f} x{tp:.2f} {CH[k]:4} vorm{j['cor']:+.2f} hoog{j['dm']:+.0f} {M[k][1]}")
out=np.zeros(N,'f4');ollie=lambda k:k in(21,22,23,24,25,29,30,31)
for g in(True,False):
    # per opname gelijk trekken op doelniveau: iedere zin naar zelfde actieve luidheid, natuurlijk verschil +-1.5 dB
    G=[r for r in rows if ollie(r[0])==g];lv=[20*np.log10(act(r[2])) for r in G];tg=np.median([20*np.log10(act(r[2])*r[3]) for r in G]);md=np.median(lv)
    for r,l in zip(G,lv):
        gain=tg+np.clip((l-md)*.4,-1.5,1.5)-l;s=int(r[1]*SR);out[s:s+len(r[2])]+=(r[2]*10**(gain/20))[:N-s]
T=[r[4] for r in rows];print('versneld >1%%: %d van %d, max %.2f'%(sum(t>1.01 for t in T),len(T),max(T)))
sf.write('aud/stem4.wav',out,SR);sf.write('aud/_m.wav',nov+out[:,None],SR,subtype='FLOAT')
subprocess.run('ffmpeg -v error -y -i aud/_m.wav -af alimiter=limit=0.89:attack=3:release=60:level=false:latency=true -c:a pcm_s24le aud/mix4.wav',shell=True,check=True)

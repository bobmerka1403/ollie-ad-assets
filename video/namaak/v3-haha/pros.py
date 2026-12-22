import numpy as np,soundfile as sf,librosa,re
src=open('mix3.py').read();S=eval(re.search(r'S=(\[.*?\])\nF,R',src,re.S).group(1))
TX=["Boys","she replied haha after four hours","am I cooked","cooked","it's over bro","haha is the friend zone","delete hinge","move to Alaska","what did you text her","had fun last night","the emoji. bro","the smiling emoji","we had three dates bro","she laughed at all my jokes","she laughed at the waiter's jokes too","wait put the chat in","the AI thing?","my sister used it","it reads the whole chat..into you","okay uploading","if I'm cooked I'm moving to Alaska"]
def con(y,sr):
    f,v,p=librosa.pyin(y.astype('float32'),fmin=65,fmax=400,sr=sr,frame_length=1024,hop_length=160);return f
def summ(y,sr):
    f=con(y,sr);g=f[~np.isnan(f)]
    if len(g)<6:return None
    st=12*np.log2(g/110);n=len(st);k=max(3,n//4)
    return np.median(st),np.percentile(st,95)-np.percentile(st,5),np.median(st[-k:])-np.median(st[:k]),st
if __name__=='__main__':
    y,sr=sf.read('voc16.wav');z,_=librosa.load('aud/stem3.wav',sr=16000)
    ts=sorted((s[3],s) for s in S);ends=[t for t,_ in ts][1:]+[63.3]
    print(' tijd | orig mediaan bereik eind-begin | v3 mediaan bereik eind-begin (halve tonen)')
    for (t,s),e in zip(ts,ends):
        a=summ(y[int((t-.03)*sr):int((e-.03)*sr)],sr);b=summ(z[int((t-.03)*sr):int((e-.03)*sr)],sr)
        fm=lambda q:'%5.1f %5.1f %+5.1f'%q[:3] if q else '--'
        r=np.sqrt((y[int(t*sr):int(e*sr)]**2).mean());print(f'{t:6.2f} {s[0]}{s[1]:>3} | {fm(a)} | {fm(b)} | vol {20*np.log10(r+1e-9):.0f}')

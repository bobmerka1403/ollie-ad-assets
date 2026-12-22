import sys,re,numpy as np,soundfile as sf,librosa,pickle,os
from asr import words
M=[(.30,'boys'),(1.08,'she replied haha after four hours'),(3.0,'am i cooked'),(3.94,'cooked'),(4.5,"it's over bro"),(5.31,'haha is the friend zone in four letters'),(6.98,'delete hinge'),(7.85,'move to alaska'),
(9.29,'what did you text her'),(10.10,'had fun last night'),(10.96,'the emoji bro'),(12.10,'the smiling emoji'),(13.05,'we had three dates bro'),(13.98,'she laughed at all my jokes'),(15.18,"she laughed at the waiter's jokes too"),
(16.57,'wait put the chat in ollie'),(18.0,'the ai thing'),(18.73,'my sister used it'),(19.55,"it reads the whole chat and tells you if she's actually into you"),(21.6,'okay uploading'),(22.55,"if i'm cooked i'm moving to alaska"),
(25.05,"ollie here so here's what i think"),(26.98,'you double texted fourteen times'),(28.75,'she double texted zero'),(30.2,'but she asked you thirty-one questions'),(31.95,"dry texters don't ask questions"),
(34.13,'thirty-one questions'),(35.28,"bro she's interviewing you"),(36.5,'so why the four hours'),(37.52,"her haha took four hours because it was her sister's wedding"),(40.1,'she told you on tuesday'),(41.25,'she texted you from the bathroom'),
(43.1,"bro you forgot her sister's wedding"),(45.44,"i forgot her sister's wedding"),(46.6,"you're not cooked"),(47.27,"you're stupid"),(47.95,'huge difference'),(48.75,'what do you even say now'),(49.77,'say sorry about the wedding'),(50.84,'do not say sorry'),(51.88,"he didn't know"),(52.5,'i did know'),(53.12,'she told me tuesday'),(53.96,'then say sorry'),
(54.77,"wait she's texting"),(56.15,'are we still on for friday'),(57.27,"we're so back"),(58.72,"we're so back"),(59.68,'ask about the wedding you idiot'),(60.88,'typing'),(61.4,"how was your sister's wedding right now")]
END=[M[i+1][0] for i in range(len(M)-1)]+[63.5]
F=lambda y,sr:librosa.pyin(y.astype('float32'),fmin=62,fmax=420,sr=sr,frame_length=1024,hop_length=160)[0]
def curve(f):
    v=np.where(~np.isnan(f))[0]
    if len(v)<6:return None
    st=12*np.log2(f[v]/110);x=np.linspace(v[0],v[-1],40);c=np.interp(x,v,st);return c,np.median(st),np.percentile(st,93)-np.percentile(st,7)
def orig():
    p='aud/ocurve.pkl'
    if os.path.exists(p):return pickle.load(open(p,'rb'))
    y,sr=sf.read('voc16.wav');O=[]
    for (t,_),e in zip(M,END):
        a=y[int((t-.02)*sr):int((min(e,t+3)-.02)*sr)];O.append(curve(F(a,sr)))
    pickle.dump(O,open(p,'wb'));return O
def norm(w):return re.sub(r"[^a-z0-9']",'',w.lower())
def split(path,i0,n):
    """verdeel opname in zinnen: knip op basis van tekst-gewogen uitlijning met stiltes"""
    y48,sr=sf.read(path,dtype='float32');w,_=words(path);import difflib
    exp=[];own=[];IX=i0 if isinstance(i0,list) else list(range(i0,i0+n));i0=IX[0]
    for k in IX:
        for q in M[k][1].replace('-',' ').split():exp.append(norm(q));own.append(k)
    num={'thirty':'31','fourteen':'14'};got=[];gi=[]
    for j,(q,_) in enumerate(w):
        for z in re.split(r'[- ]',q):
            z=norm(z)
            if z:got.append(z);gi.append(j)
    exp2=[num.get(q,q) for q in exp]
    sm=difflib.SequenceMatcher(None,exp2,got,autojunk=False);st={}
    for a,b,l in sm.get_matching_blocks():
        for d in range(l):st.setdefault(own[a+d],[]).append((a+d-own.index(own[a+d]),gi[b+d]))
    r=librosa.feature.rms(y=y48,frame_length=960,hop_length=240)[0];e=librosa.amplitude_to_db(r,ref=np.percentile(r,98))
    cuts={}
    for k in IX:
        if k in st:
            off,j=min(st[k]);x=w[max(0,j-off)][1];a=max(0,int((x-.26)*200));b=int((x+.07)*200);cuts[k]=0. if k==i0 else (a+int(e[a:b].argmin()))/200
    out={}
    ks=sorted(cuts)
    for q,k in enumerate(ks):
        b=cuts[ks[q+1]] if q+1<len(ks) else len(y48)/sr
        z=y48[int(cuts[k]*sr):int(b*sr)];ee=e[int(cuts[k]*200):int(b*200)];v=np.where(ee>-36)[0]
        if len(v)<4:continue
        out[k]=z[max(0,v[0]*240-480):min(len(z),v[-1]*240+2400)]
    return out
def judge(z,k,O):
    c=curve(F(librosa.resample(z,orig_sr=48000,target_sr=16000),16000));o=O[k];d=len(z)/48000-.04;room=END[k]-M[k][0]
    if c is None or o is None:return dict(cor=float('nan'),med=float('nan'),dm=float('nan'),rng=float('nan'),orng=float('nan'),d=d,room=room)
    return dict(cor=np.corrcoef(c[0],o[0])[0,1],med=c[1],dm=c[1]-o[1],rng=c[2],orng=o[2],d=d,room=room)
def total(j):
    q=j['d']/j['room'];s=0
    if j['cor']==j['cor']:s+=j['cor']-abs(j['dm']-1)*.07-abs(j['rng']-j['orng'])*.04
    return s-max(0,q-1.02)*5

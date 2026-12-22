import sherpa_onnx,soundfile as sf,numpy as np
X=sherpa_onnx.SpeakerEmbeddingExtractor(sherpa_onnx.SpeakerEmbeddingExtractorConfig(model='/tmp/spk/wespeaker_en_voxceleb_resnet34_LM.onnx'))
def emb(s,sr=16000):
    s=np.asarray(s,np.float32);s=s/np.abs(s).max()*.7
    while len(s)<sr*2:s=np.concatenate([s,s])
    t=X.create_stream();t.accept_waveform(sr,s);t.input_finished();e=np.array(X.compute(t));return e/np.linalg.norm(e)
L=[('me1',0,2.75),('me2',10.05,10.85),('me3',12.85,14.95),('meUp',21.5,23.9),('meForgot',45.2,46.42),('meKnow',52.45,53.65),('meTyp',60.8,62.4),('MarWaiter',14.95,16.4),('MarNot',46.55,47.7),('MarSorry',49.75,50.65),('DevHinge',6.75,8.45),('DevSmil',11.95,12.85),('DevBro',43.4,44.55),('ChFriend',5.1,6.75),('ChText',9.1,10.05),('ChWait',16.4,17.8),('ChSis',18.5,21.5),('ChInt',35.4,36.4),('ChDoNot',50.8,52.35),('ChAsk',59.7,60.6),('Emily',56.2,57),('BR1',24.8,33.5),('BR2',37.6,42.35)]
if __name__=='__main__':
    y,sr=sf.read('voc16.wav');E=np.array([emb(y[int(a*sr):int(b*sr)]) for _,a,b in L]);S=E@E.T
    print(' '*10+''.join(n[:5].rjust(6) for n,_,_ in L))
    for i,(n,_,_) in enumerate(L):print(n.ljust(10)+''.join(f'{v:6.2f}' for v in S[i]))

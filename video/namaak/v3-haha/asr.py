import sherpa_onnx,soundfile as sf,sys,numpy as np
D='/tmp/spk/asr/'
R=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=D+'encoder.int8.onnx',decoder=D+'decoder.int8.onnx',joiner=D+'joiner.int8.onnx',tokens=D+'tokens.txt',model_type='nemo_transducer',num_threads=2)
def words(p,a=0,b=None):
    y,sr=sf.read(p,dtype='float32');y=y if y.ndim==1 else y.mean(1);y=y[int(a*sr):int(b*sr) if b else None]
    s=R.create_stream();s.accept_waveform(sr,y);R.decode_stream(s);t=s.result;W=[]
    for k,x in zip(t.tokens,t.timestamps):
        if k.startswith(' ') or k.startswith('▁') or not W:W.append([k.strip(' ▁'),x+a])
        else:W[-1][0]+=k
    return W,t.text
if __name__=='__main__':
    for p in sys.argv[1:]:
        w,t=words(p);print(p,'|',' '.join(f'{x}@{y:.2f}' for x,y in w))

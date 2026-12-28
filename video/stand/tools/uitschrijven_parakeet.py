import sherpa_onnx,soundfile as sf,sys,glob
d=glob.glob('/tmp/claude-0/w/asr/sherpa*/')[0]
r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',joiner=d+'joiner.int8.onnx',tokens=d+'tokens.txt',model_type='nemo_transducer',num_threads=4)
for f in sys.argv[1:]:
    a,sr=sf.read(f,dtype='float32');s=r.create_stream();s.accept_waveform(sr,a);r.decode_stream(s);x=s.result
    o='';last=-9
    for t,w in zip(x.timestamps,x.tokens):
        if t-last>5: o+=f'\n[{t:.1f}] ';last=t
        o+=w
    print(f,o)

import numpy as np,soundfile as sf,json,os,sys,glob,av,warnings
warnings.filterwarnings('ignore')
from scripts import S
v=sys.argv[1];s=44100;os.makedirs(v,exist_ok=True);L=S[v]
todo=[i for i in range(len(L)) if not os.path.exists(f'{v}/{i:02d}.wav')]
if todo:
    from supertonic import TTS
    t=TTS(auto_download=True)
    for i in todo:
        x=L[i];vo,x=x if isinstance(x,tuple) else ('M1',x);w,d=t.synthesize(x,voice_style=t.get_voice_style(voice_name=vo),lang='hi',total_steps=14,speed=1.09 if vo=='M5' else 1.05);w=np.asarray(w).ravel();q=np.where(abs(w)>.012)[0];w=w[max(0,q[0]-900):q[-1]+2600];sf.write(f'{v}/t.wav',w,s);os.rename(f'{v}/t.wav',f'{v}/{i:02d}.wav')
o=[];t=0;P=[]
for i in range(len(L)):
    a,_=sf.read(f'{v}/{i:02d}.wav');a=a/np.sqrt((a[abs(a)>.02]**2).mean())*.13;g=.3 if i else .24
    P.append([round(t,2),round(t+len(a)/s-.05,2)]);o+=[a,np.zeros(int(g*s))];t+=len(a)/s+g
x=np.concatenate(o);n=int(len(x)*48000/s);x=np.interp(np.arange(n)*s/48000,np.arange(len(x)),x);x=np.clip(x,-.98,.98).astype('float32')
c=av.open(v+'.ogg','w');st=c.add_stream('libopus',rate=48000);st.bit_rate=30000;st.layout='mono'
f=av.AudioFrame.from_ndarray((x*32767).astype('int16')[None],format='s16',layout='mono');f.sample_rate=48000
r=av.AudioResampler(format='s16',layout='mono',rate=48000,frame_size=960)
for q in r.resample(f)+r.resample(None):
    for p in st.encode(q):c.mux(p)
for p in st.encode(None):c.mux(p)
c.close();print('P',v,json.dumps(P),flush=True)

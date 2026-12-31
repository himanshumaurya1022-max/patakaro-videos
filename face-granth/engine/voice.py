# Face Granth voice: Supertonic F1, 24 steps, speed 1.06, 3 takes per line, keep the liveliest.
# Run in the Composio sandbox (pip install supertonic soundfile av). Resumable: rerun until it prints P.
# Keep the call open while it runs, the sandbox sleeps when idle. Output is cut at 40000 characters per call.
import numpy as np,soundfile as sf,os,sys,glob,json,av
L=["रुको! क्या हल्दी से चेहरा गोरा होता है?","दादी कहती हैं, हल्दी लगाओ, रंग निखर जाएगा!","पर असली ग्रंथ में, ट्विस्ट है!","चरक संहिता में हल्दी, त्वचा रोग वाली लिस्ट में है।","पर रंग निखारने वाली लिस्ट में, हल्दी का नाम ही नहीं!","अब साइंस देखो! एक रिव्यू में, अठारह स्टडीज़ जाँची गईं।","दस में, त्वचा की बीमारी में सुधार दिखा।","पर गोरा होने का पक्का सबूत? नहीं है!","उल्टा, हल्दी पीला दाग छोड़ सकती है, और एलर्जी भी हो सकती है।","और अमेरिका के स्किन डॉक्टर, दाग धब्बों से बचने के लिए क्या कहते हैं? सनस्क्रीन!","तो हल्दी से गोरा? झूठ!","और वैसे भी, हर रंग खूबसूरत है।","अगला सच जानना है? तो फ़ॉलो करो, फ़ेस ग्रंथ!"]
s=44100
todo=[(i,k) for k in range(3) for i in range(len(L)) if not os.path.exists(f'{i:02d}_{k}.wav')]
if todo:
    from supertonic import TTS
    t=TTS(auto_download=True);st=t.get_voice_style(voice_name='F1')
    for i,k in todo:
        w,_=t.synthesize(L[i],voice_style=st,lang='hi',total_steps=24,speed=1.06);w=np.asarray(w).ravel();q=np.where(abs(w)>.012)[0];w=w[max(0,q[0]-900):q[-1]+2600];sf.write('t.wav',w,s);os.rename('t.wav',f'{i:02d}_{k}.wav')
def var(w):
    r=[]
    for i in range(0,len(w)-2048,1536):
        a=w[i:i+2048]
        if np.sqrt((a**2).mean())<.05:continue
        a=a-a.mean();F=np.fft.rfft(a,4096);c=np.fft.irfft(abs(F)**2)[:2048];lo,hi=s//420,s//120;k=lo+np.argmax(c[lo:hi])
        if c[k]>.45*c[0]:r.append(s/k)
    r=np.array(r);return float(12*np.std(np.log2(r/np.median(r))))
o=[];T=0;P=[]
for i in range(len(L)):
    c=[]
    for f in sorted(glob.glob(f'{i:02d}_*.wav')):
        w,_=sf.read(f);c.append(w/np.sqrt((w[abs(w)>.02]**2).mean())*.13)
    d=np.median([len(a) for a in c]);a=max([a for a in c if abs(len(a)/d-1)<.1],key=var)
    g=int(.2*s);P.append([round(T,2),round(T+len(a)/s-.05,2)]);o+=[a,np.zeros(g)];T+=(len(a)+g)/s
x=np.clip(np.concatenate(o),-.98,.98);n=int(len(x)*48000/s);x=np.interp(np.arange(n)*s/48000,np.arange(len(x)),x)
c=av.open('n.ogg','w');k=c.add_stream('libopus',rate=48000);k.codec_context.bit_rate=24000;k.codec_context.layout='mono'
f=av.AudioFrame.from_ndarray((x*32767).astype('int16')[None],format='s16',layout='mono');f.sample_rate=48000
r=av.AudioResampler(format='s16',layout='mono',rate=48000,frame_size=960)
for q in r.resample(f)+r.resample(None):
    for p in k.encode(q):c.mux(p)
for p in k.encode(None):c.mux(p)
c.close();print('P',json.dumps(P))

import json,subprocess,numpy as np,wave,os
from lines import S
import mkv,sys
from sc_a import SC,EV
import sc_b,sc_c,sc_d,sc_e,sc_f,sc_g,sc_h,sc_i,sc_j
SC.update(sc_b.SC);EV.update(sc_b.EV);SC.update(sc_c.SC);EV.update(sc_c.EV);SC.update(sc_d.SC);EV.update(sc_d.EV);SC.update(sc_e.SC);EV.update(sc_e.EV);SC.update(sc_f.SC);EV.update(sc_f.EV);SC.update(sc_g.SC);EV.update(sc_g.EV);SC.update(sc_h.SC);EV.update(sc_h.EV);SC.update(sc_i.SC);EV.update(sc_i.EV);SC.update(sc_j.SC);EV.update(sc_j.EV)
sr=48000
def load(b):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',b,'-f','s16le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout,'<i2')/32768
BK={'rath':('rath_src.wav','rath.json'),'gandh':('gandh.ogg','gandh.json'),'dhrit':('dhrit.ogg','dhrit.json'),'bhishma':('bhishma.ogg','bhishma.json'),'nandi':('nandi.ogg','nandi.json'),'barb':('barb.ogg','barb.json'),'mah':('new.ogg','new.json'),'jar':('new.ogg','new.json')}
# character voices: (speed, pitch, bass dB, how much pauses grow)
VO={'J':(.95,.99,2.5,1.35),'Q':(.90,.99,1,1.6),'T':(.86,.90,4,1.8),'G':(.93,1.0,0,1.3),'N':(.95,1.0,1.5,1.25),'M':(.88,.88,5,1.9),'V':(.9,.93,4,1.7),'K':(.93,.955,3.5,1.6),'R':(.88,.90,4.5,1.7),'D':(.93,.98,2,1.3),'A':(.92,.86,5,1.35),'Y':(.88,.86,5,1.6),'W':(.92,.98,2,1.5),'X':(.88,.92,3,1.5),'C':(.95,1.0,0,1.2)}
def pauses(z,g):
    f=480;e=np.array([np.sqrt((z[i:i+f]**2).mean()) for i in range(0,len(z)-f+1,f)]);q=e<max(e.max()*.045,.004);out=[];i=0
    while i<len(q):
        j=i
        while j<len(q) and q[j]==q[i]:j+=1
        s=z[i*f:j*f];out.append(s)
        if q[i] and j-i>=11 and i>0 and j<len(q):out.append(np.zeros(int(min(.5,(j-i)*.01*(g-1)+.05*(g>1.4))*sr)))
        i=j
    out.append(z[len(q)*f:]);return np.concatenate(out)
def voice(y,v,own=False):
    sp,pt,bs,g=VO[v]
    if own:sp=min(1,sp+.05)
    FXX=(',tremolo=f=5.1:d=0.16' if v in('T','Q') else '')+',equalizer=f=280:t=q:w=1:g=-1.2,equalizer=f=6800:t=q:w=1.4:g=-1.5,treble=g=1.8:f=9500'
    af=f'rubberband=tempo={sp}:pitch={pt}:pitchq=quality:transients=smooth,bass=g={bs}:f=170:w=.8,equalizer=f=3600:t=q:w=1.1:g={2.5 if pt<.95 else 1},acompressor=threshold=0.1:ratio=2.5:attack=6:release=120:makeup=1.4{FXX},alimiter=limit=0.93'
    r=subprocess.run(['ffmpeg','-v','error','-f','s16le','-ar',str(sr),'-ac','1','-i','-','-af',af.replace('{FX}',''),'-f','s16le','-ar',str(sr),'-ac','1','-'],input=(y*32767).astype('<i2').tobytes(),capture_output=True).stdout
    z=pauses(np.frombuffer(r,'<i2')/32768,g);t=z[np.abs(z)>.02];z=np.clip(z*(.13/np.sqrt((t**2).mean())),-.97,.97);n=int(np.ceil(len(z)/1600))*1600;return np.pad(z,(0,n-len(z)))
LF={('dhrit',5):0,('rahu',3):0,('kaal',3):1,('kaal',8):2,('rakt',3):0,('rakt',5):2,('prah',5):1,('mah',16):0,('jar',13):1}
LX=json.load(open('barb.json')).get('laugh') if os.path.exists('barb.json') else None
if LX:
    q=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','barb.ogg','-f','s16le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout,'<i2')/32768;c=sum(json.load(open('barb.json'))['barb']);LA=[]
    for d in LX:LA.append(q[int(c*sr):int((c+d)*sr)]);c+=d
RB='rubberband' in subprocess.run(['ffmpeg','-hide_banner','-filters'],capture_output=True,text=True).stdout
print('rubberband',RB)
for n in (sys.argv[1:] or ['rahu','kaal','much','mark','vaman','rakt','prah','ekl','ganga','aksh']):
    os.makedirs(n,exist_ok=True);bk=BK.get(n,('all.ogg','lens.json'));own=n in BK;x=load(bk[0]);L=json.load(open(bk[1]));p=sum(sum(v) for k_,v in list(L.items())[:list(L).index(n)]);l0=L[n];V=[v for s in S[n] for v,_ in s];SEG=[]
    for i,(d,v) in enumerate(zip(l0,V)):
        vv='Y' if (n=='mark' and v=='A') else 'V' if n in('vaman',) and v=='K' else v
        z=voice(x[int(p*sr):int((p+d)*sr)],vv,own);p+=d
        if LX and (n,i) in LF:z=np.concatenate([voice(LA[LF[(n,i)]],'A',True),z])
        SEG.append(z)
    for i,z in enumerate(SEG):  # VOICE CHECK: every line must really contain speech
        e_=np.array([np.sqrt((z[q:q+2205]**2).mean()) for q in range(0,len(z)-2205,2205)]);assert abs(z.mean())<.01 and e_.std()/e_.mean()>.15,('line has no voice',n,i,V[i])
    k=0
    for s in S[n]:
        for q_ in range(len(s)):
            if LX and (n,k) in LF and 'हा हा हा' not in s[q_][1]:s[q_]=(s[q_][0],s[q_][1].replace('“','“हा हा हा हा! ',1))
            k+=1
    l=[len(z)/sr for z in SEG];json.dump(l,open(n+'/lens.json','w'))
    T,TOT,C=mkv.build(n,l,SC[n],EV[n]);y=np.zeros(int((T[-1][2]+.3)*sr))
    for q,z in zip(T,SEG):
        a=z.copy();a[:120]*=np.linspace(0,1,120);a[-300:]*=np.linspace(1,0,300);i=int(q[1]*sr);y[i:i+len(a)]+=a[:len(y)-i]
    w=wave.open(n+'/v.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-v','error','-i',n+'/v.wav','-c:a','libopus','-b:a','96k',n+'/god.ogg'])
    import align;WT=[]
    for (tx,a0,b0),z in zip(T,SEG):
        r_,pr,np_,ns=align.words(tx,z,sr);WT.append(r_);print(np_,'marks',ns,'pauses',len(pr),'matched',tx[:40])
    json.dump(WT,open(n+'/wt.json','w'));mkv.build(n,l,SC[n],EV[n])
    e=np.array([np.sqrt((y[max(0,i*1600-400):i*1600+2000]**2).mean()) for i in range(len(y)//1600)]);e/=np.percentile(e,95)
    open(n+'/lip.js','w').write('const LIP='+json.dumps([round(min(1,float(q)),2) for q in e])+';');print(n,TOT);json.dump([round(sum(c)/2,2) for c in zip(C,C[1:]+[TOT-.4])],open(n+'/mid.json','w'))

# fin.sh story outname rate "nice name" : encode and check that speech is really heard at every line
cd /home/claude/g
ffmpeg -v error -y -i $1/$1.mp4 -c:v libx264 -b:v $3 -maxrate 12M -bufsize 17M -preset medium -c:a copy -movflags +faststart out/$2
ffmpeg -v error -y -i out/$2 -c:v libx264 -crf 24 -maxrate 3200k -bufsize 6M -c:a copy -movflags +faststart "out/$4.mp4"
python3 - $1 out/$2 <<'P'
import subprocess,numpy as np,json,re,sys
n,f=sys.argv[1:];sr=16000
ld=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout,'<i2')/32768
v,m=ld(n+'/v.wav'),ld(f);S=json.loads(re.search(r'const SG=(.*?);\n',open(n+'/god.html').read())[1]);bad=0
for x,a,b in S:
    y=v[int(a*sr):int(b*sr)];z=m[int((a+.1)*sr):int((a+.1)*sr)+len(y)];k=min(len(y),len(z));y=y[:k];z=z[:k]
    F=np.fft.rfft(y-y.mean());G=np.fft.rfft(z-z.mean());q=np.fft.rfftfreq(k,1/sr);w=(q>200)&(q<4000);c=abs((F[w]*np.conj(G[w])).sum())/np.sqrt((abs(F[w])**2).sum()*(abs(G[w])**2).sum())
    if c<.6:bad+=1;print('LOW',round(float(c),2),x[:40])
print(n,'lines',len(S),'not heard',bad)
P

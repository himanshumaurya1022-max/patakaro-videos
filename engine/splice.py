import json,re,glob,hashlib,subprocess,numpy as np,wave
f=max(glob.glob('/tmp/claude-tool-results/*/toolu_01T4hdVgJ77qU3THTTKocUwh*.txt'));o=json.loads(open(f,encoding='utf-8').read())['data']['stdout']
b=re.search(r'M<0\|([\u4e00-\u8fff]+)>',o)[1];n=int(''.join(bin(ord(c)-0x4e00)[2:].zfill(14) for c in b),2);h=n.to_bytes((n.bit_length()+7)//8,'big')[1:]
D=json.loads(re.search(r'LN2 (\[.*?\]) (\w+)',o)[1]);assert hashlib.sha256(h).hexdigest()==re.search(r'LN2 (\[.*?\]) (\w+)',o)[2];open('r2.ogg','wb').write(h)
sr=48000
ld=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','s16le','-ac','1','-ar','48000','-'],capture_output=True).stdout,'<i2')
def cut(x,D):
    p=0;r=[]
    for d in D:y=x[round(p*sr):round((p+d)*sr)];r.append(np.pad(y,(0,round(d*sr)-len(y))));p+=d
    return r
A=cut(ld('rath.ogg'),json.load(open('rath.json'))['rath']);Q=cut(ld('r2.ogg'),D);S=lambda s:np.zeros(int(s*sr),'<i2')
A[4]=np.r_[Q[0],S(.3),Q[1]];A[5]=Q[4];A[11]=np.r_[Q[2],S(.5),Q[3]]
w=wave.open('rath_src.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes(np.concatenate(A).astype('<i2').tobytes());w.close();json.dump({'rath':[len(a)/sr for a in A]},open('rath.json','w'))

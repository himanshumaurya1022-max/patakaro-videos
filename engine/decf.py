import json,re,glob,os,sys,hashlib
P={}
for f in glob.glob('/tmp/claude-tool-results/f79e6e87-0a78-5346-8bcb-e63b87b70888/*.txt'):
    s=open(f,encoding='utf-8').read()
    if 'F<' not in s or os.path.getmtime(f)<os.path.getmtime('/home/claude/g/mkv.py')-9e9: continue
    try:o=json.loads(s)['data']['stdout']
    except Exception:continue
    for i,b in re.findall(r'F<(\d+)\|([\u4e00-\u8fff]+)>',o):
        bits=''.join(bin(ord(c)-0x4e00)[2:].zfill(14) for c in b);n=int(bits,2);h=n.to_bytes((n.bit_length()+7)//8,'big');assert h[0]==1;P[int(i)]=h[1:] if int(i) not in P or len(h)-1>len(P[int(i)]) else P[int(i)]
    m=re.search(r'LENS (\{.*?\}) N (\d+) (\d+) (\w*) ([\d.]+)',o)
    if m:json.dump(json.loads(m[1]),open('bhishma.json','w'));print(m[2],m[3],m[4],m[5])
print(sorted(P),[len(P[i]) for i in sorted(P)][:3])
open('bhishma.ogg','wb').write(b''.join(P[i] for i in sorted(P)));print(hashlib.sha256(open('bhishma.ogg','rb').read()).hexdigest(),os.path.getsize('bhishma.ogg'))

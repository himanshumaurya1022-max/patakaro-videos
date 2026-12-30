import json,re,subprocess,numpy as np,sys,importlib
sys.path.insert(0,'/home/claude/v/w');from scripts import S
REP=[('फ़ॉलो','Follow'),('शिवजी','शिव जी'),('उन्नीस सौ पैंतालीस','1945'),('लगभग सत्तर प्रतिशत','लगभग 70%'),('उन्नीस सौ उनसठ','1959'),('लूना तीन','लूना 3'),('दो हज़ार उन्नीस','2019'),('सोलह सौ साल','1600 साल'),('छह हज़ार किलो','6000 किलो'),('सोते सोते,','सोते-सोते'),('तीन दिल','3 दिल'),('पाँच विमान','5 विमान'),('पाँच साल','5 साल'),('तीन जगहों','3 जगहों'),('सात रंग','7 रंग')]
CHX="""const CH=[{sk:['#f3bf92','#cc8a5c'],top:['#e0265f','#8e0f3c'],dh:['#e83a62','#97123d'],hair:'#1c0f0c',fem:1,sari:1,crown:.62,w:.86,h:1.04},
{sk:['#b4d0e8','#6f97bd'],bare:1,dh:['#eeb04a','#e39a34','#3a1c08','#eeb04a','#eeb04a','#4a240a','#e39a34','#eeb04a','#3a1c08','#eeb04a','#d88a28','#3a1c08','#e39a34'],hair:'#1d1411',shiv:1,w:1.18,h:1.12},
{sk:['#f8c999','#d2925c'],bare:1,jn:1,dh:['#ffc935','#d18307'],hair:'#23130d',crown:.66,w:.82,h:.72},
{sk:['#e8b184','#b97a4c'],top:['#5b8ff0','#2b4fa8'],dh:['#33406a','#1c2444'],hair:'#2a1710',st:1,w:1,h:1.02},
{sk:['#b07a50','#7a4e2e'],top:['#5d7a3a','#35491e'],dh:['#c9a36a','#8b6838'],hair:'#2a1710',st:3,w:1.05,h:.86,mus:1},
{sk:['#c98f60','#90592f'],top:['#8a4a2a','#552a14'],dh:['#d8b98a','#94754a'],hair:'#1f120c',st:1,w:.95,h:.95},
{sk:['#f0be92','#c48455'],bare:1,jn:1,dh:['#3a78d8','#1c3f86'],hair:'#23130d',crown:.9,mus:1,w:1,h:1.02},
{sk:['#e2a878','#b0733f'],bare:1,jn:1,dh:['#2fa35a','#155e30'],hair:'#23130d',crown:.9,w:1,h:1},
{sk:['#d99a66','#a5693a'],top:['#ff8a2a','#c4540c'],dh:['#fffaf0','#d8ccb8'],hair:'#1f120c',st:1,mus:1,w:1.02,h:1.04},
{sk:['#edb486','#bf7f50'],top:['#1f9e6a','#0d5c3c'],dh:['#e83a62','#97123d'],hair:'#1c0f0c',fem:1,sari:1,crown:.001,w:.86,h:1.0},
{sk:['#e2a878','#b0733f'],top:['#5b8ff0','#2b4fa8'],dh:['#5b8ff0','#2b4fa8'],hair:'#2a1710',st:3,cap:1,w:1,h:1},
{sk:['#d99a66','#a5693a'],top:['#ffd23a','#d18a07'],dh:['#7a4ad0','#4a2590'],hair:'#23130d',st:3,w:.8,h:.7},
{sk:['#e2a878','#b0733f'],top:['#ffffff','#d3dbe6'],dh:['#3b4a6b','#222c45'],hair:'#3a2a22',st:2,gls:1,w:1,h:1.03},
{sk:['#e9b27e','#b87a45'],top:['#ffd65a','#c98410'],dh:['#ff7a2a','#b8410c'],hair:'#23130d',crown:.86,arm:1,jn:1,w:1.14,h:1.1},
{sk:['#f6cf9e','#cf955c'],bare:1,jn:1,dh:['#8a5ae0','#4a2596'],hair:'#23130d',crown:1,w:1.06,h:1.06},
{beard:'#fffdf8',sk:['#d59a68','#ad7046'],top:['#ff9d2e','#c95f0c'],dh:['#ffb04a','#cf6d14'],hair:'#efe9df',w:.96,h:.98},
{sk:['#7fb2ea','#3f73b5'],bare:1,jn:1,dh:['#ffd23a','#d18a07'],hair:'#141018',crown:1.05,w:1.08,h:1.1},
{sk:['#e6b080','#b3763f'],top:['#c22a4a','#7a1230'],dh:['#ffce5a','#c98a18'],hair:'#2a1710',crown:.95,mus:1,w:1.12,h:1.06},
{sk:['#f3bf92','#cc8a5c'],top:['#7a3ad0','#451a86'],dh:['#7a3ad0','#451a86'],hair:'#1c0f0c',fem:1,sari:1,crown:.7,w:.88,h:1.04},
{sk:['#8a5a8a','#54305a'],bare:1,jn:1,dh:['#7a1f2a','#430c14'],hair:'#1a0c10',crown:.8,mus:1,w:1.16,h:1.06},
{sk:['#e8b184','#b97a4c'],top:['#8a7a4a','#5a4c28'],dh:['#8a7a4a','#5a4c28'],hair:'#3a2416',st:2,pil:1,w:1,h:1},
{sk:['#9fe08a','#4f9a48'],top:['#5ac0c8','#2a7a86'],dh:['#5ac0c8','#2a7a86'],hair:'#4f9a48',ali:1,w:.8,h:.74}].map(c=>c.top?c:{...c,top:c.sk});
"""
def split(t,a,b,e):
    pr=[p.strip() for p in re.findall(r'[^,?!।]+[,?!।]*',t) if p.strip()]
    if len(pr)==1 or t.startswith('Follow') or b-a<1.95:return [[t,a,b]]
    n=[len(p) for p in pr];out=[];st=a;tot=sum(n);c=0
    for i,p in enumerate(pr[:-1]):
        c+=n[i];g=a+(b-a)*c/tot;w=range(int((g-.35)*30),int((g+.35)*30));k=min(w,key=lambda j:e[min(j,len(e)-1)]+e[min(j+1,len(e)-1)]);cut=max(k/30+.03,st+.35)
        if cut>b-.3:cut=b-.3
        out.append([p,round(st,2),round(cut-.04,2)]);st=cut+.03
    return out+[[pr[-1],round(st,2),b]]
def build(v,P,C,TOT,clips,EV,scenes,extra='',subs=()):
    s=open('story4.html').read()
    def R(a,b,n=1):
        nonlocal s
        assert a in s,a[:70];s=s.replace(a,b,n)
    name='story_'+v
    subprocess.run(f'ffmpeg -y -v error -i {v}.ogg -af "highpass=f=60,equalizer=f=4200:t=q:w=1:g=2,acompressor=threshold=0.15:ratio=2:attack=8:release=120,loudnorm=I=-14:TP=-1.5" -ar 48000 -ac 1 -c:a libopus -b:a 112k {name}.ogg',shell=True,check=True)
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',name+'.ogg','-f','s16le','-ar','24000','-ac','1','-'],capture_output=True).stdout,'<i2')/32768
    e=np.array([np.sqrt((x[max(0,i*800-200):i*800+1000]**2).mean()) for i in range(len(x)//800)]);e/=np.percentile(e,95);open(f'lip_{v}.js','w').write('const LIP='+json.dumps([round(min(1,float(q)),2) for q in e])+';')
    L=[]
    for t in S[v]:
        t=t[1] if isinstance(t,tuple) else t
        for a,b in REP:t=t.replace(a,b)
        L.append(t)
    SG=[z for t,(a,b) in zip(L,P) for z in split(t,a,b,e)]
    i=s.index("const SG=");j=s.index("WD=SG");s=s[:i]+"const SG="+json.dumps(SG,ensure_ascii=False)+";\n"+s[j:]
    R('lip4.js',f'lip_{v}.js')
    i=s.index("const TOT=");j=s.index("const INK=")
    ev={k:'[]' for k in 'boom coin pop dig magic whoosh chirp night'.split()};ev.update(EV)
    s=s[:i]+f"const TOT={TOT},d=[{P[-1][1]+.15:.2f}];const Q={json.dumps([p[0] for p in P])}.map(x=>x+OFF);\nconst C={C},st=C.concat(TOT);\nconst CLIP={json.dumps(clips)};"+"const isClip=t=>CLIP.find(c=>t>=c[0]-1e-4&&t<c[1]-1e-4);window.clipAt=t=>{const c=isClip(t);return c?[c[2],Math.floor((t-c[0]+(c[3]||0))*24+.02)+1]:null};\nwindow.EV=()=>({"+','.join(f'{k}:{x}' for k,x in ev.items())+"});\n"+s[j:]
    i=s.index("const CH=[");j=s.index("function crownD(");s=s[:i]+CHX+s[j:]
    # extra looks: glasses, goggles cap, alien, armour
    R("}if(c.lau){","}if(c.gls){for(const q of[-1,1]){X.lineWidth=6;X.strokeStyle='#2a2a3a';X.stroke(EL(q*21+(o.look||[0])[0]*7,-9,20,20))}thick([[-2,-9],[2,-9]],5,'#2a2a3a',0)}if(c.pil){const q=new Path2D();q.moveTo(-62,-8);q.bezierCurveTo(-66,-84,66,-84,62,-8);q.bezierCurveTo(48,-38,-48,-38,-62,-8);sh(q,lg(0,-80,0,0,'#a87a4a','#6a4422'));thick([[-52,-40],[52,-40]],10,'#3a2a1c',3);for(const z of[-1,1])sh(EL(z*22,-44,17,14),lg(0,-58,0,-30,'#bfe6ff','#5a9ac8'),5)}if(c.ali){for(const z of[-1,1]){thick([[z*20,-56],[z*40,-104]],7,c.sk[0],4);sh(EL(z*40,-110,12,12),'#ffe25a',4)}}if(c.lau){")
    if 'fem' in s:pass
    i=s.index("const SC_=[");j=s.index("];\n",i)+3
    s=s[:i]+extra+"\nconst SC_=["+scenes+"];\n"+s[j:]
    for a,b in subs:R(a,b)
    k=s.index('window.NO3D=1;');k2=s.rindex('</script>')
    s=s[:k]+'(()=>{'+s[k:k2]+"\nObject.assign(window,{TOT,WD,C,st,d,frame,OFF});})();\n"+s[k2:]
    open(name+'.html','w').write(s);return SG
def prep_ts(v):
    n='story_'+v
    print(subprocess.run(f'NODE_PATH=$(npm root -g) node ts.js {n}',shell=True,capture_output=True,text=True).stdout[-200:])
    o=json.load(open('ts.json'));o[n]['st'][0]=.1;json.dump(o,open('ts.json','w'))

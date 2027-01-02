import json,re,sys
from lines import S
sys.path.insert(0,'/home/claude')
def G(sk,sk2,dh,dh2,**k):
    o=dict(sk=[sk,sk2],top=[k.pop('t',sk),k.pop('t2',sk2)],dh=[dh,dh2],hair=k.pop('hair','#1c1216'),st=1,til=2,w=1,h=1.02);o.update(k);return json.dumps(o)
NEW=[
G('#e8b88a','#bd8154','#ff9a3c','#b8501a',t='#ff9a3c',t2='#b8501a',lng=1,sash=1,crown='#e0324a',kun=1,god=1,w=.94,h=1.06),
G('#f6b45a','#d07a2a','#ff7a2a','#a8341a',bare=1,lng=1,crown='#ff6a2a',kun=1,god=1,w=1.04,h=1.08),
G('#dfe8f8','#9fb4d8','#ffffff','#a8bce0',bare=1,lng=1,crown='#7fb8ff',kun=1,god=1,hair='#2a3454',w=1,h=1.08),
G('#5b9bd8','#2f64a6','#ffd24a','#d98a1a',bare=1,lng=1,crown='#e0324a',kun=1,god=1,hair='#14182a',w=1.04,h=1.12),
G('#a8704a','#70432a','#3a2430','#180c14',t='#5a1f2a',t2='#2a0c14',lng=1,crown='#2f2f3a',kun=1,mus=1,cape=['#7a1a22','#2f060c'],w=1.24,h=1.08),
G('#f0d0b0','#c89a74','#3f7fd8','#1f3f88',bare=1,lng=1,crown='#3f7fd8',kun=1,god=1,w=1.1,h=1.1),
G('#e8bc8c','#b88656','#ffb84a','#b86a1a',t='#3f8ad8',t2='#1f4488',lng=1,crown='#3fd0e8',kun=1,god=1,cape=['#4a6fd8','#1c2a70'],w=1.06,h=1.08),
G('#c8906a','#90603f','#d8a04a','#8a5a1a',bare=1,lng=1,crown='#c8902f',kun=1,mus=2,hair='#d8d0c8',w=1.16,h=1.1),
G('#d9a478','#a8724a','#e8a03a','#a85a14',t='#e8a03a',t2='#a85a14',lng=1,sash=1,kun=1,w=.93,h=.98),
G('#e0ac7c','#b07a50','#ff9a3c','#c4581a',bare=1,st=2,til=2,w=.9,h=.92),
G('#4a5a8a','#28345c','#a82a2a','#4a0c14',t='#7a1a24',t2='#38080e',lng=1,crown='#e0324a',kun=1,mus=1,god=1,cape=['#5a1420','#22060c'],hair='#120c14',w=1.22,h=1.12),
G('#c08458','#885434','#f3e6cd','#c6ae86',t='#d8a02a',t2='#8a5a10',lng=1,crown='#36a878',kun=1,mus=1,roy=1,w=1.14,h=1.06),
G('#7fb0dc','#4a7cb0','#fff3dc','#d3b88c',bare=1,st=2,god=1,w=.92,h=.94),
G('#e8b48a','#c0845a','#e0263a','#8a0f20',t='#e0263a',t2='#8a0f20',lng=1,sash=1,crown='#36a878',kun=1,god=1,w=.98,h=1.1),
G('#3f4f88','#222c58','#c81f34','#5e0a18',t='#c81f34',t2='#5e0a18',lng=1,sash=1,crown='#e0324a',kun=1,god=1,hair='#0c0a14',w=1,h=1.1),
G('#c8503a','#8a2a20','#3a1a3a','#180818',t='#5a1a34',t2='#2a0a18',st=3,lng=1,neck=1,horn=1,kun=1,mus=1,w=1.2,h=1.06),
G('#b87850','#80482c','#3a2a5a','#1a1030',t='#6a2a8a',t2='#321048',lng=1,crown='#e0324a',kun=1,mus=1,roy=1,w=1.26,h=1.1),
G('#e4b080','#b47c50','#ffd24a','#c98a1f',bare=1,neck=1,band=1,kun=1,w=.9,h=.92),
G('#f0b050','#c07820','#ffd24a','#d0781a',bare=1,lng=1,kun=1,god=1,lion=1,crown='#e0324a',w=1.16,h=1.12),
G('#9a6240','#6a3e26','#3f8a4a','#1c4a26',bare=1,lng=1,band=1,neck=1,w=1.02,h=1.03),
G('#d8a070','#a56e44','#f3e6cd','#c6ae86',t='#3b74c8',t2='#1d3c78',lng=1,crown='#3f8ad8',kun=1,w=1.05,h=1.05),
G('#d8a47a','#a87048','#f0e4d0','#b8a078',beard=1,bare=1,st=5,til=1,lng=1,hair='#e8e4dc',w=1.02,h=1.04),
G('#d09468','#98623c','#e07a2a','#96420f',bare=1,lng=1,neck=1,kun=1,w=1,h=1.04),
G('#d8ecf8','#9cc4de','#8fd4f4','#3f8cc4',t='#eaf8ff',t2='#8cc8e8',lng=1,sash=1,crown='#3fa8e0',kun=1,god=1,hair='#1c2c48',w=.94,h=1.08),
G('#c88a60','#905a3a','#d83a7a','#7c1440',t='#d83a7a',t2='#7c1440',lng=1,sash=1,neck=1,kun=1,w=.94,h=1.02),
G('#c89a74','#926640','#3f9ab8','#1a4a60',t='#5a4ab0',t2='#2a2060',lng=1,crown='#e08a2a',kun=1,neck=1,mus=1,cape=['#7a4ab0','#2f1a58'],w=1.08,h=1.04),
G('#d8a06c','#a46c40','#f0e2c4','#b8965a',t='#e07a1a',t2='#8a3a0a',lng=1,crown='#e0324a',kun=1,neck=1,cape=['#d8472b','#6a1410'],mus=2,w=1.13,h=1.06),
G('#7f9a5a','#4a6236','#7a2a5a','#38102c',t='#7a2a5a',t2='#38102c',lng=1,sash=1,horn=1,st=3,neck=1,kun=1,hair='#1a1410',w=1.06,h=1.08),
G('#dca074','#aa6e48','#ffb02a','#c0701a',t='#e0367a',t2='#8a1648',sash=1,fem=1,lng=1,til=2,neck=1,w=.9,h=.9),
G('#e2a878','#b0744c','#ff9a3c','#c4581a',bare=1,st=2,til=1,neck=1,w=.9,h=.94),
G('#d8a47a','#a87048','#ffc04a','#b87414',beard=1,bare=1,st=5,til=1,lng=1,hair='#8a6a4a',w=1.0,h=1.06),
G('#b8c4d8','#7a8aa8','#4a90d8','#1f4a88',beard=1,bare=1,st=5,til=1,lng=1,hair='#cfd8e8',w=1.02,h=1.08),
G('#e4b080','#b07a4e','#f0e2c4','#b8965a',t='#d8283a',t2='#7a0f22',lng=1,sash=1,crown='#e0324a',kun=1,neck=1,mus=1,w=1.02,h=1.02),
G('#dca678','#9a6440','#fff8ea','#bfae98',t='#c8d0e0',t2='#6a7490',lng=1,sash=1,beard=1,crown='#3f8ad8',kun=1,neck=1,hair='#f4f0ea',w=1.08,h=1.08),
G('#dca678','#9a6440','#fff8ea','#bfae98',bare=1,lng=1,beard=1,kun=1,neck=1,til=1,hair='#f4f0ea',w=1.08,h=1.08),
G('#d8a478','#98623e','#e8c06a','#9a6a1a',t='#7a3fa8',t2='#3a1a5a',lng=1,sash=1,beard=1,crown='#36a878',kun=1,neck=1,roy=1,hair='#d8d2cc',w=1.12,h=1.06),
G('#b87a4c','#7a4a2a','#5a6a2a','#2c3614',t='#8a5a2a',t2='#4a2c12',beard=1,sash=1,band=1,neck=1,hair='#1c120e',w=1.08,h=1.05),
G('#e8b88c','#b48058','#d8e0f0','#8a98b8',t='#e8ecf8',t2='#98a4c4',sash=1,fem=1,lng=1,til=2,neck=1,crown='#3f8ad8',kun=1,w=.98,h=1.04),
G('#f0965a','#b85a24','#e0263a','#8a0f20',bare=1,lng=1,neck=1,crown='#e0324a',kun=1,god=1,hair='#7a3414',w=1.12,h=1.04)]
LION="""if(c.lion){for(let r=1;r>=0;r--)for(let i=0;i<22;i++){const a=i*P2/22+r*.14,R_=r?104:84;X.save();X.translate(co(a)*R_*.86,6+sn(a)*R_*.86);X.rotate(a);sh(EL(0,0,34,17),r?'#a8501a':'#d87a24',3,'#6a2c0c');X.restore()}sh(EL(0,8,66,68),rg(-14,-14,6,84,'#ffd88a','#f0b050','#c8812a'),6);for(const s of[-1,1]){sh(EL(s*25,-8,17,11,s*.18),'#fff8e0',4);X.fillStyle='#8a2a0c';X.fill(EL(s*23,-7,8));X.fillStyle='#1a0a06';X.fill(EL(s*23,-7,4.6));X.lineWidth=7;X.strokeStyle='#7a3410';X.lineCap='round';X.beginPath();X.moveTo(s*8,-22);X.quadraticCurveTo(s*26,-33,s*46,-24);X.stroke()}sh(EL(0,36,36,25),'#fff0cc',4);const lm=(o.m||0)*14;sh(EL(0,49+lm*.5,19,3+lm),'#7a1c18',3);sh(PG([-15,16],[15,16],[0,34]),'#8a3a28',4);X.lineWidth=7;X.strokeStyle='#e23a22';X.beginPath();X.moveTo(0,-46);X.lineTo(0,-26);X.stroke();const q=new Path2D();q.moveTo(-58,-46);q.lineTo(-66,-98);q.lineTo(-34,-84);q.lineTo(0,-150);q.lineTo(34,-84);q.lineTo(66,-98);q.lineTo(58,-46);q.quadraticCurveTo(0,-68,-58,-46);q.closePath();sh(q,lg(-60,-140,60,-40,'#fff0a8','#f7bd34','#a8660c'),5);sh(EL(0,-86,13,17),c.crown,4)}
"""
RN={'nandi':'ऋषि शिलाद','jar':'ऋषि','mah':'ऋषि','barb':'ऋषि','vaman':'शुक्राचार्य','mark':'ऋषि मृकंडु','aksh':'दुर्वासा ऋषि'}
def build(name,lens,SC,EV):
    """lens: seconds of each line; SC: list of js bodies; EV: list per scene of (sfx,line|'s',offset[,len])"""
    s=open('base.html').read()
    i=s.index('const DEV=');j=s.index('const SC_=[');k=s.index('function charpaiFront')
    sc=S[name];assert len(SC)==len(sc),(name,len(SC),len(sc))
    t=0;T=[];C=[];n=0;js=[];first=[]
    flat=[x for a in sc for x in a]
    for si,a in enumerate(sc):
        C.append(t-.12 if si else 0);first.append(n)
        for li,(v,x) in enumerate(a):
            d=lens[n];T.append([x.replace('...','…'),round(t,3),round(t+d,3)]);t+=d
            nx=flat[n+1] if n+1<len(flat) else None
            g=.2
            if li==len(a)-1:g=.42
            elif x.endswith(',') :g=.42
            elif nx and nx[0]!=v:g=.42
            t+=g;n+=1
    end=T[-1][2];TOT=round(end+1.5,2);C=[round(c,3) for c in C]
    for si,b in enumerate(SC):
        f=first[si]
        b=re.sub(r'@(\d)',lambda m:f'(SG[{f+int(m[1])}][1]+OFF)',b);b=re.sub(r'#(\d)(?![0-9a-fA-F])',lambda m:f'(SG[{f+int(m[1])}][2]+OFF)',b);b=re.sub(r'\$(\d)',lambda m:str(f+int(m[1])),b)
        js.append('(t,u)=>{window.TNOW=t;'+b+'}')
    head=s[:i]
    import re as _r
    def delf(h,n): # drop the old function so the new one is the only one
        a=h.index('function '+n+'(');d=0;q=h.index('{',h.index(')',a) if n!='man' else h.index('){',a))
        for z in range(q,len(h)):
            d+={'{':1,'}':-1}.get(h[z],0)
            if d==0:return h[:a]+h[z+1:]
    s=head+s[i:];
    s=s[:i]+open('lib.js').read()+open('epic.js').read().replace("[RSI]:'ऋषि'","[RSI]:'%s'"%RN.get(name,'ऋषि')).replace("[ASR]:'राहु'","[ASR]:'%s'"%('असुर' if name=='mah' else 'राहु')).replace("[DRO]:'द्रोणाचार्य'","[DRO]:'%s'"%('ब्राह्मण देव' if name=='barb' else 'द्रोणाचार्य'))+open('creat.js').read()+open('bg.js').read()+open('fx.js').read()+open('wide.js').read()+open('ran.js').read()+open('karma.js').read()+open('gandh.js').read()+open('rath.js').read()+'const SC_=[\n'+',\n'.join(js)+'];\n'+s[k:]
    import os as _o
    WT=json.load(open(name+'/wt.json')) if _o.path.exists(name+'/wt.json') else None
    if WT and [len(x) for x in WT]==[len(x[0].split(' ')) for x in T]:
        s=s.replace("return{a:a+OFF,b:b+OFF,w:w.map(","if(window.WT_="+json.dumps(WT)+")return{a:a+OFF,b:b+OFF,w:w.map((x,j)=>[x,a+OFF+WT_[SG.findIndex(q=>q[1]===a)][j]])};return{a:a+OFF,b:b+OFF,w:w.map(",1)
    i=s.index('const SG=');j=s.index('WD=SG.map');s=s[:i]+'const SG='+json.dumps(T,ensure_ascii=False)+';\n'+s[j:]
    ev={k:[] for k in 'boom bell pop hit magic coin dig chirp night hiss rumble damru gulp drip bat sea'.split()}
    for si,E in enumerate(EV):
        for e in E:
            b=C[si]+.1 if e[1]=='s' else T[first[si]+e[1]][1]+.1
            x=round(b+e[2],2)
            ev[e[0]].append([x,round(x+e[3],2)] if len(e)>3 else x)
    ev['boom'].insert(0,.05)
    i=s.index('const TOT=');j=s.index('const INK=')
    s=s[:i]+f'const TOT={TOT},d=[{round(end,2)}],G_=[];\nconst C={C}.map((x,i)=>i?x+OFF:0);const st=C.concat(TOT);\nwindow.EV=()=>({json.dumps(ev)[:-1]},whoosh:C.slice(1)}});\n'+s[j:]
    i=s.index('const CH=[');j=s.index('];',i);s=s[:j]+',\n'+',\n'.join(NEW)+s[j:]
    if 'c.lion' not in s:
        a='if(o.sweat){';assert a in s;pass
    open(name+'/god.html','w').write(s);return T,TOT,C

if __name__=='__main__':
    import os,shutil,importlib
    from sc_a import SC,EV
    for m in ('sc_b','sc_c','sc_d','sc_e','sc_f','sc_g','sc_h','sc_i','sc_j'):
        if os.path.exists(m+'.py'):
            x=importlib.import_module(m);SC.update(x.SC);EV.update(x.EV)
    for n in sys.argv[1:]:
        os.makedirs(n,exist_ok=True)
        for f in 'eng2.js r.js ts.js snd.py st.sh run.sh join.sh'.split():shutil.copy(f,n+'/'+f)
        p=n+'/lens.json';L=json.load(open(p)) if os.path.exists(p) else [max(1.,len(x)*.072) for a in S[n] for _,x in a]
        if not os.path.exists(n+'/lip.js'):open(n+'/lip.js','w').write('const LIP='+json.dumps([.6]*2400)+';')
        T,TOT,C=build(n,L,SC[n],EV[n])
        json.dump([round(sum(c)/2,2) for c in zip(C,C[1:]+[TOT-.4])],open(n+'/mid.json','w'));print(n,TOT,len(C))

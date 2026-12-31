import json,subprocess,numpy as np,sys
sys.path.insert(0,'/home/claude/v/w')
from mkv import split
OP=[[0,2.3],[2.55,4.82],[5.07,6.53],[6.78,9.43],[9.68,12.38],[12.63,16.28],[16.53,18.97],[19.22,21.22],[21.47,25.26],[25.51,30.33],[30.58,31.66],[31.91,33.6],[33.85,36.21]]
P=[[0, 2.38], [2.61, 4.89], [5.18, 6.64], [6.87, 9.7], [9.93, 12.7], [12.99, 16.76], [16.99, 19.41], [19.64, 21.88], [22.17, 26.26], [26.49, 31.48], [31.77, 33.05], [33.34, 35.25], [35.48, 38.09]]
OX=[x+.1 for q in OP for x in q]+[37.4];NX=[x+.1 for q in P for x in q]+[39.4]
OX[0]=NX[0]=0
new=lambda x:float(np.interp(x,OX,NX))
L=["Ruko! Kya haldi se chehra gora hota hai?","Dadi kehti hain, haldi lagao, rang nikhar jayega!","Par asli granth mein, twist hai!","Charak Samhita mein haldi, twacha rog wali list mein hai.","Par rang nikhaarne wali list mein, haldi ka naam hi nahi!","Ab science dekho! Ek review mein, 18 studies jaanchi gayin.","10 mein, twacha ki bimari mein sudhaar dikha.","Par gora hone ka pakka saboot? Nahi hai!","Ulta, haldi peela daag chhod sakti hai, aur allergy bhi ho sakti hai.","Aur America ke skin doctors, daag dhabbon se bachne ke liye kya kehte hain? Sunscreen!","Toh haldi se gora? JHOOTH!","Aur waise bhi, har rang khoobsurat hai.","Agla sach jaanna hai? Toh Follow karo, Face Granth!"]
TOT=39.4
subprocess.run('ffmpeg -y -v error -i f1.ogg -af "highpass=f=70,equalizer=f=4200:t=q:w=1:g=2,acompressor=threshold=0.15:ratio=2:attack=8:release=120,loudnorm=I=-14:TP=-1.5" -ar 48000 -ac 1 -c:a libopus -b:a 112k story_f1.ogg',shell=True,check=True)
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','story_f1.ogg','-f','s16le','-ar','24000','-ac','1','-'],capture_output=True).stdout,'<i2')/32768
e=np.array([np.sqrt((x[max(0,i*800-200):i*800+1000]**2).mean()) for i in range(len(x)//800)]);e/=np.percentile(e,95)
SG=[z for t,(a,b) in zip(L,P) for z in split(t,a,b,e)]
for q in SG:print(q)
C=[0]+[round(new(c+.1)-.1,3) for c in [2.5,5.02,6.73,9.63,12.58,16.48,19.17,21.42,25.46,30.53,31.86,33.8]]
sc=open('fg1.js').read()
html='''<!doctype html><meta charset=utf-8><style>@font-face{font-family:Po;font-weight:700;src:url(/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf)}@font-face{font-family:Po;font-weight:600;src:url(/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf)}</style><script src=eng3.js></script><script src=rig.js></script><script>
const OX=%s,NX=%s,OFF=.1,TOT=%s,LIP=%s,SG=%s,Q=%s.map(x=>x+OFF),C=%s.map((x,i)=>i?x+OFF:0);
%s
</script>'''%(json.dumps(OX),json.dumps(NX),TOT,json.dumps([round(min(1,float(q)),2) for q in e]),json.dumps(SG),json.dumps([p[0] for p in P]),json.dumps(C),sc)
open('story_f1.html','w').write(html)
# engine patches: skin, eye, hair, cloth, texture and backdrop materials
s=open('eng2.js').read()
def R(a,b):
    global s
    assert a in s,a[:60];s=s.replace(a,b,1)
R('uniform sampler2DShadow sm;out vec4 F;','uniform sampler2DShadow sm;uniform sampler2D tx;out vec4 F;')
R("else if(mat==12)","""else if(mat==20){float ps=col2.x;vec3 q=o;
 float ck=smoothstep(1.5,.2,length((q-vec3(2.7*sign(q.x),-1.35,3.4))*vec3(1.,1.15,.8)));c=mix(c,vec3(.72,.16,.12),ck*.30*step(2.,q.z));c=mix(c,vec3(.72,.10,.07),ck*col2.y*(.45+.55*smoothstep(.35,.6,fb(q*2.6))));
 if(ps>0.){float ey=min(length((q.xy-vec2(1.78,.55))*vec2(1.,1.05)),length((q.xy-vec2(-1.78,.55))*vec2(1.,1.05)));float m=smoothstep(1.62,1.85,ey+.25*(fb(q*1.7)-.5));m*=smoothstep(1.25,1.5,length((q.xy-vec2(0.,-2.45))*vec2(.62,1.35))+.2*(fb(q*2.1)-.5));m*=smoothstep(.6,1.6,q.z)*smoothstep(-5.2,-4.4,q.y+.8*fb(q*1.3));m*=ps;float n2=fb(q*3.5);c=mix(c,vec3(.93,.50,.015)*(.78+.45*n2),m);ro=mix(ro,.8,m);N=normalize(N+m*.35*(vec3(ns(q*4.),ns(q*4.+9.),ns(q*4.+17.))-.5));}
 if(col2.z>0.){float m=smoothstep(.40,.62,fb(q*.75+3.))*smoothstep(1.,3.,q.z);c=mix(c,vec3(.90,.55,.05),m*col2.z);}}
else if(mat==21){float a=acos(clamp(o.z,-1.,1.));float ir=.66,pu=.30*col2.x;c=vec3(.93,.92,.90);if(a<ir){float an=atan(o.y,o.x);c=mix(col*1.9,col*.55,smoothstep(pu,ir,a))*(.8+.5*ns(vec3(an*9.,a*5.,1.)));c=mix(c,vec3(.02),smoothstep(ir-.09,ir-.01,a));c+=col*2.2*smoothstep(.1,-.6,o.y)*smoothstep(ir,pu,a);}c=mix(c,vec3(.006),smoothstep(pu+.03,pu-.02,a));}
else if(mat==22){float g=ns(vec3(atan(o.x,o.z)*34.,o.y*.6,2.));float g2=ns(vec3(atan(o.x,o.z)*90.,o.y*1.2,5.));c=col*(.55+.6*g+.45*g2);ro=.42+.15*g;float bnd=exp(-pow((dot(N,normalize(vec3(-.2,.75,.62)))-.80+.05*g2)/.09,2.));c+=(col*2.2+vec3(.05,.03,.015))*bnd*(.4+.8*g2);}
else if(mat==23||mat==25||mat==27){float y=mat==27?0.:uv.y,x=uv.x*26.;if(mat==27){vec2 k=vec2(fract(uv.x*8.)-.5,fract(uv.y*9.)-.5);c=mix(c,col2,smoothstep(.17,.13,length(k))*.75);if(uv.y>.90){c=col2;}}else{vec2 k=vec2(fract(x)-.5,(fract(y*22.)-.5)*1.1);c=mix(c,col2,smoothstep(.17,.13,length(k))*.75);float bd=smoothstep(.052,.048,y);c=mix(c,col2,bd);}}
else if(mat==26){float e=abs(uv.x-.5)*2.;c=mix(c,col2,smoothstep(.76,.80,e));c*=.9+.2*ns(vec3(uv.x*60.,uv.y*140.,1.));}
else if(mat==24){float h=smoothstep(-5.,62.,w.y);c=mix(col2,col,h);float an=atan(w.x,w.z)*40.;c*=.94+.10*fb(vec3(an*.12,w.y*.05,1.));}
else if(mat==30){c=texture(tx,uv).rgb;c=pow(c,vec3(2.2));}
else if(mat==12)""")
R("F=vec4(o3,alpha);}`;","""if(mat==20){float tr=pow(1.-nv,2.);o3+=c*vec3(.55,.16,.08)*(.35*tr+.12*smoothstep(.35,-.1,dot(N,L))*step(-.2,dot(N,L)));}
vec3 rl=normalize(vec3(.75,.45,-.55));o3+=pow(1.-nv,3.)*max(dot(N,rl)+.25,0.)*vec3(1.5,1.25,.8)*(mat==22?.18:.8)*(1.-metal*.5);F=vec4(o3,alpha);}`;""")
R("gl.uniform1i(u.mat,d.t||0);","gl.uniform1i(u.mat,d.t||0);if(d.tex){gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,d.tex);gl.activeTexture(gl.TEXTURE0)}")
R("gl.uniform1i(pM.u.sm,0);","gl.uniform1i(pM.u.sm,0);gl.uniform1i(pM.u.tx,2);if(!window.TX0){window.TX0=gl.createTexture()}")
R('i<36;i++','i<20;i++');R('float(i)+.5)/36.','float(i)+.5)/20.');R('*.0046;sh+=','*.0105;sh+=');R('amb*.46','amb*.56');open('eng3.js','w').write(s)
pop=[.15,Q0:=1.5]
ev={k:[round(new(x),2) for x in v] for k,v in dict(boom=[.05,.3,5.95,11.6,20.6,31.15],pop=[1.25,3.6,7.3,8.6,12.9]+[13.9+i*.09 for i in range(18)]+[16.8+i*.13 for i in range(10)]+[22.6,24.0,27.0,32.0,32.4,32.8,34.4],magic=[5.2,17.9,29.6,32.1,35.5],whoosh=[2.5,30.4],coin=[34.0],dig=[],chirp=[],night=[],bad=[11.65,20.65]).items()}
json.dump({'story_f1':dict(st=[OFF for OFF in [.1]]+[c+.1 for c in C[1:]]+[TOT],d=[39.0],TOT=TOT,ev=ev)},open('ts.json','w'))

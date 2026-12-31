// tiny WebGL2 engine
const W=1080,H=1920;let RS=1;const cv=document.createElement('canvas');const gl=cv.getContext('webgl2',{preserveDrawingBuffer:true,antialias:false});
gl.getExtension('EXT_color_buffer_float');gl.getExtension('OES_texture_float_linear');
const V={a:(a,b)=>[a[0]+b[0],a[1]+b[1],a[2]+b[2]],s:(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],m:(a,k)=>[a[0]*k,a[1]*k,a[2]*k],d:(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],x:(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],l:a=>Math.hypot(...a),n:a=>{const l=Math.hypot(...a)||1;return[a[0]/l,a[1]/l,a[2]/l]},mix:(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t)};
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},mx=(a,b,t)=>a+(b-a)*t;
const mul=(a,b)=>{const o=new Array(16).fill(0);for(let i=0;i<4;i++)for(let j=0;j<4;j++)for(let k=0;k<4;k++)o[j*4+i]+=a[k*4+i]*b[j*4+k];return o};
const basis=(x,y,z,p)=>[...x,0,...y,0,...z,0,...p,1];
const T=(x,y,z)=>basis([1,0,0],[0,1,0],[0,0,1],[x,y,z]),SC=(x,y=x,z=x)=>basis([x,0,0],[0,y,0],[0,0,z],[0,0,0]);
const R=(ax,a)=>{const c=Math.cos(a),s=Math.sin(a);return ax=='x'?basis([1,0,0],[0,c,s],[0,-s,c],[0,0,0]):ax=='y'?basis([c,0,-s],[0,1,0],[s,0,c],[0,0,0]):basis([c,s,0],[-s,c,0],[0,0,1],[0,0,0])};
const M=(...a)=>a.reduce(mul);
const look=(e,t,u=[0,1,0])=>{const z=V.n(V.s(e,t)),x=V.n(V.x(u,z)),y=V.x(z,x);return[x[0],y[0],z[0],0,x[1],y[1],z[1],0,x[2],y[2],z[2],0,-V.d(x,e),-V.d(y,e),-V.d(z,e),1]};
const NR=2,FR=260;
const persp=(f,a)=>{const k=1/Math.tan(f*Math.PI/360);return[k/a,0,0,0,0,k,0,0,0,0,(FR+NR)/(NR-FR),-1,0,0,2*FR*NR/(NR-FR),0]};
const ortho=(r,n,f)=>[1/r,0,0,0,0,1/r,0,0,0,0,-2/(f-n),0,0,0,-(f+n)/(f-n),1];
// along: matrix whose y axis goes a->b (length L), r = side scale; hint gives z
const along=(a,b,rx,rz=rx,hint=[0,0,1],mid=true)=>{const d=V.s(b,a),L=V.l(d),y=V.n(d);let x=V.x(y,hint);if(V.l(x)<.01)x=V.x(y,[1,0,.1]);x=V.n(x);const z=V.x(x,y);return basis(V.m(x,rx),V.m(y,mid?L/2:L),V.m(z,rz),mid?V.mix(a,b,.5):a)};
function buf(p,n,u,ix){const v=gl.createVertexArray();gl.bindVertexArray(v);[[p,3],[n,3],[u,2]].forEach(([d,s],i)=>{gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(d),gl.STATIC_DRAW);gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,s,gl.FLOAT,false,0,0)});gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint32Array(ix),gl.STATIC_DRAW);return{v,c:ix.length}}
function surf(nu,nv,f,flip=1){const p=[],n=[],u=[],ix=[],e=1e-3;for(let j=0;j<=nv;j++)for(let i=0;i<=nu;i++){const a=i/nu,b=j/nv,q=f(a,b);const du=V.s(f(a+e,b),f(a-e,b));let dv=V.s(f(a,Math.min(1,b+e)),f(a,Math.max(0,b-e)));let N=V.x(du,dv);if(V.l(N)<1e-9){const bb=cl(b,.004,.996);N=V.x(V.s(f(a+e,bb),f(a-e,bb)),V.s(f(a,bb+e),f(a,bb-e)))}N=V.m(V.n(N),flip);p.push(...q);n.push(...N);u.push(a,b)}
for(let j=0;j<nv;j++)for(let i=0;i<nu;i++){const a=j*(nu+1)+i,b=a+nu+1;ix.push(a,b,a+1,a+1,b,b+1)}return buf(p,n,u,ix)}
const TP=Math.PI*2;
const lathe=(pr,nu=56)=>{ // profile polyline [r,y], smoothed corners by per-segment surfaces
 const p=[],n=[],u=[],ix=[];let L=0;for(let s=0;s<pr.length-1;s++){const A=pr[s],B=pr[s+1],dr=B[0]-A[0],dy=B[1]-A[1],l=Math.hypot(dr,dy)||1,b0=p.length/3;for(let k=0;k<2;k++)for(let i=0;i<=nu;i++){const a=i/nu*TP,q=k?B:A;p.push(q[0]*Math.cos(a),q[1],q[0]*Math.sin(a));n.push(dy/l*Math.cos(a),-dr/l,dy/l*Math.sin(a));u.push(i/nu,q[1])}for(let i=0;i<nu;i++){const a=b0+i,b=a+nu+1;ix.push(a,b,a+1,a+1,b,b+1)}}return buf(p,n,u,ix)};
const sph=surf(40,24,(a,b)=>{const t=b*Math.PI,r=Math.sin(t);return[r*Math.cos(a*TP),-Math.cos(t),r*Math.sin(a*TP)]},-1);
const egg=surf(36,24,(a,b)=>{const t=b*Math.PI,r=Math.sin(t)*(1-.16*Math.cos(t));return[r*Math.cos(a*TP),-Math.cos(t),r*Math.sin(a*TP)]},-1);
const limb=surf(28,22,(a,b)=>{const t=b*Math.PI,r=Math.pow(Math.sin(t)+1e-6,.42)*(1+.1*Math.cos(t));return[r*Math.cos(a*TP),-Math.cos(t),r*Math.sin(a*TP)]},-1);
const torus=r=>surf(64,14,(a,b)=>{const c=1+r*Math.cos(b*TP);return[c*Math.cos(a*TP),r*Math.sin(b*TP),c*Math.sin(a*TP)]},-1);
const ring=torus(.035),ring2=torus(.075);
const cyl=lathe([[0,-1],[.93,-1],[1,-.93],[1,.93],[.93,1],[0,1]]);
const plane=surf(1,1,(a,b)=>[a*2-1,0,b*2-1],-1);
const rbox=(sx,sy,sz,r)=>{const p=[],n=[],u=[],ix=[],N=8;const F=[[[1,0,0],[0,1,0],[0,0,1]],[[-1,0,0],[0,0,1],[0,1,0]],[[0,1,0],[0,0,1],[1,0,0]],[[0,-1,0],[1,0,0],[0,0,1]],[[0,0,1],[1,0,0],[0,1,0]],[[0,0,-1],[0,1,0],[1,0,0]]];const S=[sx/2,sy/2,sz/2];
 for(const[f,a,b]of F){const b0=p.length/3;const g=i=>i==0?-1:i==N?1:null;const co=(i,h)=>{const e=[0,.35,.7,1];const m=[-h,-h+r*.3,-h+r*.65,-h+r,0,h-r,h-r*.65,h-r*.3,h][i];return m};
 for(let j=0;j<=N;j++)for(let i=0;i<=N;i++){const ha=Math.abs(V.d(a,S.map((v,k)=>v))),hb=Math.abs(V.d(b,S)),hf=Math.abs(V.d(f,S));let q=V.a(V.a(V.m(a,co(i,ha)),V.m(b,co(j,hb))),V.m(f,hf));const c=q.map((v,k)=>cl(v,-S[k]+r,S[k]-r));const d=V.n(V.s(q,c));p.push(...V.a(c,V.m(d,r)));n.push(...d);u.push(i/N,j/N)}
 for(let j=0;j<N;j++)for(let i=0;i<N;i++){const k=b0+j*(N+1)+i,q=k+N+1;ix.push(k,q,k+1,k+1,q,q+1)}}return buf(p,n,u,ix)};
const tube=(f,r,nv=80,nu=9)=>{const e=1e-3;return surf(nu,nv,(a,b)=>{const c=f(b),t=V.n(V.s(f(b+e),f(b-e)));let x=V.n(V.x(t,[.02,1,.03])),y=V.x(x,t);const k=typeof r=='function'?r(b):r;return V.a(c,V.a(V.m(x,k*Math.cos(a*TP)),V.m(y,k*Math.sin(a*TP))))},-1)};
const free=m=>{gl.deleteVertexArray(m.v)};
function prog(v,f){const p=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,v],[gl.FRAGMENT_SHADER,f]]){const h=gl.createShader(t);gl.shaderSource(h,'#version 300 es\nprecision highp float;precision highp int;precision highp sampler2D;precision highp sampler2DShadow;\n'+s);gl.compileShader(h);if(!gl.getShaderParameter(h,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(h));gl.attachShader(p,h)}gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(p));const u={};const n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);for(let i=0;i<n;i++){const a=gl.getActiveUniform(p,i).name;u[a]=gl.getUniformLocation(p,a)}return{p,u}}
const VS=`layout(location=0)in vec3 P;layout(location=1)in vec3 N;layout(location=2)in vec2 U;uniform mat4 M,VP;uniform vec4 drum;out vec3 w,n,o;out vec2 uv;void main(){vec3 q=P;if(drum.x!=0.)q.y+=drum.x*max(0.,1.-dot(P.xz,P.xz)/(drum.y*drum.y));o=P;w=(M*vec4(q,1)).xyz;n=transpose(inverse(mat3(M)))*N;uv=U;gl_Position=VP*vec4(w,1);}`;
const FS=`in vec3 w,n,o;in vec2 uv;uniform vec3 col,col2,eye,L;uniform float rough,metal,emis,alpha;uniform int mat,clipm;uniform mat4 LV;uniform sampler2DShadow sm;out vec4 F;
float h1(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float ns(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h1(i),h1(i+vec3(1,0,0)),f.x),mix(h1(i+vec3(0,1,0)),h1(i+vec3(1,1,0)),f.x),f.y),mix(mix(h1(i+vec3(0,0,1)),h1(i+vec3(1,0,1)),f.x),mix(h1(i+vec3(0,1,1)),h1(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fb(vec3 p){return ns(p)*.5+ns(p*2.03+7.)*.27+ns(p*4.1+3.)*.15+ns(p*8.3)*.08;}
vec3 env(vec3 d,float r){vec3 c=mix(vec3(.42,.27,.17),vec3(.95,.86,.76),smoothstep(-.4,.9,d.y));float b=.04+r*.5;vec3 q=normalize(vec3(-.55,.62,.56));vec3 a=normalize(cross(q,vec3(0,1,0))),e=cross(a,q);float x=dot(d,a),y=dot(d,e),z=dot(d,q);float s=smoothstep(.34+b,.34-b*.5,abs(x))*smoothstep(.42+b,.42-b*.5,abs(y))*step(0.,z);s*=1.-.75*(1.-smoothstep(.0,.05+r*.3,min(abs(x),abs(y))))*(1.-r);return c*.75+vec3(4.2,3.7,3.)*s*(1.-r*.6);}
void main(){vec3 N=normalize(n),X=normalize(eye-w);if(dot(N,X)<0.)N=-N;
if(clipm==1&&o.z>0.)discard;
vec3 c=col;float ro=rough;
if(mat==1){float k=floor(w.z/9.);vec3 p=vec3(w.x*.09+k*13.7,w.z*1.1,k*5.);float g=fb(p*1.7+fb(p*.8)*2.2);float f=fb(vec3(w.x*.5,w.z*9.,2.));c=mix(col,col2,smoothstep(.25,.75,g))*(.86+.25*f);float e=abs(fract(w.z/9.)-.5)*2.;c*=1.-.55*smoothstep(.985,1.,e);ro=.33+.25*f;}
else if(mat==2){c=col*(.93+.14*fb(w*.35))*mix(.78,1.05,smoothstep(0.,40.,w.y));c*=.97+.05*ns(w*3.);}
else if(mat==3){float g=fb(vec3(o.x*2.6+col2.x*9.,o.y*.55,o.z*2.6+col2.y*7.)*1.6);float r=.5+.5*sin((o.x+o.z*.7+g*1.3)*17.);c=mix(col*.80,col*1.12,mix(g,r,.35));}
else if(mat==4){float s=step(.5,fract(w.z/9.6));float g=ns(w*vec3(7.,1.,7.)),g2=ns(w*vec3(17.,1.,17.));c=mix(col,col2,s*.75)*(.62+.45*g+.3*g2);ro=.95;}
else if(mat==5){float g=fb(w*vec3(1.1,1.,.5)),k=ns(w*9.);float cr=smoothstep(.035,.0,abs(fb(w*.7+4.)-.5));c=mix(col,col2,g)*(.88+.18*k)*(1.-.22*cr);ro=.9;}
else if(mat==7){float r=smoothstep(.25,.0,abs(fract(o.x*2.6+.1*ns(vec3(o.x*2.,o.y*.4,1.)))-.5));c=col*(1.-.22*r)*(.93+.12*fb(vec3(o.x*8.,o.y*.8,o.z)));}
else if(mat==9){float y=o.y;float b=smoothstep(.02,0.,abs(y-6.1)-.55)+smoothstep(.02,0.,abs(y-4.9)-.13);c=mix(col,col2,clamp(b,0.,1.));c*=.96+.07*ns(o*vec3(14.,3.,14.));}
else if(mat==11){c=col*(.75+.5*ns(vec3(uv.x*4.,uv.y*260.+uv.x*6.,1.)));}
else if(mat==12){float a=.5+.5*sin(uv.y*90.);c=mix(col,col2,a*.8);}
if(emis>0.){float fr=pow(1.-abs(dot(N,X)),2.);F=vec4(c*emis*.52*(.85+.5*fr),alpha);return;}
vec4 s=LV*vec4(w+N*.12,1);vec3 q=s.xyz*.5+.5;float sh=0.;float rn=h1(vec3(gl_FragCoord.xy,1.))*6.283;
if(all(greaterThan(q.xy,vec2(0)))&&all(lessThan(q.xy,vec2(1)))&&q.z<1.){for(int i=0;i<12;i++){float a=rn+float(i)*2.39996,r=sqrt((float(i)+.5)/12.)*.0046;sh+=texture(sm,vec3(q.xy+vec2(cos(a),sin(a))*r,q.z-.0012));}sh/=12.;float ed=max(abs(q.x-.5),abs(q.y-.5));sh=mix(sh,1.,smoothstep(.44,.5,ed));}else sh=1.;
vec3 Lc=vec3(4.3,3.5,2.6);if(mat==2){ // window light on wall
 float a=atan(w.x,w.z)*14.;vec2 g=vec2(fract(a/11.)*11.-5.5+ (w.y-20.)*.22,w.y-19.);float k=smoothstep(3.6,2.8,abs(g.x))*smoothstep(8.,6.,abs(g.y));k*=smoothstep(.12,.45,abs(g.x))*smoothstep(.2,.7,abs(g.y));sh=.12+.6*k;}
vec3 Hf=normalize(L+X);float nl=max(dot(N,L),0.),nv=max(dot(N,X),.02),nh=max(dot(N,Hf),0.),a=max(ro*ro,.02);float D=a*a/(3.1416*pow(nh*nh*(a*a-1.)+1.,2.));vec3 f0=mix(vec3(.04),c,metal);vec3 Fr=f0+(1.-f0)*pow(1.-max(dot(Hf,X),0.),5.);float k=a*.5;float G=1./((nl*(1.-k)+k)*(nv*(1.-k)+k)*4.);
float wrap=max((dot(N,L)+.25)/1.25,0.);vec3 dif=c*(1.-metal)/3.1416;vec3 o3=(dif*mix(nl,wrap,.35)+Fr*min(D*G,18.)*nl)*Lc*sh*1.25;
vec3 amb=mix(vec3(.34,.22,.15),vec3(.62,.60,.62),N.y*.5+.5);vec3 fl=normalize(vec3(.8,.35,.3));amb+=vec3(.20,.17,.20)*max(dot(N,fl),0.);
vec3 Fa=f0+(max(vec3(1.-ro),f0)-f0)*pow(1.-nv,5.);o3+=c*(1.-metal)*amb*.46+env(reflect(-X,N),ro)*Fa*(1.-ro*.65)*mix(.45,1.,sh);
F=vec4(o3,alpha);}`;
const QV=`out vec2 u;void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);u=p;gl_Position=vec4(p*2.-1.,0,1);}`;
const AO=`in vec2 u;uniform sampler2D c,d;uniform vec2 px;uniform float th;out vec4 F;float Z(vec2 p){float z=texture(d,p).r*2.-1.;return 2.*${FR}.*${NR}./(${FR+NR}.-z*${FR-NR}.);}
vec3 Pn(vec2 p){float z=Z(p);return vec3((p*2.-1.)*vec2(th*.5625,th)*z,z);}
void main(){vec3 p=Pn(u);vec3 a=Pn(u+vec2(px.x,0))-p,a2=p-Pn(u-vec2(px.x,0)),b=Pn(u+vec2(0,px.y))-p,b2=p-Pn(u-vec2(0,px.y));if(abs(a2.z)<abs(a.z))a=a2;if(abs(b2.z)<abs(b.z))b=b2;vec3 n=normalize(cross(b,a));float r=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5)*6.283,o=0.;float R=1.7;for(int i=0;i<12;i++){float t=r+float(i)*2.4,l=sqrt((float(i)+.5)/12.);vec2 q=u+vec2(cos(t)/.5625,sin(t))*l*R/(p.z*th*2.);vec3 v=Pn(q)-p;float e=length(v);o+=max(0.,dot(n,v)/(e+.001)-.12)*smoothstep(R*1.4,R*.5,e);}
o=1.-clamp(o/12.*1.9,0.,.8);vec3 k=texture(c,u).rgb;F=vec4(k*mix(vec3(1),mix(vec3(.5,.3,.25),vec3(1),o),smoothstep(2.6,1.2,max(k.r,max(k.g,k.b)))),p.z);}`;
const DF=`in vec2 u;uniform sampler2D c;uniform vec2 px;uniform float fz,ap,sd;out vec4 F;float C(float z){return clamp(abs(1./fz-1./z)*ap,0.,26.);}
vec3 ac(vec3 x){return clamp(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14),0.,1.);}
void main(){vec4 m=texture(c,u);float c0=C(m.a);vec3 s=m.rgb;float w=1.;float r=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5)*6.283;float mr=max(c0,m.a>fz?0.:0.);mr=max(mr,2.);
for(int i=0;i<36;i++){float t=r*.25+float(i)*2.39996,l=sqrt((float(i)+.5)/36.)*max(mr,1.5);vec4 q=texture(c,u+vec2(cos(t),sin(t))*l*px);float k=C(q.a);float g=q.a>m.a?min(k,c0*2.):k;g=smoothstep(l-1.,l+1.,g)*(c0<.8?0.:1.);s+=q.rgb*g;w+=g;}
s/=w;vec3 bl=vec3(0);s=ac(s*.86);s=pow(s,vec3(1./2.2));s=mix(vec3(dot(s,vec3(.3,.59,.11))),s,1.26);vec2 v=u-.5;s*=1.-dot(v,v)*.55;s+=(fract(sin(dot(gl_FragCoord.xy+sd,vec2(41.3,289.1)))*45758.5)-.5)*.018;F=vec4(s,1);}`;
let pM,pS,pA,pD,fb={};const tex=(i,f,t,w,h,lin,cmp)=>{const x=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,x);gl.texImage2D(gl.TEXTURE_2D,0,i,w,h,0,f,t,null);const l=lin?gl.LINEAR:gl.NEAREST;gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,l);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,l);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);if(cmp){gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_COMPARE_MODE,gl.COMPARE_REF_TO_TEXTURE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_COMPARE_FUNC,gl.LEQUAL)}return x};
const FB_=(c,d)=>{const f=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,f);if(c)gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,c,0);if(d)gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.TEXTURE_2D,d,0);return f};
const SM=2048;let rw,rh;
function init(rs){RS=rs;rw=Math.round(W*rs);rh=Math.round(H*rs);cv.width=rw;cv.height=rh;pM=prog(VS,FS);pS=prog(VS,`in vec3 o;uniform int clipm;void main(){if(clipm==1&&o.z>0.)discard;}`);pA=prog(QV,AO);pD=prog(QV,DF);
fb.sd=tex(gl.DEPTH_COMPONENT32F,gl.DEPTH_COMPONENT,gl.FLOAT,SM,SM,true,true);fb.s=FB_(null,fb.sd);gl.drawBuffers([gl.NONE]);
fb.ms=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,fb.ms);for(const[a,f]of[[gl.COLOR_ATTACHMENT0,gl.RGBA16F],[gl.DEPTH_ATTACHMENT,gl.DEPTH_COMPONENT32F]]){const r=gl.createRenderbuffer();gl.bindRenderbuffer(gl.RENDERBUFFER,r);gl.renderbufferStorageMultisample(gl.RENDERBUFFER,4,f,rw,rh);gl.framebufferRenderbuffer(gl.FRAMEBUFFER,a,gl.RENDERBUFFER,r)}
fb.c=tex(gl.RGBA16F,gl.RGBA,gl.HALF_FLOAT,rw,rh,true);fb.d=tex(gl.DEPTH_COMPONENT32F,gl.DEPTH_COMPONENT,gl.FLOAT,rw,rh,false);fb.r=FB_(fb.c,fb.d);fb.c2=tex(gl.RGBA16F,gl.RGBA,gl.HALF_FLOAT,rw,rh,true);fb.r2=FB_(fb.c2,null)}
let DL=[];const add=(m,mt,o={})=>DL.push({m,mt,...o});
let cam={};
function proj(p){const c=[0,0,0,0];for(let i=0;i<4;i++)c[i]=cam.vp[i]*p[0]+cam.vp[4+i]*p[1]+cam.vp[8+i]*p[2]+cam.vp[12+i];return[(c[0]/c[3]*.5+.5)*W,(.5-c[1]/c[3]*.5)*H]}
function setcam(eye,tgt,fov){cam={eye,tgt,fov,vp:mul(persp(fov,W/H),look(eye,tgt))}}
function render(o){const Ld=V.n([-.62,.95,.62]);const c=o.sc||cam.tgt,r=o.sr||22;const LV=mul(ortho(r,1,160),look(V.a(c,V.m(Ld,80)),c));
const go=(P,sh)=>{const u=P.u;for(const d of DL){if(sh&&(d.emis||d.ns))continue;gl.uniformMatrix4fv(u.M,false,d.mt);gl.uniform1i(u.clipm,d.clip||0);gl.uniform4fv(u.drum,d.drum||[0,1,0,0]);if(!sh){gl.uniform3fv(u.col,d.c||[1,1,1]);gl.uniform3fv(u.col2,d.c2||[0,0,0]);gl.uniform1f(u.rough,d.r??.5);gl.uniform1f(u.metal,d.me||0);gl.uniform1f(u.emis,d.emis||0);gl.uniform1f(u.alpha,d.a??1);gl.uniform1i(u.mat,d.t||0);const tr=(d.a??1)<1;if(tr){gl.enable(gl.BLEND);gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);gl.depthMask(false)}else{gl.disable(gl.BLEND);gl.depthMask(true)}}
gl.bindVertexArray(d.m.v);gl.drawElements(gl.TRIANGLES,d.m.c,gl.UNSIGNED_INT,0)}gl.depthMask(true);gl.disable(gl.BLEND)};
DL.sort((a,b)=>((a.a??1)<1)-((b.a??1)<1));gl.enable(gl.DEPTH_TEST);
gl.bindFramebuffer(gl.FRAMEBUFFER,fb.s);gl.viewport(0,0,SM,SM);gl.clear(gl.DEPTH_BUFFER_BIT);gl.useProgram(pS.p);gl.uniformMatrix4fv(pS.u.VP,false,LV);go(pS,true);
gl.bindFramebuffer(gl.FRAMEBUFFER,fb.ms);gl.viewport(0,0,rw,rh);gl.clearColor(.3,.3,.3,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);gl.useProgram(pM.p);gl.uniformMatrix4fv(pM.u.VP,false,cam.vp);gl.uniformMatrix4fv(pM.u.LV,false,LV);gl.uniform3fv(pM.u.eye,cam.eye);gl.uniform3fv(pM.u.L,Ld);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,fb.sd);gl.uniform1i(pM.u.sm,0);go(pM,false);
gl.bindFramebuffer(gl.READ_FRAMEBUFFER,fb.ms);gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER,fb.r);gl.blitFramebuffer(0,0,rw,rh,0,0,rw,rh,gl.COLOR_BUFFER_BIT,gl.NEAREST);gl.blitFramebuffer(0,0,rw,rh,0,0,rw,rh,gl.DEPTH_BUFFER_BIT,gl.NEAREST);
gl.disable(gl.DEPTH_TEST);gl.bindVertexArray(null);gl.bindFramebuffer(gl.FRAMEBUFFER,fb.r2);gl.useProgram(pA.p);gl.bindTexture(gl.TEXTURE_2D,fb.c);gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,fb.d);gl.uniform1i(pA.u.c,0);gl.uniform1i(pA.u.d,1);gl.uniform2f(pA.u.px,1/rw,1/rh);gl.uniform1f(pA.u.th,Math.tan(cam.fov*Math.PI/360));gl.drawArrays(gl.TRIANGLES,0,3);
gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.viewport(0,0,rw,rh);gl.useProgram(pD.p);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,fb.c2);gl.uniform1i(pD.u.c,0);gl.uniform2f(pD.u.px,1/rw,1/rh);gl.uniform1f(pD.u.fz,o.fz||V.l(V.s(cam.eye,cam.tgt)));gl.uniform1f(pD.u.ap,(o.ap??900)*RS);gl.uniform1f(pD.u.sd,(o.sd||0)%97);gl.drawArrays(gl.TRIANGLES,0,3)}
// room
const WALL=lathe([[75,-5],[75,90]],96),PLT=lathe([[0,0],[3,0],[4,6.2],[4.5,6.2],[4.5,7.4],[3.9,7.4],[3.7,6.3],[0,6.3]]);
const BK=[[16,2.2,11],[14.5,2.6,10.4],[13,1.8,9.6]].map(a=>rbox(...a,.25)),BKC=[[.62,.16,.13],[.12,.28,.42],[.85,.62,.22]];
let YB=0;const LEAF=surf(10,14,(a,b)=>{const w=Math.sin(b*Math.PI)*.95;const x=(a-.5)*2;return[x*w,b*6.4-.05*b*b*30,b*b*3.6+Math.abs(x)*w*.45]});
const LMP=lathe([[0,0],[3.4,0],[3.4,.6],[.45,.9],[.4,13],[0,13]]),SHD=lathe([[5.6,11],[3.3,17]]);
const plant=(x,z,s=1)=>{add(PLT,M(T(x,YB,z),SC(s)),{c:[.78,.36,.22],r:.7});for(let i=0;i<15;i++)add(LEAF,M(T(x,6*s+YB,z),R('y',i*2.4),R('x',.15+.055*i),SC(s*(1.15-.02*i))),{c:[.10+.02*(i%3),.34+.04*(i%4),.13],r:.45})};
const books=(x,z,a)=>{let y=0;BK.forEach((b,i)=>{const h=[2.2,2.6,1.8][i];add(b,M(T(x,y+h/2+YB,z),R('y',a+[.1,-.12,.2][i])),{c:BKC[i],r:.55});y+=h})};
const lamp=(x,z)=>{add(LMP,T(x,YB,z),{c:[.8,.58,.28],r:.28,me:1});add(SHD,T(x,YB,z),{c:[1,.78,.48],emis:1.5})};
function room(){add(plane,M(T(0,YB,0),SC(80)),{c:[.62,.37,.19],c2:[.40,.215,.10],t:1,r:.4});add(WALL,T(0,0,0),{c:[.30,.56,.54],t:2,r:.95,ns:1})}
// 2D
const out=document.createElement('canvas');out.width=W;out.height=H;const g=out.getContext('2d');
function rr(x,y,w,h,r){g.beginPath();g.roundRect(x,y,w,h,r)}
function tag(p,dx,dy,s,a,col='#ffd75a'){if(a<=0)return;const q=proj(p),x=q[0]+dx,y=Math.min(1700,q[1]+dy);g.save();g.globalAlpha=a;g.strokeStyle='#fff';g.lineWidth=4;g.beginPath();g.moveTo(...q);g.lineTo(x,y);g.stroke();g.fillStyle=col;g.beginPath();g.arc(q[0],q[1],11,0,7);g.fill();g.lineWidth=4;g.stroke();g.font='600 40px Po';const w=g.measureText(s).width+48;const cx=cl(x,w/2+30,W-w/2-30);g.fillStyle='rgba(20,18,16,.86)';rr(cx-w/2,y-36,w,72,36);g.fill();g.fillStyle='#fff';g.textAlign='center';g.textBaseline='middle';g.fillText(s,cx,y+3);g.restore()}
let WD=[];function mkwords(L,d,G,st){let t=st;const o=[];L.forEach((l,i)=>{const w=l.split(' '),k=w.map(x=>x.length+1.5+(/[।!?]$/.test(x)?4:/,$/.test(x)?2:0)),s=k.reduce((a,b)=>a+b);let c=t;const r=w.map((x,j)=>{const a=c;c+=k[j]/s*d[i];return[x,a]});o.push({a:t,b:t+d[i],w:r});t+=d[i]+G[i]});WD=o;return t}
function caps(t,y0=330){for(const s of WD){if(t<s.a-.04||t>s.b+.15)continue;let n=0;s.w.forEach((w,i)=>{if(w[1]<=t)n=i});const gp=[[]];s.w.forEach((w,i)=>{gp[gp.length-1].push(i);if(gp[gp.length-1].length==5||/[।!?,]$/.test(w[0]))gp.push([])});const G=gp.find(x=>x.includes(n));g.font='700 60px Po';g.textBaseline='middle';g.textAlign='left';const ln=[[]];let w=0;for(const i of G){const l=g.measureText(s.w[i][0]).width;if(w+l>840){ln.push([]);w=0}ln[ln.length-1].push([i,l]);w+=l+17}
ln.forEach((r,j)=>{let x=540-(r.reduce((a,b)=>a+b[1],0)+17*(r.length-1))/2;for(const[i,l]of r){const age=t-s.w[i][1];if(age>-.02){const p=ss(-.02,.12,age);g.save();g.globalAlpha=p;g.translate(x+l/2,y0+j*84+(1-p)*14);g.textAlign='center';g.lineJoin='round';g.lineWidth=13;g.strokeStyle='rgba(25,20,18,.92)';g.shadowColor='rgba(0,0,0,.45)';g.shadowBlur=14;g.strokeText(s.w[i][0],0,0);g.shadowBlur=0;g.fillStyle=i==n?'#ffd34d':'#fff';g.fillText(s.w[i][0],0,0);g.restore()}x+=l+17}});return}}
// camera keys [t,eye,tgt,fov]; cut if same t twice
function camAt(K,t){let i=0;while(i<K.length-2&&t>=K[i+1][0])i++;const a=K[i],b=K[i+1],u=cl((t-a[0])/(b[0]-a[0]||1)),e=b[4]=='lin'?u:u*u*(3-2*u);setcam(V.mix(a[1],b[1],e),V.mix(a[2],b[2],e),mx(a[3],b[3],e)*(window.FOVS||1))}
function finish(t,y0){g.drawImage(cv,0,0,W,H);}

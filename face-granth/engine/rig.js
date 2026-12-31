// Face Granth 3D cartoon rig on top of eng2.js
const P2=Math.PI*2,sn=Math.sin,co=Math.cos,rnd=s=>{const x=Math.sin(s*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const G3=(d,c,s)=>{const x=d[0]-c[0],y=d[1]-c[1],z=d[2]-c[2];return Math.exp(-(x*x+y*y+z*z)/(s*s))};
const ptM=(m,p)=>[m[0]*p[0]+m[4]*p[1]+m[8]*p[2]+m[12],m[1]*p[0]+m[5]*p[1]+m[9]*p[2]+m[13],m[2]*p[0]+m[6]*p[1]+m[10]*p[2]+m[14]];
function HR(d){const low=ss(.12,-1,d[1]),ax=4.4*(1-.16*low),ay=d[1]>0?5.0:5.05,az=4.6*(1-.05*low);let r=1/Math.sqrt((d[0]/ax)**2+(d[1]/ay)**2+(d[2]/az)**2);
for(const s of[-1,1]){r+=.30*G3(d,[s*.5,-.33,.8],.32);r-=.36*G3(d,[s*.36,.03,.93],.21);r+=.11*G3(d,[s*.062,-.235,.97],.06)}
r+=.50*G3(d,[0,-.205,.978],.085)+.13*G3(d,[0,-.06,1],.10)+.24*G3(d,[0,-.90,.44],.24)+.12*G3(d,[0,-.52,.86],.24);return r}
const dirAB=(a,b)=>{const t=b*Math.PI,q=a*P2;return[Math.sin(t)*Math.cos(q),-Math.cos(t),Math.sin(t)*Math.sin(q)]};
let HEAD,HCAP,HLONG,HBUN,FZT;
const fzRaw=(x,y)=>{let a=0,b=8;for(let i=0;i<18;i++){const z=(a+b)/2,l=Math.hypot(x,y,z);l>HR([x/l,y/l,z/l])?b=z:a=z}return(a+b)/2};
const faceZ=(x,y)=>{const u=cl((x+4)/8*80,0,79.99),v=cl((y+5)/8*80,0,79.99),i=u|0,j=v|0,f=u-i,g=v-j;const t=FZT;return mx(mx(t[j*81+i],t[j*81+i+1],f),mx(t[j*81+81+i],t[j*81+82+i],f),g)};
// hair shell: outside the skull where hair is, sunk under the skin elsewhere
const hairM=d=>{const ax=Math.abs(d[0]);const line=.74-.55*ax*ax-1.15*Math.max(0,ax-.5);const front=ss(-.12,.22,d[2]);const m=ss(line-.03,line+.075,d[1]);return mx(1,m,front)};
let HSIDE,LIDU,LIDL,TORSO,LEGM,SHOE,TOR1,EAR,JH,DUPS,DUPN,DUP,PAL,SARI,CYC,FLO,TXPL,PAGE;
const torsoR=y=>{const K=[[2,5.6],[5,5.1],[9,3.9],[11.3,3.35],[13.5,3.75],[15.3,3.95],[16.8,3.75],[17.8,2.9],[18.5,1.75],[19.2,1.3]];let i=0;while(i<K.length-2&&y>K[i+1][0])i++;const p0=K[Math.max(0,i-1)][1],p1=K[i][1],p2=K[i+1][1],p3=K[Math.min(K.length-1,i+2)][1],u=cl((y-K[i][0])/(K[i+1][0]-K[i][0]));return .5*(2*p1+(p2-p0)*u+(2*p0-5*p1+4*p2-p3)*u*u+(3*p1-p0-3*p2+p3)*u*u*u)};
const torsoP=(q,y,k=1)=>{const r=torsoR(y)*k,sh_=1+.16*ss(14.5,17,y)*ss(18.9,17.6,y);return[Math.cos(q)*r*1.1*sh_,y,Math.sin(q)*r*.8]};
function initRig(){
HEAD=surf(150,110,(a,b)=>{const d=dirAB(a,b);return V.m(d,HR(d))},-1);
FZT=new Float32Array(81*81);for(let j=0;j<81;j++)for(let i=0;i<81;i++)FZT[j*81+i]=fzRaw(-4+i*.1,-5+j*.1);
HCAP=surf(220,150,(a,b)=>{const d=dirAB(a,b),m=hairM(d);const part=Math.exp(-((d[0]/.035)**2))*ss(-.2,.35,d[1])*ss(-.45,0,d[2]);const an=Math.atan2(Math.abs(d[0]),d[1]*.7+.75);const g=.035*sn(an*30+d[2]*5)+.018*sn(an*71+d[2]*9);return V.m(d,HR(d)+mx(-.45,.46+g+.22*ss(.1,.9,d[1])-part*.42,m))},-1);
HLONG=surf(200,90,(a,b)=>{const q=a*P2,y=3.6-17.5*b,wv=ss(.3,1,b),w=mx(3.3,6.2,ss(0,.5,b))*(1-.55*ss(.72,1.04,b)),dz=mx(2.6,3.1,ss(0,.4,b))*(1-.45*ss(.75,1.04,b)),k=1+.02*sn(q*22+b*6)+.014*sn(q*47-b*9)+.05*wv*sn(q*7+b*15);const c=b>.99?.15:b<.02?.6:1;return[Math.cos(q)*w*k*c+.35*wv*sn(b*17),y,Math.sin(q)*dz*k*c-2.4-.5*b]},1);
HSIDE=[-1,1].map(s=>surf(26,70,(a,b)=>{const q=a*P2,y=3.4-15.6*b,w=mx(.35,1.45,ss(.02,.5,b))*(1-.9*ss(.62,1,b)),k=1+.09*sn(q*7+b*4);const cx=s*(3.75+1.05*ss(0,.42,b)-.9*ss(.5,1,b)+.34*sn(b*9)*ss(.2,.5,b)),cz=mx(-.3,3.8,ss(.2,.65,b))+.25*sn(b*9);return[cx+Math.cos(q)*w*k*(b<.01?.2:1),y,cz+Math.sin(q)*w*.72*k*(b<.01?.2:1)]},1));
HBUN=surf(80,50,(a,b)=>{const d=dirAB(a,b);return V.m(d,2.5+.09*sn(Math.atan2(d[1],d[0])*3+d[2]*13))},-1);
LIDU=surf(40,16,(a,b)=>{const t=b*Math.PI/2,q=a*P2;return[Math.cos(t)*Math.cos(q),Math.sin(t),Math.cos(t)*Math.sin(q)]},-1);
LIDL=surf(40,16,(a,b)=>{const t=b*Math.PI/2,q=a*P2;return[Math.cos(t)*Math.cos(q),-Math.sin(t),Math.cos(t)*Math.sin(q)]},1);
TORSO=surf(72,60,(a,b)=>{const y=2+17.2*b,q=a*P2,f=1+.028*sn(q*11)*ss(10.5,3,y);return torsoP(q,y,f)},-1);
SARI=surf(90,60,(a,b)=>{const y=.3+18.9*b,q=a*P2,f=1+.045*sn(q*17)*ss(10.5,2,y);return y<2?torsoP(q,2,f*1.01).map((v,i)=>i==1?y:v):torsoP(q,y,f)},-1);
// dupatta/pallu hugging the torso, shoulder to hip
DUPS=[-1,1].map(s=>surf(22,70,(a,b)=>{const y=mx(17.6,s<0?6.4:7.6,b),q=Math.PI/2-s*mx(.98,.80,ss(0,.6,b))+(a-.5)*mx(.42,.56,ss(0,.45,b));return torsoP(q,y,1.075+.022*sn(a*25+b*2)+.03*Math.sin(Math.PI*a))},s<0?-1:-1));
DUPN=surf(60,12,(a,b)=>{const q=Math.PI*.5-.98+(-a)*(P2-1.96),f=b*P2;const r=2.55+.42*Math.cos(f);return[Math.cos(q)*r*1.12,18.05+.42*Math.sin(f)+.25*Math.sin(a*Math.PI),Math.sin(q)*r*.86]},1);
DUP=surf(24,80,(a,b)=>{const u=b,y=mx(17.2,6.4,u),q=mx(2.25,.55,ss(0,1,u))+(a-.5)*mx(.5,.62,u);return torsoP(q,y+(a-.5)*3.0*ss(0,.5,u),1.09+.022*sn(a*25)+.03*Math.sin(Math.PI*a))},-1);
PAL=surf(18,60,(a,b)=>{const y=mx(17.2,3,b),q=mx(2.25,4.0,ss(0,.3,b))+(a-.5)*.7;return torsoP(q,y,1.09+.025*sn(a*25))},1);
TOR1=torus(.16);SHOE=egg;EAR=sph;JH=lathe([[0,0],[.28,0],[.34,-.12],[.62,-.75],[.66,-.9],[0,-.9]],24);
CYC=lathe([[95,-30],[95,120]],64);FLO=plane;TXPL=surf(1,1,(a,b)=>[a*2-1,b*2-1,0],1);
PAGE=surf(30,2,(a,b)=>[a,.13*sn(a*Math.PI*.92)+.05*(1-a),-b],1)}
// canvas textures
const TX={};function txc(k,w,h,f){if(TX[k])return TX[k];const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const x=gl.createTexture();gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,x);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,true);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,c);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);gl.activeTexture(gl.TEXTURE0);return TX[k]=x}
let TMP=[];const tmp=m=>(TMP.push(m),m);
const LK={
 host:{sk:[.60,.315,.175],hair:[.045,.022,.016],top:[.035,.30,.17],dup:[.92,.56,.10],lip:[.62,.12,.11],long:1},
 dadi:{sk:[.56,.30,.17],hair:[.62,.60,.58],top:[.62,.05,.07],dup:[.93,.80,.55],lip:[.50,.13,.11],bun:1,gls:1,sari:1,w:1.12,old:1},
 a:{sk:[.27,.125,.07],hair:[.02,.012,.01],top:[.93,.50,.06],dup:[.10,.42,.26],lip:[.42,.07,.08],bun:1},
 b:{sk:[.80,.50,.33],hair:[.09,.035,.018],top:[.62,.07,.20],dup:[.95,.72,.30],lip:[.70,.18,.17],long:1}};
function ik(S,H,l1,l2,hint){let d=V.s(H,S),D=V.l(d);const m=(l1+l2)*.995;if(D>m){H=V.a(S,V.m(d,m/D));d=V.s(H,S);D=m}const n=V.n(d),x=(l1*l1-l2*l2+D*D)/(2*D),h=Math.sqrt(Math.max(0,l1*l1-x*x));let p=V.s(hint,V.m(n,V.d(hint,n)));p=V.n(p);return[V.a(V.a(S,V.m(n,x)),V.m(p,h)),H]}
const seg=(B,a,b,r,o,m=limb)=>add(m,M(B,along(a,b,r)),o);
function hand(B,W,dir,nrm,s,curl,L,stain){const y=V.n(dir);let z=V.n(V.s(nrm,V.m(y,V.d(nrm,y))));const x=V.x(y,z),P=(a,b,c)=>V.a(W,V.a(V.a(V.m(x,a),V.m(y,b)),V.m(z,c)));const o={c:stain?V.mix(L.sk,[.95,.55,.03],stain):L.sk,t:20,r:.52};
add(sph,M(B,basis(V.m(x,.84),V.m(y,.98),V.m(z,.44),P(0,.75,0))),o);
for(let i=0;i<4;i++){const c=Array.isArray(curl)?curl[i]:curl,X0=(i-1.5)*.42,l=[1.5,1.78,1.68,1.32][i],f=(i-1.5)*.13*(1-c);const pt=u=>{const n=8,k=Math.max(1,Math.round(u*n));let y0=0,z0=0;for(let j=0;j<k;j++){const v=(j+.5)/n*u*n/k,a=.12+c*3.3*v*(1.25-.25*v);y0+=co(a)*l*u/k;z0+=sn(a)*l*u/k}return P(X0+f*l*u*1.2,1.25+y0,z0+.02)};add(tmp(tube(pt,u=>.275*(1-.22*u)*Math.sqrt(Math.max(.0004,1-Math.pow(u,9))),14,9)),B,o)}
const c=Array.isArray(curl)?curl[4]??curl[0]:curl,t0=P(-s*.5,.35,.05),t1=P(-s*mx(1.45,1.15,c),.95,mx(.15,.7,c)),t2=P(-s*mx(1.62,.25,c),mx(1.95,1.5,c),mx(.3,1.0,c));add(tmp(tube(u=>V.a(V.a(V.m(t0,(1-u)*(1-u)),V.m(t1,2*u*(1-u))),V.m(t2,u*u)),u=>.34*(1-.28*u)*Math.sqrt(Math.max(.0004,1-Math.pow(u,9))),14,9)),B,o);
return P}
// o: x,z,ry,s, head:[pitch,yaw,roll], m mouth, sm smile, br brow raise, bt brow tilt, op eye open, lk look, hl/hr {p,dir,n,c}, paste, red, bob
function girl(k,t,o={}){const L=LK[k],s=o.s||1,w=L.w||1,b=o.bob??.12*sn(t*2.4+(k=='dadi'?1:0));const B=M(T(o.x||0,o.y||0,o.z||0),R('y',o.ry||0),SC(s));const BB=M(B,T(0,b,0),R('z',(o.lean||0)+.012*sn(t*1.7)),SC(w,1,w));
const cloth={c:L.top,c2:[.95,.62,.16],r:.72,t:23};
if(L.sari){add(SARI,BB,{...cloth,t:25})}else{for(const q of[-1,1]){seg(B,[q*1.5,7,0],[q*1.5,.8,0],1.05,{c:L.dup,r:.7});add(egg,M(B,T(q*1.5,.45,.7),SC(.95,.55,1.7)),{c:[.75,.45,.12],r:.4,me:.6})}add(TORSO,BB,cloth)}
{const dm={c:L.dup,c2:L.sari?[.8,.05,.05]:[1,.80,.34],r:.6,t:26};if(L.sari){add(DUP,BB,dm);add(PAL,BB,{...dm,ns:1})}else{for(const d of DUPS)add(d,BB,dm);add(DUPN,BB,{c:L.dup,r:.6})}}
seg(BB,[0,17.2,.1],[0,21.4,.2],1.22,{c:V.m(L.sk,.93),t:20,r:.55},cyl);
add(TOR1,M(BB,T(0,18.75,.35),R('x',.22),SC(1.42,.8,1.36)),{c:[.95,.62,.18],r:.22,me:1});for(let i=-3;i<=3;i++){const q=Math.PI/2+i*.2;add(sph,M(BB,T(Math.cos(q)*1.5,18.35-.12*(3-Math.abs(i)),Math.sin(q)*1.5+.45),SC(i?.15:.24)),{c:i?[.95,.62,.18]:[.75,.04,.06],r:.2,me:i?1:.2})}
// arms
for(const q of[-1,1]){const h=(q<0?o.hl:o.hr)||{p:[q*5.6,8.6,1.6],dir:[q*.1,-1,.15],n:[-q,0,.1],c:.35};const S=[q*3.95*w,16.7+b,0],[E,H]=ik(S,h.p,5.1,5.2,h.h||[q*.8,-.8,-.45]);const C=V.s(V.m(E,1.42),V.m(V.a(S,H),.21)),f=u=>V.a(V.a(V.m(S,(1-u)*(1-u)),V.m(C,2*u*(1-u))),V.m(H,u*u));
add(tmp(tube(u=>f(u*.6),u=>mx(1.35,1.02,u)*(u>.96?1.09:1),26,18)),B,{...cloth,t:27});add(sph,M(B,T(...S),SC(1.36,1.32,1.32)),{ns:1,...cloth,t:0});add(tmp(tube(u=>f(.55+u*.45),u=>mx(.78,.56,u),16,14)),B,{c:o.stain?V.mix(L.sk,[.95,.55,.03],o.stain*.5):L.sk,t:20,r:.52});
for(let i=0;i<3;i++){const u=.88+.035*i,p=f(u),d=V.n(V.s(f(u+.02),f(u-.02)));add(TOR1,M(B,along(V.s(p,V.m(d,.1)),V.a(p,V.m(d,.1)),.74)),{c:i==1?[.05,.38,.22]:[.95,.62,.18],r:.22,me:i==1?.2:1})}
const Pn=hand(B,H,h.dir,h.n,q,h.c??.2,L,o.stain);if(h.hold)h.hold(B,Pn,H)}
// head
const hd=o.head||[0,0,0],H=M(B,T(0,24.3+b,.45),R('z',hd[2]+.02*sn(t*1.3)),R('y',hd[1]),R('x',hd[0]+.02*sn(t*2.1)),SC(.92));
const skin={c:L.sk,t:20,r:.5,c2:[o.paste||0,o.red||0,o.tint||0]};add(HEAD,H,skin);
for(const q of[-1,1]){add(sph,M(H,T(q*4.36,-.35,-.2),R('z',-q*.2),SC(.42,1.05,.72)),{c:L.sk,t:20,r:.5});add(sph,M(H,T(q*4.5,-1.45,.25),SC(.24)),{c:[.95,.62,.18],r:.2,me:1});add(JH,M(H,T(q*4.52,-1.65,.25),R('x',.25*sn(t*4+q)),SC(.86)),{c:[.95,.62,.18],r:.2,me:1,ns:1})}
const hc={c:L.hair,r:.38,t:22};add(HCAP,H,hc);if(L.long){const hm=M(B,T(0,24.3+b,.45),R('z',(hd[2]||0)*.55+.02*sn(t*1.6)),R('y',hd[1]*.7),SC(.92));add(HLONG,hm,hc);HSIDE.forEach((h,i)=>add(h,M(hm,R('z',.025*sn(t*1.9+i*2))),hc))}if(L.bun){add(HBUN,M(H,T(0,2.7,-5.1),SC(1.05)),hc);add(TOR1,M(H,T(0,2.4,-3.7),R('x',1.4),SC(2.1)),{c:L.old?[.95,.93,.85]:[.98,.55,.1],r:.6})}
// eyes
const bl0=((t*.31+(k.length*.37))%1),blink=bl0<.045?Math.sin(bl0/.045*Math.PI):0,op=(o.op??1)*(1-blink),lk=o.lk||[0,0],sm=o.sm??.6;
for(const q of[-1,1]){const er=1.2,ex=q*1.66,ey=.2,ez=faceZ(ex,ey)-.70;const E=M(H,T(ex,ey,ez),SC(er));add(sph,M(E,R('y',lk[0]*.45),R('x',-lk[1]*.4)),{c:[.085,.034,.015],t:21,r:.12,c2:[o.pup||1,0,0]});add(sph,M(E,T(-.3,.4,.88),SC(.115)),{c:[1,1,1],emis:2.6});add(sph,M(E,T(.26,-.22,.97),SC(.05)),{c:[1,1,1],emis:1.6});
const lid={c:V.mix(V.m(L.sk,.92),[.95,.6,.05],o.paste?0:0),t:20,r:.5};const th=mx(-.42,mx(.70,1.05,cl(op-1)*2),cl(op));add(LIDU,M(E,R('z',-q*.1),R('x',-th),SC(1.06)),lid);add(LIDL,M(E,R('x',.84-.24*sm*(op>.2?1:.4)),SC(1.035)),lid);
add(tmp(tube(u=>{const a=mx(.22,Math.PI-.22,u);return[Math.cos(a)*1.1,.02+.05*Math.sin(u*Math.PI),Math.sin(a)*1.1]},u=>.11*Math.sin(Math.PI*cl(u,.05,.95))+.012,30,8)),M(E,R('z',-q*.1),R('x',-th)),{c:[.02,.01,.01],r:.5});
add(tmp(tube(u=>{const a0=.42,a=q>0?a0-.30*u:Math.PI-a0+.30*u,k=1.09+.20*u*u;return[Math.cos(a)*k,.04+.40*u*u,Math.sin(a)*k]},u=>.12*(1-u)+.012,12,7)),M(E,R('z',-q*.1),R('x',-th)),{c:[.02,.01,.01],r:.5});
for(let i=0;i<4;i++){const a=q>0?.62+i*.24:Math.PI-.62-i*.24,p=[Math.cos(a)*1.09,.04,Math.sin(a)*1.09];add(tmp(tube(u=>[p[0]*(1+.13*u),p[1]+.26*u*u,p[2]*(1+.13*u)],u=>.05*(1-u)+.006,5,5)),M(E,R('z',-q*.1),R('x',-th)),{c:[.02,.01,.01],r:.5,ns:1})}
const br=o.br||0,bt=o.bt||0;add(tmp(tube(u=>{const x=q*mx(.72,2.85,u),y=2.02+.42*br+.36*sn(u*2.5)-.16*u+bt*(u-.5)*1.1;return[x,y,faceZ(x,y)+.02]},u=>.155*Math.pow(Math.sin(Math.PI*cl(.16+u*.82,0,1)),.7)+.012,26,8)),H,{c:V.m(L.hair,L.old?.85:1.2),r:.8});
if(L.gls){add(tmp(torus(.055)),M(H,T(q*1.72,.05,faceZ(q*1.72,.1)+1.0),R('y',q*.22),R('x',Math.PI/2),SC(1.62)),{c:[.85,.55,.16],r:.22,me:1})}}
if(L.gls)seg(H,[-.28,.35,5.75],[.28,.35,5.75],.09,{c:[.85,.55,.16],r:.22,me:1});
if(!o.paste)add(sph,M(H,T(0,1.75,faceZ(0,1.75)-.01),SC(.2,.2,.09)),{c:[.75,.03,.04],r:.4});
add(sph,M(H,T(.44,-1.22,faceZ(.44,-1.22)+.03),SC(.085)),{c:[1,.75,.3],r:.12,me:1});
// mouth
const m=cl(o.m||0),wd=mx(.92,1.30,sm)*(1-.25*m*(1-sm))*(o.mw||1),h=.04+1.18*m,yc=-2.36+.08*m,U=u=>yc+.42*sm*u*u-(.05*Math.exp(-u*u*30))+(sm<0?.5*sm*u*u:0),D=u=>U(u)-h*Math.pow(Math.max(0,1-u*u),.6);
const on=(x,y,z)=>[x,y,faceZ(x,y)+z];
add(tmp(surf(34,10,(a,b)=>{const u=a*2-1;return on(u*wd,mx(D(u),U(u),b),.05)},1)),H,{c:[.10,.012,.015],r:.6});
if(m>.1){add(tmp(surf(30,8,(a,b)=>{const u=(a*2-1)*.9;return on(u*wd,mx(Math.max(D(u)+.03,U(u)-.40),U(u),b),.17)},1)),H,{c:[.95,.93,.88],r:.25});add(tmp(surf(24,8,(a,b)=>{const u=(a*2-1)*.6;return on(u*wd,mx(D(u),D(u)+h*.36*Math.sqrt(Math.max(0,1-(a*2-1)**2)),b),.13)},1)),H,{c:[.72,.16,.16],r:.4})}
add(tmp(tube(u=>{const v=u*2-1,x=v*wd*1.02;return on(x,U(v)+.05,.02)},u=>.045+.115*Math.pow(Math.sin(Math.PI*cl(u,.02,.98)),.6),32,9)),H,{c:L.lip,r:.34});
add(tmp(tube(u=>{const v=u*2-1,x=v*wd*1.02;return on(x,D(v)-.07,.02)},u=>.045+.15*Math.pow(Math.sin(Math.PI*cl(u,.02,.98)),.7),32,9)),H,{c:L.lip,r:.3});
return{B,H}}
// world
let BGC=[[.015,.13,.085],[.10,.42,.27]];
function world(c=BGC,fl){add(CYC,T(0,0,0),{c:c[0],c2:c[1],t:24,emis:1.75,ns:1});add(FLO,M(T(0,0,0),SC(95)),{c:fl||V.mix(c[0],[.42,.20,.09],.7),c2:V.mix(c[0],[.24,.10,.04],.7),t:1,r:.35})}
function halo(t,x,y,z,r,a=1){const gd={c:[.98,.66,.20],r:.24,me:1};add(tmp(torus(.032)),M(T(x,y,z),R('x',Math.PI/2),SC(r*a)),gd);for(let i=0;i<16;i++){const q=i/16*P2+t*.12,l=i%2?.16:.28;seg(M(T(x,y,z),SC(r*a)),[co(q)*1.14,sn(q)*1.14,0],[co(q)*(1.14+l),sn(q)*(1.14+l),0],.034,gd)}}
function bowl(m,t,fill=1){add(BOWL,m,{c:[.85,.50,.17],r:.26,me:1});add(MOUND,m,{c:[.93,.52,.02],c2:[.80,.36,.01],t:5,r:.95})}
let BOWL,MOUND,TUBE_;function initProps(){BOWL=lathe([[0,0],[1.5,0],[1.6,.35],[2.6,1.2],[3.2,2.6],[3.45,2.7],[3.45,2.95],[3.1,2.95],[2.5,1.4],[0,.8]],64);MOUND=surf(48,20,(a,b)=>{const r=b*3.0,q=a*P2;return[co(q)*r,2.5+1.7*Math.pow(1-b,1.2)+.08*sn(q*5+b*9),sn(q)*r]},1);
TUBE_=surf(64,40,(a,b)=>{const q=a*P2,y=b*11,f=ss(.05,1,b),w=mx(2.3,2.9,f),d=mx(2.3,.16,f);return[Math.cos(q)*w,y,Math.sin(q)*d]},-1)}
function powder(t,x,y,z,n,sp=1){for(let i=0;i<n;i++){const u=(rnd(i)+t*(.25+.3*rnd(i*3))*sp)%1,q=rnd(i*7)*P2+t*.5,r=1+u*7*rnd(i*5);add(sph,M(T(x+co(q)*r,y+u*9-3*u*u,z+sn(q)*r),SC((.05+.16*rnd(i*9))*(1-u*.6))),{c:[.98,.60,.04],r:.9})}}
// open granth. an: half angle from flat (1.5 closed .. .12 open)
function granth(m,an,lt,rt){for(const q of[-1,1]){const A=M(m,R('z',q*an));add(rbox1('cov',8.9,.32,11.6,.14),M(A,T(q*4.45,-.18,0)),{c:[.03,.24,.14],r:.5});add(rbox1('rim',8.7,.8,11.1,.1),M(A,T(q*4.3,.35,0)),{c:[.90,.80,.60],c2:[.6,.45,.25],r:.9});for(const e of[-1,1])add(rbox1('crn',1.3,.42,1.3,.1),M(A,T(q*8.3,-.18,e*5.2)),{c:[.95,.62,.18],r:.22,me:1});
const K=M(A,T(0,.78,5.45),SC(8.5,8.5,10.9));add(q>0?PAGE:PAGEL,K,{c:[1,.95,.85],t:30,tex:q>0?rt:lt,r:.85})}seg(m,[0,-.1,-5.8],[0,-.1,5.8],.5,{c:[.95,.62,.18],r:.22,me:1})}
let PAGEL;const RB={};const rbox1=(k,...a)=>RB[k]||(RB[k]=rbox(...a));
function initAll(){initRig();initProps();PAGEL=surf(30,2,(a,b)=>[a-1,.13*sn((1-a)*Math.PI*.92)+.05*a,-b],1)}
// 2D
let X=g;const lg2=(x0,y0,x1,y1,...c)=>{const q=X.createLinearGradient(x0,y0,x1,y1);c.forEach((k,i)=>q.addColorStop(i/(c.length-1),k));return q};
const pop=(t,a,d=.26)=>{const u=cl((t-a)/d);return u<=0?0:u>=1?1:1+2.4*(u-1)**3+1.4*(u-1)**2};
function big(s,x,y,z,col,a,rot=0,ink='#062a1c'){if(a<=0)return;X.save();X.globalAlpha=Math.min(1,a*1.4);X.translate(x,y);X.rotate(rot);const q=1+.55*(1-Math.min(1,a));X.scale(q,q);X.font=`700 ${z}px Po`;const wd=X.measureText(s).width;if(wd>960){X.scale(960/wd,960/wd)}X.textAlign='center';X.textBaseline='middle';X.lineJoin='round';X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=24;X.lineWidth=z*.2;X.strokeStyle=ink;X.strokeText(s,0,0);X.shadowBlur=0;X.fillStyle=col=='#fff'?'#fff':lg2(0,-z*.5,0,z*.5,'#fff3b8',col);X.fillText(s,0,0);X.restore()}
function chip(s,x,y,a,z=38){if(a<=0)return;X.save();X.globalAlpha=Math.min(1,a);X.font=`600 ${z}px Po`;const w=X.measureText(s).width+52;X.fillStyle='rgba(4,30,20,.82)';X.beginPath();X.roundRect(x-w/2,y-z*.85,w,z*1.7,z*.85);X.fill();X.lineWidth=3;X.strokeStyle='#f3c04a';X.stroke();X.fillStyle='#fff';X.textAlign='center';X.textBaseline='middle';X.fillText(s,x,y+3);X.restore()}
function stamp(s,x,y,z,col,a,rot){if(a<=0)return;const q=a<1?1+1.6*(1-a):1;X.save();X.translate(x,y);X.rotate(rot);X.scale(q,q);X.globalAlpha=Math.min(1,a*1.3);X.font=`700 ${z}px Po`;const w=X.measureText(s).width+110,h=z*1.45;X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=36;X.shadowOffsetY=14;X.fillStyle='#fff8e6';X.beginPath();X.roundRect(-w/2,-h/2,w,h,34);X.fill();X.shadowColor='transparent';X.lineWidth=16;X.strokeStyle=col;X.stroke();X.lineWidth=5;X.beginPath();X.roundRect(-w/2+22,-h/2+22,w-44,h-44,20);X.stroke();X.fillStyle=col;X.textAlign='center';X.textBaseline='middle';X.fillText(s,0,z*.05);X.restore()}

let JAR,SHELFM;const iA0=initAll;initAll=()=>{iA0();JAR=lathe([[0,0],[1,0],[1.05,.2],[1.05,1.9],[.8,2.2],[.8,2.45],[0,2.45]],32)};
function decor(t,o={}){const wd={c:[.30,.13,.05],c2:[.20,.085,.03],r:.6};
for(const q of[-1,1])for(let j=0;j<3;j++){const y=13+j*8.4,x=q*(15.5+j*.4);add(rbox1('shf',13,.7,5,.12),T(x,y,-20),wd);for(let i=0;i<4;i++){const k=(i*3+j*5+(q>0?7:0)),xx=x-4.6+i*3.05,h=1+.5*rnd(k);if((i+j)%3==2){for(let n=0;n<3;n++)add(rbox1('bk',.8,4.4,3,.1),M(T(xx-.9+n*.9,y+2.5,-20),R('z',n==2?-.12:0)),{c:[[.55,.09,.07],[.04,.28,.2],[.85,.52,.12]][(n+k)%3],r:.6})}else{add(JAR,M(T(xx,y+.35,-20),SC(1.15,h*1.15,1.15)),{c:[[.80,.45,.10],[.75,.22,.08],[.16,.40,.20],[.86,.74,.52]][k%4],r:.25});add(cyl,M(T(xx,y+.35+2.6*h*1.15,-20),SC(1,.28,1)),{c:[.85,.55,.18],r:.25,me:1})}}}
YB=0;for(const q of[-1,1])plant(q*17.5,-9,1.35);
for(let i=0;i<22;i++){const u=i/21,x=-24+48*u,y=38.5-3.2*Math.sin(((u*3)%1)*Math.PI);}
for(let i=0;i<22;i++){const u=i/21,x=-24+48*u,y=38.5-3.2*Math.sin(((u*3)%1)*Math.PI);tw(x,y,t,i)}}
function tw(x,y,t,i){add(sph,M(T(x,y,-16.6),SC(.17+.05*sn(t*3+i*1.7))),{c:[1,.62,.2],emis:6,ns:1})}

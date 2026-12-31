// ---- depth, impact and mood: applied to every story ----
let ORB=0,CUR=null,PAX=0;
const EVIL=new Set([KAL,RKB,HIR,ASR,RAJD,JRA,7]);
const shake=t=>{const E=window.EV0||(window.EV0=(window.EV?window.EV():{}).boom||[]);let a=0;for(const b of E){const d=t-b;if(d>=0&&d<.6)a=Math.max(a,Math.exp(-d*8))}return a};
// backgrounds sit deeper than people, so they slide the other way when the camera moves
const deep=f=>(...a)=>{X.save();X.translate(540,960);X.scale(1.07,1.07);X.translate(-540-ORB*30+PAX*.45,-960);f(...a);X.restore()};
palace=deep(palace);cave=deep(cave);rside=deep(rside);space=deep(space);kailash_=deep(kailash_);forest_=deep(forest_);heaven_=deep(heaven_);battle_=deep(battle_);storm_=deep(storm_);
const embers=(x,y,t,a)=>{for(let i=0;i<22;i++){const q=(t*(.5+.4*rnd(i))+rnd(i*3))%1;X.save();X.globalAlpha=a*(1-q);X.fillStyle=['#ffd24a','#ff7a2a','#ff3a1a'][i%3];const s=7*(1-q*.6);X.translate(x+(rnd(i*5)-.5)*620+30*sn(t*3+i),y-q*900);X.rotate(t*4+i);X.fillRect(-s/2,-s/2,s,s);X.restore()}};
const motes=(x,y,t,a)=>{for(let i=0;i<20;i++){const q=(t*(.18+.14*rnd(i))+rnd(i*3))%1;glow(x+co(i*1.9+t*.4)*(150+rnd(i)*230),y+260-q*760,20+rnd(i*5)*16,'rgba(255,232,160,1)',a*sn(q*Math.PI)*.9)}};
const man0=man;man=function(k,x,y,s,t,o={}){const big=s>=1.4&&!o.raw;let a=0;if(CUR&&big){const d=Math.abs(x-CUR.x);if(d<150)a=CUR.a}
 const x2=x+(big||s>1.2?ORB*26*(s-1.1):-ORB*10);
 if(a>.02&&EVIL.has(k)){glow(x2,1080,760,'rgba(255,40,10,1)',.5*a);embers(x2,1750,t,a)}
 else if(a>.02&&CH[k].god){glow(x2,1000,700,CH[k].shiv?'rgba(170,220,255,1)':'rgba(255,225,130,1)',.5*a);motes(x2,1050,t,a)}
 const dim=big&&CUR&&CUR.a>.02&&!a&&CUR.n>1?CUR.a*.24:0;
 const br=1+.03*a;const oo=EVIL.has(k)&&a>.2?{...o,lit:'255,80,30'}:o;
 if(dim){X.save();X.filter=`brightness(${1-dim})`}
 if(big&&a>.01){X.save();X.translate(x2,1500);X.scale(br,br);X.translate(-x2,-1500);man0(k,x2,y,s,t,oo);X.restore()}else man0(k,x2,y,s,t,oo);
 if(dim)X.restore()};
const dcam0=dcam;dcam=(t,u,S,fn,z0=1,z1=1.07,y=1010)=>{ORB=sn(t*.62);let x=540;CUR={x:0,a:0,n:S.length};PAX=0;for(const[i,px]of S){const q=SG[i],a=ss(q[1]+OFF-.12,q[1]+OFF+.2,t)*(1-ss(q[2]+OFF+.05,q[2]+OFF+.35,t));if(a>CUR.a)CUR={x:px,a,n:S.length};PAX+=(px-540)*.3*a}
 const k=shake(t)*15,j=1-ss(0,.38,u);X.save();X.translate(540+k*sn(t*71),960+k*co(t*63));X.scale(1+.16*j*j,1+.16*j*j);X.rotate(.012*ORB*.5+.03*j*j);X.translate(-540,-960);dcam0(t,u,S,fn,z0,z1,y);X.restore();CUR=null;PAX=0};
const camz0=camz;let INC=0;camz=function(z,x,y,f){if(INC)return camz0(z,x,y,f);const T=window.TNOW||0,k=shake(T)*15;ORB=sn(T*.62);INC=1;X.save();X.translate(k*sn(T*71),k*co(T*63));try{camz0(z,x,y,f)}finally{X.restore();INC=0}};

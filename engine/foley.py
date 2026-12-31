# film foley: every visible thing gets its own sound, placed left/right. cues: [kind, start s, length s, gain, pan -1..1]
import re as _re
FL=np.zeros(N);FR=np.zeros(N);_g=np.random.default_rng(11)
def put(s,t,g,p=0,wide=0):
    i=max(0,int(t*sr));s=s[:max(0,N-i)];a=(p+1)*np.pi/4
    if len(s)==0:return
    FL[i:i+len(s)]+=s*g*np.cos(a)*1.3
    k=int(wide*sr);j=i+k;q=s[:max(0,N-j)];FR[j:j+len(q)]+=q*g*np.sin(a)*1.3
nz=lambda l:_g.normal(0,1,int(l*sr))
def bpn(l,a,b):z=nz(l);z=lp(z,b)-lp(z,a);return z/(np.abs(z).max()+1e-9)
def fade(z,a=.3,b=.4):q=np.arange(len(z))/sr;l=len(z)/sr;return z*np.minimum(1,q/a)*np.minimum(1,np.maximum(0,(l-q)/b))
def _slow(l,f0,lo=.4):q=U(l);return lo+(1-lo)*(.5+.5*np.sin(2*np.pi*f0*q+1.3*np.sin(2*np.pi*f0*.37*q)))
def f_wind(t,l,g,p):
    for s_ in(-1,1):z=bpn(l,130,620)*_slow(l,.21+.05*s_,.35)+.35*bpn(l,700,1700)*_slow(l,.33+.04*s_,.05);put(fade(z,.5,.6),t,g*.7,s_*.8)
def f_rain(t,l,g,p):
    for s_ in(-1,1):put(fade(bpn(l,1500,9000)*.55+bpn(l,300,1100)*.25,.4,.5),t,g,s_*.85)
    for _ in range(int(l*34)):q=U(.045);f=_g.uniform(1500,4200);put(np.sin(2*np.pi*(f*q-9000*q*q))*np.exp(-q*110),t+_g.uniform(0,l),g*_g.uniform(.25,.9),_g.uniform(-1,1))
def f_fire(t,l,g,p):
    for s_ in(-1,1):put(fade(bpn(l,50,360)*_slow(l,1.7+.3*s_,.55)*1.1+bpn(l,500,2300)*_slow(l,3.1+s_*.4,.3)*.35,.25,.5),t,g,np.clip(p+s_*.5,-1,1))
    for _ in range(int(l*13)):
        d=_g.uniform(.008,.05);z=nz(d);z=z-lp(z,1300);q=U(d)[:len(z)];put(z[:len(q)]*np.exp(-q*_g.uniform(70,260)),t+_g.uniform(0,l),g*_g.uniform(.25,1.0),np.clip(p+_g.uniform(-.6,.6),-1,1))
def f_cheep(t,l,g,p):
    for _ in range(int(l*15)):
        d=_g.uniform(.05,.10);q=U(d);f=_g.uniform(3300,5200);put(np.sin(2*np.pi*(f*q+_g.choice([-1,1])*9000*q*q))*np.sin(np.pi*q/d),t+_g.uniform(0,l),g*_g.uniform(.2,.8),np.clip(p+_g.uniform(-.4,.4),-1,1))
def f_birds(t,l,g,p):
    k=t
    while k<t+l-.6:
        f=_g.uniform(2200,3800);pn=_g.uniform(-.95,.95);gg=g*_g.uniform(.3,.9)
        for j in range(_g.integers(2,6)):q=U(.11);put(np.sin(2*np.pi*(f*(1+.06*j)*q+900*np.sin(2*np.pi*9*q)/60))*np.sin(np.pi*q/.11),k+j*.14,gg,pn)
        k+=_g.uniform(.5,1.4)
def f_crick(t,l,g,p):
    for f,pn,r_ in((4150,-.7,.62),(4480,.75,.81)):
        k=t+_g.uniform(0,.3)
        while k<t+l-.4:q=U(.32);put(np.sin(2*np.pi*f*q)*(np.sin(2*np.pi*29*q)>0)*np.sin(np.pi*q/.32),k,g*.5,pn);k+=r_
def f_step(t,l,g,p):
    k=t;i=0
    while k<t+l:z=bpn(.16,70,900);q=U(.16);put(z*np.exp(-q*30)+np.sin(2*np.pi*78*q)*np.exp(-q*34)*.7,k,g,p*(1-(k-t)/max(l,.1)*.6));z=bpn(.12,1400,5200);put(z*np.exp(-U(.12)*38)*.4,k+.03,g,p);k+=.44;i+=1
def f_flap(t,l,g,p):
    k=t
    while k<t+l:q=U(.10);z=bpn(.10,200,1500);put(z*np.sin(np.pi*q/.10)**2,k,g*(1-.75*(k-t)/l),np.clip(p-(k-t)/l*.8,-1,1));k+=.105
def f_bow(t,l,g,p):
    q=U(.32);put(bpn(.32,250,1100)*(np.sin(2*np.pi*31*q)>.2)*q/.32,t-.34,g*.4,p);q=U(.7);put(sum(np.sin(2*np.pi*132*k_*q)/k_ for k_ in range(1,9))*np.exp(-q*10),t,g*.6,p);q=U(.45);put(bpn(.45,1200,6000)*np.sin(np.pi*np.minimum(1,q/.45))**2,t+.02,g*.9,p+.3)
def f_thud(t,l,g,p):q=U(.3);put(np.sin(2*np.pi*(120*q+4*(1-np.exp(-q*40))))*np.exp(-q*20)+bpn(.3,600,3000)*np.exp(-q*40)*.6,t,g,p)
def f_creak(t,l,g,p):
    q=U(l);f=310+70*np.sin(2*np.pi*.45*q);z=np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))*(.4+.6*np.abs(np.sin(2*np.pi*13*q+3*np.sin(q*3))));put(fade(lp(z,1500)*np.sin(np.pi*q/l),.1,.2),t,g*.4,p)
    for f_ in(1210,1975,2890):put(np.sin(2*np.pi*f_*q)*np.exp(-q*3.2),t,g*.12,p)
def f_coin(t,l,g,p):
    k=t
    while k<t+l:
        q=U(.45);f=_g.uniform(2300,3400);put(sum(np.sin(2*np.pi*f*m_*q)*np.exp(-q*d_) for m_,d_ in((1,13),(1.48,18),(2.11,25))),k,g*_g.uniform(.3,.7),np.clip(p+_g.uniform(-.2,.2),-1,1));k+=_g.uniform(.09,.17)
def f_puff(t,l,g,p):
    k=t
    while k<t+l:d=.16;put(bpn(d,400,3200)*np.sin(np.pi*U(d)[:int(d*sr)]/d)**2,k,g*_g.uniform(.3,.8),_g.uniform(-.9,.9));k+=.085
def f_heart(t,l,g,p):
    k=t
    while k<t+l:
        for o_,a_ in((0,1),(.23,.7)):q=U(.28);put(np.sin(2*np.pi*(47*q+2.4*(1-np.exp(-q*30))))*np.exp(-q*17),k+o_,g*a_,0)
        k+=.98
def f_thunder(t,l,g,p):
    q=U(3.2);z=lp(nz(3.2),170);z/=abs(z).max();put(z*np.exp(-q*1.1)*(1+.6*np.sin(2*np.pi*3.3*q)),t,g*1.5,p);put(bpn(.35,700,6000)*np.exp(-U(.35)*13),t,g*.6,p)
def f_drip(t,l,g,p):
    k=t
    while k<t+l:q=U(.16);put(np.sin(2*np.pi*(900*q+2600*q*q))*np.exp(-q*30),k,g*.5,p);k+=.9
def f_cloth(t,l,g,p):z=bpn(.5,700,4200);put(z*np.sin(np.pi*U(.5)/.5)**2*(.6+.4*np.sin(2*np.pi*17*U(.5))),t,g*.5,p)
def f_hoof(t,l,g,p):
    k=t;i=0
    while k<t+l:q=U(.12);put(np.sin(2*np.pi*(170+40*(i%2))*q)*np.exp(-q*42)+bpn(.12,300,2400)*np.exp(-q*55)*.7,k,g*(.6+.4*(i%4==0)),p);k+=[.13,.21,.13,.27][i%4];i+=1
def f_sob(t,l,g,p):
    k=t
    while k<t+l:
        for j in range(3):d=.13;q=U(d);z=bpn(d,500,2600);put(z*np.sin(np.pi*q/d)**1.4,k+j*.17,g*(.55+.15*j),p)
        d=.75;q=U(d);z=bpn(d,350,1500)*(.6+.4*np.sin(2*np.pi*7.5*q));put(z*np.sin(np.pi*np.minimum(1,q/d))**1.2,k+.6,g*.8,p);k+=1.9
def f_gasp(t,l,g,p):d=.42;q=U(d);z=bpn(d,700,4200);put(z*(q/d)**1.6*np.minimum(1,(d-q)/.05),t,g,p)
def f_ghanti(t,l,g,p):
    q=U(4.2);put(sum(np.sin(2*np.pi*f_*q+a_)*np.exp(-q*d_)*w_ for f_,d_,w_,a_ in((392,.7,.7,0),(784,.9,1,1),(1068,1.3,.55,2),(1571,1.8,.45,.5),(2350,2.8,.3,1.7),(3140,4,.2,.3)))*(1+.15*np.sin(2*np.pi*4.1*q))*np.minimum(1,q/.002),t,g*.5,p)
_h=open('god.html').read();_SG=json.loads(_re.search(r'const SG=(.*?);\n',_h)[1])
for kind,line,off,l,g,p in json.load(open('amb.json')):
    globals()['f_'+kind](_SG[line][1]+.1+off,l,g,p)
_k=np.percentile(np.abs(np.r_[FL,FR]),99.8)+1e-9

import json,sys,numpy as np,subprocess,wave
n=sys.argv[1];o=json.load(open('ts.json'))[n];sr=48000;TOT=o['TOT'];N=int(TOT*sr);st=o['st'];ev=o['ev'];r=np.random.default_rng(4)
vx=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',n+'.ogg','-f','s16le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout,'<i2')/32768
src=np.cumsum([0]+o['d']);v=np.zeros(N)
for i in range(len(o['d'])):
    if int(src[i]*sr)+600>len(vx):break
    y=vx[int(src[i]*sr):int(src[i+1]*sr)].copy();f=300;y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f);k=int(st[i]*sr)
    if k>=N:break
    y=y[:N-k];v[k:k+len(y)]+=y
U=lambda l:np.arange(int(l*sr))/sr
def lp(a,f):F=np.fft.rfft(a);q=np.fft.rfftfreq(len(a),1/sr);return np.fft.irfft(F/(1+(q/f)**4),len(a))
def mkadd(m):
    def add(s,t,g):
        i=max(0,int(t*sr));e=min(N,i+len(s))
        if e>i:m[i:e]+=s[:e-i]*g
    return add
m=np.zeros(N);x=np.zeros(N);A=mkadd(m);X=mkadd(x)
mid=lambda k:440*2**((k-69)/12)
def pl(k,l=1.1):
    u=U(l);f=mid(k);return (np.sin(2*np.pi*f*u)+.35*np.sin(2*np.pi*f*3.0*u)*np.exp(-u*14)+.18*np.sin(2*np.pi*f*2*u))*np.exp(-u*5)*np.minimum(1,u/.003)
def bass(k,l):u=U(l);f=mid(k);return np.tanh(1.6*np.sin(2*np.pi*f*u))*np.minimum(1,u/.01)*np.minimum(1,(l-u)/.05)*np.exp(-u*1.5)
u=U(.3);kick=np.sin(2*np.pi*(48*u+5*(1-np.exp(-u*32))))*np.exp(-u*13);hat=(lambda z:z-lp(z,7000))(r.normal(0,1,int(.06*sr)))*np.exp(-U(.06)*75);clap=(lambda z:lp(z,5200)-lp(z,900))(r.normal(0,1,int(.18*sr)))*np.exp(-U(.18)*24)
bpm={'tech':100,'pull':126,'story':100,'story2':96}.get(n,112);b=60/bpm
ch=[(57,[0,3,7,12]),(53,[0,4,7,12]),(48,[0,4,7,12]),(55,[0,4,7,12])] if n=='tech' else [(48,[0,4,7,12]),(53,[0,4,7,12]),(45,[0,3,7,12]),(55,[0,4,7,12])] if n.startswith('story') else [(50,[0,3,7,12]),(50,[0,3,7,12]),(46,[0,4,7,12]),(48,[0,4,7,12])] if n=='pull' else [(50,[0,3,7,10]),(46,[0,4,7,12]),(53,[0,4,7,12]),(48,[0,4,7,12])]
GODM=n in('god','story3','story_v3','story_v6','story_v9')
if GODM:
    tt=np.arange(N)/sr;sa=130.8
    def tan(f,l=5):q=U(l);return sum(np.sin(2*np.pi*f*k*q*(1+.0004*k)+.3*np.sin(2*np.pi*.6*q))*np.exp(-q*(.5+.15*k))/k**.8 for k in range(1,12))*np.minimum(1,q/.005)
    S4=[tan(sa*.75),tan(sa),tan(sa),tan(sa/2)]
    for i in range(int(TOT/.75)+1):A(S4[i%4],i*.75,.09)
    for f,g_ in((sa/2,.16),(sa*.75,.05),(sa,.05)):m+=g_*np.sin(2*np.pi*f*tt+1.1*np.sin(2*np.pi*.11*tt))*(.7+.3*np.sin(2*np.pi*.06*tt))
    def fl(f,l):q=U(l);e=np.minimum(1,q/.15)*np.minimum(1,(l-q)/.35);ph=2*np.pi*f*q+.035*f/5.1*np.sin(2*np.pi*5.1*q)*np.minimum(1,q/.5);return (np.sin(ph)+.25*np.sin(2*ph)+.08*np.sin(3*ph))*e+lp(r.normal(0,1,len(q)),3000)*.045*e
    sc=[1,9/8,5/4,3/2,5/3,2];mel=[(3,1.8),(4,.9),(3,1.3),(2,.9),(1,.9),(0,2.4),(1,1),(2,1),(3,2.2),(5,2.0),(4,1),(3,1.6),(2,1),(1,1.2),(0,2.8)];q0=1.2;i=0
    while q0<TOT-3:nn,l=mel[i%15];A(fl(sa*2*sc[nn],l+.3),q0,.085);q0+=l+.15;i+=1
    a_,b_=st[3],st[5]
    while a_<b_:A(kick,a_,.35);A(kick,a_+.9,.2);a_+=1.8
    a_=st[7]
    while a_<TOT-1.5:A(kick,a_,.4);A(kick,a_+.45,.2);A(kick,a_+.9,.3);a_+=1.35
else:
    pat=[0,2,3,1,2,3,1,2];t=0;i=0
    while t<TOT:
        ro,iv=ch[(i//8)%4];add=A
        A(pl(ro+12+iv[pat[i%8]]),t+(.02 if i%2 else 0),.16)
        if i%8==0:A(bass(ro-12,b*1.7),t,.20)
        if i%8==5:A(bass(ro-12,b*.7),t,.15)
        if t>st[1]-.1:
            if i%8 in(0,5):A(kick,t,.42)
            if i%8==4 or i%8==4:A(clap,t,.16)
            A(hat,t,.05 if i%2 else .03)
        t+=b/2;i+=1
    if n=='pull':
        t=0;i=0
        while t<TOT:
            if i%2==0:A(kick,t,.38)
            A(hat,t+b/2,.07)
            if i%4==2:A(clap,t,.14)
            t+=b;i+=1
def pop(f=520):u=U(.16);return np.sin(2*np.pi*(f*u+ 60*u*u*8))*np.exp(-u*30)*np.minimum(1,u/.002)
def whoosh(l=.42):z=r.normal(0,1,int(l*sr));u=np.linspace(0,1,len(z));return (lp(z,2600)-lp(z,500))*np.sin(np.pi*u)**2
def crack():u=U(.28);z=r.normal(0,1,len(u));return (lp(z,3800)-lp(z,500))*np.exp(-u*75)*1.4+np.sin(2*np.pi*410*u)*np.exp(-u*42)*.9+np.sin(2*np.pi*165*u)*np.exp(-u*26)*.8
for t in ([] if n=='god' else st[1:-1]):X(whoosh(),t-.28,.30)
for j,t in enumerate(ev.get('pop',[])):X(pop(520+60*(j%3)),t,.42)
for t in ev.get('twang',[]):
    u=U(.9);X(sum(np.sin(2*np.pi*196*k*u)/k for k in range(1,8))*np.exp(-u*6),t,.22)
if 'hum' in ev:
    a,e=ev['hum'];u=U(e-a);h=(np.sin(2*np.pi*150*u+1.2*np.sin(2*np.pi*4.3*u))+.5*np.sin(2*np.pi*300*u)+.3*np.sin(2*np.pi*452*u))*(.55+.45*np.sin(2*np.pi*3.1*u)**2);h*=np.minimum(1,u/.4)*np.minimum(1,(e-a-u)/.7);X(h,a,.05)
    a,e=ev['data'];t=a
    while t<e:X(pop(900+300*r.integers(0,4)),t,.09);t+=.11
for t in ev.get('bat',[]):X(crack(),t,.85);X(whoosh(.3),t-.26,.35)
for t in ev.get('bounce',[]):u=U(.15);X(np.sin(2*np.pi*(95*u))*np.exp(-u*30),t,.6)
for t in ev.get('bad',[]):u=U(.5);X(np.sign(np.sin(2*np.pi*(150-60*u)*u))*np.exp(-u*7),t,.12)
q=U(2.6);bm=np.sin(2*np.pi*(36*q+8*(1-np.exp(-q*9))))*np.exp(-q*1.9)+lp(r.normal(0,1,len(q)),900)*np.exp(-q*6)*.7
q=U(4);bl=sum(np.sin(2*np.pi*f*q)*np.exp(-q*dc)*g_ for f,dc,g_ in((523,1.0,1),(1046,1.4,.6),(1417,2,.5),(2093,2.6,.3)))
for t in ev.get('boom',[]):X(bm,t,.7)
for t in ev.get('bell',[]):X(bl,t,.13)
if n.startswith('story'):
    def fl2(f,l):q=U(l);e=np.minimum(1,q/.08)*np.minimum(1,(l-q)/.18);ph=2*np.pi*f*q+.03*f/5.3*np.sin(2*np.pi*5.3*q)*np.minimum(1,q/.35);return (np.sin(ph)+.22*np.sin(2*ph))*e+lp(r.normal(0,1,len(q)),3200)*.04*e
    ml=[] if GODM else [(76,1),(79,1),(81,1.5),(79,.5),(76,1),(74,1),(72,2),(74,1),(76,1),(79,2),(76,1),(74,1),(72,1),(69,1),(72,2)];q0=.6;i=0
    while ml and q0<TOT-2:k_,l=ml[i%15];A(fl2(mid(k_),l*.6),q0,.10);q0+=l*.6;i+=1
    for t in ev['coin']:
        for j,f in enumerate((1318,1760,2093,2637)):q=U(.5);X(np.sin(2*np.pi*f*q)*np.exp(-q*11),t+j*.055,.15)
    for t in ev['dig']:q=U(.2);z=r.normal(0,1,len(q));X((lp(z,2600)-lp(z,300))*np.exp(-q*22),t,.55)
    for t in ev['magic']:
        for j in range(14):q=U(.6);X(np.sin(2*np.pi*mid(72+[0,2,4,7,9][j%5]+12*(j//5))*q)*np.exp(-q*7),t+j*.05,.09)
    for t in ev['chirp']:
        for j in range(4):q=U(.09);X(np.sin(2*np.pi*(2900*q+5200*q*q*np.sign(j%2-.5)))*np.sin(np.pi*q/.09),t+j*.13,.07)
    for t in ev['night']:q=U(.7);X(np.sin(2*np.pi*4200*q)*(np.sin(2*np.pi*26*q)>0)*np.sin(np.pi*q/.7),t,.05)
    q=U(.55);w_=lp(np.sign(np.sin(2*np.pi*np.cumsum(np.interp(q,[0,.18,.2,.38,.4,.55],[233,233,220,220,185,170]))/sr)),1300)*np.minimum(1,(.55-q)/.1);X(w_,16.75,.16 if n=='story' else 0)
v/=np.percentile(abs(v[abs(v)>.02]),99);env=np.clip(lp(abs(v),4)/.07,0,1);m/=np.percentile(abs(m),99.9);t=np.arange(N)/sr
y=np.clip(v,-1.1,1.1)*.8+m*(.42-.24*env)+x*.75;y*=np.minimum(1,(TOT-t)/.6);y=np.tanh(y*1.1);y=y/abs(y).max()*.93
w=wave.open(n+'.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((y*32767).astype('<i2').tobytes());print(n,TOT)

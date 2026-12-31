# film-style score that follows the scenes: strings, choir, big drums, silence before the key line
mood=json.load(open('cine'))
def env(l,a,rl):q=U(l);return np.minimum(1,q/a)*np.minimum(1,np.maximum(0,(l-q)/rl))
def strg(k,l,a=.9,rl=1.1,br=2200):
    q=U(l);f=mid(k);z=np.zeros(len(q))
    for d_ in(-.004,-.0015,.002,.005):
        ph=2*np.pi*f*(1+d_)*q+.02*f/5*np.sin(2*np.pi*(5+40*d_)*q+d_*900)+d_*700
        for h in range(1,14):
            if f*h<9000:z+=np.sin(h*ph)/h/(1+(f*h/br)**2)
    return z*env(l,a,rl)*.25
def choir(k,l,a=1.0,rl=1.3):
    q=U(l);f=mid(k);z=np.zeros(len(q))
    for j,d_ in enumerate((-.006,-.002,.003,.007)):
        ph=2*np.pi*f*(1+d_)*q+.05*f/5.4*np.sin(2*np.pi*(4.8+j*.27)*q+j)
        for h in range(1,16):
            g=f*h;w_=np.exp(-((g-700)/170)**2)+.75*np.exp(-((g-1150)/200)**2)+.3*np.exp(-((g-2700)/350)**2)+.12/h
            if g<6000:z+=w_*np.sin(h*ph+j*h)
    return z*env(l,a,rl)*.22
def taiko(g_=1):q=U(1.9);return (np.sin(2*np.pi*(52*q+9*(1-np.exp(-q*14))))*np.exp(-q*3.2)+lp(r.normal(0,1,len(q)),520)*np.exp(-q*17)*1.7)*g_
def tick():q=U(.35);return np.sin(2*np.pi*(150*q+10*(1-np.exp(-q*30))))*np.exp(-q*16)+lp(r.normal(0,1,len(q)),1800)*np.exp(-q*40)*.7
def rise(l):q=U(l);z=r.normal(0,1,len(q));return (lp(z,1400)*(q/l)**2.4+.0)*1.2+np.sin(2*np.pi*(60*q+55*q*q/l))*(q/l)**2*.35
def bans(k,l):
    q=U(l);f=mid(k);ph=2*np.pi*f*q+.035*f/5.1*np.sin(2*np.pi*5.1*q)*np.minimum(1,q/.6);return (np.sin(ph)+.24*np.sin(2*ph)+.07*np.sin(3*ph))*env(l,.16,.4)+lp(r.normal(0,1,len(q)),2800)*.05*env(l,.1,.4)
def sitar(k,l=2.4):
    q=U(l);f=mid(k);return sum(np.sin(2*np.pi*f*h*q*(1+.0003*h)+.25*np.sin(2*np.pi*.8*q))*np.exp(-q*(1.3+.32*h))/h**.75 for h in range(1,13))*np.minimum(1,q/.003)
CH_={'mystic':[(48,[0,7,12,15]),(44,[0,7,12,16])],'lonely':[(45,[0,7,12,15])],'warm':[(48,[0,7,12,16]),(53,[0,7,9,12]),(43,[0,7,12,16])],'dark':[(48,[0,7,12,15]),(44,[0,7,12,16]),(41,[0,7,12,15])],'grief':[(45,[0,7,12,15]),(41,[0,7,12,16])],'build':[(48,[0,7,12,15]),(44,[0,7,12,16]),(46,[0,7,12,16])],'grand':[(48,[0,7,12,16]),(44,[0,7,12,16]),(46,[0,7,12,16]),(48,[0,7,12,16])],'devo':[(48,[0,7,12,16]),(53,[0,7,12,16])],'hush':[(48,[0,7])],'joy':[(53,[0,7,12,16]),(55,[0,7,12,16]),(48,[0,7,12,16])]}
ML={'mystic':[72,75,74,72,67],'lonely':[76,74,72,69],'warm':[76,79,81,79,76,74,72],'grief':[76,72,71,69,72,69],'devo':[79,76,74,76,72],'joy':[81,84,83,84,88,84],'hush':[79,76]}
for i,md in enumerate(mood):
    a,e=st[i],st[i+1];L=e-a;c_=CH_[md];nn=max(1,round(L/3.4)) if len(c_)>1 else 1;seg=L/nn
    amp={'mystic':.55,'lonely':.5,'warm':.6,'dark':.7,'grief':.65,'build':.7,'grand':1.0,'devo':.6,'hush':.3,'joy':.9}[md]
    for j in range(nn):
        ro,iv=c_[j%len(c_)];t0=a+j*seg;up=1+(.7*j/max(1,nn-1) if md=='build' else 0)
        A(strg(ro-12,seg+1.0,br=900),t0,.17*amp*up)
        for v_ in iv:A(strg(ro+v_,seg+1.0,br=3200 if md in('grand','joy') else 1700),t0,.062*amp*up)
        if md in('grand','joy','devo','build'):
            for v_ in iv[1:]:A(choir(ro+12+v_-(12 if v_>12 else 0),seg+1.0),t0,(.10 if md=='grand' else .06)*amp*up)
        if md in('mystic','warm','devo','hush'):
            for q_ in range(int(seg/.85)):A(sitar(ro+12+iv[(q_*2+j)%len(iv)]),t0+q_*.85,.035)
    if md in ML:
        k_=ML[md];w_=L/len(k_)
        for j,z_ in enumerate(k_):A(bans(z_,w_*1.05),a+j*w_+.15,.085)
    if md=='dark':
        t0=a+.2
        while t0<e-.6:A(taiko(),t0,.42);A(taiko(),t0+.42,.2);t0+=2.1
    if md=='build':
        t0=a+.1;stp=1.5
        while t0<e-1.2:A(tick(),t0,.12+.3*(t0-a)/L);stp=max(.25,stp*.93);t0+=stp
        A(rise(min(4,L*.5)),e-min(4,L*.5)-.55,.3)
    if md=='grand':
        A(taiko(),a+.45,1.0);t0=a+2.2;b_=0
        while t0<e-.5:
            A(taiko(),t0,.5);A(tick(),t0+.45,.2);A(tick(),t0+.67,.16);A(taiko(),t0+.9,.3);A(tick(),t0+1.35,.2);t0+=1.8
    if md=='joy':
        t0=a+.1
        while t0<e-.4:A(taiko(),t0,.4);A(tick(),t0+.4,.22);A(tick(),t0+.6,.22);t0+=.8
# short hall echo
w0=m.copy()
for d_,g_ in((.061,.28),(.113,.24),(.187,.2),(.283,.15),(.41,.11),(.58,.07)):
    k_=int(d_*sr);m[k_:]+=w0[:-k_]*g_

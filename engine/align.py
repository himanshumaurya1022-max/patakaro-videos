# word times taken from the voice itself: pauses are found in the sound and matched to the commas and full stops
import re,numpy as np
CON='कखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसहक़ख़ग़ज़ड़ढ़फ़'
def syl(w):
    w=re.sub(r'[^\u0900-\u097F0-9A-Za-z]','',w);n=0
    if re.match(r'[A-Za-z]',w):return max(1,len(re.findall('[aeiouAEIOU]+',w)))
    for i,c in enumerate(w):
        nx=w[i+1] if i+1<len(w) else ''
        if c in CON:
            if nx=='्':n+=.35
            elif i==len(w)-1 and len(w)>1:n+=.45
            else:n+=1.25 if nx and nx in 'ाीूेैोौ' else 1
        elif '\u0904'<=c<='\u0914':n+=1.2
        elif c in 'ंँः':n+=.2
    return max(.6,n)
def words(text,z,sr):
    f=int(sr*.01);e=np.array([np.sqrt((z[i:i+2*f]**2).mean()) for i in range(0,max(1,len(z)-2*f),f)]);p5,p90=np.percentile(e,[4,90]);th=max(p90*.10,min(p90*.24,p5+.10*(p90-p5)));q=e<th
    sil=[];i=0
    while i<len(q):
        j=i
        while j<len(q) and q[j]==q[i]:j+=1
        if q[i]:sil.append([i*.01,j*.01])
        i=j
    # tiny bursts inside one pause belong to it
    m=[]
    for s in sil:
        if m and s[0]-m[-1][1]<.045:m[-1][1]=s[1]
        else:m.append(s)
    D=len(e)*.01;t0=m[0][1] if m and m[0][0]==0 else 0.;t1=m[-1][0] if m and m[-1][1]>=D-.02 else D
    S=[s for s in m if s[0]>t0 and s[1]<t1 and s[1]-s[0]>=.10]
    w=text.split(' ');k=np.array([syl(x) for x in w]);c=np.r_[0,np.cumsum(k)]/k.sum()
    P=[i+1 for i,x in enumerate(w[:-1]) if re.search(r'[।!?,…]',x)]
    tot=(t1-t0)-sum(b-a for a,b in S);pos=[];ac=0
    for a,b in S:pos.append((a-t0-ac)/tot);ac+=b-a
    # monotone matching of punctuation to pauses (long pauses preferred)
    n,h=len(P),len(S);INF=1e9;M=np.full((n+1,h+1),INF);M[0,:]=0;B={}
    for i in range(n+1):
        for j in range(h+1):
            if i==0 and j==0:M[0,0]=0;continue
            o=[]
            if i:o.append((M[i-1,j]+.09,'p'))
            if j:o.append((M[i,j-1]+.25*(S[j-1][1]-S[j-1][0]),'s'))
            if i and j:o.append((M[i-1,j-1]+abs(c[P[i-1]]-pos[j-1]),'m'))
            M[i,j],B[i,j]=min(o)
    i,j=n,h;pr=[]
    while i or j:
        b=B[i,j]
        if b=='m':pr.append((P[i-1],j-1));i-=1;j-=1
        elif b=='p':i-=1
        else:j-=1
    pr=pr[::-1];out=[];A=[(0,None)]+pr+[(len(w),None)]
    for (wa,sa),(wb,sb) in zip(A,A[1:]):
        a=t0 if sa is None else S[sa][1];b=t1 if sb is None else S[sb][0]
        ins=[s for s in S if s[0]>a+.01 and s[1]<b-.01];sp=(b-a)-sum(y-x for x,y in ins);kk=k[wa:wb];cc=np.r_[0,np.cumsum(kk)]/kk.sum()*sp
        for x in cc[:-1]:
            t=a+x
            for s in ins:
                if t>=s[0]-.03:t+=s[1]-s[0]
            out.append(round(float(t),3))
    return out,pr,len(P),len(S)

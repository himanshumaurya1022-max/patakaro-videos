import re,mkv,s10
from mkv import *
o=mkv.S['v10'];mkv.S['v11']=["₹101 ka shagun! Kya pata, aap hi jeet jao!"]+o[:4]+o[5:]
P=[[0,3.72],[4.01,5.84],[6.19,8.89],[9.24,11.65],[12.0,15.32],[15.67,17.58],[17.93,19.93],[20.28,22.24],[22.59,25.07],[25.42,30.59],[30.94,33.08],[33.43,36.0]]
D1,D2=4.01,1.68
sc=[x.rstrip().rstrip(',') for x in re.split(r'\n(?=\(t,u\)=>)',s10.SC.strip())]
assert len(sc)==len(s10.C)==14,(len(sc),len(s10.C))
keep=[(D1 if i<5 else D2,i) for i in range(14) if i!=5]
f=lambda x:round(x+(D1 if x<11.55 else D2),2)
C=[0]+[round(max(3.9,s10.C[i]+d),2) for d,i in keep]
hook=r"""(t,u)=>{stage(t,'#7a0f12','#e8452a','#2a0508');raysC(540,820,t,'rgba(255,225,120,1)',.42,20);const b=t>1.95;for(let i=0;i<26;i++){const q=(t*(.45+.3*rnd(i))+rnd(i*7))%1;coin(rnd(i*3)*1080,-80+q*2050,34+rnd(i)*22,t*5+i)}if(!b){const k=1+.12*Math.exp(-u*8)+.015*sn(t*12);glow(540,820,560,'rgba(255,230,120,1)',.7);X.save();X.translate(540,1210);X.rotate(-.04);X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=30;sh(RR(-350,-110,700,330,30),lg(0,-110,0,220,'#ff4a3a','#b3121a'),12);X.shadowColor='transparent';X.lineWidth=8;X.strokeStyle='#ffd23a';X.stroke(RR(-326,-86,652,282,20));X.restore();big('₹101',540,800,360,'#ffd23a',k,-.04);big('KA SHAGUN!',540,1265,118,'#ffe28a',k,-.04)}else{big('₹101',540,300,250,'#ffd23a',1+.02*sn(t*10),-.03);host(540,1640,2.75,t,{open:1,hl:[-20,-200+14*sn(t*9)],bl:1});big('Kya pata...',540,540,110,'#fff',pop(t,1.98,.2),-.02);big('AAP hi jeet jao!',540,1330,122,'#ffc02e',pop(t,2.7,.22),-.03);conf(t,2.7)}}"""
SC=hook+','+','.join(f'((D,g)=>(t,u)=>{{DD=D;g(t-D,u);DD=0}})({d},{sc[i]})' for d,i in keep)+','
SC=SC.replace('lip(t)','lip(t+DD)')
extra='let DD=0;'+s10.extra.replace('lip(t)','lip(t+DD)')
ev=lambda l:'['+','.join(str(f(x)) for x in l if not 11.55<=x<13.9)+']'
if __name__=='__main__':
    build('v11',P,C,38.6,[],dict(boom='[.03,2.7,'+ev([4.0,8.75,25.3,30.0,33.49])[1:],pop='[1.98,'+ev([.05,.41,.77,1.13,5.12,10.4,14.0,16.25,18.6,19.4,21,22.2,26.65,29.28,31.77,32.24])[1:],coin='[.15,.6,1.1,1.6]',magic='[.05,'+ev([8.35,17.3,20.1,25.05,30.05,33.6])[1:],whoosh='[1.9,3.9,'+ev([2.05,5.1,7.88,13.94,20.86,26.6,29.2])[1:]),SC,extra,subs=[("'Follow करो'","'Follow karo'")]);prep_ts('v11')

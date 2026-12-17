
import numpy as np
S0=10.05; SIG=0.0131; CASH=1597000.0; RF=0.015; DIV=0.3454
def gen(mu,T,seed=20261126,n=20000):
    r=np.random.default_rng(seed); Z=r.standard_normal((n,T))
    return S0*np.exp(np.cumsum(mu-0.5*SIG**2+SIG*Z,axis=1))
def run(P,steps,stop=None,divs=(),cash0=CASH,rf=RF,start=3300):
    n,T=P.shape; out=np.zeros(n); she=np.zeros(n); inc=np.zeros(n); st=np.zeros(n)
    for k in range(n):
        p=P[k]; sh=float(start); cash=cash0; done=set(); dead=False; drec=0.0
        for t in range(T):
            c=p[t]
            for (side,px,qty,lim,lbl) in steps:
                if lbl in done: continue
                if side=='up' and c>=px and sh>lim:
                    qq=min(qty,sh-lim); sh-=qq; cash+=qq*c; done.add(lbl)
                elif side=='dn' and c<=px:
                    if lim>sh: qq=min(qty,lim-sh); sh+=qq; cash-=qq*c; done.add(lbl)
                    elif sh>lim: qq=min(qty,sh-lim); sh-=qq; cash+=qq*c; done.add(lbl)
            if (not dead) and stop and c<stop and sh>0: cash+=sh*c; sh=0.0; dead=True; st[k]=1
            for (td,dv) in divs:
                if t==td: drec+=sh*dv
        out[k]=cash*(1+rf*(T/252.))+sh*p[-1]+drec; she[k]=sh; inc[k]=drec
    return out,she,inc,st
ORIG=[('up',10.50,400,2500,'A1'),('up',11.00,400,2100,'A2'),('dn',9.56,700,1500,'B1'),('dn',9.29,700,800,'B2'),('dn',9.38,300,3900,'C1'),('dn',9.10,300,3900,'C2')]
ALT =[('up',11.20,300,3000,'A1'),('up',11.80,300,2700,'A2')]
ALTADD=[('up',11.20,300,3000,'A1'),('up',11.80,300,2700,'A2'),('dn',9.29,3000,6300,'C1'),('dn',8.95,1800,8100,'C2')]
print("############ 250日 / 账户总额163.0万 / 现金1.5% / 分红0.3454在t=170")
for nm,mu in [("0",0.0),("+5%/yr",0.0002),("+10%/yr",0.0004),("-5%/yr",-0.0002)]:
    P=gen(mu,250); d=[(170,DIV)]
    pure,p5,p1=-1,-1,-1
    rows=[]
    for lab,st,stop in [("纯持有(不止损)",[],None),("持有+8.73止损",[],8.73),("原方案六档",ORIG,8.73),("替代(上移A1A2)",ALT,8.73),("替代+加仓至8100",ALTADD,8.73)]:
        v,se,inc,stt=run(P,st,stop=stop,divs=d)
        rows.append((lab,v,se,inc,stt))
    b=rows[0][1]; be,b5,b1=np.mean(b),np.percentile(b,5),np.percentile(b,1)
    print("\n== drift %s  纯持有 E=%.0f p05=%.0f p01=%.0f"%(nm,be,b5,b1))
    for lab,v,se,inc,stt in rows:
        print("   %-16s E=%9.0f (%+6.0f)  p05=%9.0f (%+6.0f)  p01=%9.0f (%+6.0f)  sh=%.0f div=%.0f stop=%.0f%%"%(
          lab,v.mean(),v.mean()-be,np.percentile(v,5),np.percentile(v,5)-b5,np.percentile(v,1),np.percentile(v,1)-b1,se.mean(),inc.mean(),100*stt.mean()))
print("\n############ 100日 / 仅持仓口径 / N=30000")
for nm,mu in [("0",0.0),("+5%",0.0005),("-5%",-0.0005)]:
    P=gen(mu,100,n=30000); rows=[]
    for lab,st,stop in [("纯持有",[],None),("原方案六档",ORIG,8.73),("替代",ALT,8.73),("替代+加仓",ALTADD,8.73)]:
        v,se,inc,stt=run(P,st,stop=stop,cash0=0.0,rf=0.0)
        rows.append((lab,v,se))
    b=rows[0][1]; be,b5=np.mean(b),np.percentile(b,5)
    print(" [%s] 纯持有 E=%.0f p05=%.0f"%(nm,be,b5))
    for lab,v,se in rows:
        print("   %-10s E=%8.0f (%+6.0f) p05=%8.0f (%+6.0f) sh=%.0f"%(lab,v.mean(),v.mean()-be,np.percentile(v,5),np.percentile(v,5)-b5,se.mean()))

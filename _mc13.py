
import numpy as np
S0=10.05; sig=0.0131; T=250; N=20000; CASH=1597000.0; RF=0.015; DIV=0.3454; TDIV=170
def gen(mu,seed=20261126,n=N):
    r=np.random.default_rng(seed); Z=r.standard_normal((n,T))
    return S0*np.exp(np.cumsum(mu-0.5*sig**2+sig*Z,axis=1))
def run(P,steps=()):
    n=P.shape[0]; out=np.zeros(n); got=np.zeros(n)
    for k in range(n):
        p=P[k]; sh=3300.0; cash=CASH; done=[False]*len(steps); dead=False; drec=0.0
        for t in range(T):
            c=p[t]
            for j,(px,q,ce) in enumerate(steps):
                if not done[j] and c<=px and ce-sh>0:
                    qq=min(q,ce-sh); sh+=qq; cash-=qq*c; done[j]=True
            if not dead and c<8.73 and sh>0: cash+=sh*c; sh=0.0; dead=True
            if t==TDIV: drec=sh*DIV
        out[k]=cash*(1+RF*(T/252.))+sh*p[-1]+drec; got[k]=sh
    return out,got
plans=[("A:9.60->8100",((9.60,4800,8100),)),("B:9.29->6300",((9.29,3000,6300),)),
       ("C:9.29->6300,8.95->8100",((9.29,3000,6300),(8.95,1800,8100))),
       ("D:9.29->6300,8.50->8100",((9.29,3000,6300),(8.50,1800,8100)))]
for nm,mu in [("0",0.0),("+5%/yr",0.0002),("+10%/yr",0.0004),("-5%/yr",-0.0002)]:
    P=gen(mu); base,_=run(P); be,b5,b1=base.mean(),np.percentile(base,5),np.percentile(base,1)
    print("\n[%s] HOLD E=%.0f p05=%.0f p01=%.0f"%(nm,be,b5,b1))
    for lab,st in plans:
        v,g=run(P,st)
        print("  %-26s E=%+6.0f p05=%+7.0f p01=%+7.0f P(E>H)=%2.0f%% E[sh]=%.0f"%(lab,v.mean()-be,np.percentile(v,5)-b5,np.percentile(v,1)-b1,100*(v>base).mean(),g.mean()))

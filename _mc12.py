
import numpy as np
S0=10.05; sig=0.0131; T=250; N=20000; CASH=1597000.0; RF=0.015; DIV=0.3454; TDIV=170
def gen(mu,seed=20261126,n=N):
    r=np.random.default_rng(seed); Z=r.standard_normal((n,T))
    return S0*np.exp(np.cumsum(mu-0.5*sig**2+sig*Z,axis=1))
def run(P,accPx=0,accQ=0,ceiling=3300,stop=8.73):
    n=P.shape[0]; out=np.zeros(n)
    for k in range(n):
        p=P[k]; sh=3300.0; cash=CASH; bought=False; dead=False; drec=0.0
        for t in range(T):
            c=p[t]
            if accPx and not bought and c<=accPx and ceiling-sh>0:
                q=min(accQ,ceiling-sh); sh+=q; cash-=q*c; bought=True
            if not dead and c<stop and sh>0: cash+=sh*c; sh=0.0; dead=True
            if t==TDIV: drec=sh*DIV
        out[k]=cash*(1+RF*(T/252.))+sh*p[-1]+drec
    return out
for nm,mu in [("0",0.0),("+5%/yr",0.0002),("-5%/yr",-0.0002)]:
    P=gen(mu); cases=[("HOLD 3300",0,0,3300),("add@10.05->8100",10.05,4800,8100),("add@9.60->8100",9.60,4800,8100),
                      ("add@9.29->8100",9.29,4800,8100),("add@8.95->8100",8.95,4800,8100),("add@8.95->6300",8.95,3000,6300)]
    base=run(P,0,0,3300); be,b5,b1=base.mean(),np.percentile(base,5),np.percentile(base,1)
    print("\n[drift %s] HOLD E=%.0f p05=%.0f p01=%.0f"%(nm,be,b5,b1))
    for lab,px,q,ce in cases:
        v=run(P,px,q,ce)
        print("  %-18s E=%+7.0f  p05=%+8.0f  p01=%+8.0f  P(E>HOLD)=%2.0f%%"%(lab,v.mean()-be,np.percentile(v,5)-b5,np.percentile(v,1)-b1,100*(v>base).mean()))

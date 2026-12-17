
import numpy as np
S0=10.05; SIG=0.0131; CASH=1597000.0; RF=0.015; DIV=0.3454
def gen(mu,T,seed=20261126,n=20000):
    r=np.random.default_rng(seed); Z=r.standard_normal((n,T))
    return S0*np.exp(np.cumsum(mu-0.5*SIG**2+SIG*Z,axis=1))
def run(P,steps,stop=None,divs=(),start=3300):
    n,T=P.shape; out=np.zeros(n); she=np.zeros(n); inc=np.zeros(n)
    for k in range(n):
        p=P[k]; sh=float(start); cash=CASH; done=set(); dead=False; drec=0.0
        for t in range(T):
            c=p[t]
            for (side,px,qty,lim,lbl) in steps:
                if lbl in done: continue
                if side=='up' and c>=px and sh>lim:
                    qq=min(qty,sh-lim); sh-=qq; cash+=qq*c; done.add(lbl)
                elif side=='dn' and c<=px:
                    if lim>sh: qq=min(qty,lim-sh); sh+=qq; cash-=qq*c; done.add(lbl)
                    elif sh>lim: qq=min(qty,sh-lim); sh-=qq; cash+=qq*c; done.add(lbl)
            if (not dead) and stop and c<stop and sh>0: cash+=sh*c; sh=0.0; dead=True
            for (td,dv) in divs:
                if t==td: drec+=sh*dv
        out[k]=cash*(1+RF*(T/252.))+sh*p[-1]+drec; she[k]=sh; inc[k]=drec
    return out,she,inc
TRIM=[('up',11.20,300,3000,'A1'),('up',11.80,300,2700,'A2')]
variants={
 "ALT 仅上移A1A2":list(TRIM),
 "ALT+加2000@9.29":TRIM+[('dn',9.29,2000,5300,'C1')],
 "ALT+加2000@9.29+1000@8.95":TRIM+[('dn',9.29,2000,5300,'C1'),('dn',8.95,1000,6300,'C2')],
 "ALT+加3000@9.29+1800@8.95(8100)":TRIM+[('dn',9.29,3000,6300,'C1'),('dn',8.95,1800,8100,'C2')],
}
d=[(170,DIV)]
for nm,mu in [("0",0.0),("+5%/yr",0.0002),("+10%/yr",0.0004),("-5%/yr",-0.0002)]:
    P=gen(mu,250)
    b,_,bi=run(P,[],stop=None,divs=d); be,b5=np.mean(b),np.percentile(b,5)
    bs,bsh,bsi=run(P,[],stop=8.73,divs=d); s5=np.percentile(bs,5)
    print("\n== drift %s  纯持有 E=%.0f p05=%.0f | 8.73止损兜底 E=%.0f p05=%.0f"%(nm,be,b5,np.mean(bs),s5))
    for lab,st in variants.items():
        v,se,inc=run(P,st,stop=8.73,divs=d)
        print("   %-36s E=%7.0f(Δ%+6.0f) p05=%7.0f(Δ%+7.0f) 期末股数=%.0f 分红=%.0f"%(lab,v.mean(),v.mean()-np.mean(bs),np.percentile(v,5),np.percentile(v,5)-s5,se.mean(),inc.mean()))

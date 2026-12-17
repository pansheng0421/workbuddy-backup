
import numpy as np
S0=10.05; SIG=0.0131; CASH=1597000.0; RF=0.015; DIV=0.3454
def gen(mu,T,seed=20261126,n=20000):
    r=np.random.default_rng(seed); Z=r.standard_normal((n,T))
    return S0*np.exp(np.cumsum(mu-0.5*SIG**2+SIG*Z,axis=1))
def run(P,steps,stop=8.73,divs=(),cash0=CASH,rf=RF):
    n,T=P.shape; out=np.zeros(n); she=np.zeros(n); inc=np.zeros(n); st=np.zeros(n)
    for k in range(n):
        p=P[k]; sh=3300.0; cash=cash0; done=set(); dead=False; drec=0.0
        for t in range(T):
            c=p[t]
            for (side,px,qty,lim,lbl) in steps:
                if lbl in done: continue
                if side=='up' and c>=px and sh>lim:
                    qq=min(qty,sh-lim); sh-=qq; cash+=qq*c; done.add(lbl)
                elif side=='dn' and c<=px:
                    if lim>sh: qq=min(qty,lim-sh); sh+=qq; cash-=qq*c; done.add(lbl)
                    elif sh>lim: qq=min(qty,sh-lim); sh-=qq; cash+=qq*c; done.add(lbl)
            if not dead and c<stop and sh>0: cash+=sh*c; sh=0.0; dead=True; st[k]=1
            for (td,dv) in divs:
                if t==td: drec+=sh*dv
        out[k]=cash*(1+rf*(T/252.))+sh*p[-1]+drec; she[k]=sh; inc[k]=drec
    return out,she,inc,st
ORIG=[('up',10.50,400,2500,'A1'),('up',11.00,400,2100,'A2'),('dn',9.56,700,1500,'B1'),('dn',9.29,700,800,'B2'),('dn',9.38,300,3900,'C1'),('dn',9.10,300,3900,'C2')]
ALT =[('up',11.20,300,3000,'A1'),('up',11.80,300,2700,'A2')]
ALTADD=[('up',11.20,300,3000,'A1'),('up',11.80,300,2700,'A2'),('dn',9.29,3000,6300,'C1'),('dn',8.95,1800,8100,'C2')]
print("### 3年(750日)账户总额，分红0.3454于t=170/420/670三次入账，现金1.5%")
for nm,mu in [("0",0.0),("+5%/yr",0.0002),("-5%/yr",-0.0002)]:
    P=gen(mu,750); divs=[(170,DIV),(420,DIV),(670,DIV)]
    base,_,bi,_=run(P,[],divs=divs); be,b5=np.mean(base),np.percentile(base,5)
    print(" [drift %s] 纯持有 E=%.0f p05=%.0f 累计分红=%.0f"%(nm,be,b5,bi.mean()))
    for lab,st in [("ORIG",ORIG),("ALT",ALT),("ALTADD",ALTADD)]:
        v,se,inc,stt=run(P,st,divs=divs)
        print("   %-6s E=%+7.0f p05=%+8.0f 止损率=%.0f%% 期末股数=%.0f 累计分红=%.0f"%(lab,v.mean()-be,np.percentile(v,5)-b5,100*stt.mean(),se.mean(),inc.mean()))
print("\n### 100日仅持仓口径(N=30000)")
for nm,mu in [("0",0.0),("+5%",0.0005),("-5%",-0.0005)]:
    P=gen(mu,100,n=30000)
    base=P[:,-1]*3300; be,b5=np.mean(base),np.percentile(base,5)
    print(" [%s] 纯持有 E=%.0f p05=%.0f"%(nm,be,b5))
    for lab,st in [("ORIG",ORIG),("ALT",ALT),("ALTADD",ALTADD)]:
        v,se,inc,stt=run(P,st,cash0=0.0,rf=0.0)
        print("   %-6s E=%+6.0f p05=%+7.0f 期末股数=%.0f"%(lab,v.mean()-be,np.percentile(v,5)-b5,se.mean()))

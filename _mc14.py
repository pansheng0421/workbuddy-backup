
import numpy as np
S0=10.05; sig=0.0131; T=250; N=20000; CASH=1597000.0; RF=0.015; DIV=0.3454; TDIV=170
def gen(mu,seed=20261126,n=N):
    r=np.random.default_rng(seed); Z=r.standard_normal((n,T))
    return S0*np.exp(np.cumsum(mu-0.5*sig**2+sig*Z,axis=1))
def run(P,stop=8.73,steps=(),trim=()):
    n=P.shape[0]; out=np.zeros(n); sh_end=np.zeros(n); inc=np.zeros(n); stoped=np.zeros(n)
    for k in range(n):
        p=P[k]; sh=3300.0; cash=CASH; dead=False; drec=0.0; d=[False]*len(steps); tr=[False]*len(trim)
        for t in range(T):
            c=p[t]
            for j,(px,q,ce) in enumerate(steps):
                if not dead and not d[j] and c<=px and ce-sh>0:
                    qq=min(q,ce-sh); sh+=qq; cash-=qq*c; d[j]=True
            for j,(px,q,fl) in enumerate(trim):
                if not dead and not tr[j] and c>=px and sh>fl:
                    qq=min(q,sh); sh-=qq; cash+=qq*c; tr[j]=True
            if not dead and c<stop and sh>0: cash+=sh*c; sh=0.0; dead=True; stoped[k]=1
            if t==TDIV: drec=sh*DIV; inc[k]=sh*DIV
        out[k]=cash*(1+RF*(T/252.))+sh*p[-1]+drec; sh_end[k]=sh
    return out,sh_end,inc,stoped
plans={
 "HOLD(8.73止损)": (8.73,(),()),
 "ALT(8.10止损,梯8.95/8.50)": (8.10,((8.95,3000,6300),(8.50,1800,8100)),()),
 "ALT'(8.73止损,仅减不加)": (8.73,(),((11.20,300,2900),(11.80,300,2600))),
}
for nm,mu in [("0",0.0),("+5%/yr",0.0002),("+10%/yr",0.0004),("-5%/yr",-0.0002)]:
    P=gen(mu); res={}
    for lab,(st,stp,tr) in plans.items(): res[lab]=run(P,st,stp,tr)
    b=res["HOLD(8.73止损)"][0]
    be,b5,b1=np.mean(b),np.percentile(b,5),np.percentile(b,1)
    print("\n[%s] HOLD E=%.0f p05=%.0f p01=%.0f 止损触发率=%.0f%% 期末股数=%.0f"%(nm,be,b5,b1,100*res["HOLD(8.73止损)"][3].mean(),res["HOLD(8.73止损)"][1].mean()))
    for lab in plans:
        v,se,inc,st=res[lab]
        print("  %-24s E=%+6.0f p05=%+7.0f p01=%+7.0f 止损率=%2.0f%% 期末股数=%.0f 分红=%.0f"%(lab,v.mean()-be,np.percentile(v,5)-b5,np.percentile(v,1)-b1,100*st.mean(),se.mean(),inc.mean()))
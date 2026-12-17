
import numpy as np
S0=10.05; sig=0.0131; T=250; N=20000; CASH=1597000.0; RF=0.015; DIV=0.3454; TDIV=170
def gen(mu,seed=20261126,n=N):
    r=np.random.default_rng(seed); Z=r.standard_normal((n,T))
    return S0*np.exp(np.cumsum(mu-0.5*sig**2+sig*Z,axis=1))
def run(P,cfg):
    n=P.shape[0]; out=np.zeros(n); she=np.zeros(n); inc=np.zeros(n); st=np.zeros(n)
    for k in range(n):
        p=P[k]; sh=3300.0; cash=CASH; s=set(); drec=0.0
        for t in range(T):
            c=p[t]; prev=p[t-1] if t else S0
            for (px,q,ce,lbl) in cfg.get('add',()):
                if lbl not in s and c<=px and ce-sh>0: qq=min(q,ce-sh); sh+=qq; cash-=qq*c; s.add(lbl)
            for (px,q,fl,lbl) in cfg.get('trim',()):
                if lbl not in s and c>=px and sh>fl: qq=min(q,sh-fl); sh-=qq; cash+=qq*c; s.add(lbl)
            if 'D' not in s and cfg.get('stop') and c<cfg['stop'] and sh>0: cash+=sh*c; sh=0.0; s.add('D'); st[k]=1
            if t==TDIV: drec=sh*DIV
        out[k]=cash*(1+RF*(T/252.))+sh*p[-1]+drec; she[k]=sh; inc[k]=drec
    return out,she,inc,st
hold=dict()
orig=dict(stop=8.73,trim=[(10.50,400,2500,'A1'),(11.00,400,2100,'A2'),(9.56,-700,-1,'B1'),(9.29,-700,-1,'B2')],
          add=[(9.38,300,3900,'C1'),(9.10,300,3900,'C2')])
alt =dict(stop=8.73,trim=[(11.20,300,3000,'A1'),(11.80,300,2700,'A2')],add=[])
altadd=dict(stop=8.73,trim=[(11.20,300,3000,'A1'),(11.80,300,2700,'A2')],add=[(9.29,3000,6300,'C1'),(8.95,1800,8100,'C2')])
for nm,mu in [("0",0.0),("+5%/yr",0.0002),("+10%/yr",0.0004),("-5%/yr",-0.0002)]:
    P=gen(mu); res={}
    for lab,c in [("HOLD",hold),("ORIG",orig),("ALT",alt),("ALT+ADD",altadd)]: res[lab]=run(P,c)
    b=res["HOLD"][0]; be,b5,b1=np.mean(b),np.percentile(b,5),np.percentile(b,1)
    print("\n[drift %s] 纯持有 E=%.0f p05=%.0f p01=%.0f  年分红=%.0f"%(nm,be,b5,b1,res["HOLD"][2].mean()))
    for lab in ["ORIG","ALT","ALT+ADD"]:
        v,se,inc,st=res[lab]
        print("  %-8s E=%+6.0f p05=%+7.0f p01=%+7.0f 止损率=%2.0f%% 期末股数=%4.0f 分红=%4.0f"%(lab,v.mean()-be,np.percentile(v,5)-b5,np.percentile(v,1)-b1,100*st.mean(),se.mean(),inc.mean()))

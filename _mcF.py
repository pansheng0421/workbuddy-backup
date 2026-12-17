
import numpy as np
S0=10.05; SIG=0.0131; T=250; N=20000; CASH=1597000.0; RF=0.015; DIV=0.3454; TDIV=170
def gen(mu,seed=20261126,n=N):
    r=np.random.default_rng(seed); Z=r.standard_normal((n,T))
    return S0*np.exp(np.cumsum(mu-0.5*SIG**2+SIG*Z,axis=1))
def run(P,cfg):
    n=P.shape[0]; out=np.zeros(n); she=np.zeros(n); inc=np.zeros(n); st=np.zeros(n); tr={}
    for k in range(n):
        p=P[k]; sh=3300.0; cash=CASH; s=set(); drec=0.0
        for t in range(T):
            c=p[t]
            for (px,q,ce,lbl,mode) in cfg.get('steps',()):
                if mode=='add' and lbl not in s and c<=px and ce-sh>0:
                    qq=min(q,ce-sh); sh+=qq; cash-=qq*c; s.add(lbl)
                if mode=='trim' and lbl not in s and c>=px and sh>ce:
                    qq=min(q,sh-ce); sh-=qq; cash+=qq*c; s.add(lbl)
            if 'D' not in s and cfg.get('stop') and c<cfg['stop'] and sh>0:
                cash+=sh*c; sh=0.0; s.add('D'); st[k]=1
            if t==TDIV: drec=sh*DIV
        out[k]=cash*(1+RF*(T/252.))+sh*p[-1]+drec; she[k]=sh; inc[k]=drec
        for x in s: tr[x]=tr.get(x,0)+1
    return out,she,inc,st,tr
PURE=dict()
STOP=dict(stop=8.73)
ORIG=dict(stop=8.73,steps=[(10.50,400,2500,'A1','trim'),(11.00,400,2100,'A2','trim'),(9.56,700,1500,'B1','trim'),(9.29,700,800,'B2','trim'),(9.38,300,3900,'C1','add'),(9.10,300,3900,'C2','add')])
ALT =dict(stop=8.73,steps=[(11.20,300,3000,'A1','trim'),(11.80,300,2700,'A2','trim')])
ALTADD=dict(stop=8.73,steps=[(11.20,300,3000,'A1','trim'),(11.80,300,2700,'A2','trim'),(9.29,3000,6300,'C1','add'),(8.95,1800,8100,'C2','add')])
for nm,mu in [("0",0.0),("+5%/yr",0.0002),("+10%/yr",0.0004),("-5%/yr",-0.0002)]:
    P=gen(mu); R={}
    for lab,c in [("PURE",PURE),("STOP",STOP),("ORIG",ORIG),("ALT",ALT),("ALTADD",ALTADD)]: R[lab]=run(P,c)
    b=R["PURE"][0]; be,b5,b1=np.mean(b),np.percentile(b,5),np.percentile(b,1)
    print("\n=== drift %s | 纯持有(无止损) E=%.0f p05=%.0f p01=%.0f 年分红=%.0f"%(nm,be,b5,b1,R["PURE"][2].mean()))
    for lab in ["STOP","ORIG","ALT","ALTADD"]:
        v,se,inc,st,tr=R[lab]
        print("  %-7s E=%+6.0f(%7.0f) p05=%+7.0f p01=%+7.0f | 止损=%.0f%% 期末股数=%.0f 分红=%.0f | %s"%(
          lab,v.mean()-be,v.mean(),np.percentile(v,5)-b5,np.percentile(v,1)-b1,100*st.mean(),se.mean(),inc.mean(),
          ",".join("%s:%.0f%%"%(k,100*x/N) for k,x in sorted(tr.items()))))

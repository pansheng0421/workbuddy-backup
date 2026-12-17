
import numpy as np
S0=10.05; SIG=0.0131; T=250; N=20000; CASH=1597000.0; RF=0.015; DIV=0.3454; TDIV=170
def gen(mu,seed=20261126,n=N):
    r=np.random.default_rng(seed); Z=r.standard_normal((n,T))
    return S0*np.exp(np.cumsum(mu-0.5*SIG**2+SIG*Z,axis=1))
# step: (side, px, qty, floor/ceil, label)  side='up' trims when c>=px; 'dn' adds/trims when c<=px
def run(P,steps,stop=8.73):
    n=P.shape[0]; out=np.zeros(n); she=np.zeros(n); inc=np.zeros(n); st=np.zeros(n); tr={}
    for k in range(n):
        p=P[k]; sh=3300.0; cash=CASH; done=set(); dead=False; drec=0.0
        for t in range(T):
            c=p[t]
            for j,(side,px,qty,lim,lbl) in enumerate(steps):
                if lbl in done: continue
                if side=='up' and c>=px and sh>lim:
                    qq=min(qty,sh-lim); sh-=qq; cash+=qq*c; done.add(lbl)
                elif side=='dn' and c<=px:
                    cap = lim if lim>sh else lim   # lim = target share count
                    if cap>sh: qq=min(qty,cap-sh); sh+=qq; cash-=qq*c; done.add(lbl)
                    elif sh>cap: qq=min(qty,sh-cap); sh-=qq; cash+=qq*c; done.add(lbl)
            if not dead and c<stop and sh>0: cash+=sh*c; sh=0.0; dead=True; st[k]=1
            if t==TDIV: drec=sh*DIV
        out[k]=cash*(1+RF*(T/252.))+sh*p[-1]+drec; she[k]=sh; inc[k]=drec
        for x in done: tr[x]=tr.get(x,0)+1
    return out,she,inc,st,tr
PURE=[]
STOPL=[]
ORIG=[('up',10.50,400,2500,'A1'),('up',11.00,400,2100,'A2'),('dn',9.56,700,1500,'B1'),('dn',9.29,700,800,'B2'),('dn',9.38,300,3900,'C1'),('dn',9.10,300,3900,'C2')]
ALT =[('up',11.20,300,3000,'A1'),('up',11.80,300,2700,'A2')]
ALTADD=[('up',11.20,300,3000,'A1'),('up',11.80,300,2700,'A2'),('dn',9.29,3000,6300,'C1'),('dn',8.95,1800,8100,'C2')]
for nm,mu in [("0",0.0),("+5%/yr",0.0002),("+10%/yr",0.0004),("-5%/yr",-0.0002)]:
    P=gen(mu); R={}
    for lab,st in [("PURE",PURE),("STOPL",STOPL),("ORIG",ORIG),("ALT",ALT),("ALTADD",ALTADD)]: R[lab]=run(P,st)
    b=R["PURE"][0]; be,b5,b1=np.mean(b),np.percentile(b,5),np.percentile(b,1)
    print("\n== drift %s | PURE(no stop) E=%.0f p05=%.0f p01=%.0f div=%.0f"%(nm,be,b5,b1,R["PURE"][2].mean()))
    for lab in ["STOPL","ORIG","ALT","ALTADD"]:
        v,se,inc,st,tr=R[lab]
        print("  %-6s E=%+6.0f(%7.0f) p05=%+7.0f p01=%+7.0f | stop=%.0f%% sh_end=%.0f div=%.0f | %s"%(
          lab,v.mean()-be,v.mean(),np.percentile(v,5)-b5,np.percentile(v,1)-b1,100*st.mean(),se.mean(),inc.mean(),
          " ".join("%s:%.0f%%"%(k,100*x/N) for k,x in sorted(tr.items()))))

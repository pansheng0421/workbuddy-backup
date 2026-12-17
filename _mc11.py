
import numpy as np
S0=10.05; sig=0.0131; T=250; N=20000; CASH=1597000.0; RF=0.015
def gen(mu,seed=20261126,n=N):
    r=np.random.default_rng(seed)
    Z=r.standard_normal((n,T)); P=S0*np.exp(np.cumsum(mu-0.5*sig**2+sig*Z,axis=1))
    return P
def run(P,cfg,div=0.3454,tdiv=170):
    n=P.shape[0]; acct=np.zeros(n); es=np.zeros(n)
    for k in range(n):
        p=P[k]; sh=3300.0; cash=CASH; drec=0.0; s=set()
        for t in range(T):
            c=p[t]; prev=p[t-1] if t else S0
            if 'ACC' not in s and cfg.get('acc') and c<=cfg['accPx'] and cfg['ceiling']-sh>0:
                q=min(cfg['acc'],cfg['ceiling']-sh); sh+=q; cash-=q*c; s.add('ACC')
            if 'A1' not in s and c>cfg['A1'] and sh>cfg['capA']: q=min(cfg['qA1'],sh-cfg['capA']); sh-=q; cash+=q*c; s.add('A1')
            if 'B1' not in s and c<cfg['B1'] and prev<cfg['B1'] and sh>cfg['capB']: q=min(cfg['qB1'],sh-cfg['capB']); sh-=q; cash+=q*c; s.add('B1')
            if 'D' not in s and t and c<8.73 and prev<8.73 and sh>0: cash+=sh*c; sh=0.0; s.add('D')
            if t==tdiv: drec=sh*div
        acct[k]=cash*(1+RF*(T/252.))+sh*p[-1]+drec; es[k]=sh
    return acct,es
base=dict(A1=999,capA=1e9,qA1=0,B1=0,qB1=0,capB=0,ceiling=3300,acc=0,accPx=0)
orig=dict(A1=10.50,capA=2500,qA1=400,B1=9.56,qB1=700,capB=1500,ceiling=3300,acc=0,accPx=0)
alt =dict(A1=11.20,capA=2700,qA1=300,B1=9.29,qB1=400,capB=1500,ceiling=3300,acc=0,accPx=0)
add5=dict(alt); add5.update(acc=4800,accPx=9.60,ceiling=8100)
add10=dict(alt); add10.update(acc=11300,accPx=9.60,ceiling=15000)
print("250个交易日(1年)口径，含2027年度分红0.3454元/股与现金1.5%%年息；组合总额163.0万")
for nm,mu in [("0",0.0),("+5%/yr",0.0002),("+10%/yr",0.0004),("-5%/yr",-0.0002)]:
    P=gen(mu); vh,eh=run(P,base); vo,_=run(P,orig); va,_=run(P,alt); v5,e5=run(P,add5); v10,_=run(P,add10)
    print("\n[drift %s]"%nm)
    for lab,v in [("HOLD",vh),("ORIG",vo),("ALT ",va),("+5%%",v5),("+10%%",v10)]:
        print("  %-5s E=%9.0f  ΔE=%+7.0f  p05=%9.0f Δp05=%+7.0f  p01=%9.0f Δp01=%+7.0f"%(
          lab,v.mean(),v.mean()-vh.mean(),np.percentile(v,5),np.percentile(v,5)-np.percentile(vh,5),np.percentile(v,1),np.percentile(v,1)-np.percentile(vh,1)))

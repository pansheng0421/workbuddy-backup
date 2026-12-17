
import numpy as np
S0=10.05; sig=0.0131; T=100; N=30000
def gen(mu,seed=20261126,n=N):
    r=np.random.default_rng(seed)
    Z=r.standard_normal((n,T)); P=S0*np.exp(np.cumsum(mu-0.5*sig**2+sig*Z,axis=1))
    rp=np.column_stack([np.full(n,S0),P]); i=np.abs(np.diff(rp,axis=1))/rp[:,:-1]
    A=1.13*np.exp(13.74*(i-0.0131))*np.exp(0.28*r.standard_normal((n,T)))
    return P,A
def run(P,A,cfg):
    n=P.shape[0]; val=np.zeros(n); tr={}; es=np.zeros(n)
    for k in range(n):
        p=P[k]; am=A[k]; sh=3300.0; cash=0.0; s=set()
        for t in range(T):
            c=p[t]; prev=p[t-1] if t else S0
            if 'A2' not in s and c>=cfg['A2'] and sh>cfg['capA']: q=min(cfg['qA2'],sh-cfg['capA']); sh-=q; cash+=q*c; s.add('A2')
            elif 'A1' not in s and c>cfg['A1'] and (cfg['gate']<=0 or am[t]>=cfg['gate']) and sh>cfg['capA']: q=min(cfg['qA1'],sh-cfg['capA']); sh-=q; cash+=q*c; s.add('A1')
            if 'ACC' not in s and cfg.get('acc') and c<=cfg['accPx']: q=min(cfg['acc'],cfg['ceiling']-sh); 
            if 'ACC' not in s and cfg.get('acc') and c<=cfg['accPx'] and cfg['ceiling']-sh>0: q=min(cfg['acc'],cfg['ceiling']-sh); sh+=q; cash-=q*c; s.add('ACC')
            if 'B1' not in s and c<cfg['B1'] and prev<cfg['B1'] and sh>cfg['capB']: q=min(cfg['qB1'],sh-cfg['capB']); sh-=q; cash+=q*c; s.add('B1')
            if 'C1' not in s and c<=cfg['C1'] and sh<cfg['ceiling']: q=min(cfg['qC1'],cfg['ceiling']-sh); sh+=q; cash-=q*c; s.add('C1')
            if 'B2' not in s and c<cfg['B2'] and prev<cfg['B2'] and sh>cfg['capC']: q=min(cfg['qB2'],sh-cfg['capC']); sh-=q; cash+=q*c; s.add('B2')
            if 'C2' not in s and c<=cfg['C2'] and sh<cfg['ceiling']: q=min(cfg['qC2'],cfg['ceiling']-sh); sh+=q; cash-=q*c; s.add('C2')
            if 'D' not in s and t and c<8.73 and prev<8.73 and sh>0: cash+=sh*c; sh=0.0; s.add('D')
        val[k]=cash+sh*p[-1]; es[k]=sh
        for x in s: tr[x]=tr.get(x,0)+1
    return val,tr,es
orig=dict(A1=10.50,A2=11.00,gate=1.8,qA1=400,qA2=400,capA=2500,B1=9.56,qB1=700,capB=1500,C1=9.38,qC1=300,B2=9.29,qB2=700,capC=0,C2=9.10,qC2=300,ceiling=3900)
alt =dict(A1=11.20,A2=11.80,gate=0.0,qA1=300,qA2=300,capA=2700,B1=9.29,qB1=400,capB=1500,C1=9.10,qC1=500,B2=8.95,qB2=400,capC=0,C2=8.80,qC2=500,ceiling=3900)
alt2=dict(alt); alt2.update(acc=4800,accPx=9.60,ceiling=8100)
for nm,mu in [("0",0.0),("+5",0.0005),("+12",0.0012),("-5",-0.0005)]:
    P,A=gen(mu); h=3300*P[:,-1]
    vo,to,eo=run(P,A,orig); va,ta,ea=run(P,A,alt); v2,t2,e2=run(P,A,alt2)
    print("\n[drift %s]"%nm)
    print(" HOLD %6.0f p05 %6.0f p01 %6.0f p95 %6.0f"%(h.mean(),np.percentile(h,5),np.percentile(h,1),np.percentile(h,95)))
    print(" ORIG %6.0f p05 %6.0f p01 %6.0f p95 %6.0f es%.0f"%(vo.mean(),np.percentile(vo,5),np.percentile(vo,1),np.percentile(vo,95),eo.mean()))
    print(" ALT  %6.0f p05 %6.0f p01 %6.0f p95 %6.0f es%.0f  d=%+.0f P>%.0f%%"%(va.mean(),np.percentile(va,5),np.percentile(va,1),np.percentile(va,95),ea.mean(),va.mean()-vo.mean(),100*(va>vo).mean()))
    print(" ALT+ %6.0f p05 %6.0f p01 %6.0f p95 %6.0f es%.0f  d=%+.0f P>%.0f%%  %s"%(v2.mean(),np.percentile(v2,5),np.percentile(v2,1),np.percentile(v2,95),e2.mean(),v2.mean()-vo.mean(),100*(v2>vo).mean(),{k:round(100*x/N) for k,x in t2.items()}))

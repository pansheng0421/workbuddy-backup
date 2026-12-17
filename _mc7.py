
import numpy as np
S0=10.05; sig=0.0131; T=100; N=30000
def gen(mu,seed=20261126,n=N):
    r=np.random.default_rng(seed)
    Z=r.standard_normal((n,T)); P=S0*np.exp(np.cumsum(mu-0.5*sig**2+sig*Z,axis=1))
    rp=np.column_stack([np.full(n,S0),P]); i=np.abs(np.diff(rp,axis=1))/rp[:,:-1]
    A=1.13*np.exp(13.74*(i-0.0131))*np.exp(0.28*r.standard_normal((n,T)))
    return P,A
def plan(P,A,cfg):
    n=P.shape[0]; val=np.zeros(n); tr={}
    for k in range(n):
        p=P[k]; am=A[k]; sh=3300.0; cash=0.0; s=set()
        for t in range(T):
            c=p[t]; prev=p[t-1] if t else S0
            if 'A2' not in s and c>=cfg['A2'] and sh-cfg['minA']>=200: sh-=400; cash+=400*c; s.add('A2')
            elif 'A1' not in s and c>cfg['A1'] and am[t]>=cfg['gate'] and sh-cfg['minA']>=200: sh-=400; cash+=400*c; s.add('A1')
            if cfg.get('C1') and 'C1' not in s and c<=cfg['C1'] and sh<=3600: sh+=300; cash-=300*c; s.add('C1')
            if cfg.get('C2') and 'C2' not in s and c<=cfg['C2'] and sh<=3600: sh+=300; cash-=300*c; s.add('C2')
            if 'B1' not in s and c<cfg['B1'] and prev<cfg['B1'] and sh>cfg['minB']: q=min(700,sh-cfg['minB']); sh-=q; cash+=q*c; s.add('B1')
            if 'B2' not in s and c<cfg['B2'] and prev<cfg['B2'] and sh>cfg['minC']: q=min(700,sh-cfg['minC']); sh-=q; cash+=q*c; s.add('B2')
            if 'D' not in s and t and c<8.73 and prev<8.73 and sh>0: cash+=sh*c; sh=0.0; s.add('D')
        val[k]=cash+sh*p[-1]
        for x in s: tr[x]=tr.get(x,0)+1
    return val,tr
base=dict(A1=10.50,A2=11.00,gate=1.8,B1=9.56,B2=9.29,C1=None,C2=None,minA=2500,minB=1500,minC=0)
alt =dict(A1=10.77,A2=11.80,gate=0.0,B1=9.29,B2=8.95,C1=9.68,C2=9.20,minA=2100,minB=2500,minC=1600)
for name,mu in [("drift 0",0.0),("drift +5%/100d",0.0005),("drift +12%/100d",0.0012),("drift -5%/100d",-0.0005)]:
    P,A=gen(mu); hold=3300*P[:,-1]
    vb,tb=plan(P,A,base); va,ta=plan(P,A,alt)
    print("\n%s"%name)
    print("  HOLD E=%6.0f p05=%6.0f p01=%6.0f"%(hold.mean(),np.percentile(hold,5),np.percentile(hold,1)))
    print("  BASE E=%6.0f (%+5.0f) p05=%6.0f p01=%6.0f  %s"%(vb.mean(),vb.mean()-hold.mean(),np.percentile(vb,5),np.percentile(vb,1),{k:round(100*x/N) for k,x in tb.items()}))
    print("  ALT  E=%6.0f (%+5.0f) p05=%6.0f p01=%6.0f  %s"%(va.mean(),va.mean()-hold.mean(),np.percentile(va,5),np.percentile(va,1),{k:round(100*x/N) for k,x in ta.items()}))
    print("  ALT-BASE=%+5.0f  P(ALT>BASE)=%.0f%%  P(ALT>HOLD)=%.0f%% P(BASE>HOLD)=%.0f%%"%(va.mean()-vb.mean(),100*(va>vb).mean(),100*(va>hold).mean(),100*(vb>hold).mean()))


import numpy as np
S0=10.05; sig=0.0131; T=100; N=80000
rng=np.random.default_rng(77)
def gen(mu,seed=77,n=N):
    r=np.random.default_rng(seed)
    Z=r.standard_normal((n,T)); P=S0*np.exp(np.cumsum(mu-0.5*sig**2+sig*Z,axis=1))
    rp=np.column_stack([np.full(n,S0),P]); i=np.abs(np.diff(rp,axis=1))/rp[:,:-1]
    A=1.13*np.exp(13.74*i-13.74*0.0131)*np.exp(0.28*r.standard_normal((n,T)))
    return P,A

def plan(P,A,cfg):
    n=P.shape[0]; val=np.zeros(n); sold=np.zeros(n); tr={}
    for k in range(n):
        p=P[k]; am=A[k]; sh=3300.0; cash=0.0; s=set()
        for t in range(T):
            c=p[t]; prev=p[t-1] if t else S0
            if cfg['A2'] and 'A2' not in s and c>=cfg['A2'] and sh>cfg['minA']: sh-=400; cash+=400*c; s.add('A2')
            elif cfg['A1'] and 'A1' not in s and c>cfg['A1'] and am[t]>=cfg['gate'] and sh>cfg['minA']: sh-=400; cash+=400*c; s.add('A1')
            if cfg['C1'] and 'C1' not in s and c<=cfg['C1'] and sh<3900: sh+=300; cash-=300*c; s.add('C1')
            if cfg['C2'] and 'C2' not in s and c<=cfg['C2'] and sh<3900: sh+=300; cash-=300*c; s.add('C2')
            if cfg['B1'] and 'B1' not in s and c<cfg['B1'] and prev<cfg['B1'] and sh>cfg['minB']: q=min(700,sh-cfg['minB']); sh-=q; cash+=q*c; s.add('B1')
            if cfg['B2'] and 'B2' not in s and c<cfg['B2'] and prev<cfg['B2'] and sh>cfg['minC']: q=min(700,sh-cfg['minC']); sh-=q; cash+=q*c; s.add('B2')
            if 'D' not in s and t and c<8.73 and prev<8.73 and sh>0: cash+=sh*c; s.add('D')
        val[k]=cash+sh*p[-1]; sold[k]=3300-sh
        for x in s: tr[x]=tr.get(x,0)+1
    return val,sold,tr

base=dict(A1=10.50,A2=11.00,gate=1.8,B1=9.56,B2=9.29,C1=None,C2=None,minA=2500,minB=1500,minC=0)
alt =dict(A1=10.77,A2=11.80,gate=0.0,B1=9.29,B2=8.95,C1=9.68,C2=9.20,minA=2500,minB=2500,minC=1600)

for name,mu in [("drift 0",0.0),("drift +5%",0.0005),("drift +12%",0.0012),("drift -5%",-0.0005)]:
    P,A=gen(mu); hold=3300*P[:,-1]
    vb,sb,tb=plan(P,A,base); va,sa,ta=plan(P,A,alt)
    print("\n== %s =="%name)
    print("   HOLD E=%.0f p05=%.0f p01=%.0f"%(hold.mean(),np.percentile(hold,5),np.percentile(hold,1)))
    print("   BASE E=%.0f (%+.0f) p05=%.0f Esold=%.0f %s"%(vb.mean(),vb.mean()-hold.mean(),np.percentile(vb,5),sb.mean(),{k:round(100*x/N,1) for k,x in tb.items()}))
    print("   ALT  E=%.0f (%+.0f) p05=%.0f Esold=%.0f %s"%(va.mean(),va.mean()-hold.mean(),np.percentile(va,5),sa.mean(),{k:round(100*x/N,1) for k,x in ta.items()}))
    print("   ALT-BASE E=%+.0f  P(ALT>BASE)=%.0f%%"%( (va-vb).mean(), 100*(va>vb).mean()))

# conditional stats on driftless
P,A=gen(0.0)
cross=(P>10.50).any(axis=1)
print("\nP(cross 10.50)=%.1f%%"%(100*cross.mean()))
print("  among crossings, terminal mean %.2f, P(term<10.50)=%.0f%%"%(P[cross,-1].mean(),100*(P[cross,-1]<10.50).mean()))
b1=(P<9.56).cumsum(axis=1)
b1f=(b1>=2).any(axis=1)
print("P(B1 pattern)=%.1f%%"%(100*b1f.mean()))
print("  among B1, P(later hit 8.73)=%.0f%%, terminal mean %.2f, P(term>9.56)=%.0f%%"%(
 100*((P[b1f]<8.73).any(axis=1)).mean(), P[b1f,-1].mean(), 100*(P[b1f,-1]>9.56).mean()))
print("  among B1&not D, terminal mean %.2f"%(P[b1f & ~(P<8.73).any(axis=1),-1].mean()))

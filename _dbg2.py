
import numpy as np
S0=10.05; sig=0.0131; T=100; N=3000
def gen(mu,seed=77,n=N):
    r=np.random.default_rng(seed)
    Z=r.standard_normal((n,T)); P=S0*np.exp(np.cumsum(mu-0.5*sig**2+sig*Z,axis=1))
    rp=np.column_stack([np.full(n,S0),P]); i=np.abs(np.diff(rp,axis=1))/rp[:,:-1]
    A=1.13*np.exp(13.74*i-13.74*0.0131)*np.exp(0.28*r.standard_normal((n,T)))
    return P,A
def plan(P,A,cfg,trace_i=None):
    n=P.shape[0]; val=np.zeros(n); sold=np.zeros(n); tr={}
    for k in range(n):
        p=P[k]; am=A[k]; sh=3300.0; cash=0.0; s=set(); log=[]
        for t in range(T):
            c=p[t]; prev=p[t-1] if t else S0
            if cfg['A2'] and 'A2' not in s and c>=cfg['A2'] and sh>cfg['minA']: sh-=400; cash+=400*c; s.add('A2'); log.append(('A2',t,round(c,2)))
            elif cfg['A1'] and 'A1' not in s and c>cfg['A1'] and am[t]>=cfg['gate'] and sh>cfg['minA']: sh-=400; cash+=400*c; s.add('A1'); log.append(('A1',t,round(c,2)))
            if cfg['C1'] and 'C1' not in s and c<=cfg['C1'] and sh<3900: sh+=300; cash-=300*c; s.add('C1')
            if cfg['C2'] and 'C2' not in s and c<=cfg['C2'] and sh<3900: sh+=300; cash-=300*c; s.add('C2')
            if cfg['B1'] and 'B1' not in s and c<cfg['B1'] and prev<cfg['B1'] and sh>cfg['minB']: q=min(700,sh-cfg['minB']); sh-=q; cash+=q*c; s.add('B1'); log.append(('B1',t,round(c,2),q))
            if cfg['B2'] and 'B2' not in s and c<cfg['B2'] and prev<cfg['B2'] and sh>cfg['minC']: q=min(700,sh-cfg['minC']); sh-=q; cash+=q*c; s.add('B2'); log.append(('B2',t,round(c,2),q))
            if 'D' not in s and t and c<8.73 and prev<8.73 and sh>0: cash+=sh*c; log.append(('D',t,round(c,2),sh)); sh=0; s.add('D')
        val[k]=cash+sh*p[-1]; sold[k]=3300-sh
        if trace_i is not None and k==trace_i: print("   trace",log)
        for x in s: tr[x]=tr.get(x,0)+1
    return val,sold,tr
base=dict(A1=10.50,A2=11.00,gate=1.8,B1=9.56,B2=9.29,C1=None,C2=None,minA=2500,minB=1500,minC=0)
P,A=gen(0.0); hold=3300*P[:,-1]
v,s,tr=plan(P,A,base,trace_i=0)
print("HOLD %.0f BASE %.0f"%(hold.mean(),v.mean()))
print("mean end shares %.0f  mean cash? val-share"%(s.mean()))
print("mean P_T %.3f"%P[:,-1].mean(), "sum check: val mean %.0f"%(v.mean()))
print("max val %.0f min val %.0f p99 %.0f"%(v.max(),v.min(),np.percentile(v,99)))
print("val>hold frac %.0f%%"%(100*(v>hold).mean()))
print("mean(shares*P_T) for nonsold %.0f"%( (3300-s.mean())*P[:,-1].mean()))

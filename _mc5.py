
import numpy as np
S0=10.05; sig=0.0131; T=100
def mk(mu,N=50000,seed=5):
    rng=np.random.default_rng(seed)
    Z=rng.standard_normal((N,T))
    P=S0*np.exp(np.cumsum(mu-0.5*sig**2+sig*Z,axis=1))
    A=1.13*np.exp(0.38*rng.standard_normal((N,T)))
    i=np.abs(np.diff(np.column_stack([np.full(N,S0),P]),axis=1))/np.column_stack([np.full(N,S0),P])[:,:-1]
    A=1.13*np.exp(13.74*i-13.74*0.0131)*np.exp(0.28*rng.standard_normal((N,T)))
    return P,A

def run(P,A,mode):
    N=P.shape[0]; val=np.zeros(N); sold=np.zeros(N); tr={}
    for k in range(N):
        p=P[k]; am=A[k]; sh=3300.0; cash=0.0; s={}
        def fired(key): return s.get(key,False)
        for t in range(T):
            c=p[t]
            if mode=='base':
                if not fired('A2') and c>=11.00 and sh>2500: sh-=400; cash+=400*c; s['A2']=1
                elif not fired('A1') and c>10.50 and am[t]>=1.8 and sh>2500: sh-=400; cash+=400*c; s['A1']=1
                if t>=1 and not fired('B1') and p[t]<9.56 and p[t-1]<9.56 and sh>1500: sh-=700; cash+=700*c; s['B1']=1
                if t>=1 and not fired('B2') and p[t]<9.29 and p[t-1]<9.29 and sh>0: q=min(700,sh); sh-=q; cash+=q*c; s['B2']=1
            elif mode=='v1':  # remove B1/B2, keep A1 (no gate) A2, D
                if not fired('A2') and c>=11.00 and sh>2900: sh-=400; cash+=400*c; s['A2']=1
                elif not fired('A1') and c>10.50 and sh>2900: sh-=400; cash+=400*c; s['A1']=1
            elif mode=='v2':  # B1->9.29 merged, B2->8.95, buy 300@9.68 & 300@9.29
                if not fired('A2') and c>=11.00 and sh>2500: sh-=400; cash+=400*c; s['A2']=1
                elif not fired('A1') and c>10.50 and sh>2500: sh-=400; cash+=400*c; s['A1']=1
                if not fired('C1') and c<=9.68 and sh<3900: sh+=300; cash-=300*c; s['C1']=1
                if not fired('C2') and c<=9.29 and sh<3900: sh+=300; cash-=300*c; s['C2']=1
                if t>=1 and not fired('B1') and p[t]<9.29 and p[t-1]<9.29 and sh>2500: sh-=700; cash+=700*c; s['B1']=1
                if t>=1 and not fired('B2') and p[t]<8.95 and p[t-1]<8.95 and sh>1600: q=min(700,sh); sh-=q; cash+=q*c; s['B2']=1
            elif mode=='v3':  # v2 + raise A1 to 10.77 / A2 to 11.80
                if not fired('A2') and c>=11.80 and sh>2500: sh-=400; cash+=400*c; s['A2']=1
                elif not fired('A1') and c>10.77 and sh>2500: sh-=400; cash+=400*c; s['A1']=1
                if not fired('C1') and c<=9.68 and sh<3900: sh+=300; cash-=300*c; s['C1']=1
                if not fired('C2') and c<=9.29 and sh<3900: sh+=300; cash-=300*c; s['C2']=1
                if t>=1 and not fired('B1') and p[t]<9.29 and p[t-1]<9.29 and sh>2500: sh-=700; cash+=700*c; s['B1']=1
                if t>=1 and not fired('B2') and p[t]<8.95 and p[t-1]<8.95 and sh>1600: q=min(700,sh); sh-=q; cash+=q*c; s['B2']=1
            if t>=1 and p[t]<8.73 and p[t-1]<8.73 and sh>0: cash+=sh*c; sh=0
        val[k]=cash+sh*p[-1]; sold[k]=3300-sh
        for kk in s: tr[kk]=tr.get(kk,0)+1
    return val,sold,tr

for name,mu in [("drift 0",0.0),("drift +5%",0.0005),("drift +12%",0.0012)]:
    P,A=mk(mu); hold=3300*P[:,-1]; print("\n=====",name,"=====")
    print("HOLD  E=%.0f p05=%.0f p01=%.0f"%(hold.mean(),np.percentile(hold,5),np.percentile(hold,1)))
    for m in ['base','v1','v2','v3']:
        v,s,tr=run(P,A,m)
        print("%-5s E=%.0f (%+.0f) p05=%.0f p01=%.0f Esold=%.0f P(<hold)=%.0f%% trig=%s"%(m,v.mean(),v.mean()-hold.mean(),np.percentile(v,5),np.percentile(v,1),s.mean(),100*(v<hold).mean(),{k:round(100*x/len(v),1) for k,x in tr.items()}))

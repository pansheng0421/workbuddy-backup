
import numpy as np
rng=np.random.default_rng(23)
S0=10.05; sig=0.0131; T=100; N=80000
Z=rng.standard_normal((N,T)); paths=S0*np.exp(np.cumsum(-0.5*sig**2+sig*Z,axis=1))
Z2=rng.standard_normal((N,T)); amount=1.13*np.exp(0.38*Z2)
hold=3300*paths[:,-1]

def sim_plan(paths, amount, use_A1=True, use_A2=True, use_B1=True, use_B2=True, use_D=True, a1_gate=1.8):
    N=paths.shape[0]; val=np.zeros(N); sold=np.zeros(N); trig={k:0 for k in ['A1','A2','B1','B2','D']}
    dhit_masks=[]
    for i in range(N):
        p=paths[i]; am=amount[i]; sh=3300; cash=0.0
        a1=a2=b1=b2=d=False
        for t in range(T):
            c=p[t]
            if use_A2 and not a2 and c>=11.00 and sh>2500: sh-=400; cash+=400*c; a2=True; trig['A2']+=1
            elif use_A1 and not a1 and c>10.50 and am[t]>=a1_gate and sh>2500: sh-=400; cash+=400*c; a1=True; trig['A1']+=1
            if use_B1 and t>=1 and not b1 and p[t]<9.56 and p[t-1]<9.56 and sh>1500: sh-=700; cash+=700*c; b1=True; trig['B1']+=1
            if use_B2 and t>=1 and not b2 and p[t]<9.29 and p[t-1]<9.29 and sh>0:
                q=min(700,sh); sh-=q; cash+=q*c; b2=True; trig['B2']+=1
            if use_D and t>=1 and not d and p[t]<8.73 and p[t-1]<8.73 and sh>0: cash+=sh*c; sh=0; d=True; trig['D']+=1
        val[i]=cash+sh*p[-1]; sold[i]=3300-sh
        dhit_masks.append(d)
    return val,sold,trig,np.array(dhit_masks)

base,soldb,trb,dm=sim_plan(paths,amount)
print("BASE      E=%.0f p05=%.0f p01=%.0f Esold=%.0f"%(base.mean(),np.percentile(base,5),np.percentile(base,1),soldb.mean()))
print("HOLD      E=%.0f p05=%.0f p01=%.0f"%(hold.mean(),np.percentile(hold,5),np.percentile(hold,1)))
print("trig", trb)

for label,kw in [("no A1",dict(use_A1=False)),("no A2",dict(use_A2=False)),("no A1A2",dict(use_A1=False,use_A2=False)),
                 ("no B1",dict(use_B1=False)),("no B1B2",dict(use_B1=False,use_B2=False)),("no D",dict(use_D=False)),
                 ("no A1A2B1B2",dict(use_A1=False,use_A2=False,use_B1=False,use_B2=False))]:
    v,s,tr,_=sim_plan(paths,amount,**kw)
    print("%-12s E=%.0f (d%+0.0f) p05=%.0f (d%+0.0f) p01=%.0f  Esold=%.0f"%(label,v.mean(),v.mean()-base.mean(),np.percentile(v,5),np.percentile(v,5)-np.percentile(base,5),np.percentile(v,1),s.mean()))

print()
print("P(D fired) = %.1f%%"%(100*dm.mean()))
print("E[S_T | D fired] = %.2f"%(paths[dm,-1].mean()))
print("P(S_T>10.05 | D fired) = %.1f%%"%(100*(paths[dm,-1]>10.05).mean()))
print("P(S_T>9.56 | D fired) = %.1f%%"%(100*(paths[dm,-1]>9.56).mean()))
print("E[S_T | not D] = %.2f"%(paths[~dm,-1].mean()))

# vol vs dividend
print()
print("annual sigma in yuan: %.0f"%(33165*0.2072), "annual dividend: %.0f"%(3300*0.3454))
print("ratio %.1f"%(33165*0.2072/(3300*0.3454)))
# per-day sigma in yuan
print("daily sigma yuan: %.0f"%(33165*0.0131))

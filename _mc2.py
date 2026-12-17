
import numpy as np
rng=np.random.default_rng(11)
S0=10.05; sig=0.0131; T=100
def sim(mu_daily, N=60000):
    Z=rng.standard_normal((N,T))
    return S0*np.exp(np.cumsum(mu_daily-0.5*sig**2+sig*Z,axis=1))

def plan(paths, amount):
    N=paths.shape[0]; val=np.zeros(N); sold=np.zeros(N)
    tr={k:0 for k in ['A1','A2','B1','B2','D']}
    for i in range(N):
        p=paths[i]; am=amount[i]; sh=3300; cash=0.0
        a1=a2=b1=b2=d=False
        for t in range(T):
            c=p[t]
            if not a2 and c>=11.00 and sh>2500: sh-=400; cash+=400*c; a2=True; tr['A2']+=1
            elif not a1 and c>10.50 and am[t]>=1.8 and sh>2500: sh-=400; cash+=400*c; a1=True; tr['A1']+=1
            if t>=1 and not b1 and p[t]<9.56 and p[t-1]<9.56 and sh>1500: sh-=700; cash+=700*c; b1=True; tr['B1']+=1
            if t>=1 and not b2 and p[t]<9.29 and p[t-1]<9.29 and sh>0:
                q=min(700,sh); sh-=q; cash+=q*c; b2=True; tr['B2']+=1
            if t>=1 and not d and p[t]<8.73 and p[t-1]<8.73 and sh>0: cash+=sh*c; sh=0; d=True; tr['D']+=1
        val[i]=cash+sh*p[-1]; sold[i]=3300-sh
    return val,sold,tr

def aggr(paths):
    N=paths.shape[0]; val=np.zeros(N); shares_extra=np.zeros(N)
    for i in range(N):
        p=paths[i]; sh=3300; cash=0.0; b600a=b600b=t400=False
        for t in range(T):
            c=p[t]
            if not b600a and c<=9.68: sh+=600; cash-=600*c; b600a=True
            if not b600b and c<=9.20: sh+=600; cash-=600*c; b600b=True
            if not t400 and c>=11.20 and sh>2900: sh-=400; cash+=400*c; t400=True
            if t>=1 and p[t]<8.73 and p[t-1]<8.73:
                cash+=sh*p[t]; sh=0; break
        val[i]=cash+sh*p[-1]; shares_extra[i]=sh
    return val,shares_extra

for name,mu in [("drift 0",0.0),("drift +5%/100td",0.05/100),("drift -5%/100td",-0.05/100)]:
    paths=sim(mu)
    Z2=rng.standard_normal((paths.shape[0],T)); amount=1.13*np.exp(0.38*Z2)
    val,sold,tr=plan(paths,amount)
    hold=3300*paths[:,-1]
    print(f"\n=== {name} ===")
    print("  plan triggers %:", {k:round(100*v/paths.shape[0],1) for k,v in tr.items()})
    print("  E[sold shares]", round(sold.mean(),0), f"({100*sold.mean()/3300:.1f}%)  E[end shares]", round(3300-sold.mean(),0))
    print("  E[plan]", round(val.mean(),0), " E[hold]", round(hold.mean(),0), " diff", round((val-hold).mean(),0))
    print("  p05 plan/hold", round(np.percentile(val,5),0), round(np.percentile(hold,5),0))
    av,sh=aggr(paths)
    print("  E[aggr]", round(av.mean(),0), " p05", round(np.percentile(av,5),0), " E[shares]", round(sh.mean(),0))
    print("  P(aggr>plan)", round(100*(av>val).mean(),1), "%   P(aggr<hold)", round(100*(av<hold).mean(),1),"%")
    print("  max drawdown-ish: p01 plan/hold/aggr", round(np.percentile(val,1),0), round(np.percentile(hold,1),0), round(np.percentile(av,1),0))

# scenario table at fixed prices
print("\n=== fixed-price scenarios (no dividends in window) ===")
for P in [8.73,9.29,9.56,10.05,10.50,11.20,12.04]:
    hold=3300*P
    print(f"  P={P}: hold {hold:,.0f}", end="")
print()


import numpy as np, json
rng = np.random.default_rng(7)

# --- empirical 68-day check on A1 joint condition ---
csv = """2026-08-17,8.64,6598000
2026-08-18,8.60,7612000
2026-08-19,8.79,14455100
2026-08-20,8.78,10277100
2026-08-21,8.73,6685100
2026-08-24,8.86,8856200
2026-08-25,8.83,7242600
2026-08-26,8.92,8877800
2026-08-27,8.84,8429900
2026-08-28,8.93,7753300
2026-08-31,9.01,11276400
2026-09-01,9.13,10004300
2026-09-02,9.05,8914100
2026-09-03,9.08,7777200
2026-09-04,9.07,7302800
2026-09-07,9.14,10157500
2026-09-08,9.14,12547900
2026-09-09,9.32,10596100
2026-09-10,9.37,11096700
2026-09-11,9.37,9550100
2026-09-14,9.45,9743600
2026-09-15,9.44,12964600
2026-09-16,9.47,11024300
2026-09-17,9.61,12834400
2026-09-18,9.51,12490300
2026-09-21,9.65,12364500
2026-09-22,9.63,7646800
2026-09-23,9.55,5300900
2026-09-24,9.61,7475900
2026-09-28,9.72,10424600
2026-09-29,9.95,12267500
2026-09-30,9.92,15110500
2026-10-08,9.91,10679400
2026-10-09,9.90,12809100
2026-10-12,9.69,19161500
2026-10-13,9.65,21402000
2026-10-14,10.05,19206200
2026-10-15,9.84,12787100
2026-10-16,9.74,12191900
2026-10-19,9.84,12016800
2026-10-20,9.76,11238900
2026-10-21,9.76,11318800
2026-10-22,9.33,15563800
2026-10-23,9.35,15638000
2026-10-26,9.31,11378400
2026-10-27,9.43,12672200
2026-10-28,9.65,13004800
2026-10-29,9.65,8998900
2026-10-30,10.01,14860500
2026-11-02,9.90,21328200
2026-11-03,9.79,19014800
2026-11-04,9.76,14711600
2026-11-05,9.68,12151000
2026-11-06,9.75,10521200
2026-11-09,9.74,8953100
2026-11-10,9.79,9597300
2026-11-11,9.74,7731500
2026-11-12,9.63,10128100
2026-11-13,9.66,9281100
2026-11-16,9.83,10964200
2026-11-17,9.93,11680900
2026-11-18,9.98,11078400
2026-11-19,10.07,11861700
2026-11-20,10.22,17726100
2026-11-23,10.03,17267700
2026-11-24,10.01,12473800
2026-11-25,9.90,10606500
2026-11-26,10.05,12688200"""
rows=[l.split(',') for l in csv.strip().split('\n')]
dates=[r[0] for r in rows]; close=np.array([float(r[1]) for r in rows]); vol=np.array([float(r[2]) for r in rows])
amt = close*vol/1e8   # 亿元, approx
big = amt>=1.8
print("n_days", len(rows), "days amt>=1.8e8:", int(big.sum()), "pct", round(100*big.mean(),1))
for d,c,a in zip(dates,close,amt):
    if a>=1.7: print("  ", d, c, round(a,3))
print("max close among big-amt days:", close[big].max() if big.any() else None)
print("joint (close>10.50 and amt>=1.8):", int(((close>10.50)&big).sum()))
print("max close overall:", close.max(), "max amt:", round(amt.max(),3))
print("mean amt:", round(amt.mean(),3), "median:", round(float(np.median(amt)),3))

# --- first passage probabilities (driftless) ---
S0=10.05; sig=0.0131; T=100
from math import log, sqrt
import math
def Phi(x): return 0.5*(1+math.erf(x/math.sqrt(2)))
def p_up(b): return min(1.0, 2*Phi(-log(b/S0)/(sig*sqrt(T))))
def p_dn(b): return min(1.0, 2*Phi(log(b/S0)/(sig*sqrt(T)))-0)  # placeholder
print("\n--- P(touch) over 100 td, sigma=1.31%/day, zero drift ---")
for b in [10.50,10.60,10.77,11.00,11.20,11.80,12.04]:
    print("  up", b, round(p_up(b),3))
for b in [9.87,9.68,9.56,9.38,9.29,9.20,8.73]:
    print("  dn", b, round(2*Phi(log(b/S0)/(sig*sqrt(T))),3))

# --- Monte Carlo: plan vs aggressive alternative ---
N=120000
Z=rng.standard_normal((N,T))
paths=S0*np.exp(np.cumsum(-0.5*sig**2+sig*Z,axis=1))
Z2=rng.standard_normal((N,T))
amount=1.13*np.exp(0.38*Z2)     # 亿元, median 1.13

def run_plan(paths, amount):
    res=np.zeros(N); s1=np.zeros(N,bool); s2=np.zeros(N,bool); b1=np.zeros(N,bool); b2=np.zeros(N,bool); dd=np.zeros(N,bool)
    val=np.zeros(N)
    for i in range(N):
        p=paths[i]; am=amount[i]; sh=3300; cash=0.0
        for t in range(T):
            c=p[t]
            if (not s2[i]) and c>=11.00 and sh>2500:
                sh-=400; cash+=400*c; s2[i]=True
            elif (not s1[i]) and c>10.50 and am[t]>=1.8 and sh>2500:
                sh-=400; cash+=400*c; s1[i]=True
            if t>=1 and p[t]<9.56 and p[t-1]<9.56 and (not b1[i]) and sh>1500:
                sh-=700; cash+=700*c; b1[i]=True
            elif t>=1 and p[t]<9.29 and p[t-1]<9.29 and (not b2[i]) and sh>0:
                sh-=700 if sh>700 else sh; cash+=sh*0; # fix below
                b2[i]=True
            if t>=1 and p[t]<8.73 and p[t-1]<8.73 and sh>0 and (not dd[i]):
                cash+=sh*c; sh=0; dd[i]=True
        val[i]=cash+sh*p[-1]
    return val,(s1,s2,b1,b2,dd)

# simpler correct b2 handling: redo with explicit
def run_plan2(paths, amount):
    val=np.zeros(N); trig={k:0 for k in ['A1','A2','B1','B2','D']}
    sold=np.zeros(N)
    for i in range(N):
        p=paths[i]; am=amount[i]; sh=3300; cash=0.0; a1=a2=b1=b2=d=False
        for t in range(T):
            c=p[t]
            if not a2 and c>=11.00 and sh>2500:
                sh-=400; cash+=400*c; a2=True; trig['A2']+=1
            elif not a1 and c>10.50 and am[t]>=1.8 and sh>2500:
                sh-=400; cash+=400*c; a1=True; trig['A1']+=1
            if t>=1 and not b1 and p[t]<9.56 and p[t-1]<9.56 and sh>1500:
                sh-=700; cash+=700*c; b1=True; trig['B1']+=1
            if t>=1 and not b2 and p[t]<9.29 and p[t-1]<9.29 and sh>0:
                q=min(700,sh); sh-=q; cash+=q*c; b2=True; trig['B2']+=1
            if t>=1 and not d and p[t]<8.73 and p[t-1]<8.73 and sh>0:
                cash+=sh*c; sh=0; d=True; trig['D']+=1
        val[i]=cash+sh*p[-1]; sold[i]=3300-sh
    return val,trig,sold

val,trig,sold=run_plan2(paths,amount)
hold=3300*paths[:,-1]
print("\n--- MC plan ---")
for k,v in trig.items(): print("  P",k, round(100*v/N,1),"%")
print("  mean sold shares", round(sold.mean(),0))
print("  plan mean", round(val.mean(),0), "hold mean", round(hold.mean(),0), "diff", round((val-hold).mean(),0))
print("  plan 5pct", round(np.percentile(val,5),0), "hold 5pct", round(np.percentile(hold,5),0))
print("  P(plan<hold)", round(100*(val<hold).mean(),1),"%")

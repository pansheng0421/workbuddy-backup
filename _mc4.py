
import numpy as np, csv, io
raw = """2026-08-17,8.64,6598000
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
rows=[l.split(',') for l in raw.strip().split('\n')]
amt=np.array([float(r[1])*float(r[2])/1e8 for r in rows])
close=np.array([float(r[1]) for r in rows])
# use actual exchange amount for 11-20 (1.7975) vs approx 1.812 -> show both
print("approx amt stats: mean %.3f median %.3f max %.3f"%(amt.mean(),np.median(amt),amt.max()))
for th in [1.5,1.6,1.7,1.8,1.9,2.0]:
    print("  days>=%.1f: %d/68 = %.1f%%  (pct rank of threshold = %.1f)"%(th,(amt>=th).sum(),100*(amt>=th).mean(),100*(amt<th).mean()))
print("  amt p90 %.3f p95 %.3f"%(np.percentile(amt,90),np.percentile(amt,95)))
print("  top6:", np.sort(amt)[-6:])

# ---- Monte Carlo for alternative ----
rng=np.random.default_rng(31)
S0=10.05; sig=0.0131; T=100; N=60000
Z=rng.standard_normal((N,T)); paths=S0*np.exp(np.cumsum(-0.5*sig**2+sig*Z,axis=1))
Z2=rng.standard_normal((N,T)); amount=1.13*np.exp(0.38*Z2)

def base_plan(p, am):
    sh=3300; cash=0.0; a1=a2=b1=b2=d=False; sold=0; bought=0
    for t in range(T):
        c=p[t]
        if not a2 and c>=11.00 and sh>2500: sh-=400; cash+=400*c; a2=True
        elif not a1 and c>10.50 and am[t]>=1.8 and sh>2500: sh-=400; cash+=400*c; a1=True
        if t>=1 and not b1 and p[t]<9.56 and p[t-1]<9.56 and sh>1500: sh-=700; cash+=700*c; b1=True
        if t>=1 and not b2 and p[t]<9.29 and p[t-1]<9.29 and sh>0:
            q=min(700,sh); sh-=q; cash+=q*c; b2=True
        if t>=1 and not d and p[t]<8.73 and p[t-1]<8.73 and sh>0: cash+=sh*c; sh=0; d=True
    return cash+sh*p[-1], 3300-sh

def alt_plan(p, am):
    sh=3300; cash=0.0; c1=c2=a2=b1=b2=d=False; sold=0; bought=0
    for t in range(T):
        c=p[t]
        if not c1 and c<=9.68 and sh<=3600: sh+=300; cash-=300*c; c1=True; bought+=300
        if not c2 and c<=9.38 and sh<=3600: sh+=300; cash-=300*c; c2=True; bought+=300
        if not a2 and c>=11.80 and sh>2900: sh-=400; cash+=400*c; a2=True; sold+=400
        if t>=1 and not b1 and p[t]<9.29 and p[t-1]<9.29 and sh>2900: sh-=400; cash+=400*c; b1=True; sold+=400
        if t>=1 and not b2 and p[t]<9.00 and p[t-1]<9.00 and sh>2400: sh-=500; cash+=500*c; b2=True; sold+=500
        if t>=1 and not d and p[t]<8.73 and p[t-1]<8.73 and sh>0: cash+=sh*c; sh=0; d=True
    return cash+sh*p[-1], sold, bought

bv=np.zeros(N); bs=np.zeros(N); av=np.zeros(N); asold=np.zeros(N); abought=np.zeros(N)
b1fire=np.zeros(N,bool); b1buyback=np.zeros(N,bool)
for i in range(N):
    bv[i],bs[i]=base_plan(paths[i],amount[i])
    av[i],asold[i],abought[i]=alt_plan(paths[i],amount[i])
    p=paths[i]
    # did base sell on B1 and end above 10.05?
    if (p<9.56).any():
        idx=np.where(p<9.56)[0]
        if idx.size>=2: b1fire[i]=True
    b1buyback[i]=b1fire[i] and p[-1]>10.05
hold=3300*paths[:,-1]

print("\n=== MC 100td driftless ===")
print("HOLD   E=%.0f p05=%.0f p01=%.0f"%(hold.mean(),np.percentile(hold,5),np.percentile(hold,1)))
print("BASE   E=%.0f p05=%.0f p01=%.0f  Esold=%.0f"%(bv.mean(),np.percentile(bv,5),np.percentile(bv,1),bs.mean()))
print("ALT    E=%.0f p05=%.0f p01=%.0f  Esold=%.0f Ebought=%.0f"%(av.mean(),np.percentile(av,5),np.percentile(av,1),asold.mean(),abought.mean()))
print("P(ALT>BASE) %.1f%%  E[ALT-BASE] %.0f"%(100*(av>bv).mean(),(av-bv).mean()))
print("P(ALT<HOLD) %.1f%%  P(BASE<HOLD) %.1f%%"%(100*(av<hold).mean(),100*(bv<hold).mean()))
print("worst 1%%: HOLD %.0f BASE %.0f ALT %.0f"%(np.percentile(hold,1),np.percentile(bv,1),np.percentile(av,1)))
print("P(B1 zone touched) %.1f%%, P(touched AND S_T>10.05) %.1f%%"%(100*b1fire.mean(),100*b1buyback.mean()))
# conditional: in paths where B1 fired and recovered, base sold 700 at ~9.5 and ended higher
m=b1buyback
if m.any():
    print("  in those paths: mean S_T %.2f, base E %.0f vs hold %.0f, gap %.0f"%(paths[m,-1].mean(),bv[m].mean(),hold[m].mean(),(hold-bv)[m].mean()))

import numpy as np
S0=10.05; sig=0.0131; T=100; N=20000
r=np.random.default_rng(77)
Z=r.standard_normal((N,T)); P=S0*np.exp(np.cumsum(0-0.5*sig**2+sig*Z,axis=1))
print("mean terminal price %.3f (S0=%.2f)"%(P[:,-1].mean(),S0))
print("mean max %.2f"%P.max(axis=1).mean())
# check a path
p=P[0]; print("path0 first 5:",np.round(p[:5],2),"last",round(p[-1],2))

def trace(p):
    sh=3300.0; cash=0.0; s=set(); log=[]
    for t in range(T):
        c=p[t]; prev=p[t-1] if t else S0
        if 'A2' not in s and c>=11.00 and sh>2500: sh-=400; cash+=400*c; s.add('A2'); log.append((t,'A2',round(c,2)))
        elif 'A1' not in s and c>10.50 and sh>2500: sh-=400; cash+=400*c; s.add('A1'); log.append((t,'A1',round(c,2)))
        if 'B1' not in s and c<9.56 and prev<9.56 and sh>1500: q=min(700,sh-1500); sh-=q; cash+=q*c; s.add('B1'); log.append((t,'B1',round(c,2),q))
        if 'B2' not in s and c<9.29 and prev<9.29 and sh>0: q=min(700,sh); sh-=q; cash+=q*c; s.add('B2'); log.append((t,'B2',round(c,2),q))
        if 'D' not in s and t and c<8.73 and prev<8.73 and sh>0: cash+=sh*c; s.add('D'); log.append((t,'D',round(c,2),sh)); sh=0
    return cash+sh*p[-1], sh, cash, log
for i in range(5):
    v,sh,cash,log=trace(P[i]); print(i,"val %.0f sh %.0f cash %.0f"%(v,sh,cash),log[:6])
vals=np.array([trace(P[i])[0] for i in range(2000)])
print("mean of 2000: %.0f  vs hold %.0f"%(vals.mean(),3300*P[:2000,-1].mean()))

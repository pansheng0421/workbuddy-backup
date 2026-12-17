
import numpy as np
rows=[l.split(',') for l in open('_series.csv').read().strip().split('\n') if l.strip()]
close=np.array([float(r[1]) for r in rows]); vol=np.array([float(r[2]) for r in rows])
amt=close*vol/1e8
ret=np.diff(close)/close[:-1]
a=amt[1:]; ar=np.abs(ret)
print("corr(amount, |ret|) = %.3f"%np.corrcoef(a,ar)[0,1])
for lo,hi in [(0,0.01),(0.01,0.02),(0.02,0.03),(0.03,1)]:
    m=(ar>=lo)&(ar<hi)
    if m.sum(): print("  |ret| %.0f-%.0f%%: n=%d mean amt %.2f  P(amt>=1.8)=%.0f%%"%(lo*100,hi*100,m.sum(),a[m].mean(),100*(a[m]>=1.8).mean()))
X=np.column_stack([np.ones_like(ar),ar]); beta=np.linalg.lstsq(X,np.log(a),rcond=None)[0]
res=np.log(a)-X@beta
print("log(amt)= %.3f + %.2f*|ret|, resid sd %.3f"%(beta[0],beta[1],res.std()))
print("implied amt at +4.5%% day: %.2f   at +1%%: %.2f  at +2%%: %.2f"%(np.exp(beta[0]+beta[1]*0.045),np.exp(beta[0]+beta[1]*0.01),np.exp(beta[0]+beta[1]*0.02)))
print("P(amt>=1.8 | ret=+4.5%%) = %.0f%%"%(100*(1-0.5*(1+__import__('math').erf(((beta[0]+beta[1]*0.045)-np.log(1.8))/(res.std()*2**0.5))))))

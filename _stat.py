
import numpy as np
S0=10.05; SIG=0.0131; N=30000; T=100
r=np.random.default_rng(20261126)
Z=r.standard_normal((N,T)); P=S0*np.exp(np.cumsum(-0.5*SIG**2+SIG*Z,axis=1))
# 1) 止损触发后到期末的路径统计
st=8.73
first=np.argmax(P<st,axis=1); hit=(P<st).any(axis=1)
print("P(250日内触及8.73)=%.1f%% (100日=%.1f%%)"%(100*hit.mean(),100*hit.mean()))
# 100日
P100=P; h100=(P100<st).any(axis=1)
print("100日触及8.73=%.1f%%"%(100*h100.mean()))
# 2) A1联合条件用真实耦合(仅100日)
A=1.13*np.exp(13.74*(np.abs(np.diff(np.column_stack([np.full(N,S0),P]),axis=1))/np.column_stack([np.full(N,S0),P])[:,:-1]-0.0131))*np.exp(0.28*r.standard_normal((N,T)))
cond=(P>10.50)&(A>=1.8)
print("P(任一日 收盘>10.50 且 成交额>=1.8亿)=%.1f%%"%(100*cond.any(axis=1).mean()))
print("P(任一日 收盘>10.50)=%.1f%%"%(100*(P>10.50).any(axis=1).mean()))
# 3) 期末价格分布(条件于触发止损)
for thr,tag in [(9.56,'B1'),(9.29,'B2')]:
    h=(P<thr).any(axis=1)
    print("%s 触发率=%.1f%%  条件期末均值=%.2f  条件P(期末>10.05)=%.0f%%"%(tag,100*h.mean(),P[h][:,-1].mean(),100*(P[h][:,-1]>10.05).mean()))
# 4) 期末价分布分位
for q in [1,5,25,50,75,95]:
    print("  期末价 p%d = %.2f"%(q,np.percentile(P[:,-1],q)))

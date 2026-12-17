# -*- coding: utf-8 -*-
import io, sys
P = r"D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/_gen_sdgs_20261113.py"
s = io.open(P, encoding="utf-8").read()
pairs = [
 ('    "WAGG": "22", "WNEU": "38", "WCON": "40",', '    "WAGG": "2.2", "WNEU": "3.8", "WCON": "4.0",'),
 ('采信权重（风险主管重排）：保守 __WCON__% / 中性 __WNEU__% / 激进 __WAGG__%', '采信权重（风险主管重排）：保守 40% / 中性 38% / 激进 22%'),
 ('决策链：Phase2 HOLD（多 __BULL__ : 空 __BEAR__）→ Phase3 HOLD → Phase4 HOLD', '决策链：Phase2 HOLD（多 __BULL__ : 空 __BEAR__）→ Phase3 HOLD 0 股 → Phase4 HOLD 0 股（风险 7.1/10）'),
 ('<tr><td>决策</td><td>🟡 HOLD 观望不建仓</td><td>🟡 HOLD 观望不建仓</td>', '<tr><td>决策</td><td>🟡 HOLD 观望不建仓</td><td>🟡 HOLD 否决型不建仓（0 股）</td>'),
]
for old, new in pairs:
    c = s.count(old)
    if c != 1:
        print("FAIL", c, old[:50]); sys.exit(1)
    s = s.replace(old, new)
io.open(P, "w", encoding="utf-8", newline="\n").write(s)
print("OK")

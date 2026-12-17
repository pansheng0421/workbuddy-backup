# -*- coding: utf-8 -*-
import io, sys
P = r"D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/_gen_sdgs_20261113.py"
s = io.open(P, encoding="utf-8").read()
old = '评级-仓位-任务书三者一致。",'
new = '评级-仓位-任务书三者一致。<br><b>注</b>：Phase 2 给出的档位（10.20 / 9.83、7,800 → 15,900 股、G ≥1.0）在 Phase 4 风险主管终裁中被<b>加严</b>为 <b>9.83 / 9.55、满仓 13,700 股 / 8.31%、G ≥1.10</b>，执行以 Phase 4 条款为准（见下方风险卡与操作框架表）。",'
assert s.count(old) == 1
s = s.replace(old, new)
io.open(P, "w", encoding="utf-8", newline="\n").write(s)
print("OK")

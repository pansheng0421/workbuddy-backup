import io
WS = r'D:\PS_wb\.workbuddy\workbuddy-backup\wiki'
def rd(p): return io.open(p, encoding='utf-8').read()
def wr(p, s): io.open(p, 'w', encoding='utf-8').write(s)

# --- 1. 高股息国企 注③ ---
p = WS + r'\topics\topic-高股息国企.md'
s = rd(p); n0 = len(s)
o = '操作改为「0 仓 + 事件门」：2027-03 年报 FCF/分红 ≥1.0 且价 ≤10.20 建 5%（7,800 股），价 ≤9.83 且 2027Q1 通行费同比 ≥0 加至 10%（15,900 股）。'
n = '操作改为「0 仓 + 事件门 G1-G7」：2027-03 年报 FCF/分红 ≥1.10、DPS ≥0.42、派息率 ≤75%、负债率 ≤65%、OCF 同比 ≥0、capex ≤50 亿、武荆否决未触发，七条全过且收盘 ≤9.83 连续 2 日 → 档1 7,800 股（4.79%）；收盘 ≤9.55 且 2027Q1 通行费 ≥0 → 累计 13,700 股（8.31%）；止损收盘 <8.90 清仓，跳空口径风险预算 14,377 元 / 0.90%，综合风险 7.1/10。'
assert s.count(o) == 1, ('gx-o', s.count(o))
s = s.replace(o, n)
o2 = '（2027-03 年报 FCF/分红 ≥1.0 且 ≤10.20 建 5%，≤9.83 且 2027Q1 通行费 ≥0 加至 10%）'
n2 = '（G1-G7 全过：FCF/分红 ≥1.10 等 7 条 + 收盘 ≤9.83 连续 2 日 → 4.79% 即 7,800 股；≤9.55 且 2027Q1 通行费 ≥0 → 8.31% 即 13,700 股；止损 8.90、风险预算 0.90%、综合风险 7.1/10）'
assert s.count(o2) == 1, ('gx-o2', s.count(o2))
s = s.replace(o2, n2)
wr(p, s); print('gaoxi OK', n0, '->', len(s))

# --- 2. 持仓观察 ---
p = WS + r'\topics\topic-持仓观察.md'
s = rd(p); n0 = len(s)
o = '2027-03 年报 FCF/分红 ≥1.0 且价 ≤10.20 建 5%（7,800 股），≤9.83 且 2027Q1 通行费同比 ≥0 加至 10%（15,900 股）'
n = '经 Phase 4 风险主管加严：2027-03 年报 G1-G7 全过（FCF/分红 ≥1.10 等 7 条）且收盘 ≤9.83 连续 2 日建 4.79%（7,800 股），≤9.55 且 2027Q1 通行费 ≥0 加至 8.31%（13,700 股）；止损收盘 <8.90、跳空口径风险预算 0.90%、综合风险 7.1/10'
assert s.count(o) == 1, ('cc-o', s.count(o))
s = s.replace(o, n)
wr(p, s); print('chicang OK', n0, '->', len(s))

# --- 3. 旧链接全局替换（仅 wiki 双链形式）---
OLD = '[[topics/topic-山东高速分析-20260820]]'
NEW = '[[topics/topic-山东高速分析-20261113]]'
import os
tot = 0
for root, dirs, files in os.walk(WS):
    for f in files:
        if not f.endswith('.md'): continue
        fp = os.path.join(root, f)
        t = rd(fp)
        c = t.count(OLD)
        if c:
            t = t.replace(OLD, NEW)
            wr(fp, t)
            tot += c
            print('  replaced', c, fp.replace(WS, 'wiki'))
print('link replaced total', tot)
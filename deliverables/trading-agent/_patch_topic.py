import io, sys
p = r'D:\PS_wb\.workbuddy\workbuddy-backup\wiki\topics\topic-山东高速分析-20261113.md'
sec = io.open(r'D:\PS_wb\.workbuddy\workbuddy-backup\deliverables\trading-agent\_p4_section.md', encoding='utf-8').read().rstrip()
s = io.open(p, encoding='utf-8').read()
n0 = len(s)

old_ph = '## 五、Phase 4 — 三方风险评估与风险主管裁决\n\n<!-- P4_PLACEHOLDER -->'
assert s.count(old_ph) == 1, ('ph', s.count(old_ph))
s = s.replace(old_ph, sec)

# 3.4 旧口径两行
o1 = '- 升级路径（事件门 G）：2027-03 年报 FCF/分红 ≥1.0 且价 ≤10.20 → 5%（7,800 股）；价 ≤9.83 且 2027Q1 通行费 ≥0 → 10%（15,900 股）。'
n1 = '- 升级路径（事件门 G，Phase 3 口径）：2027-03 年报 FCF/分红 ≥1.0 且价 ≤10.20 → 5%（7,800 股）；价 ≤9.83 且 2027Q1 通行费 ≥0 → 10%（15,900 股）。**该口径已被 Phase 4 加严为 G ≥1.10、档1 ≤9.83、满仓 13,700 股，执行以第五节为准。**'
assert s.count(o1) == 1, ('o1', s.count(o1))
s = s.replace(o1, n1)
o2 = '- 失效：2026 年报 FCF/分红 <1.0（连续第三年）→ **永久移出候选池**；DPS <0.40 或派息率 <60%；负债率 >66% 或现金短债比 <0.40；10Y >2.50%。'
n2 = '- 失效（Phase 3 口径）：2026 年报 FCF/分红 <1.0（连续第三年）→ **永久移出候选池**；DPS <0.40 或派息率 <60%；负债率 >66% 或现金短债比 <0.40；10Y >2.50%。**Phase 4 修正：「永久移出」改为「作废 + 降级观察 24 个月，连续 2 年 ≥1.10 可重新入池」。**'
assert s.count(o2) == 1, ('o2', s.count(o2))
s = s.replace(o2, n2)

# Phase3 末尾加过渡注
o3 = '- **除息调整**：10.20 / 9.83 为除息前口径；若 0.42 元在成交前除息，下调至 9.78 / 9.41。'
n3 = o3 + '\n\n> ⚠️ 本节为 Phase 3 交易员方案（保留以体现辩论过程）。Phase 4 风险主管将其整体加严：档1 10.20 → **9.83**、档2 9.83 → **9.55**、满仓 15,900 → **13,700 股（8.31%）**、止损改为 **收盘 <8.90 清仓**、事件门 ≥1.0 → **≥1.10（G1-G7）**、**取消网格与预埋仓**。执行以第五节为准。'
assert s.count(o3) == 1, ('o3', s.count(o3))
s = s.replace(o3, n3)

io.open(p, 'w', encoding='utf-8').write(s)
print('OK chars', n0, '->', len(s), 'lines', s.count(chr(10)) + 1)
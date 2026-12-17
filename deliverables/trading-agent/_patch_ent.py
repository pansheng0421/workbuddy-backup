import io
p = r'D:\PS_wb\.workbuddy\workbuddy-backup\wiki\entities\company-山东高速-600350.md'
s = io.open(p, encoding='utf-8').read(); n0 = len(s)
rec = io.open(r'D:\PS_wb\.workbuddy\workbuddy-backup\deliverables\trading-agent\_ent_rec.md', encoding='utf-8').read()
anchor = '### 2026-08-20 首次覆盖（历史结论，保留）'
assert s.count(anchor) == 1
s = s.replace(anchor, rec + anchor)
o = '**结论：未达 L1**（卡在 L1 两条：成本高于 52 周最低收盘 3.01 元/35.3%，且年分红 42 元仅为 1 手金额的 3.8%）。'
n = '**结论：未达 L1**（卡在 L1 两条：现价 11.14 元高于 52 周最低收盘 8.56 元 **2.58 元 / 30.1%**；年分红 42 元仅为买 1 手金额 1,114 元的 **3.8%**）。'
assert s.count(o) == 1
s = s.replace(o, n)
o2 = '| 🟢 低 | 政策 |'
n2 = '| 🟡 中 | 事件门时间错配 | 事件门 G 需 2027-03 年报，档1 窗口只剩约 3 个月；2026-12~2027-02 若先破 9.83 不能买 |\n| 🟡 中 | 回购托底幻觉 | 剩余额度 ≤1 亿元，按 11.14 元仅够 8-10 个交易日；年报前有静默期，17.28 元是授权上限非估值锚 |\n| 🟢 低 | 政策 |'
assert s.count(o2) == 1
s = s.replace(o2, n2)
io.open(p, 'w', encoding='utf-8').write(s)
print('entity OK', n0, '->', len(s))
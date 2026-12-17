import io
p = r'D:\PS_wb\.workbuddy\workbuddy-backup\wiki\index.md'
s = io.open(p, encoding='utf-8').read()
reps = [
 ('事件门G（年报FCF/分红≥1.0）后方可建仓', '事件门 G1-G7 全过（FCF/分红≥1.10 等 7 条）且收盘≤9.83 连续2日方可建仓首档 4.79%，≤9.55 加至 8.31%（13,700股），止损 8.90'),
 ('事件门G=2026年报FCF/分红≥1.0且价≤10.20 才建 5%；用户 0 股（观察池）', '事件门 G1-G7（FCF/分红≥1.10、DPS≥0.42、派息率≤75%、负债率≤65%、OCF同比≥0、capex≤50亿、武荆未触发）+ 收盘≤9.83 连续2日 才建档1 4.79%（7,800股），≤9.55 加至 8.31%（13,700股），止损 8.90；用户 0 股（观察池）'),
]
for o, n in reps:
    assert s.count(o) == 1, (o[:20], s.count(o))
    s = s.replace(o, n)
io.open(p, 'w', encoding='utf-8').write(s)
print('index entries aligned')
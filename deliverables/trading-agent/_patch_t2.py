import io
p = r'D:\PS_wb\.workbuddy\workbuddy-backup\wiki\topics\topic-山东高速分析-20261113.md'
s = io.open(p, encoding='utf-8').read()
reps = [
 ('**🟡 HOLD（否决型不建仓）· 目标仓位 0 股 / 0.0% · 信心 中高**', '**🟡 HOLD（否决型不建仓）· 目标仓位 0 股 / 0.0% · 信心 高**（Phase 4 风险主管终裁；研究主管 Phase 2 原给「中高」）'),
 ('只设 10.20 / 9.83 两个价格提醒。', '只设 **9.83 / 9.55** 两个价格提醒（Phase 4 终裁档位；提醒 ≠ 买入）。'),
]
for o, n in reps:
    assert s.count(o) == 1, (o[:24], s.count(o))
    s = s.replace(o, n)
io.open(p, 'w', encoding='utf-8').write(s)
print('topic 1.2 aligned')
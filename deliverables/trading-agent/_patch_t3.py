import io
p = r'D:\PS_wb\.workbuddy\workbuddy-backup\wiki\topics\topic-山东高速分析-20261113.md'
s = io.open(p, encoding='utf-8').read()
o = '① 股价 ≤9.60（建仓门槛）或 ≤8.56（L1 成本条件）'
n = '① 股价 ≤9.83（档1）或 ≤9.55（档2）或 ≤8.56（L1 成本条件）'
assert s.count(o) == 1, s.count(o)
s = s.replace(o, n)
io.open(p, 'w', encoding='utf-8').write(s)
print('7.4 aligned')
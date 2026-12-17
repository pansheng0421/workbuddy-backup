import io
p = r'D:\PS_wb\.workbuddy\workbuddy-backup\wiki\index.md'
s = io.open(p, encoding='utf-8').read()
o = '另 raw 资料 10 份（wiki/raw 实存）'
n = '另 raw 资料 11 份（wiki/raw 实存）'
assert s.count(o) == 1, s.count(o)
s = s.replace(o, n)
io.open(p, 'w', encoding='utf-8').write(s)
print('index OK')
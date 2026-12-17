import io, re
b = r'D:\PS_wb\.workbuddy\workbuddy-backup\wiki\raw\山东高速分析-2026-11-13.html'
s = io.open(b, encoding='utf-8').read()
for m in re.finditer(r'\{\{', s):
    i = m.start()
    print(repr(s[max(0,i-80):i+80]))
    print('---')
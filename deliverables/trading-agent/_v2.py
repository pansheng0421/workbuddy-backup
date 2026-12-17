import io
p = r'D:\PS_wb\.workbuddy\workbuddy-backup\wiki\topics\topic-山东高速分析-20261113.md'
s = io.open(p, encoding='utf-8').read()
print('chars', len(s), 'lines', s.count(chr(10))+1)
for k in ['13,700','Phase 4 风险主管终裁','未达 L1','数据修正项','公司画像三问','核心四个问题','与上次对比']:
    print(' ', k, s.count(k))
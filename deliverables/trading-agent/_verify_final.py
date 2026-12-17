import io, re, hashlib, os
a = r'D:\PS_wb\.workbuddy\workbuddy-backup\deliverables\trading-agent\sh600350-analysis-2026-11-13.html'
b = r'D:\PS_wb\.workbuddy\workbuddy-backup\wiki\raw\山东高速分析-2026-11-13.html'
ha = hashlib.md5(open(a,'rb').read()).hexdigest()
hb = hashlib.md5(open(b,'rb').read()).hexdigest()
print('md5 equal', ha == hb, os.path.getsize(b))
s = io.open(b, encoding='utf-8').read()
print('external http(s):', len(re.findall(r'https?://', s)))
print('script tags:', s.count('<script'), s.count('</script>'))
print('canvas:', len(re.findall(r'<canvas', s)))
print('placeholder {{:', s.count('{{'))
for kw in ['HOLD','13,700','9.83','8.90','G1-G7','未达L1','数据修正','公司画像三问','核心四个问题']:
    print(' ', kw, s.count(kw))
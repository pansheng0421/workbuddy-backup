import io, os
WS = r'D:\PS_wb\.workbuddy\workbuddy-backup\wiki'
def cnt(d, ext='.md'):
    return len([f for f in os.listdir(os.path.join(WS, d)) if f.endswith(ext)])
print('topics', cnt('topics'), 'entities', cnt('entities'), 'concepts', cnt('concepts'), 'raw', cnt('raw', '.html'))
t = os.path.join(WS, 'topics', 'topic-山东高速分析-20261113.md')
print('topic exists', os.path.exists(t), os.path.getsize(t))
print('old topic exists', os.path.exists(os.path.join(WS,'topics','topic-山东高速分析-20260820.md')))
s = io.open(t, encoding='utf-8').read()
for k in ['## 一、','## 二、','## 三、','## 四、','## 五、','## 六、','## 七、','## 八、','## 九、','## 十、','## 十一、','## 十二、']:
    print(' ', k, s.count(k))
print('updated line', [l for l in s.split(chr(10))[:8] if 'updated' in l])
e = io.open(os.path.join(WS,'entities','company-山东高速-600350.md'), encoding='utf-8').read()
print('entity has 11-13 record', '### 2026-11-13 再次覆盖' in e, '| has 08-20 history', '### 2026-08-20 首次覆盖' in e)
ch = io.open(os.path.join(WS,'topics','topic-持仓观察.md'), encoding='utf-8').read()
print('chicang row24', '| 24 | 观察 | 山东高速 | **0**' in ch)
gx = io.open(os.path.join(WS,'topics','topic-高股息国企.md'), encoding='utf-8').read()
print('gaoxi note3 new', '2026-11-13 再次覆盖' in gx, '| changelog', '2026-11-13: **山东高速(600350) 再次覆盖结论同步' in gx)
lg = io.open(os.path.join(WS,'log.md'), encoding='utf-8').read()
print('log entry', '## [2026-11-13] recheck | 山东高速(600350)' in lg, '| lines', lg.count(chr(10))+1)
ix = io.open(os.path.join(WS,'index.md'), encoding='utf-8').read()
print('index topic', 'topic-山东高速分析-20261113]]' in ix, '| entity', 'company-山东高速-600350]]' in ix, '| raw', 'raw/山东高速分析-2026-11-13.html' in ix)
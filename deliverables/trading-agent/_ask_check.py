import io, os, time
WS = r'D:\PS_wb\.workbuddy\workbuddy-backup\wiki'
def info(p):
    if not os.path.exists(p): return 'MISSING'
    st = os.stat(p)
    return 'OK %d B  mtime %s' % (st.st_size, time.strftime('%Y-%m-%d %H:%M', time.localtime(st.st_mtime)))
files = [
 (WS + r'\topics\topic-山东高速分析-20261113.md', 'topic 主题页'),
 (WS + r'\topics\topic-山东高速分析-20260820.md', '旧 topic（应不存在）'),
 (WS + r'\entities\company-山东高速-600350.md', 'entity 实体页'),
 (WS + r'\raw\山东高速分析-2026-11-13.html', 'raw HTML'),
 (WS + r'\index.md', 'index'),
 (WS + r'\log.md', 'log'),
 (WS + r'\topics\topic-持仓观察.md', '持仓观察'),
 (WS + r'\topics\topic-高股息国企.md', '高股息国企'),
]
for p, n in files:
    print('%-18s' % n, info(p))
print('---')
ch = io.open(WS + r'\topics\topic-持仓观察.md', encoding='utf-8').read()
print('持仓表含山东高速行:', '| 24 | 观察 | 山东高速 | **0**' in ch)
ix = io.open(WS + r'\index.md', encoding='utf-8').read()
print('index 引用 topic/entity/raw:', all(k in ix for k in ['topic-山东高速分析-20261113]]', 'company-山东高速-600350]]', 'raw/山东高速分析-2026-11-13.html']))
lg = io.open(WS + r'\log.md', encoding='utf-8').read()
print('log 有 11-13 条目:', '## [2026-11-13] recheck | 山东高速(600350)' in lg)
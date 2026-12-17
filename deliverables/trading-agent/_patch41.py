import io
p = r'D:\PS_wb\.workbuddy\workbuddy-backup\wiki\topics\topic-山东高速分析-20261113.md'
s = io.open(p, encoding='utf-8').read()
start = s.index('| 维度 | 2026-08-20 | 2026-11-13 | 改进 |')
end = s.index('\n\n---\n\n## 五、Phase 4')
newtbl = io.open(r'D:\PS_wb\.workbuddy\workbuddy-backup\deliverables\trading-agent\_tbl41.md', encoding='utf-8').read().rstrip()
s = s[:start] + newtbl + s[end:]
io.open(p, 'w', encoding='utf-8').write(s)
print('OK', len(s))
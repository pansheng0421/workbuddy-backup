import io
p = r'D:\PS_wb\.workbuddy\workbuddy-backup\wiki\log.md'
s = io.open(p, encoding='utf-8').read()
assert '2026-11-13] recheck | 山东高速' not in s
e = io.open(r'D:\PS_wb\.workbuddy\workbuddy-backup\deliverables\trading-agent\_log_entry.md', encoding='utf-8').read()
if not s.endswith('\n'): s += '\n'
s = s + e.rstrip() + '\n'
io.open(p, 'w', encoding='utf-8').write(s)
print('log OK lines', s.count(chr(10)) + 1)
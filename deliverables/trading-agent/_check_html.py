# -*- coding: utf-8 -*-
import re, os, subprocess, sys

p = r'D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/招商港口分析-2026-11-18.html'
h = open(p, encoding='utf-8', newline='').read()

print('BYTES', len(h))
links = re.findall(r'https?://[^\s"\'<>)]+', h)
print('EXTERNAL_LINKS', len(links), links[:5])
print('SCRIPT_OPEN', h.count('<script'), 'SCRIPT_CLOSE', h.count('</script>'))
print('PLACEHOLDER_LEFT', len(re.findall(r'__[A-Z0-9_]+__', h)))
print('CANVAS', re.findall(r'id="(\w+)"', h))

blocks = re.findall(r'<script>(.*?)</script>', h, re.S)
print('BLOCKS', len(blocks))

os.makedirs(r'D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/_chk', exist_ok=True)
fail = 0
for i, b in enumerate(blocks):
    f = r'D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/_chk/b%d.js' % i
    open(f, 'w', encoding='utf-8', newline='\n').write(b)
    r_ = subprocess.run(['node', '--check', f], capture_output=True, text=True)
    if r_.returncode != 0:
        fail += 1
        print('BLOCK %d FAILED:\n%s' % (i, r_.stderr[:1500]))
    else:
        print('BLOCK %d OK (%d bytes)' % (i, len(b)))

print('TOTAL_FAIL', fail)
sys.exit(1 if fail else 0)

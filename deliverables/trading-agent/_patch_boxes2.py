# -*- coding: utf-8 -*-
p = r'D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/_gen_sdgs_20261113.py'
h = open(p, encoding='utf-8').read()
old = "    indexAxis: 'y',\n    responsive: true,"
new = "    indexAxis: 'y',\n    responsive: true,\n    maintainAspectRatio: false,"
print('HIT', h.count(old))
h = h.replace(old, new)
open(p, 'w', encoding='utf-8', newline='\n').write(h)
print('OK')
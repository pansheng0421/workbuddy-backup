# -*- coding: utf-8 -*-
p = r'D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/_gen_sdgs_20261113.py'
h = open(p, encoding='utf-8').read()
pairs = [
  ('<canvas id="radarChart" height="115"></canvas>', '<div class="chart-box" style="position:relative;height:360px"><canvas id="radarChart"></canvas></div>'),
  ('<canvas id="priceChart" height="105"></canvas>', '<div class="chart-box" style="position:relative;height:340px"><canvas id="priceChart"></canvas></div>'),
  ('<canvas id="bullbearChart" height="170"></canvas>', '<div class="chart-box" style="position:relative;height:520px"><canvas id="bullbearChart"></canvas></div>'),
  ('<canvas id="riskChart" height="115"></canvas>', '<div class="chart-box" style="position:relative;height:340px"><canvas id="riskChart"></canvas></div>'),
]
for a, b in pairs:
    assert a in h, a
    h = h.replace(a, b)
old = 'options: {\n    responsive: true,'
new = 'options: {\n    responsive: true,\n    maintainAspectRatio: false,'
cnt = h.count(old)
print('RESPONSIVE_BLOCKS', cnt)
h = h.replace(old, new)
open(p, 'w', encoding='utf-8', newline='\n').write(h)
print('PATCHED')
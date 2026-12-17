# -*- coding: utf-8 -*-
import json
p = r'D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/_gen_sdgs_20261113.py'
h = open(p, encoding='utf-8').read()
h = h.replace(chr(34)+'BULL'+chr(34)+': '+chr(34)+'5.6'+chr(34)+', '+chr(34)+'BEAR'+chr(34)+': '+chr(34)+'5.9'+chr(34)+',', chr(34)+'BULL'+chr(34)+': '+chr(34)+'5.0'+chr(34)+', '+chr(34)+'BEAR'+chr(34)+': '+chr(34)+'6.5'+chr(34)+',')
old_l3 = 'D = 0 元；FCF/分红 1.28 倍（未触红线）；近 3 年 DPS 0.42/0.42/0.42 无下降'
new_l3 = 'D = 0 元；<b>近 3 年 FCF/分红 -0.59 / -0.87 / 1.10（2 年不达标，一票否决触发）</b>；近 3 年 DPS 0.42/0.42/0.42 无下降'
assert old_l3 in h
h = h.replace(old_l3, new_l3)
old_r = '<td>✗ 未达标（仅' + chr(34) + '公司侧' + chr(34) + '两项未触否决）</td>'
new_r = '<td>✗ 未达标（L3 ② 一票否决触发）</td>'
assert old_r in h, 'row not found'
h = h.replace(old_r, new_r)
p2 = open(r'D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/_p2text.txt', encoding='utf-8').read().strip()
marker = chr(34) + 'P2TEXT' + chr(34) + ': ' + chr(34) + '（待 Phase2 回填）' + chr(34) + ','
assert marker in h, 'meta marker not found'
h = h.replace(marker, json.dumps('P2TEXT', ensure_ascii=False) + ': ' + json.dumps(p2, ensure_ascii=False) + ',')
open(p, 'w', encoding='utf-8', newline='\n').write(h)
print('PATCHED')
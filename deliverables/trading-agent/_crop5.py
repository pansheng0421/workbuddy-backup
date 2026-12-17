# -*- coding: utf-8 -*-
from PIL import Image
im = Image.open(r"D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/_shot_tall.png")
print(im.size)
# 找页面真实底部：从上往下找全灰 background (#f7f8fa) 的最后一行
px = im.convert("RGB").load()
w, h = im.size
last = 0
for y in range(h-1, 0, -20):
    row = [px[x, y] for x in range(0, w, 40)]
    if any(abs(r-247) > 12 or abs(g-248) > 12 or abs(b-250) > 12 for (r, g, b) in row):
        last = y
        break
print("LAST_CONTENT_Y", last)
im.crop((0, 4600, w, 6200)).save(r"D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/_t1.png")
im.crop((0, 6200, w, 7800)).save(r"D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/_t2.png")
im.crop((0, max(0,last-1500), w, min(h, last+60))).save(r"D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/_t3.png")
print("ok")

# -*- coding: utf-8 -*-
from PIL import Image
im = Image.open(r"D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/_shot_full.png")
print(im.size)
w, h = im.size
# 顶部三段
segs = [(0,0,w,1500,"A"), (0,1500,w,3000,"B"), (0,3000,w,4600,"C")]
for x0,y0,x1,y1,tag in segs:
    im.crop((x0,y0,x1,min(y1,h))).save(r"D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/_crop_%s.png" % tag)
print("ok")

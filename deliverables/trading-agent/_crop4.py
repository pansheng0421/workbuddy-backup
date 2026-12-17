# -*- coding: utf-8 -*-
from PIL import Image
im = Image.open(r"D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/_shot_full.png")
im.crop((60, 3050, 1220, 3700)).save(r"D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/_crop_risk2.png")
print("ok")

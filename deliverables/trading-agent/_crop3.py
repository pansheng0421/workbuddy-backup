# -*- coding: utf-8 -*-
from PIL import Image
im = Image.open(r"D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/_shot_full.png")
im.crop((60, 2560, 1220, 3160)).save(r"D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/_crop_risk.png")
print("ok")

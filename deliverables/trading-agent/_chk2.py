# -*- coding: utf-8 -*-
import io, re
p = r"D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/sh600350-analysis-2026-11-13.html"
s = io.open(p, encoding="utf-8").read()
for m in re.finditer(r"\{\{", s):
    print(repr(s[max(0,m.start()-60):m.start()+40]))
    print("---")

# -*- coding: utf-8 -*-
import io
p = r"D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/_gen_sdgs_20261113.py"
s = io.open(p, encoding="utf-8").read()

s = s.replace("var sma20 = __SMA20__;", "var sma20 = __SMA20ARR__;")
s = s.replace("var sma60 = __SMA60__;", "var sma60 = __SMA60ARR__;")
s = s.replace(u"（__SMA20__）/ SMA60（__SMA60__）", u"（__SMA20TXT__）/ SMA60（__SMA60TXT__）")
s = s.replace("'SMA20 (__SMA20__)'", "'SMA20 (__SMA20TXT__)'")
s = s.replace("'SMA60 (__SMA60__)'", "'SMA60 (__SMA60TXT__)'")

i = s.index('html = html.replace("__DATES__"')
j = s.index('with open(CHARTJS')
new_block = u'''html = html.replace("__DATES__", dates_js)
html = html.replace("__PRICES__", prices_js)
html = html.replace("__SMA20ARR__", sma20_js)
html = html.replace("__SMA60ARR__", sma60_js)
html = html.replace("__SMA20TXT__", "%0.2f" % sma20[-1])
html = html.replace("__SMA60TXT__", "%0.2f" % sma60[-1])
html = html.replace("__REF_STOP__", refStop).replace("__REF_MID__", refMid).replace("__REF_GATE__", refGate)
assert "__SMA20ARR__" not in html and "__SMA20TXT__" not in html

'''
s = s[:i] + new_block + s[j:]
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("patched ok")

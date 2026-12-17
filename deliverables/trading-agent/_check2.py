# -*- coding: utf-8 -*-
import io, os, re, subprocess, sys
P = r"D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/sh600350-analysis-2026-11-13.html"
s = io.open(P, encoding="utf-8").read()
print("BYTES", len(s.encode("utf-8")))
print("EXTERNAL_LINKS", s.count("http://") + s.count("https://"))
print("SCRIPT_OPEN", s.count("<script"), "SCRIPT_CLOSE", s.count("</script>"))
print("PLACEHOLDER_LEFT", len(re.findall(r"__[A-Z0-9_]+__", s)))
print("HAS_P4_PENDING", "待 Phase4 回填" in s)
lib = io.open(r"D:/PS_wb/.workbuddy/_chartjs_lib.txt", encoding="utf-8", newline="").read()
print("LIB_IN_HTML", lib in s, len(lib))
# canvas check
for cid in ["radarChart","priceChart","bullbearChart","riskChart"]:
    print("CANVAS", cid, ('id="%s"' % cid) in s)
# 提取 script 块
blocks = re.findall(r"<script>(.*?)</script>", s, re.S)
print("BLOCKS", len(blocks))
d = r"D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/_chk"
os.makedirs(d, exist_ok=True)
for i, b in enumerate(blocks):
    p = os.path.join(d, "b%d.js" % i)
    io.open(p, "w", encoding="utf-8", newline="\n").write(b)
    r = subprocess.run(["node", "--check", p], capture_output=True, text=True)
    print("NODE_CHECK", i, len(b), "rc=", r.returncode, (r.stderr[:300] if r.returncode else "OK"))

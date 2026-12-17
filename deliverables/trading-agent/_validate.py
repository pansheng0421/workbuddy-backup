# -*- coding: utf-8 -*-
import io, re, os, subprocess, sys
p = r"D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/sh600350-analysis-2026-11-13.html"
s = io.open(p, encoding="utf-8").read()
print("bytes", len(s.encode("utf-8")))
print("http(s) count", s.count("http://") + s.count("https://"))
print("script open", s.count("<script"), "close", s.count("</script>"))
print("canvas", s.count("<canvas"))
print("{{ left", s.count("{{"))
blocks = re.findall(r"<script>([\s\S]*?)</script>", s)
print("script blocks", len(blocks))
d = r"D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/_chk"
os.makedirs(d, exist_ok=True)
for i, b in enumerate(blocks):
    f = os.path.join(d, "b%d.js" % i)
    io.open(f, "w", encoding="utf-8", newline="\n").write(b if b.strip() else "/*empty*/")
    r = subprocess.run(["node", "--check", f], capture_output=True, text=True, encoding="utf-8", errors="replace")
    print("block", i, "len", len(b), "node --check rc=", r.returncode, (r.stderr or "").strip()[:300])

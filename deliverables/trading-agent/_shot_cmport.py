# -*- coding: utf-8 -*-
import subprocess, urllib.parse, os

chrome = r'C:/Program Files/Google/Chrome/Application/chrome.exe'
html = 'D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/招商港口分析-2026-11-18.html'
png = 'D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/_shot_cmport.png'

url = 'file:///' + urllib.parse.quote(html.replace('\\', '/'), safe='/:')
print('URL', url)

cmd = [chrome, '--headless=new', '--disable-gpu', '--no-sandbox',
       '--screenshot=' + png, '--window-size=1080,4200',
       '--hide-scrollbars', url]
r = subprocess.run(cmd, capture_output=True, text=True)
print('exit', r.returncode)
print('stderr_tail', r.stderr[-500:] if r.stderr else '(none)')
print('exists', os.path.exists(png), 'size', os.path.getsize(png) if os.path.exists(png) else 0)

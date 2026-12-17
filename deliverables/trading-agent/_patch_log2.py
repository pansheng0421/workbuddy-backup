import io
p = r'D:\PS_wb\.workbuddy\workbuddy-backup\wiki\log.md'
s = io.open(p, encoding='utf-8').read()
o = '⑤ 旧链接全局替换 8 处、grep 无 `[[topics/topic-山东高速分析-20260820]]` 残留 ✅（log:2753 的历史文件名记录与本 topic 1.1 节的判定说明保留，属历史引用非链接）'
n = '⑤ 旧双链全局替换 **8 处**（log 4 + 宁沪 topic 1 + 宁沪 entity 1 + 粤高速A topic 1 + 高股息国企 1），复核后除历史文本引用外无 wiki 双链残留 ✅（log:2753 记录的是当日新建的文件名，本 topic 1.1 节记录的是判定依据，二者属历史引用而非链接）'
assert s.count(o) == 1, s.count(o)
s = s.replace(o, n)
io.open(p, 'w', encoding='utf-8').write(s)
print('log fix OK')
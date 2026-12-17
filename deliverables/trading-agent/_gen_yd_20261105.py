# -*- coding: utf-8 -*-
import json, os

BASE = r"D:/PS_wb/.workbuddy/workbuddy-backup"
CHARTJS = r"D:/PS_wb/.workbuddy/_chartjs_lib.txt"
OUT = os.path.join(BASE, "deliverables", "trading-agent", "中国移动分析-2026-11-05.html")

# ---- 60日收盘价（正序 2026-08-06 ~ 2026-11-05，前复权，westock kline）----
prices = [93.94,92.99,94.19,93.91,93.71,93.60,95.20,93.51,93.23,94.66,94.19,93.74,95.02,96.35,95.94,95.53,95.35,96.54,97.38,98.29,98.02,97.79,96.19,95.19,94.60,94.66,95.21,95.65,95.28,94.43,94.39,94.12,93.50,93.94,93.89,94.94,95.20,94.85,95.80,97.96,97.98,99.31,99.37,100.49,101.50,101.40,102.42,101.77,96.59,99.00,99.14,101.30,100.70,99.38,101.47,102.13,102.84,103.71,101.20,100.24]
dates = ["08-06","08-07","08-10","08-11","08-12","08-13","08-14","08-17","08-18","08-19","08-20","08-21","08-24","08-25","08-26","08-27","08-28","08-31","09-01","09-02","09-03","09-04","09-07","09-08","09-09","09-10","09-11","09-14","09-15","09-16","09-17","09-18","09-21","09-22","09-23","09-24","09-28","09-29","09-30","10-08","10-09","10-12","10-13","10-14","10-15","10-16","10-19","10-20","10-21","10-22","10-23","10-26","10-27","10-28","10-29","10-30","11-02","11-03","11-04","11-05"]
assert len(prices) == len(dates) == 60, (len(prices), len(dates))

def sma(arr, n):
    out, s = [], 0
    for i, v in enumerate(arr):
        s += v
        if i >= n:
            s -= arr[i - n]
        out.append(round(s / n, 4) if i >= n - 1 else None)
    return out

sma20 = sma(prices, 20)
sma60 = sma(prices, 60)

def js_arr(a):
    return "[" + ",".join("null" if x is None else str(x) for x in a) + "]"

dates_js = json.dumps(dates, ensure_ascii=False)
prices_js = js_arr(prices)
sma20_js = js_arr(sma20)
sma60_js = js_arr(sma60)

# 复算校验（westock technical: MA20=100.597 / MA60=96.914）
assert abs(sma20[-1] - 100.60) < 0.15, sma20[-1]
assert abs(sma60[-1] - 96.91) < 0.15, sma60[-1]

n = len(prices)
refSell = js_arr([102.5] * n)   # 兑现区上沿
refStop = js_arr([96.0] * n)    # 确认止损
refBuy  = js_arr([94.0] * n)    # 回补区

html = u"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>中国移动(600941) 再次覆盖分析报告 - 2026-11-05</title>
<style>
  :root { --red:#c62828; --green:#1b7f4d; --amber:#b26a00; --ink:#1f2937; --muted:#6b7280; }
  body { font-family: -apple-system, "PingFang SC", "Microsoft YaHei", sans-serif; max-width: 1080px; margin: 0 auto; padding: 24px; background: #f7f8fa; color: var(--ink); line-height: 1.65; }
  .decision-card { background: linear-gradient(135deg, #f59e0b, #b45309); color: #fff; padding: 30px 32px; border-radius: 16px; margin-bottom: 22px; box-shadow: 0 4px 14px rgba(180,83,9,.28); }
  .decision-card h1 { font-size: 44px; margin: 0 0 4px; letter-spacing: 2px; }
  .decision-card .sub { font-size: 14px; opacity: .94; margin-bottom: 16px; }
  .badges { display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 14px; }
  .badge { background: rgba(255,255,255,.22); border: 1px solid rgba(255,255,255,.45); padding: 4px 12px; border-radius: 999px; font-size: 13px; }
  .grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; }
  .grid-item { background: rgba(255,255,255,.16); padding: 12px 14px; border-radius: 10px; }
  .grid-item .k { font-size: 12px; opacity: .88; }
  .grid-item .v { font-size: 19px; font-weight: 700; margin-top: 2px; }
  .chart-card { background: #fff; padding: 22px 24px; border-radius: 12px; margin-bottom: 22px; box-shadow: 0 1px 3px rgba(0,0,0,.06); }
  .chart-card h2 { margin: 0 0 6px; font-size: 20px; border-left: 4px solid var(--amber); padding-left: 10px; }
  .chart-card .note { font-size: 13px; color: var(--muted); margin-bottom: 12px; }
  table { width: 100%; border-collapse: collapse; font-size: 13.5px; margin: 8px 0; }
  th { background: #f1f3f7; text-align: left; padding: 8px 10px; border: 1px solid #e5e7eb; white-space: nowrap; }
  td { padding: 7px 10px; border: 1px solid #e5e7eb; vertical-align: top; }
  .pos { color: var(--red); font-weight: 600; }
  .neg { color: var(--green); font-weight: 600; }
  .amb { color: var(--amber); font-weight: 600; }
  details { border: 1px solid #e5e7eb; border-radius: 8px; padding: 10px 14px; margin: 10px 0; background: #fbfbfc; }
  summary { cursor: pointer; font-weight: 700; font-size: 15px; }
  .disclaimer { color: var(--muted); font-size: 12.5px; padding: 16px 4px; border-top: 1px solid #e5e7eb; margin-top: 26px; }
  .tag-recheck { background: #fff3e0; color: #b26a00; border-radius: 6px; padding: 2px 8px; font-size: 12px; font-weight: 700; }
  .l1fail { background: #fdecea; color: #b3261e; border-radius: 6px; padding: 2px 8px; font-size: 12px; font-weight: 700; }
</style>
</head>
<body>

<div class="decision-card">
  <h1>HOLD · 持有降杠杆</h1>
  <div class="sub">中国移动（600941.SH）再次覆盖分析报告 · 2026-11-05 · Trading Agent Team 12人5阶段 <span class="tag-recheck">再次覆盖 · 由上次 HOLD 维持，执行降杠杆 1000→500 股</span></div>
  <div class="badges">
    <span class="badge">信心水平：高（约70%）</span>
    <span class="badge">风险等级：中</span>
    <span class="badge">决策链：Phase2 HOLD(6.73:6.38) → Phase3 HOLD → Phase4 HOLD</span>
    <span class="badge">现价 100.24 元（2026-11-05 收盘）</span>
  </div>
  <div class="grid">
    <div class="grid-item"><div class="k">核心仓（自1000降杠杆）</div><div class="v">500股</div></div>
    <div class="grid-item"><div class="k">阶梯兑现（减400）</div><div class="v">100.7-102.5</div></div>
    <div class="grid-item"><div class="k">确认止损</div><div class="v">连续2日&lt;96</div></div>
    <div class="grid-item"><div class="k">条件回补（3档）</div><div class="v">94 / 93 / 92</div></div>
  </div>
</div>

<div class="chart-card">
  <h2>与上次分析对比（2026-09-25 → 2026-11-05）</h2>
  <table>
    <tr><th>维度</th><th>上次(09-25)</th><th>本次(11-05)</th><th>变化</th></tr>
    <tr><td>决策</td><td>🟡 HOLD 持有过除息</td><td>🟡 HOLD 降杠杆</td><td>→ 维持（执行收紧）</td></tr>
    <tr><td>多头得分</td><td>6.0</td><td>6.9</td><td>+0.9</td></tr>
    <tr><td>空头得分</td><td>6.1</td><td>6.4</td><td>+0.3</td></tr>
    <tr><td>技术面</td><td>7.0</td><td>6.5</td><td>-0.5</td></tr>
    <tr><td>基本面</td><td>7.5</td><td>7.2</td><td>-0.3</td></tr>
    <tr><td>新闻面</td><td>7.0</td><td>7.2</td><td>+0.2</td></tr>
    <tr><td>情绪面</td><td>5.5</td><td>6.4</td><td>+0.9</td></tr>
    <tr><td>现价</td><td>97.45</td><td>100.24</td><td>+2.9%</td></tr>
    <tr><td>用户持仓</td><td>1000@93.486/5.78%</td><td>1000@90.976/5.94%</td><td>成本降、占比升</td></tr>
    <tr><td>股息率 TTM</td><td>4.98%</td><td>4.70%</td><td>-0.28pct</td></tr>
    <tr><td>归母增速</td><td>H1 -6.29%</td><td>9M -7.94%（Q3单季-12.2%）</td><td>扩大</td></tr>
    <tr><td>10Y 国债</td><td>约1.74%</td><td>1.605%（创新低）</td><td>下行</td></tr>
  </table>
  <div class="note">🔴 <b>关键数据变化</b>：①三季报营收 -1.81%/归母 -7.94%（Q3 单季 -12.2%），但 <b>Q3 扣非仅 -0.2% 主业企稳</b>（归母下滑主因金融资产公允价值 -31.1 亿非经常损失）；②2026 全年 DPS 前瞻约 <b>4.50 元、同比 -4% 转负</b>；③中期派息率 <b>69.0% 触及 Tier1 闸门</b>；④经营现金流 +15.1%、FCF 约 820 亿 <b>+86.6%</b>，但覆盖仅 1.0-1.1x；⑤股东户数 Q3 <b>-17.05% 筹码集中</b> + 北向 +41% 增持；⑥10Y 国债 1.605% 创新低。</div>
</div>

<div class="chart-card">
  <h2>五维综合评分雷达</h2>
  <div class="note">0-10 分统一标尺；「风险面」以风险可控性表示（风险中 → 可控性 6.0）。蓝色=本次，橙色=上次（2026-09-25）。</div>
  <canvas id="radarChart" height="115"></canvas>
</div>

<div class="chart-card">
  <h2>近 60 个交易日价格走势（2026-08-06 ~ 11-05，前复权）</h2>
  <div class="note">60日收盘区间 92.99-103.71；叠加 SMA20/SMA60；参考线=兑现102.5（红）、确认止损96（绿）、回补94（浅绿）。现价100.24跌破MA5(102.02)/MA10(101.21)，逼近MA20(100.60)，MACD零上死叉。</div>
  <canvas id="priceChart" height="100"></canvas>
</div>

<div class="chart-card">
  <h2>多空论点对比（研究主管裁定权重 1-10）</h2>
  <div class="note">多头总分 6.73 vs 空头 6.38 —— 多头首次反超（上次 6.0 vs 6.1），但微弱领先不足支撑 BUY。多头胜在股息利差历史高位+FCF+86.6%；空头胜在 DPS 转负+估值中高位+AH溢价。</div>
  <canvas id="bullbearChart" height="150"></canvas>
</div>

<div class="chart-card">
  <h2>三方风险评估（风险主管裁决）</h2>
  <div class="note">风险评分（0-10，10=最高风险）：激进7.0 / 保守7.0 / 中性5.5。采信权重：中性45%/保守40%/激进15%。终裁=核心500股，采纳保守派"breakeven+扣非/归母裂口"、中性派"104.9不追+双轨回补"、激进派"不卖光"。</div>
  <canvas id="riskChart" height="115"></canvas>
</div>

<div class="chart-card">
  <h2>收息达标分级检查（L1-L5）</h2>
  <table>
    <tr><th>级别</th><th>判定条件</th><th>实测值</th><th>结果</th></tr>
    <tr><td>L1 初步达标</td><td>①成本 C &lt; 52周低点 ②年分红 ≥ 买1手</td><td>C=90.976 vs L52=82.87；年分红≈4711元 vs 1手≈10024元</td><td>✗ 两条均未达标</td></tr>
    <tr><td>L2 规模成型</td><td>①C&lt;L52 ②市值V≥25万</td><td>V≈10.02万</td><td>✗ 未达标</td></tr>
    <tr><td>L3 永久吃息</td><td>分红稳定性5条 + 年分红≥2.5万</td><td>年分红≈4711元</td><td>✗ 未达标</td></tr>
    <tr><td>L4 / L5</td><td>组合层</td><td>—</td><td>—</td></tr>
  </table>
  <div class="note"><span class="l1fail">未达 L1</span> 根本原因：<b>建仓成本 90.976 高于 52 周最低收盘价 82.87</b>，无「成本安全垫」；且年分红（约4711元）不足买 1 手金额（约10024元）。故不具「越跌越买」的收息安全边际，加仓须走严格「估值+基本面」双确认，而非逢低加仓。此结论与 HOLD（降杠杆、不追高）决策自洽。实际收息率按成本：TTM约4.70%、前瞻约4.45%。</div>
</div>

<div class="chart-card">
  <h2>四维分析摘要（本期/上期/变化）</h2>
  <details open><summary>技术面 6.5/10（上期7.0）· 中期多头、短线回调</summary>
    <p>均线中期多头排列（MA5&gt;MA10&gt;MA20&gt;MA60&gt;MA120&gt;MA250），价格显著高于 MA60(96.91)/MA120(94.09)；但短线跌破 MA5(102.02)/MA10(101.21)、逼近 MA20(100.60)，MACD 零上死叉（DIF1.32&lt;DEA1.39）、KDJ J=33.9 回落、RSI6=43.7 偏弱。上次兑现位 100.7 已被突破（11-03 最高 103.71）。现价距 52周高 104.9 仅 4.7%、距强支撑 96.9 有 3.3%，追高盈亏比仅 1.3-1.5:1；回踩 97-98.5 低吸盈亏比 2.4-4.3:1 更优。</p>
  </details>
  <details open><summary>基本面 7.2/10（上期7.5）· 现金流强劲、红利无增量</summary>
    <p><b>亮点</b>：经营现金流 +15.1%、FCF 约 820 亿 +86.6%，为分红提供最硬支撑；股息率 TTM 4.70% 对 10Y 1.605% 利差 3.1pct 处历史高位。<b>隐忧</b>：营收 -1.81%/归母 -7.94%（Q3 单季 -12.2%）、主营 Q3 -5.1% 斜率变陡、ROE 加权 9M 7.50%（全年 9.0-9.3%，较 2025 的 9.90% 下滑）；2026 全年 DPS 前瞻约 4.50 元、同比 -4% 转负；FCF/分红覆盖仅 1.0-1.1x；中期派息率 69.0% 触及闸门。<b>关键修正</b>：Q3 归母 -12.2% 含金融资产公允价值 -31.1 亿，扣非仅 -0.2% 主业企稳。</p>
  </details>
  <details open><summary>新闻面 7.2/10（上期7.0）· 算力加速、低利率顺风</summary>
    <p>算力第二曲线加速（智算 112.7 EFLOPS、AIDC +486%、智算 +130%、移动云公有云进前三）；出海覆盖 54 国、政企客户超 3400 万；10Y 国债 1.605% 创新低利好高股息；机构普遍买入（华泰 113.9/中金 118/花旗上调目标价）。但行业"增量不增收"（电信业务收入 -2.5%）、增值税 + 国有资本上缴 20%→35% 双重政策性压制（移动三家受损最小）。</p>
  </details>
  <details open><summary>情绪面 6.4/10（上期5.5）· 筹码集中、外资进内资退</summary>
    <p>股东户数 Q3 -17.05% 筹码显著集中；北向 Q3 +41% 大幅增持、港资 +1287.8 万股；融资余额连续回升；机构 94% 买入。但主力 20 日 -8.83 亿、10 日 -2.13 亿仍净流出（5 日 +1.72 亿转正）；险资减持（人寿 -234 万/太平 -794 万）；通信板块 11/5 净流出 37.8 亿居首；A/H 溢价 46% 高于均值 34%（A 股偏贵）。</p>
  </details>
</div>

<div class="chart-card">
  <h2>多空辩论与风险评估结论</h2>
  <details open><summary>Phase 2 多空辩论（研究主管：多头6.73 : 空头6.38 → HOLD）</summary>
    <p><b>多头核心</b>：股息利差 3.1pct 历史高位（8）；FCF +86.6% 证伪"现金流恶化"、Q3 扣非 -0.2% 主业企稳（8）；算力第二曲线 AIDC +486%（6）；筹码集中 + 北向 +41%（7）；低利率顺风 4.7% 股息率是国债 2.9 倍（8）。<b>空头核心</b>：DPS 转负 -4% 红利无增量（8）；营收/归母降幅扩大斜率变陡（6）；FCF 覆盖 1.0-1.1x 偏紧（7）；估值中高位 PE17x + AH 溢价 46%（7）。<b>裁决</b>：多头最硬=现金流+筹码；空头最锋利=DPS 转负+估值高；多头微弱领先但不足支撑 BUY；现金流改善证伪了 SELL，DPS 转负证伪了 BUY → HOLD。</p>
  </details>
  <details open><summary>Phase 4 三方风险辩论与最终决策（风险主管：HOLD·核心500股·信心约70%）</summary>
    <p><b>激进派</b>(7.0，采信15%)：持有为主+双轨加仓（97-98/破104.9）至 800-1000 股——价格 EV≈0 + 4.5% carry，兑现是负期望。<b>保守派</b>(7.0，采信40%)：核心 300 股——减仓 breakeven 12.6-16% &lt; P(-15%)=20-25% 正 EV，扣非/归母 12pct 裂口=政策专打归母（股息来源）。<b>中性派</b>(5.5，采信45%)：核心 700 股——区间 carry 标的，阶梯兑现 + 双轨回补，104.9 不追。<b>终裁</b>：HOLD、核心 500 股——持有 EV 被 carry 托到 ≈0 但负偏态+肥尾真实，风险调整后"守住确定性 carry、砍掉方差"；采纳保守派 breakeven 算术 + 归母/扣非裂口（降杠杆最强依据）、中性派 104.9 不追 + 条件化回补、激进派"不卖光"（yield-on-cost 4.94%）。</p>
  </details>
</div>

<div class="chart-card">
  <h2>最终操作框架（风险主管终裁 · 全部日收盘价判定）</h2>
  <table>
    <tr><th>类型</th><th>价位</th><th>操作</th></tr>
    <tr><td>主操作</td><td>100.24（现价）</td><td><b>持有 1000 股，阶梯降杠杆至核心 500 股</b></td></tr>
    <tr><td>阶梯兑现</td><td>200股@100.7-101.5 + 200股@101.5-102.5</td><td>先减 400 股（剩 600）</td></tr>
    <tr><td>强化兑现</td><td>104.9 触及不追</td><td>再减 100-200 股（剩 400-500）</td></tr>
    <tr><td>确认止损</td><td>连续2日收盘 &lt;96</td><td>减至 500 股；&lt;92 且覆盖&lt;1x 或 DPS 再降 → 减至 300 股防御底仓</td></tr>
    <tr><td>条件回补</td><td>100股@94 + 100股@93 + 100股@92</td><td>仅"估值驱动回调"且"基本面未恶化"（归母企稳/覆盖≥1x/DPS未再降/10Y未急升）时执行；否则停止回补</td></tr>
  </table>
  <div class="note"><b>核心逻辑</b>：持有 EV 被 carry 托到 ≈0，但负偏态+肥尾真实，风险调整后应"守住确定性 carry、砍掉方差"——不 Buy 不 Sell，HOLD 并主动降杠杆至 500 股。加仓仅"放量站稳 104.9 且重估逻辑兑现"才考虑（低概率、暂不执行）。年报（2026-03）前留弹药不追高。</div>
</div>

<div class="chart-card">
  <h2>核心四个问题（再次覆盖必答）</h2>
  <details open><summary>1️⃣ 长线是否继续持有？加减仓建议？</summary>
    <p><b>HOLD（维持，执行降杠杆）——继续持有收息、逢高兑现、不追高、不清仓</b>。根源：现金流改善（FCF +86.6%）证伪 SELL，但 DPS 转负（-4%）+ 估值中高位（PE17x）+ FCF 覆盖薄（1.0-1.1x）证伪 BUY。原仓 1000 股@90.976 持有，阶梯兑现至核心 500 股（约 3.0%），止损 96，回补 94/93/92 条件化。</p>
  </details>
  <details open><summary>2️⃣ 短线是否存在机会？</summary>
    <p><b>中性，不追高、等回踩低吸</b>。现价 100.24 距 52 周高 104.9 仅 4.7%、MACD 零上死叉、11-04 单日 -2.42%，追高盈亏比仅 1.3-1.5:1。回踩 97-98.5（复权兑现位转支撑）企稳后低吸盈亏比 2.4-4.3:1，显著更优。结论：持有者以兑现区提款替代短线博弈，空仓者等回踩或年报确认。</p>
  </details>
  <details open><summary>3️⃣ 距上次分析至今的重大变化？</summary>
    <p><b>利好</b>：①10Y 国债 1.74%→1.605% 创新低，股息利差走阔；②FCF +86.6%、Q3 扣非 -0.2% 主业企稳；③算力第二曲线加速（AIDC +486%/智算 +130%）；④股东户数 Q3 -17.05% 筹码集中 + 北向 +41%。<b>利空</b>：①三季报营收 -1.81%/归母 -7.94%（Q3 单季 -12.2%）降幅扩大；②2026 全年 DPS 前瞻 -4% 转负；③中期派息率 69.0% 触及闸门；④PE 15.07x→17x、股息率 4.98%→4.70% 估值变贵。🔴 <b>数据修正</b>：上次"归母下滑=主业恶化"需修正——Q3 归母 -12.2% 含金融资产公允价值 -31.1 亿，扣非仅 -0.2%；上次"DPS 增长 2-3%"修正为"同比 -4% 转负"；ROE 由 9.55% 下修为 9M 加权 7.50%。</p>
  </details>
  <details open><summary>4️⃣ 下次分析时间建议？</summary>
    <p><b>常规节点</b>：2027 年 3 月 2026 年报披露后（全年 DPS 落地 + 派息率指引 + FCF 覆盖率判定）。<b>触发式</b>：①连续 2 日收盘跌破 96 / 92 破位；②兑现区 100.7-102.5 触及；③年报 DPS 降幅 &gt;-4% 或 FCF 覆盖 &lt;1x。<b>定期跟踪</b>：每 2 周查股东户数/主力资金/算力收入；每周查 10Y 国债。最早可分析日期：约 2026-12 月中（若年报预披露或算力收入重大披露）。</p>
  </details>
</div>

<div class="chart-card">
  <h2>关键催化剂与风险事件</h2>
  <table>
    <tr><th>时点</th><th>事件</th><th>方向</th><th>应对</th></tr>
    <tr><td>11/05-07</td><td>2026 移动网络大会（九天大模型/算力网络披露）</td><td class="pos">催化</td><td>短期情绪催化，不改方向</td></tr>
    <tr><td>2027年3月</td><td>2026 年报 + 全年派息率指引 + DPS 落地</td><td class="pos">验证</td><td>DPS≥4.5 且扣非走平→续持；DPS 意外&lt;4.3→暂停回补</td></tr>
    <tr><td>持续</td><td>算力/AIDC 收入兑现（+486% 能否放量）</td><td class="pos">催化</td><td>第二曲线成色验证</td></tr>
    <tr><td>持续</td><td>10Y 国债 1.605%（利率弹簧）</td><td class="neg">风险</td><td>回升至 2.2%+ → 红利利差踩踏，停止回补</td></tr>
    <tr><td>持续</td><td>增值税 + 国有资本上缴 20%→35% 落地</td><td class="neg">风险</td><td>直接压缩可分配利润</td></tr>
    <tr><td>持续</td><td>智算 capex 加码（在建工程 +57.8%）</td><td class="neg">风险</td><td>挤压 FCF，覆盖 1.0-1.1x 承压</td></tr>
  </table>
</div>

<div class="chart-card">
  <h2>再次覆盖说明与数据来源</h2>
  <p>本报告为中国移动<b>再次覆盖</b>（首期 2026-07-28、上次 2026-09-25），距上次 41 天，命中上次预设「10 月下旬三季报」节点。用户持仓 <b>1000 股@90.976（占总仓 5.94%）</b>，本次成本较上次 93.486 下降、占比由 5.78% 上升。<b>数据来源</b>：腾讯自选股 westock 结构化数据库（行情/财报三张表/技术指标/资金/股东/分红/宏观国债收益率）+ 券商三季报点评（华泰/中金/花旗/瑞银/美银）。全部数字来自 Phase 1-4 团队成员真实产出，无占位或虚构数据。技术面与行情数据截至 2026-11-05 收盘。<b>知识库入库待用户确认</b>：按分析范式，报告生成后先分发，等用户阅读确认后再执行知识库入库。</p>
</div>

<div class="disclaimer">⚠️ 本分析由 AI（Trading Agent Team 12 人 5 阶段流程）基于公开信息整理生成，仅供参考，不构成任何投资建议或个股推荐。数据以交易所公告及官方披露为准，投资有风险，决策需谨慎。过去的表现不代表未来的结果。</div>

__CHARTJS__

<script>
Chart.defaults.font.family = '-apple-system, PingFang SC, Microsoft YaHei, sans-serif';
Chart.defaults.color = '#4b5563';

// 1) 五维雷达（本期 vs 上期）
new Chart(document.getElementById('radarChart'), {
  type: 'radar',
  data: {
    labels: ['技术面', '基本面', '新闻面', '情绪面', '风险可控性'],
    datasets: [
      { label: '本次(11-05)', data: [6.5, 7.2, 7.2, 6.4, 6.0], backgroundColor: 'rgba(25,118,210,0.18)', borderColor: '#1976d2', pointBackgroundColor: '#1976d2', borderWidth: 2 },
      { label: '上次(09-25)', data: [7.0, 7.5, 7.0, 5.5, 5.5], backgroundColor: 'rgba(230,81,0,0.12)', borderColor: '#e65100', pointBackgroundColor: '#e65100', borderWidth: 1.5, borderDash: [5,3] }
    ]
  },
  options: {
    responsive: true,
    scales: { r: { min: 0, max: 10, ticks: { stepSize: 2 } } },
    plugins: { legend: { position: 'bottom' } }
  }
});

// 2) 价格走势
var dates = __DATES__;
var prices = __PRICES__;
var sma20 = __SMA20__;
var sma60 = __SMA60__;
var n = prices.length;
var refSell = __REF_SELL__;
var refStop = __REF_STOP__;
var refBuy = __REF_BUY__;
new Chart(document.getElementById('priceChart'), {
  type: 'line',
  data: {
    labels: dates,
    datasets: [
      { label: '收盘价', data: prices, borderColor: '#1f2937', backgroundColor: 'rgba(31,41,55,0.06)', borderWidth: 2, pointRadius: 0, fill: false, order: 1 },
      { label: 'SMA20 (100.60)', data: sma20, borderColor: '#e07b00', borderWidth: 1.5, pointRadius: 0, borderDash: [6,3], fill: false, order: 2 },
      { label: 'SMA60 (96.91)', data: sma60, borderColor: '#7c3aed', borderWidth: 1.5, pointRadius: 0, borderDash: [2,3], fill: false, order: 3 },
      { label: '兑现 102.5', data: refSell, borderColor: 'rgba(198,40,40,0.7)', borderWidth: 1, pointRadius: 0, borderDash: [10,5], fill: false, order: 4 },
      { label: '确认止损 96', data: refStop, borderColor: 'rgba(27,127,77,0.85)', borderWidth: 1.2, pointRadius: 0, borderDash: [4,4], fill: false, order: 5 },
      { label: '回补 94', data: refBuy, borderColor: 'rgba(27,127,77,0.4)', borderWidth: 1, pointRadius: 0, borderDash: [4,4], fill: false, order: 6 }
    ]
  },
  options: {
    responsive: true,
    interaction: { mode: 'index', intersect: false },
    scales: { y: { suggestedMin: 90, suggestedMax: 106 }, x: { ticks: { maxTicksLimit: 12, maxRotation: 0 } } },
    plugins: { legend: { position: 'bottom', labels: { boxWidth: 14, font: { size: 11 } } } }
  }
});

// 3) 多空论点对比
new Chart(document.getElementById('bullbearChart'), {
  type: 'bar',
  data: {
    labels: ['股息利差3.1pct(多)', 'FCF+86.6%(多)', '算力第二曲线(多)', '筹码集中+北向(多)', '低利率顺风(多)', '政策受损最小(多)',
             '营收归母降幅扩大(空)', 'DPS转负(空)', 'FCF覆盖薄(空)', '估值中高位+AH(空)', '险资减持+主力流出(空)', '政策双重压制(空)', '技术追高盈亏比差(空)'],
    datasets: [
      { label: '多头论点权重', data: [6, 8, 6, 7, 8, 5, null, null, null, null, null, null, null], backgroundColor: '#c62828', borderRadius: 3 },
      { label: '空头论点权重', data: [null, null, null, null, null, null, 6, 8, 7, 7, 5, 5, 6], backgroundColor: '#1b7f4d', borderRadius: 3 }
    ]
  },
  options: {
    indexAxis: 'y',
    responsive: true,
    scales: { x: { min: 0, max: 10, title: { display: true, text: '研究主管裁定权重（1-10）' } } },
    plugins: { legend: { position: 'bottom' },
      tooltip: { callbacks: { label: function(ctx) { return (ctx.raw == null) ? null : ctx.dataset.label + ': ' + ctx.raw; } } } }
  }
});

// 4) 风险评估三角
new Chart(document.getElementById('riskChart'), {
  type: 'radar',
  data: {
    labels: ['激进派', '中性派', '保守派'],
    datasets: [
      { label: '风险评分（0-10，10=最高）', data: [7.0, 5.5, 7.0], backgroundColor: 'rgba(230,81,0,0.16)', borderColor: '#e65100', pointBackgroundColor: '#e65100', borderWidth: 2 },
      { label: '最终采信权重（%÷10）', data: [1.5, 4.5, 4.0], backgroundColor: 'rgba(27,94,160,0.14)', borderColor: '#1b5ea0', pointBackgroundColor: '#1b5ea0', borderWidth: 2 }
    ]
  },
  options: {
    responsive: true,
    scales: { r: { min: 0, max: 10, ticks: { stepSize: 2 } } },
    plugins: { legend: { position: 'bottom' } }
  }
});
</script>
</body>
</html>
"""

# 替换数据占位符
html = html.replace("__DATES__", dates_js)
html = html.replace("__PRICES__", prices_js)
html = html.replace("__SMA20__", sma20_js)
html = html.replace("__SMA60__", sma60_js)
html = html.replace("__REF_SELL__", refSell)
html = html.replace("__REF_STOP__", refStop)
html = html.replace("__REF_BUY__", refBuy)

# 内联 Chart.js（newline='' 读保持原样，替换占位符）
with open(CHARTJS, "r", encoding="utf-8", newline="") as f:
    lib = f.read()
html = html.replace("__CHARTJS__", lib)

# 写文件（newline='\n' 避免 CRLF 污染 JS）
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)

print("OUT:", OUT)
print("BYTES:", len(html.encode("utf-8")))
assert "__CHARTJS__" not in html and "__DATES__" not in html
assert "http://" not in html and "https://" not in html, "存在外链"
assert html.count("<script") == html.count("</script>"), "script 标签不平衡"
assert "Chart.js" in lib or lib.startswith("<script>"), "Chart.js 未内联"
print("自包含校验通过：0外链，script标签平衡，Chart.js已内联")

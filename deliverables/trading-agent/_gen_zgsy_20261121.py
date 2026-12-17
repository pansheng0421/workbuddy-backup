# -*- coding: utf-8 -*-
import json

OUT = r'D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/sh601857-analysis-2026-11-21.html'
CHARTJS = r'D:/PS_wb/.workbuddy/deliverables/trading-agent/chart.umd.min.js'

dates = [
"2026-08-21","2026-08-24","2026-08-25","2026-08-26","2026-08-27","2026-08-28","2026-08-31",
"2026-09-01","2026-09-02","2026-09-03","2026-09-04","2026-09-07","2026-09-08","2026-09-09",
"2026-09-10","2026-09-11","2026-09-14","2026-09-15","2026-09-16","2026-09-17","2026-09-18","2026-09-21",
"2026-09-22","2026-09-23","2026-09-24","2026-09-28","2026-09-29","2026-09-30","2026-10-08","2026-10-09",
"2026-10-12","2026-10-13","2026-10-14","2026-10-15","2026-10-16","2026-10-19","2026-10-20","2026-10-21",
"2026-10-22","2026-10-23","2026-10-26","2026-10-27","2026-10-28","2026-10-29","2026-10-30","2026-11-02",
"2026-11-03","2026-11-04","2026-11-05","2026-11-06","2026-11-09","2026-11-10","2026-11-11","2026-11-12",
"2026-11-13","2026-11-16","2026-11-17","2026-11-18","2026-11-19","2026-11-20",
]

closes = [
10.94,10.91,10.93,10.75,10.82,10.97,11.16,
11.17,11.00,10.95,10.91,10.76,11.04,11.06,
11.01,10.98,10.78,10.85,10.81,10.62,10.56,10.67,
10.79,10.71,10.95,11.19,11.12,11.21,11.59,11.60,
11.90,12.25,12.55,12.59,12.76,12.70,12.85,12.56,
12.70,12.75,13.38,13.20,13.26,13.69,13.84,14.02,
14.00,13.62,12.54,12.70,12.62,11.82,11.92,12.03,
12.39,12.47,12.40,12.57,12.63,13.22,
]

def sma(vals, n):
    out = [None]*len(vals)
    s = 0.0
    for i, v in enumerate(vals):
        s += v
        if i >= n:
            s -= vals[i-n]
        if i >= n-1:
            out[i] = round(s/n, 4)
    return out

sma20 = sma(closes, 20)
sma60 = sma(closes, 60)

print('closes len =', len(closes), 'dates len =', len(dates))
print('last close =', closes[-1], 'last sma20 =', sma20[-1], 'last sma60 =', sma60[-1])

with open(CHARTJS, encoding='utf-8', newline='') as f:
    chartjs = f.read()

D = {'dates': dates, 'closes': closes, 'sma20': sma20, 'sma60': sma60}

debate = {
    'labels': ['分红历史与派现','盈利与DPS增长','估值与股息率','现金流与ROE','油价周期','技术趋势','资金与情绪','ESG与催化'],
    'bull': [9,9,8,7,7,6,5,4],
    'bear': [4,9,8,6,9,6,5,3],
}

config_js = """
var DATA = __DATA__;
var DEBATE = __DEBATE__;
Chart.defaults.font.family = "-apple-system,'Segoe UI','Microsoft YaHei',sans-serif";
Chart.defaults.color = "#64748b";

new Chart(document.getElementById('scoreRadar'), {
  type: 'radar',
  data: {
    labels: ['技术面','基本面','新闻面','情绪面','风险面(安全度)'],
    datasets: [{ label: '中国石油 五维评分', data: [7.0, 7.8, 7.5, 6.5, 6.0],
      backgroundColor: 'rgba(229,72,77,0.18)', borderColor: '#e5484d', borderWidth: 2, pointBackgroundColor: '#e5484d' }]
  },
  options: { responsive: true, maintainAspectRatio: false,
    scales: { r: { min: 0, max: 10, ticks: { stepSize: 2 } } }, plugins: { legend: { display: false } } }
});

new Chart(document.getElementById('riskRadar'), {
  type: 'radar',
  data: {
    labels: ['激进派','保守派','中性派'],
    datasets: [{ label: '风险评分(越高风险越高)', data: [2.0, 7.0, 3.0],
      backgroundColor: 'rgba(18,165,148,0.18)', borderColor: '#12a594', borderWidth: 2, pointBackgroundColor: '#12a594' }]
  },
  options: { responsive: true, maintainAspectRatio: false,
    scales: { r: { min: 0, max: 10, ticks: { stepSize: 2 } } }, plugins: { legend: { display: false } } }
});

new Chart(document.getElementById('priceChart'), {
  type: 'line',
  data: {
    labels: DATA.dates,
    datasets: [
      { label: '收盘价', data: DATA.closes, borderColor: '#1f2937', backgroundColor: 'rgba(31,41,55,0.05)', borderWidth: 1.7, pointRadius: 0, tension: 0.12, fill: true },
      { label: 'SMA20', data: DATA.sma20, borderColor: '#e5484d', borderWidth: 1.4, pointRadius: 0, tension: 0.2 },
      { label: 'SMA60', data: DATA.sma60, borderColor: '#3b82f6', borderWidth: 1.4, pointRadius: 0, tension: 0.2 },
      { label: '目标/压力 14.02', data: DATA.closes.map(function(){return 14.02;}), borderColor: '#16a34a', borderDash: [6,4], borderWidth: 1.2, pointRadius: 0, fill: false },
      { label: '建仓触发 11.30', data: DATA.closes.map(function(){return 11.30;}), borderColor: '#f59e0b', borderDash: [6,4], borderWidth: 1.2, pointRadius: 0, fill: false },
      { label: '灾难地板 10.30', data: DATA.closes.map(function(){return 10.30;}), borderColor: '#dc2626', borderDash: [6,4], borderWidth: 1.2, pointRadius: 0, fill: false }
    ]
  },
  options: { responsive: true, maintainAspectRatio: false,
    interaction: { mode: 'index', intersect: false },
    scales: { y: { min: 10.0, max: 14.5, grid: { color: '#eef0f4' } }, x: { ticks: { maxTicksLimit: 8 } } },
    plugins: { legend: { position: 'top' } } }
});

new Chart(document.getElementById('debateChart'), {
  type: 'bar',
  data: {
    labels: DEBATE.labels,
    datasets: [
      { label: '多头权重', data: DEBATE.bull, backgroundColor: '#e5484d' },
      { label: '空头权重', data: DEBATE.bear, backgroundColor: '#12a594' }
    ]
  },
  options: { indexAxis: 'y', responsive: true, maintainAspectRatio: false,
    scales: { x: { min: 0, max: 10 } }, plugins: { legend: { position: 'top' } } }
});
"""

config_js = config_js.replace('__DATA__', json.dumps(D, ensure_ascii=False))
config_js = config_js.replace('__DEBATE__', json.dumps(debate, ensure_ascii=False))

html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>中国石油 601857.SH 投资分析报告 · 2026-11-21</title>
<style>
  :root{--up:#e5484d;--down:#12a594;--ink:#0f172a;--muted:#64748b;--line:#e6e9ef}
  *{box-sizing:border-box}
  body{margin:0;padding:28px 18px 60px;background:#f7f8fa;color:var(--ink);
       font:15px/1.7 -apple-system,"Segoe UI","Microsoft YaHei",sans-serif;max-width:1080px;margin:0 auto}
  h1{font-size:26px;margin:0 0 6px}
  .sub{color:var(--muted);font-size:13px;margin-bottom:22px}
  .decision-card{border-radius:16px;padding:26px 28px;color:#fff;margin-bottom:22px;
       background:linear-gradient(135deg,#0f172a,#1e293b)}
  .decision-card.buy{background:linear-gradient(135deg,#b42318,#e5484d)}
  .decision-card.sell{background:linear-gradient(135deg,#065f46,#12a594)}
  .decision-card.hold{background:linear-gradient(135deg,#92400e,#f59e0b)}
  .decision-head{display:flex;align-items:center;gap:14px;flex-wrap:wrap}
  .decision-word{font-size:40px;font-weight:800;letter-spacing:1px}
  .badge{background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.28);
       padding:3px 10px;border-radius:999px;font-size:12px}
  .command{margin-top:10px;font-size:15px;opacity:.95}
  .grid{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:18px}
  .cell{background:rgba(255,255,255,.12);border-radius:10px;padding:10px 12px}
  .cell .k{font-size:12px;opacity:.8}
  .cell .v{font-size:20px;font-weight:700;margin-top:2px}
  .card{background:#fff;border-radius:12px;padding:18px 20px;margin-bottom:18px;
       box-shadow:0 1px 2px rgba(15,23,42,.06)}
  .card h2{font-size:16px;margin:0 0 12px}
  .chart-box{position:relative;height:300px}
  .two{display:grid;grid-template-columns:1fr 1fr;gap:18px}
  table{width:100%;border-collapse:collapse;font-size:14px}
  th,td{border-bottom:1px solid var(--line);padding:8px 6px;text-align:left;vertical-align:top}
  th{color:var(--muted);font-weight:600;font-size:13px}
  details{border-top:1px solid var(--line);padding:10px 0}
  summary{cursor:pointer;font-weight:600}
  .muted{color:var(--muted);font-size:13px}
  .disclaimer{color:var(--muted);font-size:13px;line-height:1.8;margin-top:24px;
       border-top:1px solid var(--line);padding-top:14px}
  .pos{color:var(--up);font-weight:600}
  .neg{color:var(--down);font-weight:600}
  @media (max-width:760px){.grid{grid-template-columns:repeat(2,1fr)}.two{grid-template-columns:1fr}}
</style>
</head>
<body>

<h1>中国石油（601857.SH）2026-11-21 投资分析报告</h1>
<div class="sub">交易分析团队 · trading-zgsy · 主理人 何执舟（首席策略官）· 现价 13.22 元 · 52 周区间 10.42–14.07 · 用户未持仓（0 股）· 首次分析</div>

<section class="decision-card hold">
  <div class="decision-head">
    <div class="decision-word">HOLD</div>
    <span class="badge">信心 中</span>
    <span class="badge">风险 中（5/10）</span>
    <span class="badge">目标仓位 ≤10%</span>
    <span class="badge">空仓观望 · 等回调</span>
  </div>
  <div class="command">现价 13.22 元（TTM 股息率 3.86%）已透支安全边际，空仓不追高；等回调至 11.30 元以下（股息率 ≥4.5%）再启动金字塔建仓，四档加仓至 10.40 元、上限 10%。基本面止损优先（DPS 转降 / WTI 破位 / 分红政策转向），灾难地板 10.30 元，时间止损 6–12 个月。</div>
  <div class="grid">
    <div class="cell"><div class="k">入场 触发 / 区间</div><div class="v">≤11.30 / 10.40–11.30</div></div>
    <div class="cell"><div class="k">目标 T1 / T2</div><div class="v">13.5 / 14.0</div></div>
    <div class="cell"><div class="k">止损（基本面 / 地板）</div><div class="v">DPS转降 / 10.30</div></div>
    <div class="cell"><div class="k">仓位变动</div><div class="v">0 → ≤10%</div></div>
  </div>
</section>

<div class="two">
  <section class="card"><h2>综合评分（0-10）</h2><div class="chart-box"><canvas id="scoreRadar"></canvas></div></section>
  <section class="card"><h2>风险三角（三方风险评分）</h2><div class="chart-box"><canvas id="riskRadar"></canvas></div></section>
</div>

<section class="card">
  <h2>价格走势：近 60 交易日收盘 + SMA20 / SMA60 + 关键价位</h2>
  <div class="chart-box" style="height:360px"><canvas id="priceChart"></canvas></div>
  <div class="muted">数据来源：neodata-financial-search + westockdata（前复权，2026-11-20 收盘）；SMA20/SMA60 由收盘序列自行计算。关键价位：18 年新高 14.07（2026-11-02 盘中）/ 收盘新高 14.02、建仓触发 11.30、52 周最低 10.42（2026-09-21 盘中）/ 收盘最低 10.56、灾难地板 10.30。</div>
</section>

<section class="card">
  <h2>多空交锋：8 个争议焦点权重对比（多头 76 : 空头 59）</h2>
  <div class="chart-box" style="height:300px"><canvas id="debateChart"></canvas></div>
  <div class="muted" style="margin-top:10px">多头在「分红历史、盈利与 DPS 增长、估值与现金流」占优；空头在「油价周期顶部、股息率安全边际消失、ROE 偏低配 PB 溢价」占优；「技术趋势、资金情绪」双方接近。研究主管裁定：方向偏多但价格不配合，HOLD（观望等回调）。</div>
</section>

<section class="card">
  <h2>四维评分与核心结论</h2>
  <table>
    <thead><tr><th>维度</th><th>评分</th><th>一句话结论</th></tr></thead>
    <tbody>
      <tr><td>技术面</td><td>7.0</td><td>中长期升势 + 11-20 放量 +4.67% 收复短中期均线，但 18 年新高 14.07 未破、RSI 约 40 偏弱、MA10 未金叉 MA20，高位滞涨待方向选择</td></tr>
      <tr><td>基本面</td><td>7.8</td><td>派现募资比 14.5 倍行业第 1 + 31 次连续分红 + DPS 四连增 + 2026H1 归母 +22%，但股息率压缩至 3.86%、ROE 6.3% 仍偏低</td></tr>
      <tr><td>新闻面</td><td>7.5</td><td>WTI 83.62 美元油价走强 + ESG 甲烷控排正面 + 国铁集团战略合作，油价中枢支撑盈利但炼化成本承压</td></tr>
      <tr><td>情绪面</td><td>6.5</td><td>主力资金偏多、机构评级中性偏正面，但连续大涨后短期获利盘与高位分歧并存</td></tr>
      <tr><td>风险面</td><td>6.0（中）</td><td>基本面扎实（现金流 2512 亿 + 分红连续性）托底，但股息率安全边际不足 + 周期顶部风险</td></tr>
    </tbody>
  </table>
  <div class="muted" style="margin-top:10px">评分口径：四维评分来自 Phase 1 独立分析师（技术 7.0 / 基本面 7.8 / 新闻 7.5 / 情绪 6.5）；风险维度由风险主管风险等级映射（低 8 / 中 5 / 高 2）→ 本次「中」记 5.0，但综合基本面扎实度上修至 6.0。风险三角为三方「执行该决策的风险」评分（激进 2.0 / 保守 7.0 / 中性 3.0），越高风险越高；三方标尺已对齐（激进派原始 8/10 为「上行潜力」方向，已换算为风险方向）。</div>
</section>

<section class="card">
  <h2>关键财务与分红（红利可持续性核心）</h2>
  <table>
    <thead><tr><th>指标</th><th>数值</th><th>口径 / 说明</th></tr></thead>
    <tbody>
      <tr><td>2026H1 营收 / 归母 / 扣非</td><td>15274.91 亿（+5.34%）/ 1039.34 亿（+22.03%）/ 1055.33 亿（+23.73%）</td><td>基本每股收益 0.57 元</td></tr>
      <tr><td>2026H1 经营现金流</td><td>2512.81 亿元（+10.58%）</td><td>投资活动 -1283.65 亿、筹资活动 -980.41 亿</td></tr>
      <tr><td>加权平均 ROE</td><td>6.30%（同比 +0.9pct）</td><td>投入资本回报率 5.38%（+0.71pct）</td></tr>
      <tr><td>每股分红 DPS（年度）</td><td>0.43 → 0.45 → 0.47 → 0.51 元（连续 4 年递增）</td><td>一年两次分红（中期 + 末期）</td></tr>
      <tr><td>最近分红落地</td><td>2026 中期每 10 股派 2.6 元（2026-09-16 除权）+ 2025 末期每 10 股派 2.5 元（2026-06-26 除权）</td><td>2026 年度累计 DPS 已达 0.26 元（中期）</td></tr>
      <tr><td>派现募资比 / 分红次数</td><td>1450%（约 14.5 倍，行业第 1）/ 累计 31 次、连续分红</td><td>累计派现 9686.20 亿 &gt;&gt; 累计募资 668 亿</td></tr>
      <tr><td>TTM 股息率</td><td>约 3.86%（0.51 元 ÷ 13.22 元）</td><td>⚠️ 股价上涨压缩股息率，低于红利型 4%+ 门槛</td></tr>
      <tr><td>PE(TTM) / PB / PS</td><td>11.67 倍 / 1.25 倍 / 0.70 倍</td><td>⚠️ 周期股 PE 低点可能为盈利高点幻觉</td></tr>
      <tr><td>油价背景</td><td>WTI 83.62 美元（+1.43%）</td><td>52 周区间 54.98–119.48 美元</td></tr>
    </tbody>
  </table>
</section>

<section class="card">
  <h2>公司画像三问（首次分析速写）</h2>
  <table>
    <thead><tr><th>维度</th><th>一句话速写</th></tr></thead>
    <tbody>
      <tr><td>① 背景介绍</td><td>中国石油天然气集团（央企）旗下 A+H 上市平台，全球最大石油公司之一，油气勘探开发—炼化—销售—天然气一体化；最大股东中国石油集团（约 82%）；连续分红 31 次、DPS 四连增、派现募资比 14.5 倍行业第 1；盈利模式 = 上游油气（量价弹性）+ 炼化销售（价差）+ 天然气管道。</td></tr>
      <tr><td>② 成本侧</td><td>上游受资源品位、折旧折耗与开采成本影响；炼化受原油采购成本（外购比例高，油价上涨挤压炼化毛利）；整体成本随油价联动，油价是成本与营收的「双刃剑」——高油价利好上游、利空炼化。</td></tr>
      <tr><td>③ 营收与利润侧</td><td>利润弹性主要由上游油气量价（油价 × 产量）主导，炼化看裂解价差（成品油 − 原油），天然气看门站价与管道；受油价周期、国内成品油定价机制、天然气价格政策影响，2026H1 归母 +22% 源于油价中枢 + 上游放量，不可线性外推。</td></tr>
    </tbody>
  </table>
</section>

<section class="card">
  <h2>多空辩论结论</h2>
  <details open><summary>多头核心逻辑（76）</summary>
    <p>「分红机器 + 估值不贵 + 盈利增长」三者同框：派现募资比 14.5 倍行业第 1、31 次连续分红、DPS 四连增是 A 股罕见的持续分红资产；PE 11.67 / PB 1.25 对 3.86% 股息率仍有溢价；2026H1 归母 +22%、经营现金流 2512 亿 +10.58%、ROE +0.9pct 是基本面改善的硬证据；油价走强（WTI 83.62）提供盈利与分红双增长的上行期权。</p>
  </details>
  <details open><summary>空头核心逻辑（59）</summary>
    <p>「优质资产 + 糟糕价格」：ROE 6.3% 配 PB 1.25 是为平庸资产付溢价；TTM 股息率被股价上涨压缩至 3.86%，安全边际已消失（低于红利型 4%+ 门槛）；周期股 PE 11.67 是盈利高点幻觉，+22% 增速源于油价高基数 + 上游放量，油价一旦回落即回吐；18 年新高 14.07 未破、高位滞涨，追高风险大；派现募资比与连续分红是「历史」非「未来承诺」。</p>
  </details>
  <details open><summary>研究主管裁决</summary>
    <p><b>HOLD（空仓观望、等回调建仓）</b>：空头最强论点（股息率压缩 + ROE 偏低 + 周期顶部）真实且针对「当前时点」，多头最强论点（分红连续性 + 现金流）结构性但已被价格反映。方向偏多（76 &gt; 59）但价格不配合——3.86% 股息率低于用户收息体系门槛，故不在现价建仓，等股息率回到 4.5%+ 再动手。</p>
  </details>
</section>

<section class="card">
  <h2>风险评估结论（风险主管终裁）</h2>
  <table>
    <thead><tr><th>项目</th><th>结论</th></tr></thead>
    <tbody>
      <tr><td>最终决策</td><td>HOLD（空仓观望、等回调建仓），总仓位 ≤10%（四档金字塔 11.30 / 11.00 / 10.70 / 10.40，仓位 2% / 2.5% / 3% / 2.5%）</td></tr>
      <tr><td>三方裁决</td><td>采纳保守派「止损 = 第五档」漏洞修复（删价格止损 10.99 或下移地板）→ 仓位 15% 下调至 10%；压制激进派「立即建 3% 底仓、上限提 20%」；综合中性派「删价格止损改基本面止损 + 时间止损」</td></tr>
      <tr><td>风险等级</td><td>中（5/10）——基本面扎实托底，但股息率安全边际不足 + 周期顶部 + 18 年新高高位</td></tr>
      <tr><td>触发条件（三重）</td><td>价格 ≤11.30（股息率 ≥4.5%）+ 基本面验证（DPS 0.51 下季落地 / 油价不破位）+ 时间止损 6–12 个月</td></tr>
      <tr><td>止损结构</td><td>基本面止损优先：DPS 转降 / WTI 破 54.98 / 分红政策转向 → 清仓；灾难地板 10.30 元；时间止损 6–12 个月未到目标价则重新评估</td></tr>
    </tbody>
  </table>
  <div class="muted" style="margin-top:10px"><b>标尺对齐说明</b>：激进派原始 8/10 为「上行潜力」方向（10=极高潜力），保守派 7/10、中性派 3/10 为「风险」方向（10=高风险）；合并前已统一换算为「风险」方向 → 激进 2.0 / 保守 7.0 / 中性 3.0，避免图表反向。</div>
</section>

<section class="card">
  <h2>关键催化剂 &amp; 风险事件</h2>
  <table>
    <thead><tr><th>类型</th><th>事件</th><th>方向</th></tr></thead>
    <tbody>
      <tr><td>催化剂</td><td>2026 年报（2027 年 3 月）确认 DPS 继续提升 / 派息率上移至 50%+</td><td>✅ 核心验证点</td></tr>
      <tr><td>催化剂</td><td>油价突破上行（WTI 向 100 美元）→ 上游盈利与分红双增</td><td>✅ 上行期权</td></tr>
      <tr><td>催化剂</td><td>中特估市值管理 + 央企分红比例提升政策</td><td>✅ 慢变量</td></tr>
      <tr><td>催化剂</td><td>天然气旺季 / 冬季保供提价</td><td>✅ 季节性顺风</td></tr>
      <tr><td>风险</td><td>油价回落（WTI 跌破 54.98 下沿）→ 盈利与分红回吐</td><td>❌ 最高优先级</td></tr>
      <tr><td>风险</td><td>DPS 四连增断裂 / 2026 分红下调 → 清仓</td><td>❌ 基本面止损</td></tr>
      <tr><td>风险</td><td>炼化裂解价差收窄 / 成品油需求结构性逆风</td><td>❌</td></tr>
      <tr><td>风险</td><td>18 年新高 14.07 后获利回吐、高位滞涨回调</td><td>❌ 技术风险</td></tr>
      <tr><td>风险</td><td>PB 1.25 处中高历史分位、估值回调空间</td><td>⚠️</td></tr>
    </tbody>
  </table>
</section>

<section class="card">
  <h2>收息达标分级检查（L1–L5）· 未持仓</h2>
  <table>
    <thead><tr><th>级别</th><th>核心条件</th><th>实测</th><th>达标</th></tr></thead>
    <tbody>
      <tr><td>L1 初步达标</td><td>成本 &lt; 52 周最低收盘 + 年分红 ≥ 买 1 手金额</td><td>未建仓（无成本）；现价 13.22 远高于 52 周最低收盘 10.56</td><td>✗</td></tr>
      <tr><td>L2 规模成型</td><td>成本 &lt; 52 周低点 + 持仓市值 ≥ 25 万</td><td>未建仓</td><td>✗</td></tr>
      <tr><td>L3 永久吃息</td><td>分红稳定性 5 条全达标 + 年分红 ≥ 2.5 万</td><td>DPS 四连增、FCF 覆盖充足，但未建仓</td><td>✗</td></tr>
    </tbody>
  </table>
  <div class="muted" style="margin-top:10px"><b>结论：🏁未达 L1</b>（未建仓，无成本，且现价高于 52 周低点，不具备「低成本建仓」条件）。此结论与 HOLD（等回调建仓）自洽——只有等股价回落至 11.30 以下、以低于 52 周低点附近的成本建仓，才可能向 L1 靠拢。⚠️ 用户未持仓（0 股），按知识库规范本页结论仅写入本报告与 entity/topic 页，不写入「持仓现状」持仓明细表。</div>
</section>

<section class="card">
  <h2>建仓框架（无持仓 → 条件化首次建仓）</h2>
  <table>
    <thead><tr><th>批次</th><th>触发价</th><th>对应股息率</th><th>仓位</th><th>触发逻辑</th></tr></thead>
    <tbody>
      <tr><td>第一档</td><td>≤11.30</td><td>≥4.51%</td><td>2.0%</td><td>回调至估值锚（研究主管 11.3 以下）+ DPS 0.51 下季财报落地确认</td></tr>
      <tr><td>第二档</td><td>≤11.00</td><td>≥4.64%</td><td>2.5%</td><td>继续回落，累计 4.5%</td></tr>
      <tr><td>第三档</td><td>≤10.70</td><td>≥4.77%</td><td>3.0%</td><td>深回调，累计 7.5%</td></tr>
      <tr><td>第四档</td><td>≤10.40</td><td>≥4.90%</td><td>2.5%</td><td>逼近 52 周低点 10.42，累计 10%（上限）</td></tr>
    </tbody>
  </table>
  <div class="muted" style="margin-top:10px">金字塔网格间距约 2.18%（≈ATR）；满仓加权成本约 10.8 元（对应 TTM 股息率约 4.7%）。目标 T1 13.5 / T2 14.0（前高）。基本面止损：DPS 转降 / WTI 破 54.98 / 分红政策转向 → 清仓；灾难地板 10.30；时间止损 6–12 个月。单标的 10% 低于 15% 上限、石油石化行业低于 30% 上限。红利/收息主线：以「累计分红现金流」为保底、油价上行为期权，不追高、耐心等 4.5%+ 股息率的安全边际。</div>
</section>

<div class="disclaimer">
  ⚠️ 本报告由 AI 交易分析团队基于公开信息（neodata-financial-search 主源 + westockdata 交叉验证）整理生成，仅供投资研究参考，<b>不构成任何投资建议或个股推荐</b>。文中所有数据截至 2026-11-20 收盘，可能存在滞后或误差。股市有风险，投资需谨慎，决策请独立判断并自负盈亏。<br>
  数据来源：NeoData 金融数据服务 ｜ 分析团队：交易分析团队（12 角色 5 阶段）｜ 主理人：何执舟（首席策略官）
</div>

__CHARTJS__
__CONFIGJS__
</body>
</html>
"""

html = html.replace('__CHARTJS__', '<script>' + chartjs + '</script>')
html = html.replace('__CONFIGJS__', '<script>' + config_js + '</script>')

with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
    f.write(html)

print('WROTE', OUT)
print('html bytes =', len(html))
print('has chartjs =', chartjs[:60] in html)
print('http count =', html.count('http'))

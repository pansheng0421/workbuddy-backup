# -*- coding: utf-8 -*-
import json

OUT = r'D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/宁波港分析-2026-11-19.html'
CHARTJS = r'D:/PS_wb/.workbuddy/deliverables/trading-agent/chart.umd.min.js'

dates = [
"2026-08-20","2026-08-21","2026-08-24","2026-08-25","2026-08-26","2026-08-27","2026-08-28","2026-08-31",
"2026-09-01","2026-09-02","2026-09-03","2026-09-04","2026-09-07","2026-09-08","2026-09-09","2026-09-10",
"2026-09-11","2026-09-14","2026-09-15","2026-09-16","2026-09-17","2026-09-18","2026-09-21","2026-09-22",
"2026-09-23","2026-09-24","2026-09-28","2026-09-29","2026-09-30","2026-10-08","2026-10-09","2026-10-12",
"2026-10-13","2026-10-14","2026-10-15","2026-10-16","2026-10-19","2026-10-20","2026-10-21","2026-10-22",
"2026-10-23","2026-10-26","2026-10-27","2026-10-28","2026-10-29","2026-10-30","2026-11-02","2026-11-03",
"2026-11-04","2026-11-05","2026-11-06","2026-11-09","2026-11-10","2026-11-11","2026-11-12","2026-11-13",
"2026-11-16","2026-11-17","2026-11-18","2026-11-19",
]

closes = [
3.36,3.35,3.40,3.42,3.46,3.41,3.43,3.41,
3.47,3.44,3.45,3.44,3.43,3.46,3.52,3.51,
3.48,3.49,3.47,3.46,3.51,3.42,3.47,3.42,
3.40,3.40,3.43,3.49,3.53,3.59,3.63,3.65,
3.65,3.71,3.63,3.59,3.61,3.58,3.58,3.53,
3.50,3.55,3.54,3.54,3.54,3.55,3.58,3.59,
3.59,3.54,3.56,3.58,3.54,3.52,3.51,3.56,
3.65,3.61,3.66,3.63,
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
    'labels': ['估值与破净','分红可持续性','现金流与财务','区位与成长','关税与宏观','资金与筹码','技术趋势','机构与国际化'],
    'bull': [9,9,8,8,7,6,6,5],
    'bear': [7,8,7,6,6,6,6,5],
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
    datasets: [{ label: '宁波港 五维评分', data: [6.5, 6.5, 6.5, 6.0, 5.0],
      backgroundColor: 'rgba(229,72,77,0.18)', borderColor: '#e5484d', borderWidth: 2, pointBackgroundColor: '#e5484d' }]
  },
  options: { responsive: true, maintainAspectRatio: false,
    scales: { r: { min: 0, max: 10, ticks: { stepSize: 2 } } }, plugins: { legend: { display: false } } }
});

new Chart(document.getElementById('riskRadar'), {
  type: 'radar',
  data: {
    labels: ['激进派','保守派','中性派'],
    datasets: [{ label: '风险评分(越高风险越高)', data: [2.5, 7.0, 4.5],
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
      { label: '收盘价', data: DATA.closes, borderColor: '#1f2937', backgroundColor: 'rgba(31,41,55,0.06)', borderWidth: 1.6, pointRadius: 0, tension: 0.15, fill: true },
      { label: 'SMA20', data: DATA.sma20, borderColor: '#e5484d', borderWidth: 1.4, pointRadius: 0, tension: 0.2 },
      { label: 'SMA60', data: DATA.sma60, borderColor: '#3b82f6', borderWidth: 1.4, pointRadius: 0, tension: 0.2 }
    ]
  },
  options: { responsive: true, maintainAspectRatio: false,
    interaction: { mode: 'index', intersect: false },
    scales: { y: { min: 3.0, max: 4.5, grid: { color: '#eef0f4' } }, x: { ticks: { maxTicksLimit: 8 } } },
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
<title>宁波港 601018.SH 投资分析报告 · 2026-11-19</title>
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

<h1>宁波港（601018.SH）2026-11-19 投资分析报告</h1>
<div class="sub">交易分析团队 · trading-nbport · 主理人 何执舟（首席策略官）· 现价 3.63 元 · 52 周区间 3.06–4.23 · 用户未持仓（0 股）· 首次分析</div>

<section class="decision-card buy">
  <div class="decision-head">
    <div class="decision-word">BUY</div>
    <span class="badge">信心 中</span>
    <span class="badge">风险 中（5/10）</span>
    <span class="badge">目标仓位 6.00%</span>
  </div>
  <div class="command">分批建仓、限价不追高：底仓 2%（1% 立即现价 3.60–3.63 + 1% 回踩 3.45–3.50）→ 回踩 3.50–3.55 企稳补至 4% → 放量突破 3.75 补至 5% → 年报确认 DPS 维持 0.12 补满 6%（DPS 增长上浮 7–8%）。逻辑止损分级（DPS 0.113 减半 / DPS&lt;0.10 或 FCF&lt;1 清仓）；趋势止损收盘破 3.40 减半、终极破 3.30 清仓。</div>
  <div class="grid">
    <div class="cell"><div class="k">入场 底仓 / 回踩</div><div class="v">3.60–3.63 / 3.45–3.50</div></div>
    <div class="cell"><div class="k">目标 T1 / T2</div><div class="v">3.78–3.85 / 4.25</div></div>
    <div class="cell"><div class="k">止损（减半 / 清仓）</div><div class="v">3.40 / 3.30</div></div>
    <div class="cell"><div class="k">仓位变动</div><div class="v">0 → 6.00%</div></div>
  </div>
</section>

<div class="two">
  <section class="card"><h2>综合评分（0-10）</h2><div class="chart-box"><canvas id="scoreRadar"></canvas></div></section>
  <section class="card"><h2>风险三角（三方风险评分）</h2><div class="chart-box"><canvas id="riskRadar"></canvas></div></section>
</div>

<section class="card">
  <h2>价格走势：近 60 交易日收盘 + SMA20 / SMA60</h2>
  <div class="chart-box" style="height:340px"><canvas id="priceChart"></canvas></div>
  <div class="muted">数据来源：neodata-financial-search + westockdata（前复权，2026-11-19 收盘）；SMA20/SMA60 由收盘序列自行计算。关键价位：批1 入场 3.52–3.55、批2 入场 3.42–3.47、目标 T1 3.78–3.85 / T2 4.25、减半 3.40 / 清仓 3.30。</div>
</section>

<section class="card">
  <h2>多空交锋：8 个争议焦点权重对比（裁决后多空 6.8 : 6.1）</h2>
  <div class="chart-box" style="height:280px"><canvas id="debateChart"></canvas></div>
  <div class="muted" style="margin-top:10px">多头在「估值破净、分红、现金流、区位」占优；空头在「盈利现金流边际恶化、破净=价值陷阱」占优；「资金筹码、技术趋势、机构」双方接近。研究主管裁定：多头 6.8 &gt; 空头 6.1，方向建仓但轻仓起步、分批限价不追高。</div>
</section>

<section class="card">
  <h2>四维评分与核心结论</h2>
  <table>
    <thead><tr><th>维度</th><th>评分</th><th>一句话结论</th></tr></thead>
    <tbody>
      <tr><td>技术面</td><td>6.5</td><td>中期上升趋势+均线多头排列+站上 MA250，但 ADX 17.25 弱趋势、KDJ J=94.6 短线超买、逼近 3.65–3.75 阻力，不宜追高</td></tr>
      <tr><td>基本面</td><td>6.5</td><td>连续分红+DPS 连增 4 年+PB 0.86 极低分位+负债率 27% 极稳健，但 ROE 仅 6.4%、2026 现金流/利润走弱、FCF 覆盖历史波动大</td></tr>
      <tr><td>新闻面</td><td>6.5</td><td>集装箱吞吐强劲+分红率提升+中美关税缓和+巴西 TCP 国际化，但盈利弹性有限、运价淡季下行</td></tr>
      <tr><td>情绪面</td><td>6.0</td><td>主力 20 日连续净流入+筹码集中+PB 极低分位，但北向减持、两融降杠杆、机构覆盖仅 1 家、低关注度</td></tr>
      <tr><td>风险面</td><td>5.0（中）</td><td>估值硬底（PB 9.75% 分位）+ 财务稳健托底，但 2026 边际走弱待确认 + 派息率口径打架 + 破净修复是慢变量</td></tr>
    </tbody>
  </table>
  <div class="muted" style="margin-top:10px">评分口径：四维评分来自 Phase 1 独立分析师（技术 6.5 / 基本面 6.5 / 新闻 6.5 / 情绪 6.0）；风险维度由风险主管风险等级映射（低 8 / 中 5 / 高 2）→ 本次「中」记 5.0。风险三角为三方「执行该决策的风险」评分（激进 2.5 / 保守 7.0 / 中性 4.5），越高风险越高；风险主管终裁风险等级「中」5.0/10。</div>
</section>

<section class="card">
  <h2>关键财务与分红（红利可持续性核心）</h2>
  <table>
    <thead><tr><th>指标</th><th>数值</th><th>口径 / 说明</th></tr></thead>
    <tbody>
      <tr><td>2025 全年营收 / 归母</td><td>310.20 亿（+7.41%）/ 51.68 亿（+5.63%）</td><td>毛利率 28.86%、净利率 18.29%</td></tr>
      <tr><td>2026 边际走弱</td><td>H1 OCF 18.2 亿（-81.02%）；Q3 单季归母 10.61 亿（-17.16%）</td><td>⚠️ 现金流/利润边际恶化，卖方预测全年归母约 48.5 亿（-6.19%）</td></tr>
      <tr><td>每股分红 DPS</td><td>0.087 → 0.091 → 0.108 → 0.120 元（连续 4 年递增，CAGR≈11%）</td><td>2025 年改中期+末期双次分红；2026 中期每 10 股 0.31 元</td></tr>
      <tr><td>派息率</td><td>实账 45.2%（23.35 亿÷51.68 亿）</td><td>⚠️ 口径打架：新闻面「60%→65%」与实账 45.2% 对不上，风险主管裁定以 45.2% 为准</td></tr>
      <tr><td>FCF / 现金分红</td><td>2023 −0.87× / 2024 0.74× / 2025 2.50×</td><td>⚠️ 历史波动大；2025 靠异常 OCF 134.47 亿才转正</td></tr>
      <tr><td>TTM 股息率 / 静态</td><td>3.33% / 3.77%</td><td>按 45.2% 派息率+48.5 亿归母测算 2026 DPS≈0.113，较 0.120 降 6.1%</td></tr>
      <tr><td>ROE（加权）</td><td>约 6.4%（6.36%–6.46% 低位企稳）</td><td>高净利率 18.29% × 极低周转 0.26 × 低杠杆 1.47</td></tr>
      <tr><td>PE(TTM) / PB</td><td>14.43 倍（38% 分位）/ 0.86 倍（9.75% 分位，极低）</td><td>破净；PB-ROE 隐含收益约 7.5%</td></tr>
      <tr><td>资产负债率</td><td>26.99%（2021 年 38% 持续压降）</td><td>利息保障 36.23 倍，财务费用仅 1.06 亿，极稳健</td></tr>
      <tr><td>派现募资比 / 投资净收益</td><td>0.62×（净融资方）/ 占利润总额 18.1%</td><td>累计派现 212.01 亿 &lt; 累计募资；依赖联营宁波远洋等</td></tr>
    </tbody>
  </table>
</section>

<section class="card">
  <h2>公司画像三问（首次分析速写）</h2>
  <table>
    <thead><tr><th>维度</th><th>一句话速写</th></tr></thead>
    <tbody>
      <tr><td>① 背景介绍</td><td>浙江省海港集团旗下港口运营平台（宁波舟山港，全球货物吞吐量第一、集装箱全球第三），浙江省属国企、招商局系 23.08% 二股东；连续分红、DPS 连续 4 年递增、2025 年分红率提升；盈利模式=码头装卸仓储 + 联营投资收益。</td></tr>
      <tr><td>② 成本侧</td><td>港口重资产，成本受折旧、人力、能源与外购服务影响；负债率 27% 极低、利息保障 36 倍、财务费用仅 1.06 亿，成本端刚性低、财务负担极轻。</td></tr>
      <tr><td>③ 营收与利润侧</td><td>营收端受吞吐量（集装箱 +5.6%、散杂货 −2.3%）与费率驱动；利润端「增收难增利」——投资收益占利润总额 18.1%、依赖联营宁波远洋等，毛利率 28.86% 缓降，2026 现金流/利润边际走弱。</td></tr>
    </tbody>
  </table>
</section>

<section class="card">
  <h2>多空辩论结论</h2>
  <details open><summary>多头核心逻辑（6.8）</summary>
    <p>「极低估值 + 递增分红 + 垄断区位」三者同框：PB 0.86（9.75% 分位）+ DPS 连续 4 年递增（派息率提升）+ 全球货量第一的垄断枢纽 + 负债率 27%/利息保障 36 倍三重硬底，买的是净资产折扣与递增现金分红的确定性，破净有向 1 倍净资产回归的引力。</p>
  </details>
  <details open><summary>空头核心逻辑（6.1）</summary>
    <p>「2026 数据正在撕毁分红承诺」：H1 OCF −81%、Q3 归母 −17.16%、卖方预测全年 −6.19%；连续 4 年递增分红靠筹资/现金储备硬撑（2023 FCF 覆盖 −0.87×、派现募资比 0.62× 净融资方）；PB 0.86 破净是 ROE 6.4% 且走低的价值陷阱定价。应等回踩或年报确认后再动手。</p>
  </details>
  <details open><summary>研究主管裁决</summary>
    <p><b>BUY（分批建仓、轻仓起步）</b>：空头最强论点（盈利/现金流边际恶化）真实但周期性，动摇「短期时点」而非「长期收息逻辑」；多头最强论点（PB 极低分位 + 递增分红 + 垄断区位）结构性且被硬数据支撑。方向建仓 + 轻仓分批化解超买追高与年报证伪双重风险。</p>
  </details>
</section>

<section class="card">
  <h2>风险评估结论（风险主管终裁）</h2>
  <table>
    <thead><tr><th>项目</th><th>结论</th></tr></thead>
    <tbody>
      <tr><td>最终决策</td><td>BUY（分批建仓、限价不追高），总仓位 6% 核心（底仓 2% + 回踩 2% + 突破 1% + 年报确认 1%），年报 DPS 增长上浮 7–8%</td></tr>
      <tr><td>三方裁决</td><td>采纳保守派三处硬伤（盈亏比口径失真、派息率口径打架、逻辑止损自相矛盾）→ 降仓 + 下移入场 + 收紧止损；采纳中性派「逻辑止损优先 + 首档缩量」；压制激进派「9% 重仓博破净修复」</td></tr>
      <tr><td>风险等级</td><td>中（5/10）——估值硬底 + 财务稳健托底，但 2026 边际走弱待确认 + 派息率口径打架 + 破净修复是慢变量</td></tr>
      <tr><td>盈亏比口径</td><td>真实约 1.5–2:1（非交易员的 3:1）——分母用清仓线而非减半线，破净修复降格为「乐观期权」而非主目标</td></tr>
      <tr><td>止损结构</td><td>逻辑止损分级（最高优先级）：DPS 降至 0.113（递增断裂但股息仍 3%+）→ 减半至 3%；DPS&lt;0.10 或 FCF&lt;1 → 清仓；趋势止损收盘破 3.40 减半、终极破 3.30 清仓（尾部 −15.2%→−5.7%）</td></tr>
    </tbody>
  </table>
  <div class="muted" style="margin-top:10px"><b>派息率口径红旗（保守派提出、终裁采纳）</b>：基本面实账 45.2%、新闻面「60%→65%」、交易决策「38%→45%→65%」三处不一致；以可验证实账 45.2% 为准，「65%」疑似分红率/股利支付率口径混用，不能作为「派息率有上升空间」的定价依据。据此 2026 DPS 或降至 0.113 元（较 0.120 降 6.1%），「4 年递增」有真实断裂风险，列入最高优先级逻辑止损。</div>
</section>

<section class="card">
  <h2>关键催化剂 &amp; 风险事件</h2>
  <table>
    <thead><tr><th>类型</th><th>事件</th><th>方向</th></tr></thead>
    <tbody>
      <tr><td>催化剂</td><td>2026 年报（2027 年 3–4 月）确认 DPS≥0.12 / OCF 企稳 / FCF÷分红≥1</td><td>✅ 核心验证点</td></tr>
      <tr><td>催化剂</td><td>中特估市值管理 + 破净修复（PB 0.86→1 倍约 4.2 元）</td><td>✅ 慢变量期权</td></tr>
      <tr><td>催化剂</td><td>集装箱放量 + 中美关税缓和窗口（暂停至 2027-01）</td><td>✅ 外贸顺风</td></tr>
      <tr><td>催化剂</td><td>巴西 TCP 码头 10.73% 股权落地（第二成长曲线）</td><td>✅ 中长期期权</td></tr>
      <tr><td>风险</td><td>2026 年报 DPS 下调 / 4 年递增断裂 → 清仓</td><td>❌ 最高优先级</td></tr>
      <tr><td>风险</td><td>全年 OCF 回落 40–60 亿且 FCF÷分红 &lt;1 → 减半</td><td>❌</td></tr>
      <tr><td>风险</td><td>收盘破 3.40 减半 / 破 3.30 清仓</td><td>❌ 价格止损</td></tr>
      <tr><td>风险</td><td>关税窗口期后出口塌陷 / 集装箱增速转负；美联储 12 月加息超预期</td><td>❌</td></tr>
      <tr><td>风险</td><td>低流动性（换手 0.24%）破位滑点；港口费率下调 / 巴西 TCP 减值</td><td>⚠️</td></tr>
    </tbody>
  </table>
</section>

<section class="card">
  <h2>建仓框架（无持仓 → 首次建仓）</h2>
  <table>
    <thead><tr><th>批次</th><th>入场价</th><th>仓位</th><th>触发逻辑</th></tr></thead>
    <tbody>
      <tr><td>底仓</td><td>3.60–3.63 / 3.45–3.50</td><td>2%</td><td>1% 立即现价（坏消息已计价，PB 9.75% 极低分位）+ 1% 回踩 3.45–3.50（SMA60 下方）</td></tr>
      <tr><td>回踩加仓</td><td>3.50–3.55</td><td>2%</td><td>回踩 3.50–3.55 企稳、收盘不破 3.40 才补，补至总 4%</td></tr>
      <tr><td>突破加仓</td><td>3.75</td><td>1%</td><td>放量突破 3.75（量&gt;5日均量 1.5 倍、回踩 3.70 不破）补至总 5%</td></tr>
      <tr><td>年报确认</td><td>年报确认后</td><td>1%</td><td>2026 年报确认 DPS 维持 0.12 → 补满 6%；DPS 增长 → 上浮 7–8%</td></tr>
    </tbody>
  </table>
  <div class="muted" style="margin-top:10px">网格间距约 2.18%（≈ATR20）；总仓位 6% 核心（约 9.6 万 / 2.6 万股），加权均价约 3.55；年报 DPS 增长上浮至 7–8%（不预支）。建仓后行业合计由 7.4% 提至约 13.4%，低于 30% 上限；单标的 6% 低于 15% 上限。红利/收息主线：以「累计分红现金流」为保底、破净修复为期权，12 月美联储议息前保留后续档位弹药不提前打满。</div>
</section>

<div class="disclaimer">
  ⚠️ 本报告由 AI 交易分析团队基于公开信息（neodata-financial-search 主源 + westockdata 交叉验证）整理生成，仅供投资研究参考，<b>不构成任何投资建议或个股推荐</b>。文中所有数据截至 2026-11-19 收盘，可能存在滞后或误差。股市有风险，投资需谨慎，决策请独立判断并自负盈亏。<br>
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

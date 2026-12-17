# -*- coding: utf-8 -*-
import json, os

OUT = r'D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/招商港口分析-2026-11-18.html'
CHARTJS = r'D:/PS_wb/.workbuddy/deliverables/trading-agent/chart.umd.min.js'

dates = [
"2026-08-10","2026-08-11","2026-08-12","2026-08-13","2026-08-14","2026-08-17","2026-08-18","2026-08-19","2026-08-20","2026-08-21",
"2026-08-24","2026-08-25","2026-08-26","2026-08-27","2026-08-28","2026-08-31","2026-09-01","2026-09-02","2026-09-03","2026-09-04",
"2026-09-07","2026-09-08","2026-09-09","2026-09-10","2026-09-11","2026-09-14","2026-09-15","2026-09-16","2026-09-17","2026-09-18",
"2026-09-21","2026-09-22","2026-09-23","2026-09-24","2026-09-28","2026-09-29","2026-09-30","2026-10-09","2026-10-12","2026-10-13",
"2026-10-14","2026-10-15","2026-10-16","2026-10-19","2026-10-20","2026-10-21","2026-10-22","2026-10-23","2026-10-26","2026-10-27",
"2026-10-28","2026-10-29","2026-10-30","2026-11-02","2026-11-03","2026-11-04","2026-11-05","2026-11-06","2026-11-09","2026-11-10",
"2026-11-11","2026-11-12","2026-11-13","2026-11-16","2026-11-17","2026-11-18",
]

closes = [
21.97,21.62,21.45,21.34,21.16,21.59,22.27,22.31,22.69,22.64,
22.97,23.14,22.70,22.50,22.50,23.72,24.37,23.73,23.56,23.57,
22.99,23.05,23.23,23.34,23.14,22.68,23.01,23.03,22.98,22.89,
22.89,22.71,22.61,23.06,23.92,24.20,23.98,24.43,24.70,25.24,
26.05,24.65,24.63,25.16,25.14,24.62,23.60,23.47,23.95,24.25,
24.02,24.15,25.09,25.36,25.29,25.06,24.89,25.35,25.66,25.07,
25.08,25.28,25.69,26.72,26.61,27.03,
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
print('sma20 count =', sum(1 for x in sma20 if x is not None), 'sma60 count =', sum(1 for x in sma60 if x is not None))

with open(CHARTJS, encoding='utf-8', newline='') as f:
    chartjs = f.read()
print('chartjs bytes =', len(chartjs))

D = {
    'dates': dates,
    'closes': closes,
    'sma20': sma20,
    'sma60': sma60,
}

# 多空焦点（对齐 8 维度）
debate = {
    'labels': ['分红可持续性','现金流与杠杆','估值性价比','机构观点','关税与宏观','护城河与海外成长','技术趋势与量价','资金与筹码结构'],
    'bull': [10,9,6,8,8,7,7,6],
    'bear': [4,5,9,6,6,5,7,7],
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
    datasets: [{
      label: '招商港口 五维评分',
      data: [7.5, 7.0, 7.5, 7.0, 5.0],
      backgroundColor: 'rgba(229,72,77,0.18)',
      borderColor: '#e5484d',
      borderWidth: 2,
      pointBackgroundColor: '#e5484d'
    }]
  },
  options: { responsive: true, maintainAspectRatio: false,
    scales: { r: { min: 0, max: 10, ticks: { stepSize: 2 } } },
    plugins: { legend: { display: false } } }
});

new Chart(document.getElementById('riskRadar'), {
  type: 'radar',
  data: {
    labels: ['激进派','保守派','中性派'],
    datasets: [{
      label: '执行风险评分(越高风险越高)',
      data: [4.0, 5.0, 5.0],
      backgroundColor: 'rgba(18,165,148,0.18)',
      borderColor: '#12a594',
      borderWidth: 2,
      pointBackgroundColor: '#12a594'
    }]
  },
  options: { responsive: true, maintainAspectRatio: false,
    scales: { r: { min: 0, max: 10, ticks: { stepSize: 2 } } },
    plugins: { legend: { display: false } } }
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
    scales: {
      y: { min: 21, max: 32.5,
        grid: { color: '#eef0f4' } },
      x: { ticks: { maxTicksLimit: 8 } }
    },
    plugins: { legend: { position: 'top' },
      annotation: {} } }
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
    scales: { x: { min: 0, max: 10 } },
    plugins: { legend: { position: 'top' } } }
});
"""

config_js = config_js.replace('__DATA__', json.dumps(D, ensure_ascii=False))
config_js = config_js.replace('__DEBATE__', json.dumps(debate, ensure_ascii=False))

html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>招商港口 001872.SZ 投资分析报告 · 2026-11-18</title>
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

<h1>招商港口（001872.SZ）2026-11-18 投资分析报告</h1>
<div class="sub">交易分析团队 · trading-cmport · 主理人 何执舟（首席策略官）· 现价 27.03 元 · 52 周区间 18.20–27.35 · 用户未持仓（0 股）· 首次分析</div>

<section class="decision-card buy">
  <div class="decision-head">
    <div class="decision-word">BUY</div>
    <span class="badge">信心 中高</span>
    <span class="badge">风险 中（5/10）</span>
    <span class="badge">目标仓位 10.00%</span>
  </div>
  <div class="command">分批逢回踩建仓，现价 27.03 不追高：批1 价值底仓 25.10 × 4%（2,500 股 / 6.4 万）→ 批2 安全边际仓 23.70 × 4%（2,600 股 / 6.16 万）→ 批3 2%（1% 时间触发观察仓 + 1% 事件确认仓）。事件止损为主（派息率大降 / 中期分红取消 / FCF 覆盖恶化 / 2027-01 关税恢复 24% → 无条件清仓）；技术破位 23.00 暂停加仓并减半。</div>
  <div class="grid">
    <div class="cell"><div class="k">入场 批1 / 批2</div><div class="v">25.10 / 23.70</div></div>
    <div class="cell"><div class="k">目标 T1 / T2</div><div class="v">28.00 / 31.20</div></div>
    <div class="cell"><div class="k">技术止损（减半）</div><div class="v">23.00</div></div>
    <div class="cell"><div class="k">仓位变动</div><div class="v">0 → 10.00%</div></div>
  </div>
</section>

<div class="two">
  <section class="card"><h2>综合评分（0-10）</h2><div class="chart-box"><canvas id="scoreRadar"></canvas></div></section>
  <section class="card"><h2>风险三角（三方执行风险评分）</h2><div class="chart-box"><canvas id="riskRadar"></canvas></div></section>
</div>

<section class="card">
  <h2>价格走势：近 66 交易日收盘 + SMA20 / SMA60</h2>
  <div class="chart-box" style="height:340px"><canvas id="priceChart"></canvas></div>
  <div class="muted">数据来源：neodata-financial-search（前复权，2026-11-18 收盘）；SMA20/SMA60 由收盘序列自行计算。关键价位：批1 入场 25.10、批2 入场 23.70、目标 T1 28.00 / T2 31.20、技术止损 23.00。</div>
</section>

<section class="card">
  <h2>多空交锋：8 个争议焦点权重对比（裁决后多空 7.6 : 6.8）</h2>
  <div class="chart-box" style="height:280px"><canvas id="debateChart"></canvas></div>
  <div class="muted" style="margin-top:10px">多头在「分红可持续性、现金流、机构、宏观、护城河」占优；空头在「估值性价比、资金筹码」占优；「技术趋势」双方打平。研究主管裁定：多头 7.6 &gt; 空头 6.8，方向性支持建仓，但 0.8 分窄差印证「必须分批、不可追高」。</div>
</section>

<section class="card">
  <h2>四维评分与核心结论</h2>
  <table>
    <thead><tr><th>维度</th><th>评分</th><th>一句话结论</th></tr></thead>
    <tbody>
      <tr><td>技术面</td><td>7.5</td><td>ADX=32.55 强趋势、多头排列、放量突破 52 周新高，但 RSI 69.6 / KDJ J=94.8 短线超买，现价不是最优买点</td></tr>
      <tr><td>基本面</td><td>7.0</td><td>分红可持续性强（FCF 覆盖 3 倍、派息率 43% 抬升、DPS 三年 CAGR≈17%、首推中期分红），但估值历史高位（PB 100% 分位、PE 94% 分位）</td></tr>
      <tr><td>新闻面</td><td>7.5</td><td>首次中期分红 + 中美关税缓和 + 宁波港入股巴西 TCP + 机构密集上调，利好确定性强于利空</td></tr>
      <tr><td>情绪面</td><td>7.0</td><td>机构 100% 买入/增持、目标价 +17%，但主力净流出、北向三连减、融资降杠杆，资金面清淡</td></tr>
      <tr><td>风险面</td><td>5.0（中）</td><td>执行风险中等：信用风险极低（负债率 35.5% + FCF 覆盖 3 倍 + 央企锁 84.45%），但 PB 5 年 100% 分位 + 同 Beta 因子集中 + 2027-01 关税反复</td></tr>
    </tbody>
  </table>
  <div class="muted" style="margin-top:10px">评分口径：四维评分来自 Phase 1 独立分析师（技术 7.5 / 基本面 7.0 / 新闻 7.5 / 情绪 7.0）；风险维度由风险主管风险等级映射（低 8 / 中 5 / 高 2）→ 本次「中」记 5.0。风险三角为三方「执行该决策的组合风险」评分（激进 4.0 / 保守 5.0 / 中性 5.0），越高风险越高；保守派另单列「标的估值风险 7/10」（PB 5 年 100% 分位 + 风格贝塔）不并入主分。</div>
</section>

<section class="card">
  <h2>关键财务与分红（红利可持续性核心）</h2>
  <table>
    <thead><tr><th>指标</th><th>数值</th><th>口径 / 说明</th></tr></thead>
    <tbody>
      <tr><td>2026 前三季归母净利</td><td>41.69 亿元（+9.51%）</td><td>营收 135.41 亿（+6.11%）；Q3 单季归母 13.88 亿（+17.6%，含 2.38 亿一次性资产处置收益）</td></tr>
      <tr><td>2025 全年归母净利</td><td>46.11 亿元（+2.1%）</td><td>2024 年 +26.4% → 2025 年增速断崖至 +2.1%</td></tr>
      <tr><td>每股分红 DPS</td><td>0.58 → 0.74 → 0.799 元（三年 CAGR≈17%）</td><td>2026 全年预计约 0.90 元（中期 0.20 + 年度约 0.70）</td></tr>
      <tr><td>派息率</td><td>40% → 43%（逐年抬升）</td><td>2025–2027 承诺「现金分红不低于可分配利润 40%」</td></tr>
      <tr><td>FCF / 现金分红</td><td>连续 3 年约 3.0–3.3 倍</td><td>OCF 81.74 亿（2025）；资本开支仅 19–22 亿/年，成熟港口现金牛</td></tr>
      <tr><td>TTM 股息率 / 前瞻股息率</td><td>3.70% / 约 3.3%</td><td>前瞻口径（DPS 0.90 元）下，批1 25.10 → 3.59%、批2 23.70 → 3.80%，均 &lt; 4%</td></tr>
      <tr><td>ROE（加权）</td><td>约 7.3%（6.3%–7.5% 区间）</td><td>重资产 + 少数股东权益 669 亿摊薄所致，非杠杆风险</td></tr>
      <tr><td>PE(TTM) / PB</td><td>13.3 倍（94% 分位）/ 1.02 倍（100% 分位）</td><td>PB 仍低于行业均值，但处自身 5 年历史最高</td></tr>
      <tr><td>资产负债率</td><td>35.95%（2026-09 末 35.47%）</td><td>逐年下降；财务费用连续 3 年降 33%</td></tr>
      <tr><td>投资净收益 / 归母净利</td><td>64.22 亿 / 46.11 亿（&gt;100%）</td><td>利润靠全球分散的联营投资收益撑，少数股东损益占净利润 48%</td></tr>
    </tbody>
  </table>
</section>

<section class="card">
  <h2>公司画像三问（首次分析速写）</h2>
  <table>
    <thead><tr><th>维度</th><th>一句话速写</th></tr></thead>
    <tbody>
      <tr><td>① 背景介绍</td><td>招商局集团旗下央企港口运营平台（对应港股招商局港口 00144.HK），全球 26 国 51 港布局；上市以来连续 12 次分红、DPS 三年 CAGR≈17%、2026 年首推中期分红；前三大股东锁 84.45% 股权；盈利模式=码头装卸仓储 + 全球码头组合投资收益。</td></tr>
      <tr><td>② 成本侧</td><td>码头重资产行业，成本主受资本开支折旧、人力、能源与外购服务影响；但资本开支低（19–22 亿/年）、财务费用连续 3 年降 33%，成本端总体刚性偏低、受利率下行正向受益。</td></tr>
      <tr><td>③ 营收与利润侧</td><td>营收端受吞吐量（集装箱 +4.4%、散杂货 −4.2%）与单箱费率驱动，海外高毛利（60%）占比 39.14% 拉动毛利率连升；利润端高度依赖全球分散的联营投资收益（63–74 亿，抗周期）与汇率折算，归母口径利润仅占总利润约一半。</td></tr>
    </tbody>
  </table>
</section>

<section class="card">
  <h2>多空辩论结论</h2>
  <details open><summary>多头核心逻辑（7.6）</summary>
    <p>「分红只增不减、FCF 3 倍覆盖、央企信用背书」的港口现金牛：DPS 三年 CAGR≈17%、派息率 43% 逐年抬升、2026 首推中期分红；OCF 81.74 亿、资产负债率 35.5%、财务费用 3 年降 33%；叠加关税缓和、海外高毛利成长、机构一致看多、强趋势突破，对 1 年+ 收息者，错失整条上行分红现金流的机会成本 &gt; 现价追高的短期回撤。</p>
  </details>
  <details open><summary>空头核心逻辑（6.8）</summary>
    <p>「好公司、坏价格」：红利投资者的真实回报 = 买入成本股息率，而 27.03 元锁定的是历史最低的 3.3% 前瞻股息率、PB 5 年 100% 分位、贴着 52 周高点；DPS 增速已从 +27.6% 断崖到 +8%；利润靠投资收益撑、少数股东分走 48%、归母增速仅 +2.1%；且创新高当日量价背离 + 主力/北向/融资三线撤退 = 诱多式突破。正确动作是等价格回落到股息率重新有吸引力（22.5–24 元）再建仓。</p>
  </details>
  <details open><summary>研究主管裁决</summary>
    <p><b>BUY（分批逢回踩，现价不追高）</b>：空头赢了「择时」（27.03 是超买溢价、非建仓点），多头赢了「配置」（优质分红现金牛、行业仓位仅 7.4% 有空间）。方向建仓 + 价位纪律化解追高风险；不套用 HOLD（无事件落地前夜，价格是超买溢价而非充分定价）。</p>
  </details>
</section>

<section class="card">
  <h2>风险评估结论（风险主管终裁）</h2>
  <table>
    <thead><tr><th>项目</th><th>结论</th></tr></thead>
    <tbody>
      <tr><td>最终决策</td><td>BUY（分批逢回踩建仓），总仓位 10%（三方收敛 2:1 共识）</td></tr>
      <tr><td>三方裁决</td><td>保守派赢「账目」（前瞻股息率口径 + 止损倒挂）→ 采纳前瞻口径 + 事件止损；中性派赢「执行」（分层止损 + 批2 下移 23.70 + 批3 改确认）→ 采纳为骨架；激进派仅吸收「防踏空」预警（批1 不深求 + 保留批3 + 时间触发）</td></tr>
      <tr><td>风险等级</td><td>中等（5/10）——信用风险极低，但估值历史高位 + 同 Beta 因子集中 + 关税反复</td></tr>
      <tr><td>止损结构</td><td>技术破位 23.00 减仓 50%（保留红利底仓）；逻辑证伪（派息率大降 / 中期分红取消 / FCF 覆盖恶化 / 2027-01 关税恢复 24%）无条件清仓</td></tr>
      <tr><td>时间触发</td><td>批1 挂单 25.10 在 20 个交易日内未成交且放量站稳 27.35 上方 → 建 1% 观察仓（突破回踩确认），防完全踏空（观察仓封顶 1%，是防踏空上限、非加仓通道）</td></tr>
    </tbody>
  </table>
  <div class="muted" style="margin-top:10px"><b>评分双口径（三方已锁定）</b>：主分 = 组合执行风险 5/10（收敛方案成立后，中性/保守一致）；独立披露 = 标的估值风险 7/10（PB 5 年 100% 分位 + PE 94% 分位 + 前瞻股息率 3.3% + 风格贝塔，写入风险章节，不并入主分）。</div>
  <div class="muted" style="margin-top:8px"><b>保守方三条保留（已纳入）</b>：① 成本股息率统一前瞻口径（0.90 元）——批1 3.59%、批2 3.80%，禁用 TTM 口径，不得写「锁 4%」（锁 4% 前瞻需 22.5 元）；② 网格固有风险——批1/批2 在「下跌中」成交，若回踩是均值回归启动（PB 回 0.8 ≈ 20–21 元），8% 底仓会边跌边接、吃满 −19%~−26%，故「破 23.0 减半」与「事件止损」是方案的生死开关；③ 观察仓封顶 1%，是防踏空上限而非加仓通道。</div>
</section>

<section class="card">
  <h2>关键催化剂 &amp; 风险事件</h2>
  <table>
    <thead><tr><th>类型</th><th>事件</th><th>方向</th></tr></thead>
    <tbody>
      <tr><td>催化剂</td><td>2027 年 3–4 月 2026 年报 + 年度分红落地（预期 DPS≈0.90、派息率 ≥43%）</td><td>✅ 核心红利验证点</td></tr>
      <tr><td>催化剂</td><td>2027-01 关税暂停期结束后维持 10% 低税率</td><td>✅ 外贸预期上修</td></tr>
      <tr><td>催化剂</td><td>海外码头放量（斯里兰卡 HIPG +80.6%、土耳其 Kumport +14.6%）+ 宁波港入股巴西 TCP 落地</td><td>✅ 海外高毛利拉动</td></tr>
      <tr><td>风险</td><td>2027-01 关税恢复 24% + SCFI 运价回落 + 红利/中特估风格退潮 → 戴维斯双杀（回撤 −15%~−20%）</td><td>❌</td></tr>
      <tr><td>风险</td><td>跌破 23.00（前低平台下沿）技术破位</td><td>❌ 减仓 50%</td></tr>
      <tr><td>风险</td><td>跌破 SMA60（24.00）且连续 3 日不收回</td><td>❌ 暂停加仓转观察</td></tr>
      <tr><td>风险</td><td>量价背离加剧（创新高但成交萎缩）+ 主力/北向/融资三线撤退</td><td>❌ 诱多式突破，批3 不追</td></tr>
      <tr><td>风险</td><td>同 Beta 因子集中：青岛港/中远海控/宁沪高速/粤高速A 与招商港口同属集运/外贸/中特估/红利同一因子</td><td>⚠️ 未来加港口需行业内取舍</td></tr>
    </tbody>
  </table>
</section>

<section class="card">
  <h2>建仓框架（无持仓 → 首次建仓）</h2>
  <table>
    <thead><tr><th>批次</th><th>入场价</th><th>仓位</th><th>金额 / 股数</th><th>触发逻辑</th></tr></thead>
    <tbody>
      <tr><td>批1 价值底仓</td><td>25.10（25.00–25.30）</td><td>4%</td><td>6.4 万 / 2,500 股</td><td>回踩 SMA20（25.08）+ 11 月上旬整理平台上沿；前瞻股息率 3.59%</td></tr>
      <tr><td>批2 安全边际仓</td><td>23.70（23.60–24.00）</td><td>4%</td><td>6.16 万 / 2,600 股</td><td>贴近 10/22 低点 23.60 + SMA60（24.04）共振下沿，盈亏比约 10.7:1</td></tr>
      <tr><td>批3 确认仓</td><td>突破回踩确认 / 年报确认</td><td>2%</td><td>3.2 万 / 1,100 股</td><td>1% 时间触发观察仓（挂单未成交且站稳 27.35 后突破回踩确认）+ 1% 事件确认仓（2027 年报派息率 ≥43% 或关税 2027-01 明朗后补）</td></tr>
    </tbody>
  </table>
  <div class="muted" style="margin-top:10px">网格间距约 2.18%；建仓后行业合计由 7.4% 提至约 17%，显著低于 30% 上限；单标的 10% 低于 15% 上限。「结构自限」：8% 底仓（批1+批2）全挂在现价下方 7%~12%，只有真实回踩才成交，现价附近/上方最多 2%（批3）——踏空最多踏 2%、追高最多追 2%。红利/收息主线：以「累计分红现金流 + DPS 增长」为回报主轴，目标价仅作再平衡参考。</div>
</section>

<div class="disclaimer">
  ⚠️ 本报告由 AI 交易分析团队基于公开信息（neodata-financial-search 主源 + westockdata 交叉验证）整理生成，仅供投资研究参考，<b>不构成任何投资建议或个股推荐</b>。文中所有数据截至 2026-11-18 收盘，可能存在滞后或误差。股市有风险，投资需谨慎，决策请独立判断并自负盈亏。<br>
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

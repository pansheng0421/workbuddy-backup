# -*- coding: utf-8 -*-
"""生成格力电器 000651.SZ 首次分析 HTML 研报（自包含 Chart.js）"""
import json

SRC = r"D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/sh601857-analysis-2026-11-21.html"
OUT = r"D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/sz000651-analysis-2026-11-24.html"

# 1) 从中国石化 HTML 提取内联 Chart.js 库（第 208 行，0-based index 207）
with open(SRC, encoding="utf-8", newline="") as f:
    lines = f.readlines()
chartjs_line = lines[207]
assert chartjs_line.startswith("<script>"), "chartjs line anchor mismatch"
core = chartjs_line[len("<script>"):]
if core.rstrip("\r\n").endswith("</script>"):
    core = core[:core.rfind("</script>")]
chartjs_lib = core
assert len(chartjs_lib) > 100000, "chartjs lib too short: %d" % len(chartjs_lib)
assert "Chart" in chartjs_lib and "function" in chartjs_lib

# 2) 价格数据（近 63 交易日，前复权，来自 market-analyst）
dates = ["08-20","08-21","08-24","08-25","08-26","08-27","08-28","08-31",
"09-01","09-02","09-03","09-04","09-07","09-08","09-09","09-10","09-11","09-14",
"09-15","09-16","09-17","09-18","09-21","09-22","09-23","09-24","09-28","09-29",
"09-30","10-08","10-09","10-12","10-13","10-14","10-15","10-16","10-19","10-20",
"10-21","10-22","10-23","10-26","10-27","10-28","10-29","10-30","11-02","11-03",
"11-04","11-05","11-06","11-09","11-10","11-11","11-12","11-13","11-16","11-17",
"11-18","11-19","11-20","11-23","11-24"]
closes = [39.42,39.24,39.45,39.62,39.58,39.27,39.00,38.95,38.55,38.48,38.74,38.98,
38.90,38.29,38.87,38.95,38.74,38.71,38.30,38.10,37.98,38.56,38.00,38.18,38.36,
38.50,38.40,38.10,38.28,38.32,38.83,39.59,39.63,39.72,39.70,39.49,39.91,38.60,
37.13,37.43,37.23,37.18,36.60,37.30,37.58,38.49,38.52,39.19,38.96,38.70,39.02,
39.07,39.10,38.66,38.89,39.96,40.15,40.66,40.75,40.98,40.86,40.65,40.50]
assert len(dates) == len(closes) == 63, (len(dates), len(closes))

sma20 = [None] * len(closes)
for i in range(19, len(closes)):
    sma20[i] = round(sum(closes[i-19:i+1]) / 20.0, 4)
sma60 = [None] * len(closes)
for i in range(59, len(closes)):
    sma60[i] = round(sum(closes[i-59:i+1]) / 60.0, 4)

DATA = {"dates": dates, "closes": closes, "sma20": sma20, "sma60": sma60}
DEBATE = {
    "labels": ["估值与股息率","红利质地","业绩趋势","内部人信号","行业与竞争","资金与筹码","质押与尾部风险"],
    "bull": [10, 9, 7, 8, 6, 6, 4],
    "bear": [8, 9, 10, 5, 8, 7, 7]
}

CSS = """  :root{--up:#e5484d;--down:#12a594;--ink:#0f172a;--muted:#64748b;--line:#e6e9ef}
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
  @media (max-width:760px){.grid{grid-template-columns:repeat(2,1fr)}.two{grid-template-columns:1fr}}"""

# 3) body 内容
body = []
body.append('<h1>格力电器（000651.SZ）2026-11-24 投资分析报告</h1>')
body.append('<div class="sub">交易分析团队 · trading-gree · 主理人 何执舟（首席策略官）· 现价 40.50 元 · 52 周区间 36.01–41.16 · 用户未持仓（0 股）· 首次分析</div>')

body.append('<section class="decision-card hold">')
body.append('  <div class="decision-head">')
body.append('    <div class="decision-word">HOLD</div>')
body.append('    <span class="badge">信心 中高（70%）</span>')
body.append('    <span class="badge">风险 中高（7/10）</span>')
body.append('    <span class="badge">目标仓位 ≤10%</span>')
body.append('    <span class="badge">条件化分批 · 不追高</span>')
body.append('  </div>')
body.append('  <div class="command">现价 40.50 元（贴 52 周高点 41.16、TTM 股息率 7.4%）已透支「困境反转」预期，空仓不追高；等回踩 38.5–39.5（首档 5%）且确认止跌信号才建仓，右侧加仓至 10% 上限；价格止损 36 + 基本面红线，目标 44–46 元。</div>')
body.append('  <div class="grid">')
body.append('    <div class="cell"><div class="k">入场 触发 / 区间</div><div class="v">38.5–39.5 / 右侧</div></div>')
body.append('    <div class="cell"><div class="k">目标 T1 / T2</div><div class="v">44 / 46</div></div>')
body.append('    <div class="cell"><div class="k">止损（价格 / 基本面）</div><div class="v">36 / 红线清单</div></div>')
body.append('    <div class="cell"><div class="k">仓位变动</div><div class="v">0 → ≤10%</div></div>')
body.append('  </div>')
body.append('</section>')

body.append('<div class="two">')
body.append('  <section class="card"><h2>综合评分（0-10）</h2><div class="chart-box"><canvas id="scoreRadar"></canvas></div></section>')
body.append('  <section class="card"><h2>风险三角（三方风险评分）</h2><div class="chart-box"><canvas id="riskRadar"></canvas></div></section>')
body.append('</div>')

body.append('<section class="card">')
body.append('  <h2>价格走势：近 63 交易日收盘 + SMA20 / SMA60 + 关键价位</h2>')
body.append('  <div class="chart-box" style="height:360px"><canvas id="priceChart"></canvas></div>')
body.append('  <div class="muted">数据来源：neodata-financial-search（前复权，2026-11-24 收盘）；SMA20/SMA60 由收盘序列自行计算。关键价位：52 周高点 41.16、建仓触发 38.5、价格止损 36（52 周低点 36.01 附近）、目标 45。</div>')
body.append('</section>')

body.append('<section class="card">')
body.append('  <h2>多空交锋：7 个争议焦点权重对比（多头 50 : 空头 54）</h2>')
body.append('  <div class="chart-box" style="height:300px"><canvas id="debateChart"></canvas></div>')
body.append('  <div class="muted" style="margin-top:10px">多头在「估值与股息率、内部人信号、红利质地」占优；空头在「业绩趋势、行业与竞争、质押尾部风险、资金筹码」占优。研究主管裁定：空头净胜 1.4 分（质量最高证据=基本面加速恶化），但 PB 历史低位+注销回购封下限 → HOLD（条件化分批，不追高）。</div>')
body.append('</section>')

body.append('<section class="card">')
body.append('  <h2>四维评分与核心结论</h2>')
body.append('  <table>')
body.append('    <thead><tr><th>维度</th><th>评分</th><th>一句话结论</th></tr></thead>')
body.append('    <tbody>')
body.append('      <tr><td>技术面</td><td>6.1</td><td>均线多头排列 + MACD 零上金叉，但 RSI 超买 + KDJ 高位死叉 + ADX 18.6&lt;25，短线偏超买有回踩 40.0–39.4 需求</td></tr>')
body.append('      <tr><td>基本面</td><td>6.6</td><td>连续 49 次分红 + 派现募资比 30 倍 + FCF 覆盖 2.7 倍，但营收连降 3 年 + 净利 -19.5% + DPS 有下台阶风险</td></tr>')
body.append('      <tr><td>新闻面</td><td>4.0</td><td>Q3 业绩大幅下滑 + 国补收官 + 行业去库存，但 50–100 亿注销回购 + 中期派现 + 董明珠增持托底</td></tr>')
body.append('      <tr><td>情绪面</td><td>6.0</td><td>机构 100% 买入 + 筹码集中 + 高管增持，但主力/融资/北向三线净流出</td></tr>')
body.append('      <tr><td>风险面</td><td>3.0（安全度）</td><td>PB 历史低位 + 高股息封下限，但基本面加速恶化 + 质押 91.98% 封上限（风险等级 7/10）</td></tr>')
body.append('    </tbody>')
body.append('  </table>')
body.append('  <div class="muted" style="margin-top:10px">评分口径：四维评分来自 Phase 1 独立分析师（技术 6.1 / 基本面 6.6 / 新闻 4.0 / 情绪 6.0）；风险维度 = 10 − 风险主管风险等级 7.0 = 3.0（安全度）。风险三角为三方「执行该决策的风险」评分（激进 6.5 / 保守 8.0 / 中性 6.5），越高风险越高；三方标尺已统一为风险方向。</div>')
body.append('</section>')

body.append('<section class="card">')
body.append('  <h2>关键财务与分红（红利可持续性核心）</h2>')
body.append('  <table>')
body.append('    <thead><tr><th>指标</th><th>数值</th><th>口径 / 说明</th></tr></thead>')
body.append('    <tbody>')
body.append('      <tr><td>2026 前三季营收 / 归母 / 扣非</td><td>1260.75 亿（-8.10%）/ 172.74 亿（-19.51%）/ 164.03 亿（-20.32%）</td><td>Q3 单季归母 39.96 亿（-43.31%）、扣非 -44.32%</td></tr>')
body.append('      <tr><td>2026 前三季经营现金流</td><td>240.63 亿元（-47.38%）</td><td>⚠️ 现金流塌方，前向覆盖被击穿</td></tr>')
body.append('      <tr><td>加权平均 ROE</td><td>20.3%（2025 年，较 2024 年 -3.1pct）</td><td>2026 前三季约 11.43%</td></tr>')
body.append('      <tr><td>毛利率（2025 → 2026Q3）</td><td>29.81% → 23.10%（-6.7pct）</td><td>铜/制冷剂成本高位 + 去库存压价</td></tr>')
body.append('      <tr><td>每股分红 DPS（年度）</td><td>1.0 → 2.38 → 3.0 → 3.0 元（2022–2025）</td><td>2024 起停在 3 元平台，有下台阶风险</td></tr>')
body.append('      <tr><td>派现募资比 / 分红次数</td><td>30.14 倍（行业第 1）/ 累计 49 次</td><td>累计派现 1588.41 亿 ≫ 累计募资 52.69 亿</td></tr>')
body.append('      <tr><td>派息率（2025）/ FCF 覆盖</td><td>57.88% / FCF 446.66 亿、覆盖 2.7 倍</td><td>净利润现金含量 160%</td></tr>')
body.append('      <tr><td>TTM 股息率 / 10Y 国债</td><td>7.4% / 1.64%（利差约 5.8pct）</td><td>⚠️ 前向 DPS≈2.3–2.4 元时真实股息率约 5.7–5.9%</td></tr>')
body.append('      <tr><td>PE(TTM) / PB / 总市值</td><td>9.14 倍 / 1.51 倍 / 2268.57 亿</td><td>PB 近 5 年分位 11.16%；PE 分位 96.45%（盈利下滑被动抬升）</td></tr>')
body.append('      <tr><td>大股东结构</td><td>珠海明骏（高瓴）15.35% / 京海互联网 7.83% / 董明珠 2.22%</td><td>⚠️ 珠海明骏质押 91.98%（17.41% 股份质押）</td></tr>')
body.append('    </tbody>')
body.append('  </table>')
body.append('</section>')

body.append('<section class="card">')
body.append('  <h2>公司画像三问（首次分析速写）</h2>')
body.append('  <table>')
body.append('    <thead><tr><th>维度</th><th>一句话速写</th></tr></thead>')
body.append('    <tbody>')
body.append('      <tr><td>① 背景介绍</td><td>珠海格力电器，A 股白电龙头；第一大股东珠海明骏（高瓴 15.35%）、第二大股东京海互联网（经销商联盟 7.83%）、董明珠持股 2.22%；核心空调（消费电器占营收约 83%），延伸智能装备（26H1 +19%）、工业制品、绿色能源、半导体；盈利模式 = 空调高毛利 + 渠道返利蓄水；连续 49 次分红、累计派现 1588 亿、派现募资比 30 倍；前景看更新周期 + 多元化（AIDC 制冷/储能/数控机床）第二曲线，但短期空调主业承压。</td></tr>')
body.append('      <tr><td>② 成本侧</td><td>主导为铜/铝等大宗原材料 + 制冷剂（R32 年内 +40%）+ 人力 + 渠道返利；弹性方向——铜价回落则毛利率修复（2026 毛利率下滑主因，已现边际改善），2027 年初长协重签是关键观察点。</td></tr>')
body.append('      <tr><td>③ 营收与利润侧</td><td>营收主导 = 空调量价 + 国内更新周期 + 海外（中东/拉美拓展）；利润主导 = 毛利率（铜价）+ 渠道返利调节 + 投资收益（占比小）+ 汇率。2026 下滑 = 空调下滑 + 海外受挫（26H1 外销 -21.98%）+ 成本高企三重叠加，多元化尚未能对冲。</td></tr>')
body.append('    </tbody>')
body.append('  </table>')
body.append('</section>')

body.append('<section class="card">')
body.append('  <h2>多空辩论结论</h2>')
body.append('  <details open><summary>多头核心逻辑（50）</summary>')
body.append('    <p>「破产式估值错杀 + 真红利 + 真金白银内部人信号」三箭齐发：PE 9.14/PB 5 年分位 11.16%/股息率 7.4% 与国债利差 5.8pct 历史极端高位；连续 49 次分红、派现募资比 30 倍、FCF 覆盖 2.7 倍、净利现金含量 160%；50–100 亿注销式回购（已 23.25 亿）+ 董明珠增持至 2.22% + 高管密集增持；去库存见底 + Q4/明年排产转正 + 铜铝回落 + 出口提速的困境反转尚未被定价。目标价 45–52 元。</p>')
body.append('  </details>')
body.append('  <details open><summary>空头核心逻辑（54）</summary>')
body.append('    <p>「恶化加速非见底 + 高股息是假象 + 估值陷阱」：营收连降 3 年、净利 2026 前三季 -19.5%（Q3 单季 -43.3% 最差）、毛利率 29.81%→23.10% 崩塌；7.4% 股息率是 3 元 DPS 的后视镜，前向 DPS 仅 2.3–2.4 元（前向股息率 5.7–5.9%），OCF -47.4% 击穿覆盖；PE 5 年分位 96.45% 是盈利崩塌的被动低估值；大股东质押 91.98% + 国补退坡（Q4 空调 -19.2%）+ 份额被美的海尔抢；主力/融资/北向三线净流出。下行 39.4/38.9→破位 36→最坏 26–28。</p>')
body.append('  </details>')
body.append('  <details open><summary>研究主管裁决</summary>')
body.append('    <p><b>HOLD（暂不建仓、条件化分批）</b>：空头「基本面加速恶化」（Q3 单季 -43.3%、OCF -47.4%）是质量最高证据，40.50 元贴 52 周高点已透支「困境反转」预期，现价追高收益风险比不足；但 PB 历史低位 + 注销回购 + 内部人增持封住下限，不激进做空。空头净胜 1.4 分（多头有效 6.2 vs 空头有效 7.6），采信空头方向、保留多头下限保护。</p>')
body.append('  </details>')
body.append('</section>')

body.append('<section class="card">')
body.append('  <h2>风险评估结论（风险主管终裁）</h2>')
body.append('  <table>')
body.append('    <thead><tr><th>项目</th><th>结论</th></tr></thead>')
body.append('    <tbody>')
body.append('      <tr><td>最终决策</td><td>HOLD（条件化分批建仓、不追高、不接飞刀），总仓位 ≤10%（首档 5% 回踩 38.5–39.5 + 右侧加仓 5%）</td></tr>')
body.append('      <tr><td>三方裁决</td><td>采信激进派「38.5–39.5 是比 34.5 现实得多的回撤档」；采信保守派「34 止损太低 + 三档接飞刀 + EV 为负」并将仓位 15% 下调至 10%、止损上移 36；综合中性派「条件三档 + 基本面止损」为操作框架（采信度最高）</td></tr>')
body.append('      <tr><td>风险等级</td><td>中高（7/10）——PB 历史低位 + 高股息封下限，但基本面加速恶化 + 质押 91.98% + 贴 52 周高点无安全垫</td></tr>')
body.append('      <tr><td>触发条件（三重）</td><td>价格回踩 38.5–39.5 + 确认条件（毛利率止跌/OCF 改善/资金转净流入/回购增持落地/质押率下降，满足其一）+ 时间止损 6–9 个月</td></tr>')
body.append('      <tr><td>止损结构</td><td>价格止损 36（收盘破 52 周低点 36.01）+ 基本面红线（派息率下调 / OCF 连续两季为负且恶化 / 毛利率环比再降 &gt;3pct / 质押强平 / 单季归母降幅 &lt;-50%）+ 早预警线 38（跌破且放量 → 冻结加仓）</td></tr>')
body.append('    </tbody>')
body.append('  </table>')
body.append('</section>')

body.append('<section class="card">')
body.append('  <h2>关键催化剂 &amp; 风险事件</h2>')
body.append('  <table>')
body.append('    <thead><tr><th>类型</th><th>事件</th><th>方向</th></tr></thead>')
body.append('    <tbody>')
body.append('      <tr><td>催化剂</td><td>Q4/2026 年报单季净利降幅收窄（Q3 -43% → Q4 -20% 内）、OCF 转正/回升</td><td>✅ 核心验证点</td></tr>')
body.append('      <tr><td>催化剂</td><td>毛利率企稳 + 铜铝成本回落（长协重签）+ 排产/零售转正</td><td>✅ 困境反转</td></tr>')
body.append('      <tr><td>催化剂</td><td>国补 2027 续期或加码、出口提速 + 中美对等降税</td><td>✅ 政策/出口</td></tr>')
body.append('      <tr><td>催化剂</td><td>50–100 亿注销回购持续执行 + 董明珠/高管增持 + 中期派现 55.5 亿落地</td><td>✅ 股东回报</td></tr>')
body.append('      <tr><td>风险</td><td>单季净利降幅继续扩大（&lt;-50%）、OCF 持续为负 → 基本面止损</td><td>❌ 最高优先级</td></tr>')
body.append('      <tr><td>风险</td><td>派息率下调 / 分红不兑现 → 7.4% 股息率不可维持，红利逻辑崩塌</td><td>❌ 最大逻辑风险</td></tr>')
body.append('      <tr><td>风险</td><td>大股东质押强平（预警线约 36–40 / 平仓线 33–36）→ 踩踏式抛售</td><td>❌ 尾部风险</td></tr>')
body.append('      <tr><td>风险</td><td>国补退坡（Q4 空调 -19.2%）+ 地产链 -13%~-25% + 份额被美的海尔蚕食</td><td>❌ 行业逆风</td></tr>')
body.append('    </tbody>')
body.append('  </table>')
body.append('</section>')

body.append('<section class="card">')
body.append('  <h2>收息达标分级检查（L1–L5）· 未持仓</h2>')
body.append('  <table>')
body.append('    <thead><tr><th>级别</th><th>核心条件</th><th>实测</th><th>达标</th></tr></thead>')
body.append('    <tbody>')
body.append('      <tr><td>L1 初步达标</td><td>成本 &lt; 52 周最低收盘 + 年分红 ≥ 买 1 手金额</td><td>未建仓（无成本）；现价 40.50 远高于 52 周低点 36.60；年分红 100 股×3.0=300 元 &lt; 1 手 4050 元</td><td>✗</td></tr>')
body.append('      <tr><td>L2 规模成型</td><td>成本 &lt; 52 周低点 + 持仓市值 ≥ 25 万</td><td>未建仓</td><td>✗</td></tr>')
body.append('      <tr><td>L3 永久吃息</td><td>分红稳定性 5 条全达标 + 年分红 ≥ 2.5 万</td><td>连续 49 次分红、FCF 覆盖 2.7 倍，但未建仓</td><td>✗</td></tr>')
body.append('    </tbody>')
body.append('  </table>')
body.append('  <div class="muted" style="margin-top:10px"><b>结论：🏁未达 L1</b>（未建仓、无成本，现价高于 52 周低点，不具备「低成本建仓」条件）。此结论与 HOLD（回踩 38.5–39.5 条件化建仓）自洽——只有等股价回落、以低于 52 周低点附近的成本建仓，才可能向 L1 靠拢。⚠️ 用户未持仓（0 股），按知识库规范本页结论仅写入本报告与 entity/topic 页，不写入「持仓现状」持仓明细表。</div>')
body.append('</section>')

body.append('<section class="card">')
body.append('  <h2>建仓框架（无持仓 → 条件化首次建仓）</h2>')
body.append('  <table>')
body.append('    <thead><tr><th>批次</th><th>触发价</th><th>对应股息率</th><th>仓位</th><th>触发逻辑</th></tr></thead>')
body.append('    <tbody>')
body.append('      <tr><td>首档</td><td>38.5–39.5</td><td>约 7.8%</td><td>5%</td><td>回踩 SMA20(39.4)/SMA60(38.9) 支撑区 + 至少 1 个确认条件（毛利率止跌/OCF 改善/资金转净流入/回购增持落地/质押率下降）</td></tr>')
body.append('      <tr><td>二档（右侧）</td><td>站回首档成本上方</td><td>—</td><td>+5%</td><td>基本面止跌信号确认（毛利率止跌 或 OCF 改善）双满足才加，总仓封顶 10%</td></tr>')
body.append('    </tbody>')
body.append('  </table>')
body.append('  <div class="muted" style="margin-top:10px">总仓位 ≤10%（较交易员 15% 下调、采纳保守派；否决激进派 20%）。价格止损 36（收盘破 52 周低点 36.01）；早预警线 38（跌破且放量 → 冻结加仓）；基本面红线 5 条任一触发即全仓离场；时间止损 6–9 个月无回撤到位且基本面未止跌则放弃本轮。目标 44–46（PB 约 1.6–1.7x，机构目标 45.28 支撑），乐观 48+ 仅右侧突破后上移。红利/收息主线：以「连续 49 次分红的现金流」为保底、困境反转为期权，不追高、耐心等 7.8%+ 股息率的安全边际。单标的 10% 低于 15% 上限、家电行业低于 30% 上限。</div>')
body.append('</section>')

body.append('<div class="disclaimer">')
body.append('  ⚠️ 本报告由 AI 交易分析团队基于公开信息（neodata-financial-search 主源）整理生成，仅供投资研究参考，<b>不构成任何投资建议或个股推荐</b>。文中所有数据截至 2026-11-24 收盘，可能存在滞后或误差。股市有风险，投资需谨慎，决策请独立判断并自负盈亏。<br>')
body.append('  数据来源：NeoData 金融数据服务 ｜ 分析团队：交易分析团队（12 角色 5 阶段）｜ 主理人：何执舟（首席策略官）')
body.append('</div>')

BODY = "\n".join(body) + "\n"

# 4) 业务 JS
js_lines = []
js_lines.append("var DATA = " + json.dumps(DATA, ensure_ascii=False) + ";")
js_lines.append("var DEBATE = " + json.dumps(DEBATE, ensure_ascii=False) + ";")
js_lines.append("Chart.defaults.font.family = \"-apple-system,'Segoe UI','Microsoft YaHei',sans-serif\";")
js_lines.append("Chart.defaults.color = \"#64748b\";")
js_lines.append("")
js_lines.append("new Chart(document.getElementById('scoreRadar'), {")
js_lines.append("  type: 'radar',")
js_lines.append("  data: {")
js_lines.append("    labels: ['技术面','基本面','新闻面','情绪面','风险面(安全度)'],")
js_lines.append("    datasets: [{ label: '格力电器 五维评分', data: [6.1, 6.6, 4.0, 6.0, 3.0],")
js_lines.append("      backgroundColor: 'rgba(229,72,77,0.18)', borderColor: '#e5484d', borderWidth: 2, pointBackgroundColor: '#e5484d' }]")
js_lines.append("  },")
js_lines.append("  options: { responsive: true, maintainAspectRatio: false,")
js_lines.append("    scales: { r: { min: 0, max: 10, ticks: { stepSize: 2 } } }, plugins: { legend: { display: false } } }")
js_lines.append("});")
js_lines.append("")
js_lines.append("new Chart(document.getElementById('riskRadar'), {")
js_lines.append("  type: 'radar',")
js_lines.append("  data: {")
js_lines.append("    labels: ['激进派','保守派','中性派'],")
js_lines.append("    datasets: [{ label: '风险评分(越高风险越高)', data: [6.5, 8.0, 6.5],")
js_lines.append("      backgroundColor: 'rgba(18,165,148,0.18)', borderColor: '#12a594', borderWidth: 2, pointBackgroundColor: '#12a594' }]")
js_lines.append("  },")
js_lines.append("  options: { responsive: true, maintainAspectRatio: false,")
js_lines.append("    scales: { r: { min: 0, max: 10, ticks: { stepSize: 2 } } }, plugins: { legend: { display: false } } }")
js_lines.append("});")
js_lines.append("")
js_lines.append("new Chart(document.getElementById('priceChart'), {")
js_lines.append("  type: 'line',")
js_lines.append("  data: {")
js_lines.append("    labels: DATA.dates,")
js_lines.append("    datasets: [")
js_lines.append("      { label: '收盘价', data: DATA.closes, borderColor: '#1f2937', backgroundColor: 'rgba(31,41,55,0.05)', borderWidth: 1.7, pointRadius: 0, tension: 0.12, fill: true },")
js_lines.append("      { label: 'SMA20', data: DATA.sma20, borderColor: '#e5484d', borderWidth: 1.4, pointRadius: 0, tension: 0.2 },")
js_lines.append("      { label: 'SMA60', data: DATA.sma60, borderColor: '#3b82f6', borderWidth: 1.4, pointRadius: 0, tension: 0.2 },")
js_lines.append("      { label: '目标 45', data: DATA.closes.map(function(){return 45;}), borderColor: '#16a34a', borderDash: [6,4], borderWidth: 1.2, pointRadius: 0, fill: false },")
js_lines.append("      { label: '建仓触发 38.5', data: DATA.closes.map(function(){return 38.5;}), borderColor: '#f59e0b', borderDash: [6,4], borderWidth: 1.2, pointRadius: 0, fill: false },")
js_lines.append("      { label: '止损 36', data: DATA.closes.map(function(){return 36;}), borderColor: '#dc2626', borderDash: [6,4], borderWidth: 1.2, pointRadius: 0, fill: false }")
js_lines.append("    ]")
js_lines.append("  },")
js_lines.append("  options: { responsive: true, maintainAspectRatio: false,")
js_lines.append("    interaction: { mode: 'index', intersect: false },")
js_lines.append("    scales: { y: { min: 34, max: 47, grid: { color: '#eef0f4' } }, x: { ticks: { maxTicksLimit: 8 } } },")
js_lines.append("    plugins: { legend: { position: 'top' } } }")
js_lines.append("});")
js_lines.append("")
js_lines.append("new Chart(document.getElementById('debateChart'), {")
js_lines.append("  type: 'bar',")
js_lines.append("  data: {")
js_lines.append("    labels: DEBATE.labels,")
js_lines.append("    datasets: [")
js_lines.append("      { label: '多头权重', data: DEBATE.bull, backgroundColor: '#e5484d' },")
js_lines.append("      { label: '空头权重', data: DEBATE.bear, backgroundColor: '#12a594' }")
js_lines.append("    ]")
js_lines.append("  },")
js_lines.append("  options: { indexAxis: 'y', responsive: true, maintainAspectRatio: false,")
js_lines.append("    scales: { x: { min: 0, max: 10 } }, plugins: { legend: { position: 'top' } } }")
js_lines.append("});")
JS = "\n".join(js_lines) + "\n"

# 5) 拼接完整 HTML
html = (
    '<!DOCTYPE html>\n<html lang="zh-CN">\n<head>\n'
    '<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
    '<title>格力电器 000651.SZ 投资分析报告 · 2026-11-24</title>\n'
    '<style>\n' + CSS + '\n</style>\n</head>\n<body>\n\n'
    + BODY
    + '<script>' + chartjs_lib + '</script>\n'
    + '<script>\n' + JS + '</script>\n'
    + '</body>\n</html>\n'
)

# 6) 写文件（LF）
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)

# 7) 校验
lib_in = (chartjs_lib in html)
no_http = ("http://" not in html) and ("https://" not in html)
n_script_open = html.count("<script")
n_script_close = html.count("</script>")
print("OUT bytes:", len(html.encode("utf-8")))
print("chartjs lib embedded:", lib_in, "| lib len:", len(chartjs_lib))
print("no external http(s):", no_http)
print("script tags balanced:", n_script_open, n_script_close, n_script_open == n_script_close)
print("sma20 last:", sma20[-1], "| sma60 last:", sma60[-1])

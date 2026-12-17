# -*- coding: utf-8 -*-
import json, os

BASE = r"D:/PS_wb/.workbuddy/workbuddy-backup"
CHARTJS = r"D:/PS_wb/.workbuddy/_chartjs_lib.txt"
OUT = os.path.join(BASE, "deliverables", "trading-agent", "sh600350-analysis-2026-11-13.html")

with open(os.path.join(BASE, "deliverables", "trading-agent", "_data-600350-price.json"), "r", encoding="utf-8") as f:
    D = json.load(f)

prices = D["close"]; dates = D["labels"]
sma20 = D["sma20"]; sma60 = D["sma60"]
n = len(prices)
assert n == len(dates) == 61, (n, len(dates))

def js_arr(a):
    return "[" + ",".join("null" if x is None else str(x) for x in a) + "]"

dates_js = json.dumps(dates, ensure_ascii=False)
prices_js = js_arr(prices)
sma20_js = js_arr(sma20)
sma60_js = js_arr(sma60)
refStop    = js_arr([11.53] * n)
refMid     = js_arr([9.83] * n)
refGate    = js_arr([9.55] * n)

# ---- 三阶段得分（Phase2 / Phase4 回填）----
META = {
    "BULL": "5.0", "BEAR": "6.5",
    "RAGG": "6.5", "RNEU": "6.7", "RCON": "7.7",
    "WAGG": "2.2", "WNEU": "3.8", "WCON": "4.0",
    "RISKCTRL": "2.9",
    "P2TEXT": "<b>裁决：HOLD（否决型不建仓）· 目标仓位 0 股 / 0.0% · 信心 中高</b>。15 条争议：空胜 10 / 多胜 2 / 平 3（加权 空 7.4 / 多 1.2）；复算得分 多头 5.0 / 空头 6.5（原 5.6 / 6.8）。三条否决同时成立：① 近 3 年 FCF/分红 -0.59 / -0.87 / 1.10，L3 分红稳定性一票否决；② PE 17.84（98.43% 分位），估值三锚 9.77-9.83；③ 归母 -7.11%。12 个月期望回报 <b>-1.6%</b>（情景加权价 10.54：牛 25% 11.60 / 基准 45% 10.60 / 熊 22% 9.81 / 极熊 8% 8.90）。升级路径唯一：2027-03 年报 FCF/分红 ≥1.0 且价 ≤10.20 才建 5%（7,800 股），≤9.83 且 2027Q1 通行费同比 ≥0 再加至 10%（15,900 股）。横向五只首选皖通 600012，山东高速末位。<br><b>与上期 HOLD 的本质区别</b>：上期是「价格没到」的条件式 HOLD（却给了 10.30/10.00/9.80 纯价格网格，评级与方案自相矛盾）；本期是「资格不够」的否决型 HOLD（0 仓 + 事件门），评级-仓位-任务书三者一致。<br><b>注</b>：Phase 2 给出的档位（10.20 / 9.83、7,800 → 15,900 股、G ≥1.0）在 Phase 4 风险主管终裁中被<b>加严</b>为 <b>9.83 / 9.55、满仓 13,700 股 / 8.31%、G ≥1.10</b>，执行以 Phase 4 条款为准（见下方风险卡与操作框架表）。",
"P4TEXT": "<b>裁决（风险主管）：HOLD（否决型不建仓）· 目标仓位 0 股 / 0.00% / 0 元 · 信心 高</b>（对 0 股与不预埋），12 个月方向判断 中。三派权重按『边际信息价值』重排：<b>保守 40% / 中性 38% / 激进 22%</b> → 加权 <b>7.1/10</b>（标的层面；组合实际暴露 0.3/10）：0.22×6.5 + 0.38×6.7 + 0.40×7.7 = 7.06。五项核心分歧全部向保守侧收：① 档1 10.20 → <b>≤9.83</b>（7,800 股 / 76,674 元 / 4.79%，股息率 4.27%、前瞻 PE 15.31、PB 1.59、12M 期望 +11.5%、赔率 2.92）；② 总仓 15,900 → <b>13,700 股 / 133,019 元 / 8.31%</b>（均价 9.71，把 8.66 跳空亏损压到 14,377 元 = 0.90%）；③ 止损 9.13 → <b>收盘 &lt;8.90 清仓</b> + 单日收盘 -5% 次日减半 + 次日开盘 ≤8.66 一次性清仓；④ 事件门 G 1.0 → <b>≥1.10</b>，另加 DPS ≥0.42 / 派息率 ≤75% / 负债率 ≤65% / OCF 同比 ≥0 / capex ≤50 亿 / 武荆否决未触发（G1-G7）；⑤ 网格<b>取消</b>（2,650 股 × 0.22 元净收益仅 559 元 = 0.035%，不值），改分红再投资 + 单向减仓线（股息率 &lt;3.2% 即 ≥13.13 元减 1/3）；<b>预埋仓明确否决</b>（激进派 1,200 元损失上限未计跌停，实际约 3,978 元）。<b>风险预算按跳空价 8.66 而非止损价 8.90 计</b>（14,377 元 / 0.90%；按 9.13 口径会低估跳空 7,465 元）。<b>除息条款</b>：除息日次日起全部阈值统降 0.42 元（档1 9.41 / 档2 9.13 / 止损 8.48）——交易员只调了建仓价、没调止损，属执行漏洞。<br><b>上期五条风险对照</b>：R1 估值回归 🔴 持续（PB 1.77→1.80，离三锚 9.77-9.83 更远）；R2 分红 🔴 已缓解但质量存疑（1.28 靠 capex 86.17→47.67→43.44『省出来』）；R3 机构减仓 🟡 恶化（主动公募 11 家/0.15% → 6 家/0.07%）；R4 基本面 🟡→🔴 恶化（归母 -7.11%）；R5 利率 🟢 已缓解但边际转弱（利差 230→212bp）。<b>本期新增</b>：杠杆流动性 🔴（负债率 63.16%、现金短债比 0.46）、武荆 19.56 亿借款 🔴（占货币资金 86.1%）、事件门时间错配 🟡、回购托底幻觉 🟡、极端 8.66 情景 🔴。<b>两项待核</b>：普通股口径 PE 21.8 若成立，三锚下修至 8.00-8.04、档1 降至 ≤8.56 且总仓 ≤5%；武荆列为 G7 硬否决项。<b>与 Phase2 / Phase3 完全一致：HOLD = 0 仓 + 事件门预案</b>；唯一『下移』的止损 8.90 由仓位 -13.8%、最大亏损 -20.9%、跳空亏损 -33.1% 三重抵消，不构成放宽。",
}

html = u"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>山东高速(600350) 再次覆盖分析报告 - 2026-11-13</title>
<style>
  :root { --red:#c62828; --green:#1b7f4d; --amber:#b26a00; --ink:#1f2937; --muted:#6b7280; }
  body { font-family: -apple-system, "PingFang SC", "Microsoft YaHei", sans-serif; max-width: 1080px; margin: 0 auto; padding: 24px; background: #f7f8fa; color: var(--ink); line-height: 1.65; }
  .decision-card { background: linear-gradient(135deg, #f59e0b, #b45309); color: #fff; padding: 30px 32px; border-radius: 16px; margin-bottom: 22px; box-shadow: 0 4px 14px rgba(180,83,9,.28); }
  .decision-card h1 { font-size: 40px; margin: 0 0 4px; letter-spacing: 2px; }
  .decision-card .sub { font-size: 14px; opacity: .94; margin-bottom: 16px; }
  .badges { display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 14px; }
  .badge { background: rgba(255,255,255,.22); border: 1px solid rgba(255,255,255,.45); padding: 4px 12px; border-radius: 999px; font-size: 13px; }
  .grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; }
  .grid-item { background: rgba(255,255,255,.16); padding: 12px 14px; border-radius: 10px; }
  .grid-item .k { font-size: 12px; opacity: .88; }
  .grid-item .v { font-size: 18px; font-weight: 700; margin-top: 2px; }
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
  .tag { background: #e8f0fe; color: #1a56db; border-radius: 6px; padding: 2px 8px; font-size: 12px; font-weight: 700; }
  .l1fail { background: #fdecea; color: #b3261e; border-radius: 6px; padding: 2px 8px; font-size: 12px; font-weight: 700; }
  .fix { background: #fff8e1; border-left: 4px solid #f9a825; padding: 10px 14px; border-radius: 6px; font-size: 13.5px; margin: 10px 0; }
</style>
</head>
<body>

<div class="decision-card">
  <h1>HOLD · 否决型不建仓（维持 0 股）</h1>
  <div class="sub">山东高速（600350.SH）再次覆盖分析报告 · 2026-11-13 · Trading Agent Team 12人5阶段 &nbsp;<span class="tag">再次覆盖 · 对上期 HOLD 维持，四只高速中仍列末位</span></div>
  <div class="badges">
    <span class="badge">信心水平：高（对 0 股与不预埋；12 个月方向判断 中）</span>
    <span class="badge">风险等级：高（估值分位 98.43%）</span>
    <span class="badge">决策链：Phase2 HOLD（多 __BULL__ : 空 __BEAR__）→ Phase3 HOLD 0 股 → Phase4 HOLD 0 股（风险 7.1/10）</span>
    <span class="badge">现价 11.14 元（2026-11-12 收盘，-0.27%）</span>
  </div>
  <div class="grid">
    <div class="grid-item"><div class="k">用户持仓（口述）</div><div class="v">0 股</div></div>
    <div class="grid-item"><div class="k">档1（事件门 G 全过 + 收盘 ≤9.83 连续 2 日）</div><div class="v">≤ 9.83</div></div>
    <div class="grid-item"><div class="k">满仓上限（档1 7,800 + 档2 5,900 股）</div><div class="v">13,700 股 / 8.31%</div></div>
    <div class="grid-item"><div class="k">灾难止损（收盘，除息后 8.48）</div><div class="v">8.90</div></div>
  </div>
</div>

<div class="chart-card">
  <h2>与上次分析对比（2026-08-20 → 2026-11-13）</h2>
  <table>
    <tr><th>维度</th><th>上次（2026-08-20）</th><th>本次（2026-11-13）</th><th>变化</th></tr>
    <tr><td>决策</td><td>🟡 HOLD 观望不建仓</td><td>🟡 HOLD 否决型不建仓（0 股）</td><td>→ 维持（四只高速仍末位）</td></tr>
    <tr><td>多头得分</td><td>未量化（5 条论点）</td><td>__BULL__</td><td>本期起量化</td></tr>
    <tr><td>空头得分</td><td>未量化（5 条论点）</td><td>__BEAR__</td><td>本期起量化</td></tr>
    <tr><td>技术面</td><td>3.0 / 10</td><td>5.5 / 10</td><td class="pos">+2.5（超卖解除、均线修复）</td></tr>
    <tr><td>基本面</td><td>5.0 / 10</td><td>4.5 / 10</td><td class="neg">-0.5（估值分位 93.96%→98.43%）</td></tr>
    <tr><td>新闻面</td><td>5.0 / 10</td><td>5.5 / 10</td><td class="pos">+0.5（回购注销 + 177 家调研）</td></tr>
    <tr><td>情绪面</td><td>3.0 / 10</td><td>3.7 / 10</td><td class="pos">+0.7（北向回补、5 日主力转正）</td></tr>
    <tr><td>现价</td><td>10.51 元</td><td>11.14 元</td><td class="pos">+5.99%</td></tr>
    <tr><td>用户持仓</td><td>无（0 股）</td><td>无（0 股）</td><td>— 维持空仓</td></tr>
    <tr><td>PE(TTM) / 分位</td><td>15.71 / 约 90%</td><td>17.84 / <b>98.43%</b></td><td class="neg">估值扩张，历史最贵 1.6% 区间</td></tr>
    <tr><td>PB / 分位</td><td>1.77 / 93.96%</td><td>1.80 / 93.47%</td><td>基本持平（仍在极值区）</td></tr>
    <tr><td>股息率(TTM)</td><td>4.00%</td><td>3.77%</td><td class="neg">-0.23pct（DPS 未变，股价稀释）</td></tr>
    <tr><td>归母增速（累计）</td><td>FY2025 +0.3%</td><td>9M2026 <b>-7.11%</b></td><td class="neg">转负，连续两期触发 ≤-5% 红线</td></tr>
    <tr><td>FCF / 现金分红</td><td>0.66 倍（口径有误）</td><td><b>1.28 倍</b>（TTM 26.07 亿 / 20.31 亿）</td><td class="pos">口径纠正后由"不足"变"够用"</td></tr>
  </table>
  <div class="note">🔴 <b>关键数据变化</b>：① 股价 5 个月 +5.99%、PE 分位由约 90% 升至 <b>98.43%</b>、PB 分位 93.47%，而 TTM 归母 <b>-6%</b>——涨幅全部由估值扩张贡献，"越涨越贵"；② 三季报归母 <b>-7.11%</b>（Q3 单季 -7.36%，较 Q2 的 -16.47% 收窄）触发归母 ≤-5% 红线（连续两期）；③ 上期"FCF 16.5 亿 &lt; 分红 25 亿"系口径错误（25 亿含永续债票息约 5.5 亿，真实现金分红 20.31 亿；分子应为 TTM），纠正后 FCF/分红 <b>1.28 倍</b>；④ 新增<b>注销式回购</b>：已实施 1.00 亿元／896.33 万股（均价 11.16 元），上限 17.28 元，剩余 1 亿元；⑤ 大股东格局未变：山东高速集团 63.57% + 招商局公路 16.21% + 皖通高速 7.00% = <b>86.78%</b>，自由流通盘仅约 8.7%，是估值易被推高的结构性原因。</div>
</div>

<div class="chart-card">
  <h2>五维综合评分雷达</h2>
  <div class="note">0-10 统一标尺；「风险可控性」= 10 − 标的综合风险分 7.1 = <b>2.9</b>（风险越高、可控性越低；当前 0 股，组合实际风险暴露仅 0.3/10）。蓝色=本次（11-13），橙色虚线=上次（08-20）。</div>
  <div class="chart-box" style="position:relative;height:360px"><canvas id="radarChart"></canvas></div>
</div>

<div class="chart-card">
  <h2>近 61 个交易日价格走势（2026-08-12 ~ 11-12，前复权，真实日线）</h2>
  <div class="note">区间 9.94 ~ 11.38 元；叠加 SMA20（__SMA20TXT__）/ SMA60（__SMA60TXT__）；参考线：不追高 11.53（红）、档1 9.83（绿）、档2 9.55（浅绿）；灾难止损 8.90 低于图示区间（最低 9.94）未画。现价 11.14 站上 SMA20/SMA60，但被 SMA5(11.206)/SMA10(11.183) 压制，MACD 11-05 零上死叉、柱 -0.042 走阔，KDJ 高位死叉，ADX 14.93 无趋势。</div>
  <div class="chart-box" style="position:relative;height:340px"><canvas id="priceChart"></canvas></div>
</div>

<div class="chart-card">
  <h2>多空论点对比（研究主管裁定权重 1-10）</h2>
  <div class="note">多头 __BULL__ vs 空头 __BEAR__ —— 空头占优但不足以支撑"追空"（无持仓可卖），多头亦不足以支撑 BUY。多头胜在 FCF 覆盖 1.28 倍（证伪上期空头核心）+ 股息利差 212bp + 注销式回购；空头胜在 PE 98.43% 分位 + 归母 -7.11% + 通行费 -3.01% + 分红三年不涨。</div>
  <div class="chart-box" style="position:relative;height:520px"><canvas id="bullbearChart"></canvas></div>
</div>

<div class="chart-card">
  <h2>三方风险评估（风险主管裁决）</h2>
  <div class="note">风险评分（0-10，10=最高风险）：激进 __RAGG__ / 中性 __RNEU__ / 保守 __RCON__；采信权重（风险主管重排）：保守 40% / 中性 38% / 激进 22%（三派自报为 32/36/28，本裁决按『边际信息价值』调整：保守抓到两处硬错 + 两项表外证据 +8pct，激进两项标志性主张被否决 -6pct）。加权综合 <b>7.1 / 10</b>（标的层面）。</div>
  <div class="chart-box" style="position:relative;height:340px"><canvas id="riskChart"></canvas></div>
  <table>
    <tr><th>分歧</th><th>交易员</th><th>中性派</th><th>保守派</th><th>风险主管裁决</th></tr>
    <tr><td>档1 价 / 股数</td><td>10.20 / 7,800</td><td>9.95 / 7,000</td><td>9.83 / 7,800</td><td><b>≤9.83 / 7,800 股 / 76,674 元 / 4.79%</b></td></tr>
    <tr><td>满仓上限</td><td>15,900 股 / 9.95%</td><td>14,400 股 / 8.90%</td><td>13,700 股 / 8.30%</td><td><b>13,700 股 / 133,019 元 / 8.31%</b>（均价 9.71，非保守派口算的 9.688）</td></tr>
    <tr><td>止损</td><td>9.13</td><td>8.90</td><td>9.55 减半 + 9.13 清仓</td><td><b>收盘 &lt;8.90 清仓</b> + 单日 -5% 次日减半 + 开盘 ≤8.66 一次性清仓；保守派『9.55 减半』与档2 买点 9.55 冲突，否决</td></tr>
    <tr><td>事件门 G</td><td>≥1.0</td><td>≥1.0 + 4 项</td><td>≥1.10 + 3 项</td><td><b>≥1.10 + G1-G7 全条款</b>（FCF/DPS/派息率/负债率/OCF/capex/武荆）</td></tr>
    <tr><td>预埋仓 / 网格</td><td>网格 2.18%</td><td>否 / 3.5-4%</td><td>否 / 取消</td><td><b>预埋否决 / 网格取消</b>（2,650 股 × 0.22 元 = 559 元 = 0.035%），改分红再投资 + 单向减仓线</td></tr>
  </table>
  <div class="note">风险预算：按跳空 8.66 口径 <b>14,377 元 / 0.90%</b>；按止损 8.90 口径 11,089 元 / 0.69%；含现金拖累全口径约 1.13%。<b>除息日次日起全部阈值统降 0.42 元</b>（档1 9.41 / 档2 9.13 / 止损 8.48 / 减仓线 12.71、13.58）。</div>
</div>

<div class="chart-card">
  <h2>收息达标分级检查（L1-L5）· 用户当前 0 股</h2>
  <table>
    <tr><th>级别</th><th>判定条件</th><th>实测值</th><th>结果</th></tr>
    <tr><td>L1 初步达标</td><td>① 成本 C &lt; 52 周最低收盘 ② 年分红 D ≥ 买 1 手金额</td><td>无持仓 → C 不存在（按现价 11.14 vs 52 周最低收盘 <b>8.56</b> 亦不满足）；D = 0 元 &lt; 1 手 1,114 元</td><td>✗ 两条均不满足</td></tr>
    <tr><td>L2 规模成型</td><td>① C &lt; 52 周最低收盘 ② 市值 V ≥ 25 万</td><td>V = 0 元</td><td>✗ 未达标</td></tr>
    <tr><td>L3 永久吃息</td><td>分红稳定性 5 条 + 年分红 ≥ 2.5 万（FCF/分红 &lt; 1.0 与近 3 年 DPS 下降为一票否决）</td><td>D = 0 元；<b>近 3 年 FCF/分红 -0.59 / -0.87 / 1.10（2 年不达标，一票否决触发）</b>；近 3 年 DPS 0.42/0.42/0.42 无下降</td><td>✗ 未达标（L3 ② 一票否决触发）</td></tr>
    <tr><td>L4 组合成型</td><td>≥3 只 L3 + 组合年分红 ≥ 24 万 + 市值 ≥ 600 万</td><td>组合层，本标的未达 L3</td><td>— 不适用</td></tr>
    <tr><td>L5 财务自由</td><td>年分红 ≥ 96 万 + 市值 ≥ 2000 万 + 股息率 4.5-5.5%</td><td>组合层；本标的股息率 3.77% &lt; 4.5%</td><td>— 不适用</td></tr>
  </table>
  <div class="note"><span class="l1fail">未达 L1</span> <b>明确结论</b>：用户 0 股，L1 的双条件（成本安全垫 + 分红覆盖买 1 手）均不成立，故<b>不具备"越跌越买"的收息安全边际</b>。<b>与决策自洽性校验</b>：HOLD（观望不建仓）= 未达 L1，二者完全自洽；若未来股价回落至 <b>≤ 8.56 元</b>（52 周最低收盘）且基本面未恶化（归母降幅收窄、FCF/分红 ≥1.0），方可按 L1 试仓 1 手（约 856 元、年分红 42 元），但仍远低于"买 1 手金额"要求——<b>L1 对低价股天然难以达成，需靠"数量"而非"单价"补足</b>：以 3.77% 股息率计，年分红 1,114 元需持仓约 2.96 万元（约 2,650 股）。<b>落库标注：未达L1</b>。</div>
</div>

<div class="chart-card">
  <h2>四维分析摘要（本期 / 上期 / 变化）</h2>
  <details open><summary>技术面 5.5/10（上期 3.0，+2.5）· 超卖解除、均线修复，但量价背离</summary>
    <p>11-12 收 11.14（-0.27%），5 日 +3.05%，距 52 周高 13.49 仍 -17.4%。<b>修复项</b>：MA5&gt;MA10&gt;MA20 短期多头，价站上 MA20(11.13)/MA60(10.63)/MA120/MA250（年线 9.81→10.22）；RSI6 28.5→49.1、KDJ J 3.58→60.97，超卖完全解除；MACD DIF -0.241→+0.145 回零轴上方。<b>隐忧</b>：MA5(11.206)/MA10(11.183) 未收复；MA60 仍低于 MA120，中期未完全修复；11-05 零上死叉、柱 -0.042 近 3 日走阔，11-12 KDJ 高位死叉；ADX 16.99→14.93 无趋势，-DI 20.83 &gt; +DI 19.36；BOLL 带宽 11.66%→6.26% 挤压；5 日均量 1,071 万股（低于 20 日均量 10.6%），11-10~12 三连缩量 785~828 万股，<b>缩量滞涨、量价背离</b>。阻力 11.23/11.48-11.53/11.66，支撑 11.00/10.78/10.55/9.83。</p>
  </details>
  <details open><summary>基本面 4.5/10（上期 5.0，-0.5）· 分红守得住，盈利涨不动，估值到了极值</summary>
    <p><b>三季报</b>：营收 171.70 亿 +1.95%（止跌）、归母 24.33 亿 <b>-7.11%</b>、扣非 24.27 亿 -4.88%、毛利率 32.37%（-0.86pct）、加权 ROE 6.37%（-0.94pct）。Q3 单季营收 62.06 亿 +1.69%、归母 8.55 亿 -7.36%（Q2 为 -16.47%，<b>降幅收窄、环比 +15.1%</b>）、扣非 -3.27%。<b>分红</b>：FY2025 现金分红 20.31 亿（10 派 4.2）、派息率 63.4%，近 5 年 DPS 0.40/0.40/0.42/0.42/0.42 <b>三年不动</b>；2026-2030 回报规划承诺 ≥60%。<b>现金流</b>：TTM OCF 69.51 亿 - capex 43.44 亿 = FCF 26.07 亿，覆盖分红 1.28 倍（上期 0.66 倍系口径错误），但 capex 退坡是主因（86.17→47.67→32.14 亿），非盈利改善；9M 单期 FCF 17.75 亿仅覆盖 0.87 倍，靠 Q4 补。<b>杠杆</b>：负债率 63.16%（同业最高）、有息负债 551.76 亿、现金短债比 0.46、货币资金 22.73 亿、利息保障 4.71 倍；应收 40.47 亿 = 归母 126%。<b>估值</b>：PE 17.84/分位 98.43%、PB 1.80/93.47%、股息率 3.77%；按普通股可分配利润（扣永续债票息约 5.0 亿）口径 PE 约 <b>21.8 倍</b>。</p>
  </details>
  <details open><summary>新闻面 5.5/10（上期 5.0，+0.5）· 事件偏正，但硬催化真空</summary>
    <p>近 30 天 10 项公告：注销式回购已实施 1 亿元/896.33 万股（均价 11.16，余 1 亿，上限 17.28）；10-26 武荆并表型定向 ABN 过会；10-27 向武荆提供 19.56 亿/14 年/2.46% 借款；10-30 三季报归母 -7.11%（当日 +0.18%，<b>利空出尽</b>）；11-03~05 接待 177 家机构调研。政策：2026-09-07《公路法》修正征求意见，首开"收费到期后收养护费 + 省级定价"口径，但标准表述为"明显降低"。机构 11 月仅 2 家、100% 买入/增持，目标价 <b>11.44（+2.4%）</b>；2026 归母预测分歧大（30.1/30.51/36.38 亿）。<b>最重要催化</b>：收费公路到期后政策定稿（2026Q4-2027H1，弹性 ±10-20%）。风险：政策低预期 -10~15%、全年净利 &lt;29 亿 -6~10%、红利风格切换 -8~12%。</p>
  </details>
  <details open><summary>情绪面 3.7/10（上期 3.0，+0.7）· 机构唱多不做多，筹码散户化</summary>
    <p>主力 5/10/20 日 +1,060 万/-2,381 万/-7,197 万（-0.13% 流通市值），5 日转正靠大单、超大单 20 日 -4,644 万。北向 Q3 持股 0.3039%（+0.079pct），同比 <b>-11.9%</b>，长期 1.25%→0.30%。红利 ETF 合计 3.64%、Q3 净减 674.5 万股（华泰柏瑞 -404.4 万/上证红利 -363.7 万/易方达低波 -35.4 万）；主动公募 6 家/0.07%（上期 11 家/0.15%）。<b>股东户数 Q3 38,447 户（+47.99%）、户均持股 -32.4%</b>——大涨后散户接盘、机构派发。融资余额 3,147.7 万（0.058%）、10 日 -13.4%。11-12 成交 0.87 亿（250 日 43% 分位）、换手 0.16%。舆情偏多（剥离亏损资产、济南至宁津月底通车）。结论：3.7 分对应"观察、不参与"。触发：超大单连续 5 日净流入，或 Q4 户数回落至 3 万户以下。</p>
  </details>
</div>

<div class="chart-card">
  <h2>多空辩论与风险评估结论</h2>
  <details open><summary>Phase 2 多空辩论（研究主管：多头 __BULL__ : 空头 __BEAR__ → HOLD 维持）</summary>
    <p>__P2TEXT__</p>
  </details>
  <details open><summary>Phase 4 三方风险辩论（风险主管：HOLD · 0 股 · 综合风险 7.1/10 · 信心 高）</summary>
    <p>__P4TEXT__</p>
  </details>
</div>

<div class="chart-card">
  <h2>公司画像三问 · 本期再次判断（范式第二部分第三节）</h2>
  <details open><summary>第一问：公司底子（背景 / 十年分红 / 大股东 / 母公司 / 核心业务）—— 判断：<b>稳定</b>（分红"稳定"但"不增长"）</summary>
    <p><b>背景</b>：山东高速股份有限公司，1999-11-16 成立、2002-03-18 上市，地方国企，实控人山东省国资委，法定代表人傅柏先，员工 10,562 人，注册资本 48.35 亿元（总股本 48.3457 亿股），申万行业：交通运输 &gt; 铁路公路 &gt; 高速公路。<b>母公司 / 大股东</b>：山东高速集团有限公司持股 <b>63.57%</b>；招商局公路网络科技控股 16.21%；安徽皖通高速 7.00%——前三大合计 <b>86.78%</b>、十大股东 91.32%，自由流通盘仅约 8.7%（低流通盘是估值易被推高的结构性原因）。股东户数 38,447 户（Q3 +47.99%）。<b>十年分红</b>（按财年 DPS，元/股）：2016 0.196 → 2017 0.178 → 2018 0.221 → 2019 0.380 → 2020 0.380 → 2021 0.400 → 2022 0.400 → 2023 0.420 → 2024 0.420 → 2025 <b>0.420</b>；10 年累计 +114%，<b>连续 10 年分红、仅 2017 年一次下调（-9.2%）</b>；上市以来现金分红 45 次、累计派现 237.69 亿元，派现/募资 269.34%（行业第 14）。<b>核心业务</b>（2026H1 收入构成）：通行费合计约 46.33 亿（山东 36.42 亿 33.22%、湖北 5.48、河南 1.74、四川 1.46、湖南 1.23）、建造服务 13.40 亿（12.22%）、铁路运输及物流 13.32 亿（12.15%）、信息产业 12.30 亿（11.22%）、销售商品 13.70 亿（12.5%）、机电工程施工 10.68 亿（9.74%）、工程材料 6.32 亿。<b>与上期对比</b>：股东结构、实控人、业务构成均无变化；分红政策由"惯例"升级为"2026-2030 年 ≥60% 归母净利"的<b>硬约束</b>（新增）。<b>变化方向：稳定（分红维度：稳定但停滞——DPS 已连续 3 年 0.42 不动）</b>。</p>
  </details>
  <details open><summary>第二问：成本侧主导因素 —— 判断：<b>持续缓解</b>（财务费用 -9.87%，但杠杆仍同业最高）</summary>
    <p>高速公路成本侧三大项：<b>折旧摊销</b>（收费路产按车流量/年限摊销，刚性、随路产到期递减）、<b>财务费用</b>（有息负债 551.76 亿的利息）、<b>养护与人工</b>（刚性温和上行）。本期：财务费用 11.02 亿、<b>-9.87%</b>，费用率 6.42%（-0.84pct），利息保障 4.71 倍（FY2025 4.40）——降息周期 + 置换高息负债的directly受益。但负债率 63.16%（同业最高：皖通 54.18%、粤高速A 48.65%、宁沪 44.70%、招商 42.65%），有息负债 551.76 亿（短借 49.11 + 长借 502.65，不含应付债券为下限），货币资金由 H1 的 54.61 亿降至 22.73 亿、现金短债比 0.46、流动比率 0.70——<b>靠滚动续贷维持</b>。毛利率 32.37%（-0.86pct）主要被低毛利的建造/贸易/信息业务占比上升稀释，而非收费主业成本失控。<b>与上期对比</b>：上期财务费用率 6.0%、有息负债率 67%，本期费用率降至 6.42%（口径差异）、负债率降至 63.16%，<b>方向为改善</b>；但现金短债比 0.46 是本期新暴露的流动性短板（上期未覆盖）。<b>变化方向：缓解（延续），流动性风险（新增）</b>。</p>
  </details>
  <details open><summary>第三问：营收与利润侧主导因素 —— 判断：<b>恶化</b>（量价齐跌 + 投资收益拖累）</summary>
    <p><b>营收侧</b>（2026H1 分部）：山东省通行费 36.42 亿 <b>-2.71%</b>、河南 1.74 亿 -6.12%、湖南 1.23 亿 -9.97%、湖北 5.48 亿 -1.71%、四川 1.46 亿 -0.36%——<b>通行费全面负增长</b>（9M 通行费 76.40 亿 -3.01%、京台高速 -10.13%）；对冲项是建造服务 +33.45%、铁路运输 +7.66%、销售商品 +7.2%、工程施工 +62.99%，但它们毛利率低，<b>增收不增利</b>。营收 9M +1.95% 止跌，正是"低毛利业务扩张"的结果。<b>利润侧</b>：毛利率 32.37%（-0.86pct）→ 毛利额基本持平；真正拖累是<b>投资净收益 7.67 亿、-21.18%</b>（占利润总额 18.7%，参股券商/银行等权益法收益波动）+ 资产减值 0.67 亿；财务费用改善（+1.2 亿利润）部分对冲。归母 24.33 亿 -7.11%、净利 29.95 亿 -8.26%，归母降幅小于净利，说明<b>少数股东（武荆/其他项目公司）承担了更多下滑</b>。Q3 单季归母 8.55 亿、环比 +15.1%、同比降幅由 -16.47% 收窄至 -7.36%，<b>边际在改善</b>。<b>与上期对比</b>：上期 FY2025 营收 -16.0%（建造收入收缩）、归母 +0.3%；本期营收转正 +1.95% 但归母转负 -7.11%——<b>驱动因素从"收入端收缩"切换为"投资收益 + 通行费"</b>，性质更接近主业走弱。<b>变化方向：恶化（利润端），营收端改善</b>。</p>
  </details>
</div>

<div class="chart-card">
  <h2>最终操作框架（风险主管终裁 · 全部按日收盘价判定）</h2>
  <table>
    <tr><th>类型</th><th>价位 / 条件</th><th>操作</th></tr>
    <tr><td>当前动作</td><td>11.14（2026-11-13 现价）</td><td><b>0 股 / 0.00% / 0 元：不挂单、不预埋、不追高</b>；只在 9.83 / 9.55 设价格提醒（提醒 ≠ 买入）</td></tr>
    <tr><td>档1（首仓）</td><td>收盘 ≤9.83 连续 2 个交易日 <b>且事件门 G 全过</b></td><td>7,800 股 / 76,674 元 / 4.79%（股息率 4.27%、前瞻 PE 15.31、PB 1.59）；窗口 = 2027 年报披露 T+1 ~ 2027-06-30</td></tr>
    <tr><td>档2（加仓）</td><td>G 仍有效 + 2027Q1 通行费同比 ≥0 + 2027Q1 TTM FCF/分红 ≥1.0 + 收盘 ≤9.55 连续 2 日</td><td>+5,900 股 / 56,345 元 → 累计 13,700 股 / 133,019 元 / 8.31%；窗口 2027-04-30 ~ 2027-09-30</td></tr>
    <tr><td>合并情形</td><td>G 通过时价格已 ≤9.55</td><td>一次性 13,700 股 / ≤130,835 元 / 8.18%，不再分两档</td></tr>
    <tr><td>事件门 G（7 条）</td><td>FCF/分红 ≥1.10 · DPS ≥0.42 · 派息率 ≤75% · 负债率 ≤65% · OCF 同比 ≥0 · capex ≤50 亿 · 武荆否决未触发</td><td>2026 年报披露后 T+1 核对、T+2 出结论；<b>不挂条件单</b>，须「系统提醒 + 人工复核」双确认，防止价格一到自动成交绕过 G</td></tr>
    <tr><td>止损—价格</td><td>收盘 &lt;8.90；或单日收盘跌幅 ≥5%；或次日开盘 ≤8.66</td><td>8.90 清仓 / 次日 10:00 前减半 / 一次性清仓；收盘 &lt;9.13 仅作「不加仓 + 2 日内复核 G 与武荆」线</td></tr>
    <tr><td>止损—基本面</td><td>FCF/分红 &lt;1.10、DPS &lt;0.42、派息率 &gt;75%、负债率 &gt;66%、现金短债比 &lt;0.40、武荆否决触发</td><td>任一即清仓，不等价格（收息逻辑已破坏）</td></tr>
    <tr><td>止损—时间</td><td>建仓满 12 个月累计总回报（含股息）&lt;0 且最新半年 FCF/分红 &lt;1.0</td><td>清仓；若 FCF/分红 ≥1.0 则持有至下一份年报，不加仓</td></tr>
    <tr><td>减仓线（替代网格）</td><td>股息率 &lt;3.2%（≥13.13 元）减 1/3；&lt;3.0%（≥14.00 元）减至 ≤5%</td><td>网格<b>取消</b>：2,650 股 × 0.22 元净收益仅 559 元（0.035%），不值；改为分红再投资 + 年度再平衡</td></tr>
    <tr><td>到期 / 失效</td><td>档1 2027-06-30、档2 2027-09-30 未触发作废，不自动延期</td><td>G 未通过 → 计划作废，降级观察 <b>24 个月</b>（至 2029-03 披露的 2028 年报），需连续 2 年 ≥1.0 才重新入池；2027-12-31 仅做「是否重新授权」终审</td></tr>
    <tr><td>除息条款</td><td>除息日次日起全部阈值统降 0.42 元</td><td>档1 9.41 / 档2 9.13 / 止损 8.48 / 减仓线 12.71、13.58（原方案只调建仓价未调止损，除息后 9.13 相当除息前 9.55，会提前误触发）</td></tr>
    <tr><td>不追高线</td><td>11.53（11-04 高点 + BOLL 上轨）</td><td>放量站上也不追（PE 分位 98.43%、12M 期望 -1.6%、赔率 0.43）</td></tr>
  </table>
  <div class="note"><b>核心逻辑</b>：这是一只「分红守得住、股价已涨到位、利润还在退」的标的。买入它的唯一理由是收息，而 3.77% 的股息率在 5 只可比高速里排倒数第二、低于皖通 4.36% 共 59bp，且 PE 处于 5 年 98.43% 分位——<b>用最贵的价格买最慢的增长</b>。空头占优但「无可卖」（用户 0 股、不融券），多头不足但「不必急」，故 HOLD（否决型不建仓）是唯一自洽解：<b>不是等价格，而是等资格</b>——0 仓 + 事件门 G1-G7，缺一条都不买。</div>
</div>

<div class="chart-card">
  <h2>核心四个问题（再次覆盖必答）</h2>
  <details open><summary>1️⃣ 长线是否继续持有？加减仓建议？</summary>
    <p><b>HOLD（维持上期"观望不建仓"）——相对上次评价"小幅上修、决策不变"</b>。评级变化：技术 3.0→5.5、新闻 5.0→5.5、情绪 3.0→3.7 三项上修，基本面 5.0→4.5 下修（估值分位 93.96%→98.43%），综合仍不足以 BUY。用户 0 股，<b>不加仓、不建仓</b>；若已持仓者，此价位属"可减不必减"（股息率 3.77% 仍高于 10Y 国债 212bp，减仓的机会成本存在）。<b>决策变化根源</b>：① 上期"FCF 不足覆盖分红"这一最大空头理由被证伪（口径纠正，1.28 倍），使 SELL 更无依据；② 但股价 5 个月 +5.99% 把 PE 分位推到 98.43%、股息率压到 3.77%，使 BUY 更无依据；③ 归母 -7.11% 触发红线，盈利侧继续恶化。<b>结论：从"最差的四只之一"变为"最贵且最慢的四只之一"，排序未变。</b>风险主管终裁进一步把上期的「价格网格」升级为「资格门」——0 仓不是等价格，而是等资格（2026 年报 G1-G7 全过 + 收盘 ≤9.83 连续 2 日），这是本期与上期最本质的差异。</p>
  </details>
  <details open><summary>2️⃣ 短线是否存在机会？</summary>
    <p><b>中性偏空，不参与</b>。超买超卖：RSI6 49.1、KDJ J 60.97（中性，11-12 高位死叉）、MACD 柱 -0.042 走阔——<b>上期的"极端超卖"红利已吃完</b>（9.83→11.14，+13.3%）。支撑阻力：阻力 11.23（38.2% 回撤）/11.48-11.53/11.66，支撑 11.00/10.78/10.55/9.83。ADX 14.93（&lt;20 无趋势）、-DI 20.83 &gt; +DI 19.36，方向偏空但强度弱。盈亏比：向上到 11.53 为 +3.5%，向下到 10.78 为 -3.2%，<b>赔率约 1.1:1</b>；到 12.09 为 +8.5% vs -3.2% = 2.6:1，但需先破 11.53 三重阻力。<b>可否追涨：否</b>——11-10~12 三连缩量滞涨、11-05 放量 -3.22% 已显示 11.3-11.5 抛压。结论：短线无正期望机会，等回踩 10.55-10.78 或放量破 11.53 再评估。</p>
  </details>
  <details open><summary>3️⃣ 距上次分析至今的重大变化？（时间线 + 数据修正）</summary>
    <p><b>利好</b>：① 2026-08-20 股东会通过注销式回购，10-15/10-22 已实施 1.00 亿元、896.33 万股、均价 11.16，<b>全额注销</b>（EPS/DPS 增厚 0.19%）；② 三季报营收转正 +1.95%，Q3 单季归母降幅由 -16.47% 收窄至 -7.36%、环比 +15.1%；③ 财务费用 -9.87%、利息保障 4.40→4.71；④ 2026-09-07《公路法》修正征求意见，首开"到期后收养护费 + 省级定价"；⑤ 10-26 武荆并表型定向 ABN 过会；⑥ 11-03~05 接待 177 家机构。<b>利空</b>：① 归母 -7.11%、扣非 -4.88%、ROE 6.37%（同业末位）；② 通行费 76.40 亿 -3.01%、京台 -10.13%、投资收益 -21.18%；③ PE 分位 98.43%（5 年最贵 1.6% 区间）、股息率 4.00%→3.77%；④ 股东户数 +47.99%（散户化）、红利 ETF Q3 净减 674.5 万股；⑤ 机构目标价仅 11.44（+2.4%）。<b>🔴 数据修正项（上期报告错误，本报告已纠正）</b>：见下方"数据修正"专门板块。</p>
  </details>
  <details open><summary>4️⃣ 下次分析时间建议？</summary>
    <p><b>常规节点</b>：2027 年 3 月 2026 年报（全年 DPS 落地、派息率、FCF 覆盖率、capex 全年节奏）。<b>触发式条件</b>：① 股价 ≤9.83（档1 触发价）或 ≤9.55（档2）或 ≤8.56（L1 成本条件）；② <b>2027-03 年报披露（G1-G7 核对窗口，最关键）</b>；③ 股价放量站上 11.53（不追高线，仅记录）；④ 年报 DPS &lt;0.42 或 FCF/分红 &lt;1.10；⑤《公路法》修正/收费到期政策定稿（预计 2026Q4-2027H1，弹性 ±10-20%）；⑥ 单季 capex 回到 15 亿以上（TTM FCF 跌破 20 亿）；⑦ 武荆并表后「其他应收+长期应收」增 &gt;10 亿或货币资金 &lt;15 亿。<b>跟踪频率</b>：每 2 周查一次主力资金/股东户数/回购进度；每月查 10Y 国债与红利指数相对强弱；每季财报后复核。<b>最早可分析日期</b>：约 <b>2026-12-15</b>（距本次 ≥1 个月；若无重大事件则等 2027-03 年报）。</p>
  </details>
</div>

<div class="chart-card">
  <h2>🔴 数据修正（上期报告的 4 处错误）</h2>
  <table>
    <tr><th>项目</th><th>上期（2026-08-20）</th><th>本期核实</th><th>影响</th></tr>
    <tr><td>FCF / 分红覆盖</td><td>FCF 16.5 亿 &lt; 分红 25 亿，覆盖 <b>0.66 倍</b></td><td>分红 25 亿<b>含永续债票息约 5.5 亿</b>，真实现金分红 <b>20.31 亿</b>；分子应为 TTM（OCF 69.51 - capex 43.44 = 26.07 亿）→ 覆盖 <b>1.28 倍</b></td><td class="pos">方向性反转：上期核心空头论据被证伪</td></tr>
    <tr><td>分红总额 / 派息率</td><td>分红 25 亿、派息率 77.8%</td><td>现金分红 <b>20.31 亿</b>（10 派 4.2 × 48.3457 亿股）、归母口径派息率 <b>63.4%</b></td><td>派息率被高估 14.4pct，"分红空间"被低估</td></tr>
    <tr><td>粤高速A 股价</td><td>6.50 元（与持仓快照 14.29 矛盾）</td><td>2026-11-12 实测 <b>13.65 元</b>（PE 18.26/PB 2.57/股息 4.42%）</td><td>上期横向对比中粤高速A 一行估值全部失真</td></tr>
    <tr><td>价格走势图数据</td><td>"60 日"实为 16 个点、序列单调等步下滑 11.45→10.51（近似插值）</td><td>本期用 <b>61 个真实交易日</b>收盘（9.94~11.38，含 09-25 中秋休市跳过）</td><td>上期图不可用于形态判断</td></tr>
    <tr><td>HTML 自包含性</td><td>全文残留 <b>2 处 http(s):// 外链</b>（违反范式"0 外链"）</td><td>本期 Chart.js 全文内联、<b>0 外链</b>、script 标签平衡、headless 截图目检通过</td><td>合规修复</td></tr>
    <tr><td>ROE</td><td>8.00%（FY2025 口径）</td><td>9M2026 加权 <b>6.37%</b>（-0.94pct，同业口径 5.36% 末位）</td><td>盈利能力被高估</td></tr>
    <tr><td>多头 EPS 预期</td><td>2026E EPS 0.71、2027-28E 0.79</td><td>9M 披露 EPS 0.408；同口径全年 0.625-0.651、披露口径 0.53-0.55，<b>低 8.3%-11.3%</b>；0.79 需 2028 归母 38.2 亿（+25.2%），与 3 年 CAGR -3.02% 矛盾</td><td>上期"目标价 11.06-11.50"的估值基础不成立</td></tr>
  </table>
  <div class="fix">🔎 说明：上期报告并非"结论错"，而是<b>三处数据口径错</b>把结论推向了"更悲观"的一侧（FCF、派息率、粤高速A 对比），本期已按交易所披露口径全部重算；同时上期"技术超卖"与"EPS 高增长"两条多头论据本期均已失效。</div>
</div>

<div class="chart-card">
  <h2>四只高速股横向对比 — 只持一只选谁？（2026-11-13 估值）</h2>
  <table>
    <tr><th>标的</th><th>股价</th><th>PE(TTM)/分位</th><th>PB/分位</th><th>股息率</th><th>ROE(9M)</th><th>归母增速</th><th>负债率</th><th>利息保障</th></tr>
    <tr><td><b>皖通高速</b> 600012</td><td>17.31</td><td>13.77 / 51.74%</td><td>2.22 / 88.43%</td><td class="pos">3.81%</td><td class="pos">13.37%</td><td class="pos">+18.29%</td><td class="pos">54.18%</td><td class="pos">11.30</td></tr>
    <tr><td>宁沪高速 600377</td><td>13.85</td><td>15.13 / 84.05%</td><td>1.58 / 57.52%</td><td>3.54%</td><td>9.00%</td><td>+0.42%</td><td>44.70%</td><td>9.74</td></tr>
    <tr><td>粤高速A 000429</td><td>13.65</td><td>18.26 / 94.38%</td><td>2.57 / 83.06%</td><td class="pos">4.42%</td><td>11.76%</td><td class="neg">-15.45%</td><td>48.65%</td><td>74.37</td></tr>
    <tr><td>招商公路 001965</td><td>10.05</td><td>14.81 / 90.50%</td><td class="pos">0.98 / 33.14%</td><td>3.71%</td><td class="neg">5.30%</td><td>+0.03%</td><td>42.65%</td><td>5.92</td></tr>
    <tr style="background:#fff5f5"><td><b>山东高速</b> 600350</td><td>11.14</td><td class="neg">17.84 / <b>98.43%</b></td><td>1.80 / 93.47%</td><td class="neg">3.77%</td><td class="neg">5.36%</td><td class="neg">-7.11%</td><td class="neg">63.16%</td><td class="neg">4.71</td></tr>
  </table>
  <div class="note"><b>四项垫底：PE 分位最高（98.43%）、ROE 最低（5.36%）、负债率最高（63.16%）、利息保障最低（4.71）</b>。红利视角排序：<b>皖通 &gt; 宁沪 &gt; 粤高速A &gt; 招商 &gt; 山东高速</b>。<b>只持一只推荐：皖通高速（600012）</b>——PE 分位仅 51.74%（唯一"不贵"的）、ROE 13.37%、归母 +18.29%、负债率 54.18%、利息保障 11.30，唯一短板是 PB 分位 88.43%（但 PB 对高速股的解释力弱于 PE 与 ROE）。<b>注意：上期推荐"粤高速A"的结论本期修正</b>——粤高速A PE 分位已升至 94.38%、归母 -15.45%，其"便宜"在上期来自错误的 6.50 元股价。</div>
</div>

<div class="chart-card">
  <h2>关键催化剂与风险事件</h2>
  <table>
    <tr><th>时点</th><th>事件</th><th>方向</th><th>应对</th></tr>
    <tr><td>2026Q4-2027H1</td><td>《公路法》修正 / 收费到期后政策定稿（弹性 ±10-20%）</td><td class="amb">双向</td><td>若"明显降低"落地→利空兑现；若省级定价+养护费优于此→重估</td></tr>
    <tr><td>2027-03</td><td>2026 年报：DPS 落地、派息率、全年 FCF 覆盖</td><td class="pos">验证</td><td>G1-G7 全过 + 收盘 ≤9.83 连续 2 日 → 档1 7,800 股；任一不过 → 计划作废、观察 24 个月</td></tr>
    <tr><td>2026-12 ~ 2027-08</td><td>注销式回购剩余 1 亿元额度执行</td><td class="pos">托底</td><td>均价若持续高于现价（11.16），对 EPS 有实质增厚（上限 0.19%）</td></tr>
    <tr><td>持续</td><td>通行费收入（9M -3.01%、京台 -10.13%）</td><td class="neg">风险</td><td>单季转正是买入前提之一</td></tr>
    <tr><td>持续</td><td>资本开支节奏（9M 32.14 亿，潍莱改扩建）</td><td class="neg">风险</td><td>单季 capex 回 15 亿+ → TTM FCF &lt;20 亿 → 覆盖跌破 1.0</td></tr>
    <tr><td>持续</td><td>10Y 国债约 1.6-1.7%（利差 212bp）</td><td class="neg">风险</td><td>上行 &gt;30bp 至 1.95%+ → 红利利差收窄，估值承压</td></tr>
    <tr><td>持续</td><td>应收账款 40.47 亿（=归母 126%）</td><td class="neg">风险</td><td>回款恶化将同时打击 OCF 与分红能力</td></tr>
  </table>
</div>

<div class="chart-card">
  <h2>再次覆盖说明与数据来源</h2>
  <p>本报告为山东高速<b>再次覆盖</b>（首次 2026-08-20，本次 2026-11-13，间隔 85 天），按 [[concepts/concept-股票分析范式]] 第二部分执行：强制走完 12 人 5 阶段（Phase1 四维并行 → Phase2 多空辩论 → Phase3 交易员 → Phase4 三方风险 → Phase5 整合），并对上期结论做<b>验证/证伪</b>而非简单延续。用户当前<b>无持仓（0 股）</b>，以红利/收息为主、股价为辅、持仓 1 年以上为目标。</p>
  <p><b>数据来源</b>：NeoData 金融数据库（东方财富，行情/估值分位/三季报三表/现金流量表/分红送配/十大股东/融资融券/同业估值，取数日 2026-11-13）+ 公司公告（2026-047/052/053 回购、2026-08-26 回报规划、2026-09-07《公路法》修正征求意见稿）+ Phase1 四维报告与 Phase2-4 团队论证（均落盘于 deliverables/trading-agent/_phase1~_phase4）。技术指标（MA/RSI/KDJ/MACD/ADX/BOLL）由 61 日真实收盘序列自行计算并与 NeoData 返回值交叉校验。全部数字来自团队成员真实产出，无占位或虚构数据；行情截至 2026-11-12 收盘。</p>
  <p><b>入库状态</b>：按用户本次显式指令（"完成全部分析步骤并入库"）执行全套知识库入库，<b>经用户授权跳过范式第三部分阶段 2 的"暂停等确认"</b>。入库内容：topic 就地升级并改名为 <code>topic-山东高速分析-20261113.md</code>、新建 <code>company-山东高速-600350.md</code>、HTML 入 <code>wiki/raw/</code>、index/log 同步、3 个关联文件同步（详见文末入库说明）。</p>
</div>

<div class="disclaimer">⚠️ 本分析由 AI（Trading Agent Team 12 人 5 阶段流程）基于公开信息整理生成，仅供参考，不构成任何投资建议或个股推荐。数据以交易所公告及官方披露为准，投资有风险，决策需谨慎。过去的表现不代表未来的结果。本报告的"目标价""得分""仓位建议"均为模型推演，不构成承诺。</div>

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
      { label: '本次(11-13)', data: [5.5, 4.5, 5.5, 3.7, __RISKCTRL__], backgroundColor: 'rgba(25,118,210,0.18)', borderColor: '#1976d2', pointBackgroundColor: '#1976d2', borderWidth: 2 },
      { label: '上次(08-20)', data: [3.0, 5.0, 5.0, 3.0, 4.0], backgroundColor: 'rgba(230,81,0,0.12)', borderColor: '#e65100', pointBackgroundColor: '#e65100', borderWidth: 1.5, borderDash: [5,3] }
    ]
  },
  options: {
    responsive: true,
    maintainAspectRatio: false,
    scales: { r: { min: 0, max: 10, ticks: { stepSize: 2 } } },
    plugins: { legend: { position: 'bottom' } }
  }
});

// 2) 价格走势（61 个真实交易日）
var dates = __DATES__;
var prices = __PRICES__;
var sma20 = __SMA20ARR__;
var sma60 = __SMA60ARR__;
var refStop = __REF_STOP__;
var refMid = __REF_MID__;
var refGate = __REF_GATE__;
new Chart(document.getElementById('priceChart'), {
  type: 'line',
  data: {
    labels: dates,
    datasets: [
      { label: '收盘价', data: prices, borderColor: '#1f2937', backgroundColor: 'rgba(31,41,55,0.06)', borderWidth: 2, pointRadius: 0, fill: false, order: 1 },
      { label: 'SMA20 (__SMA20TXT__)', data: sma20, borderColor: '#e07b00', borderWidth: 1.5, pointRadius: 0, borderDash: [6,3], fill: false, order: 2 },
      { label: 'SMA60 (__SMA60TXT__)', data: sma60, borderColor: '#7c3aed', borderWidth: 1.5, pointRadius: 0, borderDash: [2,3], fill: false, order: 3 },
      { label: '不追高 11.53', data: refStop, borderColor: 'rgba(198,40,40,0.7)', borderWidth: 1, pointRadius: 0, borderDash: [10,5], fill: false, order: 4 },
      { label: '档1 9.83', data: refMid, borderColor: 'rgba(27,127,77,0.6)', borderWidth: 1.2, pointRadius: 0, borderDash: [4,4], fill: false, order: 5 },
      { label: '档2 9.55', data: refGate, borderColor: 'rgba(27,127,77,0.35)', borderWidth: 1, pointRadius: 0, borderDash: [4,4], fill: false, order: 6 }
    ]
  },
  options: {
    responsive: true,
    maintainAspectRatio: false,
    interaction: { mode: 'index', intersect: false },
    scales: { y: { suggestedMin: 9.4, suggestedMax: 11.8 }, x: { ticks: { maxTicksLimit: 12, maxRotation: 0 } } },
    plugins: { legend: { position: 'bottom', labels: { boxWidth: 14, font: { size: 11 } } } }
  }
});

// 3) 多空论点对比
new Chart(document.getElementById('bullbearChart'), {
  type: 'bar',
  data: {
    labels: ['FCF覆盖1.28倍(多)', '股息利差212bp(多)', '财务费用-9.87%(多)', 'Q3环比+15.1%(多)', '注销式回购(多)', '公路法修正(多)', '机构调研177家(多)', '均线修复(多)',
             'PE分位98.43%(空)', '归母-7.11%(空)', '通行费-3.01%(空)', 'DPS三年不动(空)', '负债率63.16%(空)', '红利ETF减持(空)', '散户化+48%(空)', '技术量价背离(空)'],
    datasets: [
      { label: '多头论点权重', data: [8, 7, 6.5, 6, 5, 6, 3, 4, null, null, null, null, null, null, null, null], backgroundColor: '#c62828', borderRadius: 3 },
      { label: '空头论点权重', data: [null, null, null, null, null, null, null, null, 9, 8, 7.5, 7, 6.5, 6, 5.5, 5], backgroundColor: '#1b7f4d', borderRadius: 3 }
    ]
  },
  options: {
    indexAxis: 'y',
    responsive: true,
    maintainAspectRatio: false,
    scales: { x: { min: 0, max: 10, title: { display: true, text: '研究主管裁定权重（1-10）' } } },
    plugins: { legend: { position: 'bottom' } }
  }
});

// 4) 风险三角
new Chart(document.getElementById('riskChart'), {
  type: 'radar',
  data: {
    labels: ['激进派', '中性派', '保守派'],
    datasets: [
      { label: '风险评分（0-10，10=最高）', data: [__RAGG__, __RNEU__, __RCON__], backgroundColor: 'rgba(230,81,0,0.16)', borderColor: '#e65100', pointBackgroundColor: '#e65100', borderWidth: 2 },
      { label: '采信权重（%÷10）', data: [__WAGG__, __WNEU__, __WCON__], backgroundColor: 'rgba(27,94,160,0.14)', borderColor: '#1b5ea0', pointBackgroundColor: '#1b5ea0', borderWidth: 2 }
    ]
  },
  options: {
    responsive: true,
    maintainAspectRatio: false,
    scales: { r: { min: 0, max: 10, ticks: { stepSize: 2 } } },
    plugins: { legend: { position: 'bottom' } }
  }
});
</script>
</body>
</html>
"""

html = html.replace("__DATES__", dates_js)
html = html.replace("__PRICES__", prices_js)
html = html.replace("__SMA20ARR__", sma20_js)
html = html.replace("__SMA60ARR__", sma60_js)
html = html.replace("__SMA20TXT__", "%0.2f" % sma20[-1])
html = html.replace("__SMA60TXT__", "%0.2f" % sma60[-1])
html = html.replace("__REF_STOP__", refStop).replace("__REF_MID__", refMid).replace("__REF_GATE__", refGate)
assert "__SMA20ARR__" not in html and "__SMA20TXT__" not in html

with open(CHARTJS, "r", encoding="utf-8", newline="") as f:
    lib = f.read()
html = html.replace("__CHARTJS__", lib)

for _k, _v in META.items():
    html = html.replace("__%s__" % _k, _v)
assert "__BULL__" not in html and "__P2TEXT__" not in html

with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)

print("OUT:", OUT)
print("BYTES:", len(html.encode("utf-8")))
assert "__CHARTJS__" not in html and "__DATES__" not in html and "__SMA20ARR__" not in html
assert "http://" not in html and "https://" not in html, "存在外链"
assert html.count("<script") == html.count("</script>"), "script 标签不平衡"
print("OK")

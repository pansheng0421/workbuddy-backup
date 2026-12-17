# -*- coding: utf-8 -*-
import json, os

BASE = r"D:/PS_wb/.workbuddy/workbuddy-backup"
CHARTJS = r"D:/PS_wb/.workbuddy/_chartjs_lib.txt"
OUT = os.path.join(BASE, "deliverables", "trading-agent", "洪城环境分析-2026-11-05.html")

# ---- 60日收盘价（正序 2026-08-05 ~ 2026-11-04，前复权，westock kline）----
prices = [8.95,8.93,8.90,8.99,9.03,8.96,8.93,8.88,8.86,8.84,8.91,8.90,8.83,8.91,8.93,9.04,8.95,9.00,8.88,8.96,8.93,8.98,8.92,8.89,8.93,8.96,8.96,8.98,9.14,9.09,9.06,8.91,8.95,8.88,8.83,8.84,8.76,8.70,8.73,8.81,8.89,8.92,9.08,8.98,9.15,8.97,8.99,9.02,8.96,8.76,8.55,8.49,8.69,8.66,8.66,8.73,8.68,8.71,8.80,8.73]
dates = ["08-05","08-06","08-07","08-10","08-11","08-12","08-13","08-14","08-17","08-18","08-19","08-20","08-21","08-24","08-25","08-26","08-27","08-28","08-31","09-01","09-02","09-03","09-04","09-07","09-08","09-09","09-10","09-11","09-14","09-15","09-16","09-17","09-18","09-21","09-22","09-23","09-24","09-28","09-29","09-30","10-08","10-09","10-12","10-13","10-14","10-15","10-16","10-19","10-20","10-21","10-22","10-23","10-26","10-27","10-28","10-29","10-30","11-02","11-03","11-04"]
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

# 复算校验
assert abs(sma20[-1] - 8.821) < 0.02, sma20[-1]  # MA20 8.821
assert abs(sma60[-1] - 8.8875) < 0.02, sma60[-1]  # MA60 8.8875

n = len(prices)
refSL = js_arr([8.38] * n)   # 确认止损
refHH = js_arr([8.15] * n)   # 盘中硬止损
refS1 = js_arr([9.02] * n)   # 减仓区下沿
refS2 = js_arr([9.42] * n)   # 减仓区上沿

html = u"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>洪城环境(600461) 再次覆盖分析报告 - 2026-11-05</title>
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
  .kv { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin: 10px 0; }
  .kv div { background: #f8f9fb; border: 1px solid #e5e7eb; border-radius: 8px; padding: 10px 12px; font-size: 13px; }
  .kv b { display: block; font-size: 16px; margin-top: 2px; }
  .disclaimer { color: var(--muted); font-size: 12.5px; padding: 16px 4px; border-top: 1px solid #e5e7eb; margin-top: 26px; }
  .tag-recheck { background: #fff3e0; color: #b26a00; border-radius: 6px; padding: 2px 8px; font-size: 12px; font-weight: 700; }
  .l1fail { background: #fdecea; color: #b3261e; border-radius: 6px; padding: 2px 8px; font-size: 12px; font-weight: 700; }
</style>
</head>
<body>

<div class="decision-card">
  <h1>HOLD · 持有不增不减</h1>
  <div class="sub">洪城环境（600461.SH）再次覆盖分析报告 · 2026-11-05 · Trading Agent Team 12人5阶段 <span class="tag-recheck">再次覆盖 · 由上次 BUY 降级</span></div>
  <div class="badges">
    <span class="badge">信心水平：65%（中高）</span>
    <span class="badge">风险等级：中高</span>
    <span class="badge">决策链：Phase2 HOLD(6.8:7.5) → Phase3 HOLD → Phase4 HOLD</span>
    <span class="badge">现价 8.73 元（2026-11-04 收盘）</span>
  </div>
  <div class="grid">
    <div class="grid-item"><div class="k">持仓（维持）</div><div class="v">1500股@8.664</div></div>
    <div class="grid-item"><div class="k">确认止损 / 硬止损</div><div class="v">8.38 / 8.15</div></div>
    <div class="grid-item"><div class="k">减仓区 S1 / S2</div><div class="v">9.02-9.11 / 9.42-9.50</div></div>
    <div class="grid-item"><div class="k">仓位上限（13%→）</div><div class="v">8%</div></div>
  </div>
</div>

<div class="chart-card">
  <h2>与上次分析对比（2026-09-23 → 2026-11-05）</h2>
  <table>
    <tr><th>维度</th><th>上次(09-23)</th><th>本次(11-05)</th><th>变化</th></tr>
    <tr><td>决策</td><td>🟢 BUY 分批建仓</td><td>🟡 HOLD 持有</td><td>↓ 降级</td></tr>
    <tr><td>多头得分</td><td>7.4</td><td>6.8（bull原始7.6）</td><td>-0.6</td></tr>
    <tr><td>空头得分</td><td>7.1</td><td>7.5（bear原始7.4）</td><td>+0.4</td></tr>
    <tr><td>技术面</td><td>4/10</td><td>5/10</td><td>+1</td></tr>
    <tr><td>基本面</td><td>7/10</td><td>6.5/10</td><td>-0.5</td></tr>
    <tr><td>新闻面</td><td>7/10</td><td>7.5/10</td><td>+0.5</td></tr>
    <tr><td>情绪面</td><td>6/10</td><td>5/10</td><td>-1</td></tr>
    <tr><td>现价</td><td>8.83</td><td>8.73</td><td>-1.1%</td></tr>
    <tr><td>PB / 股息率TTM</td><td>1.17 / 5.16-5.29%</td><td>1.13 / 5.09%</td><td>微降</td></tr>
    <tr><td>ROE-TTM</td><td>11.67%</td><td>10.97%</td><td>-0.7pct</td></tr>
    <tr><td>归母增速(前三季)</td><td>H1 -4.5%</td><td>-4.65%（单季-4.97%）</td><td>未收敛</td></tr>
    <tr><td>FCF覆盖分红</td><td>1.56x</td><td>约1.66x（预估）</td><td>改善</td></tr>
  </table>
  <div class="note">🔴 <b>关键数据变化</b>：①上次预设验证点「Q3归母降幅收敛至-3%以内」<b>未达成</b>（实际-4.65%）；②洪城转债 11/20 到期兑付摘牌，摊薄压力彻底解除；③10Y国债 1.74%→1.611% 续降；④股东户数 17429→21467（+23.2%）筹码转分散；⑤污水结算价 0.93→1.38元/吨已落地。</div>
</div>

<div class="chart-card">
  <h2>五维综合评分雷达</h2>
  <div class="note">0-10 分统一标尺；「风险面」以风险可控性表示（风险中高 → 可控性 5.5）。蓝色=本次，橙色=上次（2026-09-23）。</div>
  <canvas id="radarChart" height="115"></canvas>
</div>

<div class="chart-card">
  <h2>近 60 个交易日价格走势（2026-08-05 ~ 11-04，前复权）</h2>
  <div class="note">60日收盘区间 8.40-9.15；叠加 SMA20/SMA60；参考线=确认止损8.38（绿）、盘中硬止损8.15（深绿）、减仓区9.02/9.42（红）。现价8.73被MA20(8.821)/MA60(8.8875)压制，KDJ J=82.7短线超买。</div>
  <canvas id="priceChart" height="100"></canvas>
</div>

<div class="chart-card">
  <h2>多空论点对比（研究主管裁定权重 1-10）</h2>
  <div class="note">多头总分 6.8 vs 空头 7.5 —— 天平向空头倾斜。多头胜在FCF质变(8)+调价落地(7)；空头胜在归母未收敛(9)+应收滚雪球(8)+DPS转负(8)。</div>
  <canvas id="bullbearChart" height="150"></canvas>
</div>

<div class="chart-card">
  <h2>三方风险评估三角（风险主管裁决）</h2>
  <div class="note">统一审慎度标尺（0=最激进，10=最审慎）；采信权重：中性50%/保守35%/激进15%。统一均值≈5.67，加权有效审慎度6.25（中性偏保守）。</div>
  <canvas id="riskChart" height="115"></canvas>
</div>

<div class="chart-card">
  <h2>收息达标分级检查（L1-L5）</h2>
  <table>
    <tr><th>级别</th><th>判定条件</th><th>实测值</th><th>结果</th></tr>
    <tr><td>L1 初步达标</td><td>①成本 C &lt; 52周低点 ②年分红 ≥ 买1手</td><td>C=8.664 vs L52=8.40；年分红≈700元 vs 1手≈873元</td><td>✗ 两条均未达标</td></tr>
    <tr><td>L2 规模成型</td><td>①C&lt;L52 ②市值V≥25万</td><td>V=1.31万</td><td>✗ 未达标</td></tr>
    <tr><td>L3 永久吃息</td><td>分红稳定性5条 + 年分红≥2.5万</td><td>年分红≈700元</td><td>✗ 未达标</td></tr>
    <tr><td>L4 / L5</td><td>组合层</td><td>—</td><td>—</td></tr>
  </table>
  <div class="note"><span class="l1fail">未达 L1</span> 根本原因：<b>建仓成本 8.664 高于 52 周最低收盘价 8.40</b>，无「成本安全垫」，故不具「越跌越买」的收息安全边际——加仓须走严格「价格+年报」双确认，而非逢低加仓。此结论与 HOLD（不加仓）决策自洽。实际收息率按成本：DPS不转负≈5.39%，DPS转负至0.44≈5.08%。</div>
</div>

<div class="chart-card">
  <h2>四维分析摘要（本期/上期/变化）</h2>
  <details open><summary>技术面 5/10（上期4）· 短线修复、中长期空头未破</summary>
    <p>MA5(8.73)/MA10(8.67)金叉、价格站上，但低于MA20(8.821)/MA60(8.8875)/MA120(9.0748)/MA250(9.1529)全线压制；MACD零轴下刚金叉(弱势)；KDJ J=82.7高位透支；RSI 46-49中性；BOLL带宽扩张至8.05%。52周低8.40反弹至8.73(+3.93%)属跌深反弹。资金5/10/20日净流入+405万/+3371万/+4269万，但11/4单日转流出-1505万。支撑8.67/8.47/8.40/8.29；阻力8.821/8.8875/9.15/9.40。</p>
  </details>
  <details open><summary>基本面 6.5/10（上期7）· FCF质变延续、盈利未收敛</summary>
    <p><b>归母降幅未收敛</b>：前三季-4.65%、单季-4.97%（预设「收敛至-3%」FAIL）；营收-8.21%连续收缩；扣非-6.39%更深。但<b>FCF质变延续加速</b>：前三季FCF 4.05亿(+25.8%，capex收缩-18.29%驱动)、全年预估覆盖分红1.66x(高于25年1.56x)；收现比92.23%(+4.59pct)；负债率53.82%续降；Q3毛利率41.27%(+3.16pct)。风险：应收36.73亿(+17.09%)、2-3年账龄+172%、工程款计提28%、DPS增速+1.3%→+0.6%→-6%转负。</p>
  </details>
  <details open><summary>新闻面 7.5/10（上期7）· 政策明牌+转债利空出清+利率下行</summary>
    <p>11/4五部门《全面节约战略行动方案》首次正式点名「优化居民阶梯水价、非居民超定额累进加价」；污水结算价0.93→1.38元/吨已落地(无需听证)；洪城转债11/20到期兑付摘牌、摊薄压力彻底解除；10Y国债1.74%→1.611%续降，股息率TTM 5.12%较国债溢价约3.5pct。但南昌水价立项仍未落地、券商目标价下修11.13→10.67。</p>
  </details>
  <details open><summary>情绪面 5/10（上期6）· 筹码派发、外资独多</summary>
    <p>股东户数17429→21467(+23.2%)筹码从集中转分散；主力11/4净流出1505万、散户接盘；红利ETF分化(华泰柏瑞-170万股、易方达+110万股)；但北向连续增持983万股(+2869万)、机构100%买入(目标10.67仍+21%)、融资余额+19.5%至6893万、国资43.79%稳定。</p>
  </details>
</div>

<div class="chart-card">
  <h2>多空辩论与风险评估结论</h2>
  <details open><summary>Phase 2 多空辩论（研究主管：多头6.8 : 空头7.5 → HOLD）</summary>
    <p><b>多头核心</b>：FCF质变验证增强(8)——前三季FCF 4.05亿(+25.8%)、全年覆盖1.66x，回答「分红可持续」；调价催化剂升级(7)——污水结算价+48%落地+五部门点名阶梯水价。<b>空头核心</b>：归母降幅未收敛(9)——单季-4.97%恶化，证伪上次BUY验证点；应收滚雪球(8)——36.73亿+17%、2-3年账龄+172%、信用减值已成利润下滑主因；DPS转负(8)——+1.3%→+0.6%→-6%，「5.09%是后视镜、前瞻股息率缩水」。<b>裁决</b>：分红可持续被多头证实，但「股息率真实且可持续增长」被空头证伪，核心验证点失败 → BUY逻辑客观失效，但不构成卖出 → HOLD（持有收息、暂停加仓、等年报）。</p>
  </details>
  <details open><summary>Phase 4 三方风险辩论与最终决策（风险主管：HOLD·信心65%）</summary>
    <p><b>激进派</b>(审慎度3.0，采信15%)：主张逢低加仓BUY上限10%——污水结算价+48%落地+10Y国债1.611%未反转，错失成本8-14pct。<b>中性派</b>(审慎度6.0，采信50%)：支持HOLD+三处加固(加仓双确认/确认止损/减仓区提款)，框架=高票息+劣化信用的类债券资产。<b>保守派</b>(审慎度8.0，采信35%)：主张主动降仓至≤4%——DPS转负后利率锚下移7.98/7.32(跌破8.40止损)，三颗尾雷=信用减值暴雷/利率弹簧/筹码派发。<b>终裁</b>：HOLD，采纳中性派三处加固+保守派尾雷识别+激进派两项事实；否决激进派逢低加仓(接飞刀)与保守派降仓(0.79%极轻仓无意义)。</p>
  </details>
</div>

<div class="chart-card">
  <h2>最终操作框架（风险主管终裁 · 全部日收盘价判定）</h2>
  <table>
    <tr><th>类型</th><th>价位</th><th>操作</th></tr>
    <tr><td>主操作</td><td>8.73（现价）</td><td><b>持有 1500 股不增不减</b>，继续收息（年收息约700元）</td></tr>
    <tr><td>确认止损</td><td>连续两日收盘 &lt;8.38</td><td>减半 750 股；随后3日不收回→清仓</td></tr>
    <tr><td>盘中硬止损</td><td>8.15 破位</td><td>立即清仓（对应利率锚下移7.98/7.32缓冲带）</td></tr>
    <tr><td>减仓区 S1</td><td>9.02-9.11</td><td>减 1/3（1500→1000股，锁定浮盈）</td></tr>
    <tr><td>减仓区 S2</td><td>9.42-9.50</td><td>再减 1/3（1000→500股，剩底仓变「免费看涨期权」）</td></tr>
    <tr><td>加仓再评估</td><td>8.40-8.60</td><td>仅「年报三项验证通过」后启动，单批2-3%、上限8%</td></tr>
  </table>
  <div class="note"><b>加仓双确认（年报三项，两条不满足不加）</b>：①DPS下调≤10%且一次性；②应收2-3年账龄环比不再加速；③FCF覆盖&gt;1.3x。<b>减仓区当提款机而非逃命</b>：把「利率交易」利润落袋，底仓变免费看涨期权。事件仓2%与右侧加仓均已取消。</div>
</div>

<div class="chart-card">
  <h2>核心四个问题（再次覆盖必答）</h2>
  <details open><summary>1️⃣ 长线是否继续持有？加减仓建议？</summary>
    <p><b>HOLD（由上次 BUY 降级）——继续持有、暂停加仓、不减仓</b>。根源：上次BUY的核心验证点「Q3归母降幅收敛至-3%」失败（实际-4.65%），加仓逻辑客观失效；但分红可持续（FCF覆盖1.66x）未破坏、现价贴52周低、PB1.13低分位，底部卖出是负EV。原仓1500股@8.664持有收息，止损8.38/8.15，减仓区9.02-9.11/9.42-9.50分批落袋，年报验证后再评估8.40-8.60轻仓加回。</p>
  </details>
  <details open><summary>2️⃣ 短线是否存在机会？</summary>
    <p><b>中性偏多但已现超买，不建议追涨</b>。8.73距MA20(8.821)仅+1%、上方压力密集，KDJ J=82.7透支、11/4量价背离(放量但主力流出)。博反弹最佳窗口8.40-8.55已过。盈亏比≈1:1(上行+3~4.4% vs 下行-3.8%)，不满足2:1门槛。结论：<b>持有者以减仓区提款替代短线博弈，空仓者等年报验证</b>。</p>
  </details>
  <details open><summary>3️⃣ 距上次分析至今的重大变化？</summary>
    <p><b>利好</b>：①污水结算价0.93→1.38元/吨(+48%)落地；②洪城转债11/20到期兑付摘牌、摊薄压力解除；③10Y国债1.74%→1.611%续降；④11/4五部门《全面节约战略》点名阶梯水价；⑤FCF前三季+25.8%、覆盖1.66x。<b>利空</b>：①Q3归母-4.65%未收敛(单季-4.97%)；②应收36.73亿+17%、2-3年账龄+172%；③DPS转负-6%；④股东户数+23.2%筹码派发；⑤券商目标价下修11.13→10.67。🔴 <b>数据修正</b>：上次「52周低8.20/硬止损8.20」→本次实际52周低8.40，止损体系整体上移。</p>
  </details>
  <details open><summary>4️⃣ 下次分析时间建议？</summary>
    <p><b>常规节点</b>：2027年3-4月2026年报披露后（DPS≥0.467且派息率≥50%底线判定）。<b>触发式</b>：①收盘有效跌破8.38/8.15破位；②减仓区9.02/9.42触及；③年报DPS实质下调或全年归母&lt;-5%。<b>定期跟踪</b>：每2周查股东户数/主力资金/应收增速；每周查10Y国债。最早可分析日期：约2026-12月中（若年报预披露或调价立项落地）。</p>
  </details>
</div>

<div class="chart-card">
  <h2>关键催化剂与风险事件</h2>
  <table>
    <tr><th>时点</th><th>事件</th><th>方向</th><th>应对</th></tr>
    <tr><td>11/20</td><td>洪城转债到期兑付摘牌 + 董事会换届股东会</td><td class="pos">利好</td><td>摊薄出清，跟踪转股余额</td></tr>
    <tr><td>2027年3-4月</td><td>2026年报：DPS≥0.467且派息率≥50%底线</td><td class="pos">验证</td><td>达标→续持；DPS实质下调→清仓</td></tr>
    <tr><td>持续</td><td>南昌水价/污水费调价立项文件</td><td class="pos">催化</td><td>落地→估值+情绪强催化</td></tr>
    <tr><td>持续</td><td>应收36.73亿+17%、2-3年账龄+172%</td><td class="neg">风险</td><td>信用减值集中计提→利润-8%~-10%</td></tr>
    <tr><td>持续</td><td>10Y国债1.611%（利率弹簧）</td><td class="neg">风险</td><td>低位+50bp反抽→红利利差踩踏</td></tr>
    <tr><td>持续</td><td>股东户数+23.2%筹码派发</td><td class="neg">风险</td><td>反弹9.0+遇解套盘压制</td></tr>
  </table>
</div>

<div class="chart-card">
  <h2>再次覆盖说明与数据来源</h2>
  <p>本报告为洪城环境<b>再次覆盖</b>（首次分析 2026-09-23），距上次43天，命中上次预设「10月底三季报」节点。用户持仓<b>1500股@8.664(占总仓0.79%)</b>，已从上次0股建仓。<b>数据来源</b>：腾讯自选股 westock 结构化数据库（行情/财报三张表/技术指标/资金/股东/分红/一致预期）+ 券商三季报点评（长江/东吴/华泰/广发）。全部数字来自 Phase 1-4 团队成员真实产出，无占位或虚构数据。技术面数据截至 2026-11-04 收盘。<b>知识库入库暂缓</b>：按分析范式，待用户阅读确认后再执行入库。</p>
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
      { label: '本次(11-05)', data: [5, 6.5, 7.5, 5, 5.5], backgroundColor: 'rgba(25,118,210,0.18)', borderColor: '#1976d2', pointBackgroundColor: '#1976d2', borderWidth: 2 },
      { label: '上次(09-23)', data: [4, 7, 7, 6, 6], backgroundColor: 'rgba(230,81,0,0.12)', borderColor: '#e65100', pointBackgroundColor: '#e65100', borderWidth: 1.5, borderDash: [5,3] }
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
var refSL = __REF_SL__;
var refHH = __REF_HH__;
var refS1 = __REF_S1__;
var refS2 = __REF_S2__;
new Chart(document.getElementById('priceChart'), {
  type: 'line',
  data: {
    labels: dates,
    datasets: [
      { label: '收盘价', data: prices, borderColor: '#1f2937', backgroundColor: 'rgba(31,41,55,0.06)', borderWidth: 2, pointRadius: 0, fill: false, order: 1 },
      { label: 'SMA20 (8.821)', data: sma20, borderColor: '#e07b00', borderWidth: 1.5, pointRadius: 0, borderDash: [6,3], fill: false, order: 2 },
      { label: 'SMA60 (8.888)', data: sma60, borderColor: '#7c3aed', borderWidth: 1.5, pointRadius: 0, borderDash: [2,3], fill: false, order: 3 },
      { label: '减仓 9.02', data: refS1, borderColor: 'rgba(198,40,40,0.7)', borderWidth: 1, pointRadius: 0, borderDash: [10,5], fill: false, order: 4 },
      { label: '减仓 9.42', data: refS2, borderColor: 'rgba(198,40,40,0.4)', borderWidth: 1, pointRadius: 0, borderDash: [10,5], fill: false, order: 5 },
      { label: '确认止损 8.38', data: refSL, borderColor: 'rgba(27,127,77,0.85)', borderWidth: 1.2, pointRadius: 0, borderDash: [4,4], fill: false, order: 6 },
      { label: '硬止损 8.15', data: refHH, borderColor: 'rgba(27,127,77,0.4)', borderWidth: 1, pointRadius: 0, borderDash: [4,4], fill: false, order: 7 }
    ]
  },
  options: {
    responsive: true,
    interaction: { mode: 'index', intersect: false },
    scales: { y: { suggestedMin: 7.9, suggestedMax: 9.6 }, x: { ticks: { maxTicksLimit: 12, maxRotation: 0 } } },
    plugins: { legend: { position: 'bottom', labels: { boxWidth: 14, font: { size: 11 } } } }
  }
});

// 3) 多空论点对比
new Chart(document.getElementById('bullbearChart'), {
  type: 'bar',
  data: {
    labels: ['FCF质变(多)', '调价落地(多)', '股息真实/估值修复(多)', '转债摘牌(多)',
             '归母未收敛(空)', '应收滚雪球(空)', 'DPS转负(空)', '筹码派发(空)', '价值陷阱(空)', '技术非底(空)'],
    datasets: [
      { label: '多头论点权重', data: [8, 7, 5, 5, null, null, null, null, null, null], backgroundColor: '#c62828', borderRadius: 3 },
      { label: '空头论点权重', data: [null, null, null, null, 9, 8, 8, 6, 6, 5], backgroundColor: '#1b7f4d', borderRadius: 3 }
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
      { label: '审慎度（统一标尺 0-10）', data: [3.0, 6.0, 8.0], backgroundColor: 'rgba(230,81,0,0.16)', borderColor: '#e65100', pointBackgroundColor: '#e65100', borderWidth: 2 },
      { label: '最终采信权重（%÷10）', data: [1.5, 5.0, 3.5], backgroundColor: 'rgba(27,94,160,0.14)', borderColor: '#1b5ea0', pointBackgroundColor: '#1b5ea0', borderWidth: 2 }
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
html = html.replace("__REF_SL__", refSL)
html = html.replace("__REF_HH__", refHH)
html = html.replace("__REF_S1__", refS1)
html = html.replace("__REF_S2__", refS2)

# 内联 Chart.js（newline='' 读保持原样，替换占位符）
with open(CHARTJS, "r", encoding="utf-8", newline="") as f:
    lib = f.read()
html = html.replace("__CHARTJS__", lib)

# 写文件（newline='\n' 避免 CRLF 污染 JS）
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)

print("OUT:", OUT)
print("BYTES:", len(html.encode("utf-8")))
# 自包含校验
assert "__CHARTJS__" not in html and "__DATES__" not in html
assert "http://" not in html and "https://" not in html, "存在外链"
assert html.count("<script") == html.count("</script>"), "script 标签不平衡"
assert "Chart.js" in lib or lib.startswith("<script>"), "Chart.js 未内联"
print("自包含校验通过：0外链，script标签平衡，Chart.js已内联")

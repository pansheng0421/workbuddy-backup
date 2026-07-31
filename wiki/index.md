# Wiki 索引

> 总页面数: 17 | 最后更新: 2026-07-28
> 知识库根目录: `~/.workbuddy/wiki-knowledge/`

---

## 按类型

### 主题 / 综述 (7)
- [[topics/topic-high-dividend-soe]] — ⭐ 高股息国企十年分红分析（117只全覆盖，全部累计口径，主入口，含行业分组、选股维度、数据质量标注）
- [[topics/topic-holdings-watchlist]] — 🔭 持仓重点观察（20标的实际持仓：18股票+2基金，含分类标签🟢收息养老/🔵红利网格/📊基金网格/🔴计划退出、成本价/盈亏/仓位配比、退出计划）
- [[topics/topic-trading-strategy]] — 📋 交易策略总结（选股+持仓分类+执行(红利网格+基金固定网格)+风控+跟踪全链条，含网格参数、定投规则、退出计划）
- [[topics/topic-2026-dividend-tracker]] — 2026年87家A股公司分红跟踪（当年度实施记录，是117只的子集）
- [[topics/topic-shenhua-cgn-analysis-20260722]] — 📊 中国神华+中国广核投资分析（12位AI分析师协作，5阶段全流程：四维评分→多空辩论→交易执行→风险评估→最终报告，含定增解禁风险发现）
- [[topics/topic-telecom-analysis-20260728]] — 📡 **中国电信+中国移动联合投资分析**（12位AI分析师协作，5阶段全流程，双方均判SELL：电信Q1-17%为致命伤→卖出85%，移动筹码分散+主力出逃→卖出75%保留25%底仓）
- [[topics/topic-xingye-analysis-20260728]] — 🏦 **兴业银行投资分析**（12位AI分析师协作，5阶段全流程，HOLD偏空：股东户数+46.3%证伪吸筹+ROE下滑构成价值陷阱，但PB 0.48x底线+Q2窗口不支持清仓，三层仓位分批减持）

### 概念 (3)
- [[concepts/concept-stock-dividend]] — 股票分红基础术语（派息、送转股、除权除息、决案、前复权股息等）
- [[concepts/concept-dividend-grid-strategy]] — 红利网格交易策略（11只标的、0.0218网格参数、买卖挂单逻辑）
- [[concepts/concept-ah-premium]] — AH溢价分析（42只两地上市国企、溢价率、港股市值占比）

### 实体 (5)
- [[entities/company-shenhua-601088]] — 中国神华（601088.SH）：A股煤炭龙头，央企，4.24%股息率，HOLD减仓至300股底仓，⚠️定增18.2亿股9-10月解禁
- [[entities/company-cgn-003816]] — 中国广核（003816.SZ）：A股核电龙头，央企，2.12%股息率+FCF-24亿，SELL清仓退出
- [[entities/company-chinatelecom-601728]] — 中国电信（601728.SH）：A股运营商老三，4.44%股息率，🔴SELL 85%：Q1-17%硬数据+天翼云失速+高管被查
- [[entities/company-chinamobile-600941]] — 中国移动（600941.SH）：A股运营商龙头，4.98%股息率+智算92.5EFLOPS，🔴SELL 75%：筹码分散+主力出逃，保留25%底仓吃股息
- [[entities/company-xingye-601166]] — 兴业银行（601166.SH）：A股股份制银行，5.83%股息率+PB 0.48x，🟡HOLD偏空：股东户数+46.3%派发进行中+ROE下滑价值陷阱，三层仓位分批减持

## 原始资料 (raw/)

| 文件 | 说明 | 入库日期 |
|---|---|---|
| [[raw/ha-stock-analysis-20260713.xlsx]] | 高股息国企分析Excel（7个Sheet：交易费率、网格策略、激进策略、总表117只、历年股息表1112行、AH溢价42只），雪球导出 | 2026-07-18 |
| [[raw/dividend-2026-report-20260718.md]] | 87家公司2026年分红记录汇总报告（Markdown） | 2026-07-18 |
| [[raw/dividend-2026-report-20260718.csv]] | 同上数据，CSV格式（99行，可导入Excel） | 2026-07-18 |
| [[raw/dividend-history-28stocks-batch1-20260719.txt]] | 28只补全标的十年分红记录第1批（腾讯自选股） | 2026-07-19 |
| [[raw/dividend-history-28stocks-batch2-20260719.txt]] | 28只补全标的十年分红记录第2批 | 2026-07-19 |
| [[raw/quote-28stocks-batch1-20260719.txt]] | 28只补全标的实时行情第1批 | 2026-07-19 |
| [[raw/quote-28stocks-batch2-20260719.txt]] | 28只补全标的实时行情第2批 | 2026-07-19 |
| [[raw/dividend-calc-28stocks-20260719.json]] | 28只补全标的股息率计算结果（JSON） | 2026-07-19 |
| [[raw/dividend-history-2newstocks-20260719.txt]] | 中国移动+中国电信十年分红记录（半年派息制，新增标的） | 2026-07-19 |
| [[raw/quote-2newstocks-20260719.txt]] | 中国移动+中国电信实时行情 | 2026-07-19 |
| [[raw/dividend-calc-2newstocks-20260719.json]] | 中国移动+中国电信股息率计算结果（JSON） | 2026-07-19 |
| [[raw/holdings-actual-20260721.csv]] | **券商导出的实际持仓数据**（20标的：18股票+2基金，含成本价/盈亏/市值/仓位占比） | 2026-07-21 |
| [[raw/shenhua-cgn-analysis-20260722.md]] | 中国神华+中国广核投资分析报告（Markdown，12位AI分析师协作完成，含四维评分/多空辩论/交易执行/风险评估全流程） | 2026-07-22 |
| [[raw/shenhua-cgn-analysis-20260722.html]] | 同上分析的自包含HTML富媒体报告（含Chart.js交互图表：决策卡片/雷达图/走势图/多空对比/风险三角图） | 2026-07-22 |
| [[raw/sh601728-analysis-2026-07-28.html]] | **中国电信(601728)投资分析报告**（自包含HTML，5个交互图表：决策卡片/五维雷达/60日走势/多空对比/三方风险三角），12位AI分析师协作，结论SELL 85% | 2026-07-28 |
| [[raw/sh600941-analysis-2026-07-28.html]] | **中国移动(600941)投资分析报告**（自包含HTML，5个交互图表：决策卡片/五维雷达/60日走势/多空对比/三方风险三角），12位AI分析师协作，结论SELL 75% | 2026-07-28 |
| [[raw/sh601166-analysis-2026-07-28.html]] | **兴业银行(601166)投资分析报告**（自包含HTML，4个纯内联SVG图表：五维雷达/60日走势+均线/多空对比/三方风险），12位AI分析师协作，结论HOLD偏空 | 2026-07-28 |

## 配置文件
- [[WIKI-SCHEMA]] — 知识库规则配置（目录结构、页面模板、工作流）

## 使用指引

### 查询入口
- **选股/筛股**：从 [[topics/topic-high-dividend-soe]] 入手，按十年股息率排序、行业分组筛选
- **持仓跟踪**：从 [[topics/topic-holdings-watchlist]] 入手，查看20标的实际持仓明细（成本价/盈亏/仓位配比）、累计息率、连续分红、风险标注
- **查个股分析**：从 [[topics/topic-shenhua-cgn-analysis-20260722]]（神华+广核）、[[topics/topic-telecom-analysis-20260728]]（电信+移动）或 [[topics/topic-xingye-analysis-20260728]]（兴业银行）入手
- **策略总览**：从 [[topics/topic-trading-strategy]] 入手，查看选股+持仓+执行+风控+跟踪全链条
- **查当年度分红**：从 [[topics/topic-2026-dividend-tracker]] 入手，查看除息日和实施状态
- **理解策略**：参考 [[concepts/concept-dividend-grid-strategy]] 的网格参数和逻辑
- **跨市场比较**：参考 [[concepts/concept-ah-premium]] 的AH溢价数据
- **理解术语**：参考 [[concepts/concept-stock-dividend]]

### 更新数据
- 十年总表更新：见 [[topics/topic-high-dividend-soe]] 底部「如何更新本数据」
- 当年度分红更新：见 [[topics/topic-2026-dividend-tracker]] 底部「如何更新本数据」
- 新增资料：放入 `raw/` 后通知 LLM 执行 ingest

### 知识库结构图

```
topic-high-dividend-soe (主入口) ──┬── concept-stock-dividend (术语)
                                   ├── concept-dividend-grid-strategy (网格策略)
                                   ├── concept-ah-premium (AH溢价)
                                   ├── topic-2026-dividend-tracker (当年度跟踪)
                                   ├── topic-holdings-watchlist (持仓观察 🔭)
                                   ├── topic-trading-strategy (策略总结 📋)
                                   ├── topic-shenhua-cgn-analysis-20260722 (个股分析 📊) ──┬── entity/company-shenhua-601088
                                   │                                                          └── entity/company-cgn-003816
                                   └── topic-telecom-analysis-20260728 (运营商分析 📡) ──┬── entity/company-chinatelecom-601728
                                                                                         └── entity/company-chinamobile-600941
                                   └── topic-xingye-analysis-20260728 (银行个股分析 🏦) ──┬── entity/company-xingye-601166
                                                                                           └── concept-dividend-grid-strategy
```

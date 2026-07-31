# Wiki Schema — 知识库规则配置

> 本文件定义知识库的目录结构、页面规范和工作流。用户与 LLM 共同维护，随领域演进。
> **最后更新**: 2026-07-18

---

## 一、目录结构

```
~/.workbuddy/wiki-knowledge/
├── raw/                    # 第一层：原始资料（只读，用户投放/LLM复制）
│   ├── assets/             # 下载的图片等附件
│   ├── *.md / *.csv / *.pdf
├── wiki/                   # 第二层：LLM 编译维护的知识层
│   ├── index.md            # 内容目录索引
│   ├── log.md              # 变更时间线日志
│   ├── entities/           # 实体页面（人物、公司、产品）
│   ├── concepts/           # 概念页面（理论、术语、方法论）
│   └── topics/             # 主题综述页面（汇总、对比、分析）
└── WIKI-SCHEMA.md          # 第三层：本文件
```

## 二、页面命名规范

- 使用 `kebab-case`，全小写，单词用连字符分隔
- 实体页前缀：`person-`、`company-`、`product-`
- 概念页前缀：`concept-`、`method-`
- 主题页前缀：`topic-`、`comparison-`
- 原始资料文件名应包含日期或版本，如 `dividend-2026-report-20260718.md`

## 三、页面模板（Frontmatter 格式）

```markdown
---
title: 页面标题
type: entity | concept | topic | comparison | source-summary
created: YYYY-MM-DD
updated: YYYY-MM-DD
sources: [raw 文件名列表]
tags: [相关标签]
---

# 页面标题

正文内容。使用 [[wiki-links]] 进行交叉引用。

## See Also
- [[related-page-1]]
- [[related-page-2]]
```

## 四、交叉引用规则

- 链接格式：`[[相对路径]]`，如 `[[topics/topic-2026-dividend-tracker]]`、`[[raw/dividend-2026-report-20260718.md]]`
- 引用原始资料时给出文件名和引用说明
- 双向链接：在页面 A 引用 B 后，尽量在 B 中也回链 A

## 五、工作流

### Ingest（灌入资料）
1. 将原始资料放入 `raw/`（只读，永不修改）
2. LLM 读取并提取关键信息，撰写结构化摘要
3. 创建/更新实体页、概念页、主题页
4. 建立双向 `[[wiki-link]]` 交叉引用
5. 标注矛盾：用 `> ⚠️ 矛盾标注` 引用块
6. 更新 `index.md` 和 `log.md`

### Query（查询）
1. 读取 `index.md` 定位相关页面
2. 综合多个页面内容作答，标注来源
3. 有价值的新洞察主动提议归档为新页面

### Lint（健康巡检）
- 检查矛盾结论、过时信息、孤立页面、缺失引用
- 主动提出探索方向

## 六、质量标准

- **Never Hallucinate**：内容必须来源于 `raw/` 或明确标注的 AI 推理
- **Always Cite**：每个知识点标注来源 `[[raw/xxx]]`
- **Mark Conflicts**：不同来源说法不一致时用 `⚠️` 标记
- **Incremental Updates**：更新保留历史，追加新内容，记录变更

## 七、当前领域

本知识库当前聚焦：**A股上市公司分红跟踪**（2026年度）。
- 主入口：[[topics/topic-2026-dividend-tracker]]
- 术语参考：[[concepts/concept-stock-dividend]]
- 数据工具：腾讯自选股 westock-data（`dividend list` 命令）

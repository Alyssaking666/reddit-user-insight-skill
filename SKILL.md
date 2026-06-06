---
name: reddit-user-insight-v3
description: Reddit用户洞察分析工具v3.0，包含两种分析场景（已知品牌分析、品类切入分析）的完整SOP，细化的情感分析规则，自动化脚本，以及推广/运营/内容策略模块。适用于品牌声量监测、用户痛点挖掘、竞品分析、内容策略制定及危机公关。
---

# Reddit 用户洞察分析 SKILL v3.0 (实操落地增强版)

本SKILL将Reddit用户洞察拆解为可直接执行的SOP，包含两种核心分析场景、细化的情感分析规则、自动化脚本，以及完整的推广/运营/内容策略模块。

---

## 1. 两种分析场景概览

### 场景一：已知品牌分析
**适用情况**：品牌方需要了解自身在Reddit的讨论情况、用户反馈、痛点问题。

**核心目标**：
- 监测品牌声量和舆情
- 挖掘用户痛点和需求
- 分析竞品对比情况
- 制定推广/运营/内容策略

**详细SOP**：见 `references/brand_analysis_sop.md`

---

### 场景二：品类切入分析
**适用情况**：品牌方需要了解某个品类的市场现状、核心玩家、用户需求。

**核心目标**：
- 识别品类内核心品牌
- 分析各品牌核心产品
- 挖掘品类共性痛点
- 发现市场机会点
- 判断是否值得切入

**详细SOP**：见 `references/category_analysis_sop.md`

---

## 2. 情感分析判定规则（细化版）

### 2.1 正向判定词汇库

**强正向词汇**（权重 +2）：
- 推荐类：highly recommend, must buy, worth every penny, best purchase
- 满意类：love it, amazing, excellent, perfect, outstanding
- 忠诚类：big fan, loyal customer, will buy again, can't live without
- 惊喜类：blown away, exceeded expectations, game changer, revolutionary

**中正向词汇**（权重 +1）：
- 认可类：good, great, nice, solid, decent, reliable
- 倾向类：prefer, choose, go with, stick with
- 满意类：happy, satisfied, pleased, impressed

**弱正向词汇**（权重 +0.5）：
- 一般认可：okay, fine, not bad, works well
- 改进认可：better than before, improved, fixed

### 2.2 负向判定词汇库

**强负向词汇**（权重 -2）：
- 退货类：returned it, sent it back, getting refund, waste of money
- 失望类：terrible, horrible, worst, garbage, trash, scam
- 愤怒类：hate it, regret buying, never again, stay away
- 故障类：broken, dead, failed, bricked, unusable

**中负向词汇**（权重 -1）：
- 不满类：disappointed, frustrated, annoying, problematic
- 抱怨类：not worth, overpriced, overrated, misleading
- 问题类：issue, problem, bug, glitch, defect

**弱负向词汇**（权重 -0.5）：
- 一般不满：meh, okay I guess, not great, could be better
- 轻微抱怨：slow, laggy, confusing, complicated

### 2.3 情感判定规则

**判定公式**：
```
情感得分 = Σ(词汇权重 × 出现次数)

判定标准：
- 得分 > 2：Positive（正面）
- 得分 < -2：Negative（负面）
- -2 ≤ 得分 ≤ 2：Neutral（中性）
```

**特殊规则**：
1. **否定词反转**：not + 正向词 = 负向；not + 负向词 = 正向
2. **程度词加权**：very/so/really + 情感词 × 1.5
3. **讽刺识别**：包含"sure"、"right"、"obviously"等词时，情感反转
4. **上下文判断**：结合前后句判断真实情感

**示例**：
| 文本 | 词汇分析 | 得分 | 判定 |
|-----|---------|------|------|
| "Love this camera! Best purchase ever." | love(+1) + best(+2) | +3 | Positive |
| "Terrible quality, returned it immediately." | terrible(-2) + returned(-2) | -4 | Negative |
| "It's okay, not great but works." | okay(+0.5) + not great(-1) | -0.5 | Neutral |
| "Not bad at all, actually impressed." | not bad(+0.5) + impressed(+1) | +1.5 | Neutral |

详细规则见：`references/sentiment_analysis_rules.md`

---

## 3. 数据收集框架

### 3.1 关键词策略

**品牌词 (Brand Keywords)**
- 品牌名：`Insta360`, `Insta 360`, `insta-360`
- 产品型号：`X3`, `X4`, `Ace Pro`, `GO 3`
- 品牌相关话题标签

**品类词 (Category Keywords)**
- 产品品类：`action camera`, `360 camera`, `vlogging gear`
- 使用场景：`skiing camera`, `travel vlog`, `motorcycle recording`
- 效果描述：`stabilization`, `waterproof`, `4K video`

**竞品词 (Competitor Keywords)**
- 主要竞品品牌名：`GoPro`, `DJI Osmo`, `Pocket 3`
- 竞品产品型号：`Hero 12`, `Osmo Action 4`
- 竞品对比话题：`Insta360 vs GoPro`, `best action camera 2024`

**检索逻辑示例**：
```
(Insta360 OR "Insta 360" OR X4 OR X3) 
AND (review OR issue OR problem OR vs OR "how to" OR recommend)
```

### 3.2 数据源分层

**核心 Subreddit（优先级 P0）**
- 官方/品牌社区：`r/Insta360`, `r/gopro`
- 垂类社区：`r/actioncam`, `r/videography`

**关联 Subreddit（优先级 P1）**
- 场景社区：`r/travel`, `r/motorcycles`, `r/skiing`
- 技术社区：`r/photography`, `r/cinematography`

**泛人群 Subreddit（优先级 P2）**
- 生活方式：`r/giftideas`, `r/gadgets`
- 购物决策：`r/BuyItForLife`, `r/ShouldIbuythis`

### 3.3 数据收集周期

| 分析类型 | 推荐周期 | 数据量要求 |
|---------|---------|-----------|
| 日常监测 | 每周 | 50-100条 |
| 深度分析 | 每月 | 300-500条 |
| 专项研究 | 每季度 | 1000+条 |

**详细指南**：见 `references/data_collection_guide.md`

---

## 4. 六大分析维度

### 4.1 品牌声量监测

**核心指标**：
- 提及量（Mentions）：品牌被提及的总次数
- 讨论热度（Trend）：提及量的时间趋势
- 互动量（Engagement）：Upvotes + Comments + Shares
- 声量占比（Share of Voice）：本品 vs 竞品

**判断标准**：
| 指标 | 高 | 中 | 低 |
|-----|---|---|---|
| 周提及量 | >100 | 30-100 | <30 |
| 平均互动量 | >50 | 20-50 | <20 |
| 声量占比 | >40% | 20-40% | <20% |

### 4.2 舆情情感分析

**情感分类标准**（基于细化规则）：
- **Positive（正面）**：得分 > 2
- **Negative（负面）**：得分 < -2
- **Neutral（中性）**：-2 ≤ 得分 ≤ 2

**情感分布健康度判断**：
| 情感分布 | 健康状态 | 预警状态 | 危机状态 |
|---------|---------|---------|---------|
| 正面占比 | >60% | 40-60% | <40% |
| 负面占比 | <15% | 15-30% | >30% |

### 4.3 用户痛点挖掘（核心维度）

**痛点分类体系**：

| 类型 | 定义 | 典型表现 |
|-----|------|---------|
| **功能性痛点** | 产品核心功能问题 | 续航短、发热、死机、画质差 |
| **体验性痛点** | 使用体验问题 | App卡顿、操作复杂、导出慢 |
| **价格痛点** | 价格/性价比问题 | 太贵、配件贵、不值这个价 |
| **服务痛点** | 售后服务问题 | 客服慢、维修周期长、配件缺货 |

**痛点优先级判断矩阵**：
| 出现频率 \ 严重程度 | 高严重程度 | 中严重程度 | 低严重程度 |
|-------------------|-----------|-----------|-----------|
| **高频率（>20%）** | P0（立即处理） | P1（优先处理） | P2（计划处理） |
| **中频率（10-20%）** | P1（优先处理） | P2（计划处理） | P3（观察） |
| **低频率（<10%）** | P2（计划处理） | P3（观察） | P4（记录） |

### 4.4 用户需求洞察

**KANO模型应用**：

| 需求层次 | 定义 | 满足程度影响 |
|---------|------|-------------|
| **基础需求** | 必须满足的基本功能 | 不满足→极度不满；满足→无感觉 |
| **期望需求** | 用户期望的改进功能 | 越满足越满意 |
| **兴奋需求** | 超出预期的惊喜功能 | 没有无所谓；有则非常满意 |

**需求识别方法**：
- 基础需求：用户抱怨"不能用"、"有问题"
- 期望需求：用户建议"如果能..."、"希望..."
- 兴奋需求：用户惊喜"没想到还能..."、"太酷了"

### 4.5 竞品分析

**对比维度**：
| 维度 | 分析要点 | 数据来源 |
|-----|---------|---------|
| 声量对比 | 提及量、互动量 | 帖子统计 |
| 情感对比 | 正负面比例 | 情感分析 |
| 痛点对比 | 各自核心问题 | 痛点提取 |
| 优势对比 | 用户认可点 | 正面反馈 |
| 劣势对比 | 用户吐槽点 | 负面反馈 |

**竞品选择标准**：
- 直接竞品：同品类、同价位、同目标用户
- 间接竞品：不同品类但满足相同需求
- 潜在竞品：可能进入市场的新玩家

### 4.6 内容策略洞察

**高互动内容类型识别**：

| 内容类型 | 特征 | 互动量参考 | 适用场景 |
|---------|------|-----------|---------|
| **对比评测** | 产品A vs 产品B | 高 | 新品发布、购买决策 |
| **使用教程** | How to、技巧分享 | 中高 | 产品使用、问题解决 |
| **避坑指南** | Don't buy before... | 高 | 负面舆情、竞品攻击 |
| **真实体验** | 长期使用报告 | 中 | 建立信任、口碑传播 |

**详细分析框架**：见 `references/analysis_framework.md`

---

## 5. 推广/运营/内容策略模块

### 5.1 推广策略

**推广渠道选择**：
| 渠道 | 适用场景 | 投入产出比 | 执行难度 |
|-----|---------|-----------|---------|
| KOL合作 | 新品发布、品牌曝光 | 高 | 中 |
| 社区运营 | 长期品牌建设 | 中 | 低 |
| 广告投放 | 短期流量获取 | 中 | 低 |
| 活动营销 | 节点促销 | 高 | 中 |

**推广节奏建议**：
| 阶段 | 时间 | 重点 | 内容类型 |
|-----|------|------|---------|
| 预热期 | 发布前2周 | 悬念、期待 | 预告、爆料 |
| 爆发期 | 发布后1周 | 曝光、转化 | 评测、对比 |
| 持续期 | 发布后1月 | 口碑、复购 | 教程、体验 |
| 长尾期 | 长期 | 维护、迭代 | 更新、答疑 |

详细策略见：`references/promotion_strategy.md`

### 5.2 账号运营策略

**账号定位**：
| 账号类型 | 定位 | 内容方向 | 发布频率 |
|---------|------|---------|---------|
| 官方账号 | 品牌发声 | 产品、活动、服务 | 每周2-3次 |
| 技术账号 | 专业支持 | 教程、技巧、答疑 | 每周3-5次 |
| 社区账号 | 用户互动 | 互动、活动、反馈 | 每日1-2次 |

**内容规划**：
| 内容类型 | 占比 | 目的 |
|---------|------|------|
| 产品内容 | 30% | 展示功能、卖点 |
| 教程内容 | 25% | 教育用户、降低门槛 |
| 互动内容 | 20% | 增强粘性、收集反馈 |
| UGC内容 | 15% | 口碑传播、信任建设 |
| 活动内容 | 10% | 促销转化 |

详细策略见：`references/account_operation_strategy.md`

### 5.3 内容策略

**内容创作指南**：
| 要素 | 建议 | 说明 |
|-----|------|------|
| 标题 | 包含数字、对比词、情感词 | 提升点击率 |
| 开头 | 3秒内抓住注意力 | 决定阅读率 |
| 结构 | 问题-方案-效果 | 提升完读率 |
| 结尾 | CTA引导互动 | 提升互动率 |

**发布时间优化**：
| 时段 | 互动量 | 说明 |
|-----|-------|------|
| 周末上午9-11点 | 高 | 用户活跃度高 |
| 工作日晚8-10点 | 中高 | 下班后浏览 |
| 周一上午 | 低 | 工作开始 |

详细策略见：`references/content_strategy.md`

---

## 6. 自动化脚本

### 6.1 数据收集脚本

**脚本功能**：
- 自动搜索指定关键词
- 收集帖子和评论数据
- 保存为CSV格式
- 支持多Subreddit

**使用方法**：
```bash
python scripts/data_collection.py \
  --keywords "Insta360,X4" \
  --subreddits "actioncam,videography" \
  --timeframe "month" \
  --output "data.csv"
```

详细说明见：`scripts/README.md`

### 6.2 情感分析脚本

**脚本功能**：
- 基于规则的情感分析
- 支持批量处理
- 输出情感得分和标签
- 生成情感分布报告

**使用方法**：
```bash
python scripts/sentiment_analysis.py \
  --input "data.csv" \
  --output "sentiment.csv" \
  --rules "sentiment_rules.json"
```

### 6.3 报告生成脚本

**脚本功能**：
- 自动生成洞察报告
- 支持多种报告模板
- 包含数据可视化
- 输出Markdown/PDF

**使用方法**：
```bash
python scripts/report_generator.py \
  --input "analysis_results.json" \
  --template "brand_insight" \
  --output "report.md"
```

---

## 7. 模板清单

| 模板名称 | 用途 | 文件路径 |
|---------|------|---------|
| 品牌洞察报告 | 已知品牌分析输出 | `templates/brand_insight_report.md` |
| 品类洞察报告 | 品类切入分析输出 | `templates/category_insight_report.md` |
| 痛点分析报告 | 深度痛点挖掘输出 | `templates/painpoint_analysis.md` |
| 内容策略建议 | 内容策略制定输出 | `templates/content_strategy.md` |
| 竞品对比卡 | 竞品分析输出 | `templates/competitive_battlecard.md` |
| 危机公关方案 | 负面舆情应对 | `templates/crisis_management.md` |

---

## 8. 参考文档清单

| 文档名称 | 内容 | 文件路径 |
|---------|------|---------|
| 已知品牌分析SOP | 场景一完整操作流程 | `references/brand_analysis_sop.md` |
| 品类切入分析SOP | 场景二完整操作流程 | `references/category_analysis_sop.md` |
| 数据收集指南 | 数据收集方法和工具 | `references/data_collection_guide.md` |
| 分析框架详解 | 分析维度详细说明 | `references/analysis_framework.md` |
| 情感分析规则 | 细化情感判定规则 | `references/sentiment_analysis_rules.md` |
| 推广策略 | 推广渠道和节奏 | `references/promotion_strategy.md` |
| 账号运营策略 | 账号定位和内容规划 | `references/account_operation_strategy.md` |
| 内容策略 | 内容创作和发布 | `references/content_strategy.md` |

---

## 9. 使用场景指南

### 9.1 新品上市分析

**分析重点**：
1. 上市前：用户需求调研、竞品对比
2. 上市中：声量监测、舆情跟踪
3. 上市后：用户反馈收集、痛点挖掘

**输出物**：
- 上市前：市场需求报告、竞品分析报告
- 上市中：实时声量监测、舆情预警
- 上市后：用户反馈报告、改进建议

### 9.2 竞品对标

**分析重点**：
1. 声量对比：本品 vs 竞品
2. 情感对比：口碑差异分析
3. 功能对比：优劣势识别
4. 策略对比：推广策略分析

**输出物**：
- 竞品对比报告
- Battle Card
- 差异化策略建议

### 9.3 危机公关

**分析重点**：
1. 危机识别：负面舆情监测
2. 影响评估：声量、情感变化
3. 原因分析：问题根源挖掘
4. 应对策略：公关方案制定

**输出物**：
- 危机预警报告
- 影响评估报告
- 公关应对方案

### 9.4 日常监测

**分析重点**：
1. 声量监测：提及量趋势
2. 情感监测：口碑变化
3. 痛点监测：新问题识别
4. 竞品监测：竞品动态

**输出物**：
- 周报/月报
- 趋势分析
- 预警提示

---

## 10. 快速开始

### 场景一：已知品牌分析

1. 确认品牌词、品类词、竞品词
2. 执行数据收集（参考 `brand_analysis_sop.md`）
3. 进行六大维度分析
4. 制定推广/运营/内容策略
5. 生成品牌洞察报告

### 场景二：品类切入分析

1. 确认品类词和核心关键词
2. 执行数据收集（参考 `category_analysis_sop.md`）
3. 识别核心品牌和产品
4. 对各品牌进行深度分析
5. 判断是否值得切入
6. 生成品类洞察报告

---

## 11. 注意事项

1. **数据质量**：确保数据来源可靠，避免spam内容干扰
2. **样本量**：分析结论需要足够的数据支撑（建议>300条）
3. **时效性**：Reddit讨论变化快，建议定期更新分析
4. **文化差异**：注意Reddit社区文化和表达方式
5. **隐私保护**：引用用户原声时注意隐私处理
6. **规则更新**：情感分析规则需要根据实际效果持续优化

---

## 12. 版本记录

- v3.0 - 增强版本，增加细化情感分析规则、自动化脚本、推广/运营/内容策略模块、使用场景指南
- v2.0 - 重构版本，增加两种分析场景SOP、具体操作指南、判断标准
- v1.0 - 初始版本，基础分析框架

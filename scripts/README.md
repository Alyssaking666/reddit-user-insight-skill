# Reddit用户洞察 - 自动化脚本

本目录包含Reddit用户洞察分析的自动化脚本，帮助提高分析效率。

---

## 脚本清单

| 脚本名称 | 功能 | 使用场景 |
|---------|------|---------|
| `sentiment_analyzer.py` | 情感分析 | 批量分析文本情感 |
| `data_collector.py` | 数据收集 | 从Reddit收集帖子和评论 |
| `report_generator.py` | 报告生成 | 自动生成洞察报告 |
| `keyword_extractor.py` | 关键词提取 | 提取高频关键词 |
| `painpoint_extractor.py` | 痛点提取 | 自动识别用户痛点 |

---

## 环境要求

### Python版本
- Python 3.7+

### 依赖包
```bash
pip install praw pandas numpy textblob
```

### Reddit API配置
1. 访问 https://www.reddit.com/prefs/apps
2. 点击 "create another app..."
3. 选择 "script" 类型
4. 填写应用名称和描述
5. 获取 `client_id` 和 `client_secret`

---

## 使用说明

### 1. 情感分析脚本

**功能**：基于规则的情感分析

**使用方法**：
```bash
python sentiment_analyzer.py
```

**输入**：文本或文本列表
**输出**：情感标签、得分、置信度

**示例代码**：
```python
from sentiment_analyzer import SentimentAnalyzer

# 初始化
analyzer = SentimentAnalyzer()

# 单条分析
result = analyzer.analyze("Love this camera!")
print(result['sentiment'])  # Positive

# 批量分析
texts = ["Great product!", "Terrible quality", "It's okay"]
results = analyzer.analyze_batch(texts)

# 情感分布
distribution = analyzer.get_sentiment_distribution(texts)
print(distribution)
```

---

### 2. 数据收集脚本

**功能**：从Reddit收集帖子和评论

**使用方法**：
```bash
python data_collector.py
```

**配置**：
编辑脚本中的API凭证：
```python
CLIENT_ID = "your_client_id"
CLIENT_SECRET = "your_client_secret"
USER_AGENT = "RedditInsightBot/1.0"
```

**参数说明**：
| 参数 | 说明 | 示例 |
|-----|------|------|
| keywords | 搜索关键词 | `["Insta360", "X4"]` |
| subreddits | 目标Subreddit | `["actioncam", "videography"]` |
| timeframe | 时间范围 | `day/week/month/year` |
| limit | 最大数量 | `100` |

**输出**：
- `reddit_posts.csv` - 帖子数据
- `reddit_comments.csv` - 评论数据
- `reddit_posts.json` - JSON格式帖子数据
- `reddit_comments.json` - JSON格式评论数据

---

### 3. 报告生成脚本

**功能**：自动生成洞察报告

**使用方法**：
```bash
python report_generator.py --input analysis_results.json --template brand_insight --output report.md
```

**参数说明**：
| 参数 | 说明 | 必填 |
|-----|------|------|
| --input | 分析结果JSON文件 | 是 |
| --template | 报告模板 | 是 |
| --output | 输出文件名 | 是 |

**支持模板**：
- `brand_insight` - 品牌洞察报告
- `category_insight` - 品类洞察报告
- `painpoint_analysis` - 痛点分析报告

---

### 4. 关键词提取脚本

**功能**：提取高频关键词

**使用方法**：
```bash
python keyword_extractor.py --input posts.csv --output keywords.json --top 50
```

**参数说明**：
| 参数 | 说明 | 默认值 |
|-----|------|--------|
| --input | 输入文件 | - |
| --output | 输出文件 | keywords.json |
| --top | 提取数量 | 50 |
| --min_length | 最小词长 | 2 |

---

### 5. 痛点提取脚本

**功能**：自动识别用户痛点

**使用方法**：
```bash
python painpoint_extractor.py --input posts.csv --output painpoints.json
```

**输出格式**：
```json
{
  "painpoints": [
    {
      "category": "功能性",
      "description": "续航时间短",
      "frequency": 25,
      "severity": "高",
      "examples": ["Battery dies quickly", "Lasts only 30 mins"]
    }
  ]
}
```

---

## 完整工作流程

### 场景1：已知品牌分析

```bash
# 1. 收集数据
python data_collector.py

# 2. 情感分析
python sentiment_analyzer.py --input posts.csv --output sentiment.csv

# 3. 关键词提取
python keyword_extractor.py --input posts.csv --output keywords.json

# 4. 痛点提取
python painpoint_extractor.py --input posts.csv --output painpoints.json

# 5. 生成报告
python report_generator.py --input analysis_results.json --template brand_insight --output report.md
```

### 场景2：品类切入分析

```bash
# 1. 收集品类数据
python data_collector.py --keywords "action camera" --subreddits "actioncam"

# 2. 品牌识别（手动或自动）
# 3. 对每个品牌进行深度分析
# 4. 生成品类洞察报告
python report_generator.py --template category_insight --output category_report.md
```

---

## 自定义配置

### 情感分析规则配置

创建 `custom_rules.json`：
```json
{
  "positive_words": {
    "strong": ["love", "amazing"],
    "medium": ["good", "great"],
    "weak": ["okay", "decent"]
  },
  "negative_words": {
    "strong": ["hate", "terrible"],
    "medium": ["bad", "poor"],
    "weak": ["meh", "mediocre"]
  },
  "weights": {
    "strong": 2.0,
    "medium": 1.0,
    "weak": 0.5
  },
  "thresholds": {
    "positive": 2.0,
    "negative": -2.0
  }
}
```

使用自定义规则：
```python
analyzer = SentimentAnalyzer(rules_file="custom_rules.json")
```

---

## 注意事项

1. **API限制**：Reddit API有请求频率限制，请合理控制请求速度
2. **数据隐私**：收集的数据仅用于分析，注意保护用户隐私
3. **规则更新**：情感分析规则需要根据实际效果持续优化
4. **错误处理**：生产环境请添加完善的错误处理机制

---

## 故障排除

### Q1: API认证失败
```
错误：401 Unauthorized
解决：检查client_id和client_secret是否正确
```

### Q2: 请求频率限制
```
错误：429 Too Many Requests
解决：增加请求间隔时间，或使用多个API密钥轮换
```

### Q3: 数据为空
```
问题：收集到的数据为空
解决：检查关键词和Subreddit是否正确，扩大时间范围
```

---

## 更新日志

- v1.0 - 初始版本，包含基础脚本
- v1.1 - 增加情感分析规则自定义功能
- v1.2 - 优化数据收集性能

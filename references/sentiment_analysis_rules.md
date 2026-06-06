# 情感分析判定规则（细化版）

本文档提供Reddit用户洞察中情感分析的详细判定规则，包括词汇库、判定公式、特殊规则和示例。

---

## 1. 情感词汇库

### 1.1 强正向词汇（权重 +2）

**推荐类**：
- highly recommend
- must buy
- worth every penny
- best purchase
- can't recommend enough
- you won't regret it
- go for it
- pull the trigger

**满意类**：
- love it
- amazing
- excellent
- perfect
- outstanding
- fantastic
- incredible
- awesome
- brilliant
- superb
- phenomenal

**忠诚类**：
- big fan
- loyal customer
- will buy again
- can't live without
- never switching
- lifetime user
- brand loyal

**惊喜类**：
- blown away
- exceeded expectations
- game changer
- revolutionary
- mind blowing
- life changing
- pleasantly surprised

### 1.2 中正向词汇（权重 +1）

**认可类**：
- good
- great
- nice
- solid
- decent
- reliable
- satisfactory
- acceptable
- fine
- okay

**倾向类**：
- prefer
- choose
- go with
- stick with
- leaning towards
- would pick

**满意类**：
- happy
- satisfied
- pleased
- impressed
- content
- comfortable

### 1.3 弱正向词汇（权重 +0.5）

**一般认可**：
- works
- functional
- does the job
- not bad
- alright
- fair
- reasonable

**改进认可**：
- better than before
- improved
- fixed
- updated
- enhanced

### 1.4 强负向词汇（权重 -2）

**退货类**：
- returned it
- sent it back
- getting refund
- waste of money
- money down the drain
- total waste
- regret buying

**失望类**：
- terrible
- horrible
- worst
- garbage
- trash
- junk
- crap
- scam
- fraud
- rip off

**愤怒类**：
- hate it
- never again
- stay away
- avoid at all costs
- don't buy
- warning
- scam alert

**故障类**：
- broken
- dead
- failed
- bricked
- unusable
- defective
- DOA (dead on arrival)

### 1.5 中负向词汇（权重 -1）

**不满类**：
- disappointed
- frustrated
- annoyed
- upset
- dissatisfied
- let down

**抱怨类**：
- not worth
- overpriced
- overrated
- misleading
- false advertising
- overhyped

**问题类**：
- issue
- problem
- bug
- glitch
- defect
- flaw
- concern

### 1.6 弱负向词汇（权重 -0.5）

**一般不满**：
- meh
- okay I guess
- not great
- could be better
- underwhelming
- mediocre

**轻微抱怨**：
- slow
- laggy
- confusing
- complicated
- tricky
- finicky

---

## 2. 情感判定公式

### 2.1 基础公式

```
情感得分 = Σ(词汇权重 × 出现次数)

判定标准：
- 得分 > 2：Positive（正面）
- 得分 < -2：Negative（负面）
- -2 ≤ 得分 ≤ 2：Neutral（中性）
```

### 2.2 程度词加权

**程度词列表**：
| 程度词 | 权重倍数 | 示例 |
|-------|---------|------|
| very, really, so, extremely | × 1.5 | very good (+1.5) |
| quite, pretty, fairly | × 1.2 | quite good (+1.2) |
| somewhat, slightly, a bit | × 0.8 | somewhat good (+0.8) |
| not very, not really | × 0.5 | not very good (-0.5) |

**计算示例**：
```
文本："It's very good and really reliable"

分析：
- very good: +1 × 1.5 = +1.5
- really reliable: +1 × 1.5 = +1.5

总分：+3.0 → Positive
```

### 2.3 否定词反转

**否定词列表**：
- not, no, never, don't, doesn't, didn't, won't, wouldn't, can't, couldn't

**反转规则**：
```
否定词 + 正向词 = 负向
否定词 + 负向词 = 正向

示例：
- not good = -1 (而非 +1)
- not bad = +1 (而非 -1)
- never disappoints = +2 (而非 -2)
```

**计算示例**：
```
文本："It's not bad at all"

分析：
- not bad: -0.5 → 反转 → +0.5
- at all: 程度加强 × 1.2

总分：+0.6 → Neutral (接近Positive)
```

### 2.4 讽刺识别

**讽刺信号词**：
- sure, right, obviously, clearly, definitely (用于否定语境)
- yeah, yep, uh-huh (单独使用表示讽刺)
- great, wonderful, fantastic (用于抱怨语境)

**讽刺判定规则**：
```
如果文本包含讽刺信号词 + 负面语境：
  情感反转

示例：
- "Sure, it's 'great' when it crashes every 5 minutes" → Negative
- "Right, because I definitely wanted a broken product" → Negative
- "Oh wonderful, another software bug" → Negative
```

---

## 3. 上下文判断规则

### 3.1 句子级分析

**分析粒度**：
- 优先分析整句情感
- 长句拆分为子句分别分析
- 取整句情感或主要子句情感

**示例**：
```
文本："The camera is great but the app is terrible"

拆分：
- 子句1: "The camera is great" → +1
- 子句2: "but the app is terrible" → -2

判断：
- 存在转折词"but"，后半句权重 × 1.5
- 调整后: +1 + (-2 × 1.5) = +1 - 3 = -2

结果：Negative (主要抱怨app)
```

### 3.2 转折词处理

**转折词列表**：
- but, however, although, though, yet, still, nevertheless

**权重调整**：
```
转折词后的内容权重 × 1.5

示例：
"Good quality but terrible battery"
- good: +1
- terrible: -2 × 1.5 = -3

总分：-2 → Negative
```

### 3.3 因果关系处理

**因果词列表**：
- because, since, as, therefore, so, that's why

**判断规则**：
```
原因部分情感 + 结果部分情感 × 1.2

示例：
"Love it because the quality is amazing"
- love: +2
- amazing: +2 × 1.2 = +2.4

总分：+4.4 → Positive
```

---

## 4. 特殊场景处理

### 4.1 问题求助场景

**特征**：
- 包含问题描述
- 寻求帮助或解决方案
- 不一定表达负面情感

**判定规则**：
```
如果文本是问题求助：
  - 仅描述问题 → Neutral
  - 描述问题 + 抱怨 → Negative
  - 描述问题 + 积极寻求解决 → Neutral/Positive

示例：
- "How do I fix the overheating issue?" → Neutral
- "This overheating is driving me crazy, anyone know a fix?" → Negative
- "Having some overheating but love the camera otherwise" → Neutral
```

### 4.2 对比选择场景

**特征**：
- 比较多个产品
- 寻求购买建议
- 表达偏好

**判定规则**：
```
根据表达倾向判定：
- 明确倾向某产品 → Positive (倾向的产品)
- 犹豫不定 → Neutral
- 明确不推荐 → Negative

示例：
- "Should I get X4 or Hero 12?" → Neutral
- "Leaning towards X4, any thoughts?" → Positive (X4)
- "Avoid X4, get Hero 12 instead" → Negative (X4)
```

### 4.3 更新/改进反馈

**特征**：
- 提及固件/软件更新
- 描述改进或退步

**判定规则**：
```
根据改进方向判定：
- 改进后更好 → Positive
- 改进后更差 → Negative
- 无明显变化 → Neutral

示例：
- "Latest update fixed the battery issue" → Positive
- "Update made it worse, now it crashes" → Negative
- "Update didn't change much" → Neutral
```

---

## 5. 判定示例集

### 5.1 Positive示例

| 文本 | 分析 | 得分 | 判定 |
|-----|------|------|------|
| "Love this camera! Best purchase ever." | love(+2) + best(+2) | +4 | Positive |
| "Highly recommend, exceeded my expectations" | highly recommend(+2) + exceeded expectations(+2) | +4 | Positive |
| "Great quality and very reliable" | great(+1) + very(+1.5) reliable(+1) | +3.5 | Positive |
| "Not bad at all, actually impressed" | not bad(+0.5) + impressed(+1) | +1.5 | Neutral (接近Positive) |

### 5.2 Negative示例

| 文本 | 分析 | 得分 | 判定 |
|-----|------|------|------|
| "Terrible quality, returned it immediately" | terrible(-2) + returned(-2) | -4 | Negative |
| "Worst camera I've ever used, complete waste" | worst(-2) + waste(-2) | -4 | Negative |
| "Overheats constantly, very disappointed" | overheats(-1) + very(-1.5) disappointed(-1) | -3.5 | Negative |
| "Not worth the money, regret buying" | not worth(-1) + regret(-2) | -3 | Negative |

### 5.3 Neutral示例

| 文本 | 分析 | 得分 | 判定 |
|-----|------|------|------|
| "It's okay, works as expected" | okay(+0.5) + works(+0.5) | +1 | Neutral |
| "Does the job but nothing special" | does the job(+0.5) + nothing special(-0.5) | 0 | Neutral |
| "How do I update the firmware?" | 问题求助 | 0 | Neutral |
| "X4 vs Hero 12, which should I get?" | 对比选择 | 0 | Neutral |

### 5.4 复杂场景示例

| 文本 | 分析 | 得分 | 判定 |
|-----|------|------|------|
| "Good camera but terrible battery life" | good(+1) + but(×1.5) terrible(-3) | -2 | Negative |
| "Love the quality, hate the price" | love(+2) + hate(-2) | 0 | Neutral |
| "Sure, it's 'great' when it crashes" | 讽刺识别 → 反转 | -2 | Negative |
| "Not the best but definitely not the worst" | not best(-1) + not worst(+1) | 0 | Neutral |

---

## 6. 自动化实现

### 6.1 Python实现示例

```python
class SentimentAnalyzer:
    def __init__(self):
        self.positive_words = {
            'strong': ['love', 'amazing', 'excellent', ...],  # +2
            'medium': ['good', 'great', 'nice', ...],         # +1
            'weak': ['okay', 'decent', 'fair', ...]           # +0.5
        }
        self.negative_words = {
            'strong': ['terrible', 'horrible', 'hate', ...],  # -2
            'medium': ['bad', 'disappointed', 'frustrated', ...], # -1
            'weak': ['meh', 'mediocre', 'underwhelming', ...]  # -0.5
        }
        self.intensifiers = {
            'very': 1.5, 'really': 1.5, 'so': 1.5,
            'quite': 1.2, 'pretty': 1.2,
            'somewhat': 0.8, 'slightly': 0.8
        }
        self.negations = ['not', 'no', 'never', 'don\'t', 'doesn\'t']
        self.sarcasm_signals = ['sure', 'right', 'obviously', 'yeah']
    
    def analyze(self, text):
        # 分词
        words = text.lower().split()
        
        score = 0
        negation_active = False
        
        for i, word in enumerate(words):
            # 检查否定词
            if word in self.negations:
                negation_active = True
                continue
            
            # 检查程度词
            multiplier = 1.0
            if i > 0 and words[i-1] in self.intensifiers:
                multiplier = self.intensifiers[words[i-1]]
            
            # 计算情感得分
            word_score = self.get_word_score(word)
            if negation_active:
                word_score = -word_score
                negation_active = False
            
            score += word_score * multiplier
        
        # 检查讽刺
        if self.is_sarcastic(text):
            score = -score
        
        # 判定结果
        if score > 2:
            return 'Positive', score
        elif score < -2:
            return 'Negative', score
        else:
            return 'Neutral', score
    
    def get_word_score(self, word):
        # 返回词汇权重
        pass
    
    def is_sarcastic(self, text):
        # 检测讽刺
        pass
```

### 6.2 规则配置文件

```json
{
  "positive_words": {
    "strong": ["love", "amazing", "excellent", "perfect", "outstanding"],
    "medium": ["good", "great", "nice", "solid", "decent"],
    "weak": ["okay", "fair", "reasonable", "acceptable"]
  },
  "negative_words": {
    "strong": ["terrible", "horrible", "hate", "worst", "garbage"],
    "medium": ["bad", "disappointed", "frustrated", "annoying"],
    "weak": ["meh", "mediocre", "underwhelming", "confusing"]
  },
  "weights": {
    "strong": 2,
    "medium": 1,
    "weak": 0.5
  },
  "intensifiers": {
    "very": 1.5,
    "really": 1.5,
    "quite": 1.2,
    "somewhat": 0.8
  },
  "thresholds": {
    "positive": 2,
    "negative": -2
  }
}
```

---

## 7. 规则优化建议

### 7.1 持续优化

1. **收集反馈**：记录误判案例
2. **调整权重**：根据实际效果调整词汇权重
3. **扩充词库**：添加新出现的情感词汇
4. **场景优化**：针对特定品类优化规则

### 7.2 验证方法

1. **人工标注**：抽样人工标注，计算准确率
2. **交叉验证**：多轮次验证规则稳定性
3. **A/B测试**：对比不同规则版本效果

### 7.3 准确率目标

| 指标 | 目标值 | 说明 |
|-----|-------|------|
| 整体准确率 | >85% | 所有样本 |
| Positive准确率 | >90% | 正面样本 |
| Negative准确率 | >85% | 负面样本 |
| Neutral准确率 | >75% | 中性样本 |

---

## 8. 使用建议

1. **预处理**：清洗文本，去除URL、特殊符号
2. **分词**：使用合适的分词工具
3. **上下文**：考虑句子上下文关系
4. **人工复核**：对边界案例进行人工复核
5. **持续更新**：定期更新词汇库和规则

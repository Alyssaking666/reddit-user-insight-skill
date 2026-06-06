#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Reddit情感分析器
基于规则的情感分析工具
"""

import json
import re
from typing import Dict, List, Tuple
from collections import defaultdict

class SentimentAnalyzer:
    """基于规则的情感分析器"""
    
    def __init__(self, rules_file: str = None):
        """
        初始化情感分析器
        
        Args:
            rules_file: 规则配置文件路径，如果为None则使用默认规则
        """
        self.rules = self._load_rules(rules_file)
        self._compile_patterns()
    
    def _load_rules(self, rules_file: str = None) -> Dict:
        """加载情感分析规则"""
        if rules_file:
            with open(rules_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        
        # 默认规则
        return {
            "positive_words": {
                "strong": [
                    "love", "amazing", "excellent", "perfect", "outstanding",
                    "fantastic", "incredible", "awesome", "brilliant", "superb",
                    "highly recommend", "must buy", "worth every penny", "best purchase",
                    "can't recommend enough", "blown away", "exceeded expectations",
                    "game changer", "revolutionary", "mind blowing"
                ],
                "medium": [
                    "good", "great", "nice", "solid", "decent", "reliable",
                    "satisfactory", "acceptable", "fine", "okay",
                    "prefer", "choose", "go with", "stick with",
                    "happy", "satisfied", "pleased", "impressed", "content"
                ],
                "weak": [
                    "works", "functional", "does the job", "not bad", "alright",
                    "fair", "reasonable", "better than before", "improved", "fixed"
                ]
            },
            "negative_words": {
                "strong": [
                    "terrible", "horrible", "worst", "garbage", "trash", "junk",
                    "crap", "scam", "fraud", "rip off",
                    "returned it", "sent it back", "getting refund", "waste of money",
                    "hate it", "never again", "stay away", "avoid at all costs",
                    "don't buy", "broken", "dead", "failed", "bricked", "unusable"
                ],
                "medium": [
                    "bad", "disappointed", "frustrated", "annoyed", "upset",
                    "dissatisfied", "let down", "not worth", "overpriced",
                    "overrated", "misleading", "issue", "problem", "bug",
                    "glitch", "defect", "flaw", "concern"
                ],
                "weak": [
                    "meh", "okay i guess", "not great", "could be better",
                    "underwhelming", "mediocre", "slow", "laggy", "confusing",
                    "complicated", "tricky", "finicky"
                ]
            },
            "weights": {
                "strong": 2.0,
                "medium": 1.0,
                "weak": 0.5
            },
            "intensifiers": {
                "very": 1.5, "really": 1.5, "so": 1.5, "extremely": 1.5,
                "quite": 1.2, "pretty": 1.2, "fairly": 1.2,
                "somewhat": 0.8, "slightly": 0.8, "a bit": 0.8,
                "not very": 0.5, "not really": 0.5
            },
            "negations": [
                "not", "no", "never", "don't", "doesn't", "didn't",
                "won't", "wouldn't", "can't", "couldn't", "isn't", "aren't"
            ],
            "sarcasm_signals": [
                "sure", "right", "obviously", "clearly", "definitely",
                "yeah", "yep", "uh-huh"
            ],
            "contrast_words": [
                "but", "however", "although", "though", "yet", "still", "nevertheless"
            ],
            "thresholds": {
                "positive": 2.0,
                "negative": -2.0
            }
        }
    
    def _compile_patterns(self):
        """编译正则表达式模式"""
        # 编译情感词汇模式
        self.positive_patterns = {}
        for level, words in self.rules["positive_words"].items():
            pattern = r'\b(' + '|'.join(re.escape(w) for w in words) + r')\b'
            self.positive_patterns[level] = re.compile(pattern, re.IGNORECASE)
        
        self.negative_patterns = {}
        for level, words in self.rules["negative_words"].items():
            pattern = r'\b(' + '|'.join(re.escape(w) for w in words) + r')\b'
            self.negative_patterns[level] = re.compile(pattern, re.IGNORECASE)
        
        # 编译其他模式
        self.intensifier_pattern = re.compile(
            r'\b(' + '|'.join(re.escape(w) for w in self.rules["intensifiers"].keys()) + r')\b',
            re.IGNORECASE
        )
        self.negation_pattern = re.compile(
            r'\b(' + '|'.join(re.escape(w) for w in self.rules["negations"]) + r')\b',
            re.IGNORECASE
        )
        self.sarcasm_pattern = re.compile(
            r'\b(' + '|'.join(re.escape(w) for w in self.rules["sarcasm_signals"]) + r')\b',
            re.IGNORECASE
        )
    
    def analyze(self, text: str) -> Dict:
        """
        分析文本情感
        
        Args:
            text: 待分析的文本
            
        Returns:
            包含情感标签、得分、详细分析的字典
        """
        if not text or not isinstance(text, str):
            return {
                "sentiment": "Neutral",
                "score": 0.0,
                "confidence": 0.0,
                "details": {}
            }
        
        # 预处理
        text_lower = text.lower()
        words = text_lower.split()
        
        # 计算基础得分
        score = 0.0
        matched_words = []
        
        # 检查正向词汇
        for level, pattern in self.positive_patterns.items():
            weight = self.rules["weights"][level]
            matches = pattern.findall(text_lower)
            for match in matches:
                # 检查否定词
                negation = self._check_negation(words, match)
                if negation:
                    score -= weight
                    matched_words.append(f"NOT {match}(-{weight})")
                else:
                    score += weight
                    matched_words.append(f"{match}(+{weight})")
        
        # 检查负向词汇
        for level, pattern in self.negative_patterns.items():
            weight = self.rules["weights"][level]
            matches = pattern.findall(text_lower)
            for match in matches:
                # 检查否定词
                negation = self._check_negation(words, match)
                if negation:
                    score += weight
                    matched_words.append(f"NOT {match}(+{weight})")
                else:
                    score -= weight
                    matched_words.append(f"{match}(-{weight})")
        
        # 应用程度词
        intensifier_matches = self.intensifier_pattern.findall(text_lower)
        for intensifier in intensifier_matches:
            multiplier = self.rules["intensifiers"].get(intensifier.lower(), 1.0)
            # 程度词影响其后的情感词
            score *= multiplier
        
        # 检查讽刺
        if self._is_sarcastic(text_lower):
            score = -score
            matched_words.append("[SARCASM DETECTED]")
        
        # 检查转折
        contrast_multiplier = self._check_contrast(text_lower)
        score *= contrast_multiplier
        
        # 判定情感
        threshold_pos = self.rules["thresholds"]["positive"]
        threshold_neg = self.rules["thresholds"]["negative"]
        
        if score > threshold_pos:
            sentiment = "Positive"
            confidence = min(abs(score) / 4.0, 1.0)
        elif score < threshold_neg:
            sentiment = "Negative"
            confidence = min(abs(score) / 4.0, 1.0)
        else:
            sentiment = "Neutral"
            confidence = 1.0 - min(abs(score) / 2.0, 1.0)
        
        return {
            "sentiment": sentiment,
            "score": round(score, 2),
            "confidence": round(confidence, 2),
            "details": {
                "matched_words": matched_words,
                "word_count": len(words),
                "intensifiers": intensifier_matches,
                "is_sarcastic": self._is_sarcastic(text_lower)
            }
        }
    
    def _check_negation(self, words: List[str], target: str) -> bool:
        """检查目标词前是否有否定词"""
        target_lower = target.lower()
        for i, word in enumerate(words):
            if target_lower in word.lower():
                # 检查前3个词
                start = max(0, i - 3)
                for j in range(start, i):
                    if self.negation_pattern.match(words[j]):
                        return True
        return False
    
    def _is_sarcastic(self, text: str) -> bool:
        """检测文本是否包含讽刺"""
        # 检查讽刺信号词
        has_sarcasm_signal = bool(self.sarcasm_pattern.search(text))
        
        # 检查引号内的正面词（可能表示讽刺）
        quoted_positive = re.search(r'["\']\s*(good|great|awesome|fantastic)\s*["\']', text, re.IGNORECASE)
        
        # 检查负面语境中的正面词
        negative_context = any(word in text for word in ["but", "however", "although"])
        
        return has_sarcasm_signal and (quoted_positive or negative_context)
    
    def _check_contrast(self, text: str) -> float:
        """检查文本中的转折关系"""
        for word in self.rules["contrast_words"]:
            if word in text.lower():
                # 转折词后的内容权重增加
                return 1.5
        return 1.0
    
    def analyze_batch(self, texts: List[str]) -> List[Dict]:
        """
        批量分析文本情感
        
        Args:
            texts: 待分析的文本列表
            
        Returns:
            情感分析结果列表
        """
        return [self.analyze(text) for text in texts]
    
    def get_sentiment_distribution(self, texts: List[str]) -> Dict:
        """
        获取情感分布统计
        
        Args:
            texts: 文本列表
            
        Returns:
            情感分布统计
        """
        results = self.analyze_batch(texts)
        
        distribution = defaultdict(int)
        total_score = 0.0
        
        for result in results:
            distribution[result["sentiment"]] += 1
            total_score += result["score"]
        
        total = len(results)
        
        return {
            "distribution": {
                "Positive": {
                    "count": distribution["Positive"],
                    "percentage": round(distribution["Positive"] / total * 100, 2)
                },
                "Neutral": {
                    "count": distribution["Neutral"],
                    "percentage": round(distribution["Neutral"] / total * 100, 2)
                },
                "Negative": {
                    "count": distribution["Negative"],
                    "percentage": round(distribution["Negative"] / total * 100, 2)
                }
            },
            "average_score": round(total_score / total, 2),
            "total_analyzed": total
        }


def main():
    """主函数 - 示例用法"""
    # 初始化分析器
    analyzer = SentimentAnalyzer()
    
    # 测试文本
    test_texts = [
        "Love this camera! Best purchase ever.",
        "Terrible quality, returned it immediately.",
        "It's okay, works as expected.",
        "Not bad at all, actually impressed.",
        "Good camera but terrible battery life.",
        "Sure, it's 'great' when it crashes every 5 minutes."
    ]
    
    print("=" * 60)
    print("Reddit情感分析器 - 测试结果")
    print("=" * 60)
    
    for text in test_texts:
        result = analyzer.analyze(text)
        print(f"\n文本: {text}")
        print(f"情感: {result['sentiment']} (置信度: {result['confidence']})")
        print(f"得分: {result['score']}")
        print(f"匹配词汇: {', '.join(result['details']['matched_words'])}")
    
    # 批量分析
    print("\n" + "=" * 60)
    print("情感分布统计")
    print("=" * 60)
    
    distribution = analyzer.get_sentiment_distribution(test_texts)
    print(f"\n总分析数: {distribution['total_analyzed']}")
    print(f"平均得分: {distribution['average_score']}")
    print("\n情感分布:")
    for sentiment, data in distribution['distribution'].items():
        print(f"  {sentiment}: {data['count']} ({data['percentage']}%)")


if __name__ == "__main__":
    main()

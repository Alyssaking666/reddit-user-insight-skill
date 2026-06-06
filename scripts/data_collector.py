#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Reddit数据收集器
用于收集Reddit帖子和评论数据
"""

import praw
import pandas as pd
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import time
import json


class RedditDataCollector:
    """Reddit数据收集器"""
    
    def __init__(self, client_id: str, client_secret: str, user_agent: str):
        """
        初始化Reddit数据收集器
        
        Args:
            client_id: Reddit API client_id
            client_secret: Reddit API client_secret
            user_agent: Reddit API user_agent
        """
        self.reddit = praw.Reddit(
            client_id=client_id,
            client_secret=client_secret,
            user_agent=user_agent
        )
        self.collected_posts = []
        self.collected_comments = []
    
    def search_posts(
        self,
        keywords: List[str],
        subreddits: List[str],
        timeframe: str = "month",
        limit: int = 100,
        sort: str = "relevance"
    ) -> List[Dict]:
        """
        搜索Reddit帖子
        
        Args:
            keywords: 搜索关键词列表
            subreddits: 目标Subreddit列表
            timeframe: 时间范围 (day/week/month/year/all)
            limit: 每关键词最大收集数量
            sort: 排序方式 (relevance/new/hot/top)
            
        Returns:
            帖子数据列表
        """
        posts = []
        
        for keyword in keywords:
            print(f"正在搜索关键词: {keyword}")
            
            # 构建查询字符串
            if subreddits:
                subreddit_str = "+".join(subreddits)
                subreddit = self.reddit.subreddit(subreddit_str)
            else:
                subreddit = self.reddit.subreddit("all")
            
            try:
                # 搜索帖子
                search_results = subreddit.search(
                    keyword,
                    sort=sort,
                    time_filter=timeframe,
                    limit=limit
                )
                
                for post in search_results:
                    post_data = self._extract_post_data(post, keyword)
                    posts.append(post_data)
                
                print(f"  找到 {len(list(search_results))} 条帖子")
                
                # 避免请求过快
                time.sleep(2)
                
            except Exception as e:
                print(f"  搜索出错: {e}")
                continue
        
        # 去重
        unique_posts = self._deduplicate_posts(posts)
        print(f"\n去重后共 {len(unique_posts)} 条帖子")
        
        return unique_posts
    
    def collect_comments(
        self,
        post_ids: List[str],
        limit: int = 100
    ) -> List[Dict]:
        """
        收集帖子评论
        
        Args:
            post_ids: 帖子ID列表
            limit: 每帖子最大评论数
            
        Returns:
            评论数据列表
        """
        comments = []
        
        for post_id in post_ids:
            try:
                post = self.reddit.submission(id=post_id)
                post.comments.replace_more(limit=0)  # 移除MoreComments
                
                for comment in post.comments.list()[:limit]:
                    comment_data = self._extract_comment_data(comment, post_id)
                    comments.append(comment_data)
                
                time.sleep(1)  # 避免请求过快
                
            except Exception as e:
                print(f"收集评论出错 (post_id: {post_id}): {e}")
                continue
        
        print(f"共收集 {len(comments)} 条评论")
        return comments
    
    def _extract_post_data(self, post, keyword: str) -> Dict:
        """提取帖子数据"""
        return {
            "post_id": post.id,
            "title": post.title,
            "content": post.selftext,
            "author": str(post.author),
            "created_time": datetime.fromtimestamp(post.created_utc).strftime("%Y-%m-%d %H:%M:%S"),
            "upvotes": post.score,
            "upvote_ratio": post.upvote_ratio,
            "num_comments": post.num_comments,
            "subreddit": post.subreddit.display_name,
            "url": post.url,
            "permalink": f"https://reddit.com{post.permalink}",
            "is_self": post.is_self,
            "keyword": keyword
        }
    
    def _extract_comment_data(self, comment, post_id: str) -> Dict:
        """提取评论数据"""
        return {
            "comment_id": comment.id,
            "content": comment.body,
            "author": str(comment.author),
            "created_time": datetime.fromtimestamp(comment.created_utc).strftime("%Y-%m-%d %H:%M:%S"),
            "upvotes": comment.score,
            "post_id": post_id,
            "parent_id": comment.parent_id if hasattr(comment, 'parent_id') else None
        }
    
    def _deduplicate_posts(self, posts: List[Dict]) -> List[Dict]:
        """帖子去重"""
        seen_ids = set()
        unique_posts = []
        
        for post in posts:
            if post["post_id"] not in seen_ids:
                seen_ids.add(post["post_id"])
                unique_posts.append(post)
        
        return unique_posts
    
    def save_to_csv(self, data: List[Dict], filename: str):
        """
        保存数据到CSV
        
        Args:
            data: 数据列表
            filename: 文件名
        """
        df = pd.DataFrame(data)
        df.to_csv(filename, index=False, encoding='utf-8-sig')
        print(f"数据已保存到: {filename}")
    
    def save_to_json(self, data: List[Dict], filename: str):
        """
        保存数据到JSON
        
        Args:
            data: 数据列表
            filename: 文件名
        """
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"数据已保存到: {filename}")


def main():
    """主函数 - 示例用法"""
    # 配置Reddit API凭证（需要替换为实际凭证）
    CLIENT_ID = "your_client_id"
    CLIENT_SECRET = "your_client_secret"
    USER_AGENT = "RedditInsightBot/1.0"
    
    # 初始化收集器
    collector = RedditDataCollector(CLIENT_ID, CLIENT_SECRET, USER_AGENT)
    
    # 配置搜索参数
    keywords = ["Insta360", "X4", "action camera"]
    subreddits = ["actioncam", "videography", "Insta360"]
    timeframe = "month"
    limit = 50
    
    print("=" * 60)
    print("Reddit数据收集器")
    print("=" * 60)
    
    # 收集帖子
    print("\n开始收集帖子...")
    posts = collector.search_posts(
        keywords=keywords,
        subreddits=subreddits,
        timeframe=timeframe,
        limit=limit
    )
    
    # 保存帖子数据
    collector.save_to_csv(posts, "reddit_posts.csv")
    collector.save_to_json(posts, "reddit_posts.json")
    
    # 收集评论（可选）
    print("\n开始收集评论...")
    post_ids = [post["post_id"] for post in posts[:10]]  # 只收集前10个帖子的评论
    comments = collector.collect_comments(post_ids, limit=50)
    
    # 保存评论数据
    collector.save_to_csv(comments, "reddit_comments.csv")
    collector.save_to_json(comments, "reddit_comments.json")
    
    print("\n" + "=" * 60)
    print("数据收集完成！")
    print(f"帖子数: {len(posts)}")
    print(f"评论数: {len(comments)}")
    print("=" * 60)


if __name__ == "__main__":
    # 注意：运行前需要配置Reddit API凭证
    # 获取方式：https://www.reddit.com/prefs/apps
    print("请先在代码中配置Reddit API凭证后再运行")
    # main()  # 取消注释以运行

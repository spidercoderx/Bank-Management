"""
Trending Content Analyzer
Discovers and analyzes trending topics across various platforms
"""

import requests
import feedparser
from typing import List, Dict, Optional
from datetime import datetime
import json
import os
from bs4 import BeautifulSoup


class TrendingAnalyzer:
    """
    Analyzes trending topics and content across multiple platforms
    """

    def __init__(self, api_keys: Optional[Dict[str, str]] = None):
        self.api_keys = api_keys or {}
        self.trending_sources = {
            "youtube": "https://www.youtube.com/feed/trending",
            "google_trends": "https://trends.google.com/trends/trendingsearches/daily/rss",
            "reddit": "https://www.reddit.com/r/all/top.json?limit=25",
            "twitter": "https://api.twitter.com/2/tweets/search/recent"
        }

    def get_trending_topics(
        self,
        sources: Optional[List[str]] = None,
        limit: int = 10,
        category: Optional[str] = None
    ) -> List[Dict[str, any]]:
        """
        Get trending topics from multiple sources

        Args:
            sources: List of sources to check (youtube, google_trends, reddit, twitter)
            limit: Maximum number of topics to return
            category: Optional category filter (tech, entertainment, news, etc.)

        Returns:
            List of trending topics with metadata
        """
        if not sources:
            sources = ["google_trends", "reddit"]

        all_trends = []

        for source in sources:
            try:
                if source == "google_trends":
                    trends = self._get_google_trends()
                    all_trends.extend(trends)
                elif source == "reddit":
                    trends = self._get_reddit_trends(category)
                    all_trends.extend(trends)
                elif source == "youtube":
                    trends = self._get_youtube_trends()
                    all_trends.extend(trends)
                elif source == "twitter" and "twitter" in self.api_keys:
                    trends = self._get_twitter_trends()
                    all_trends.extend(trends)
            except Exception as e:
                print(f"Error fetching trends from {source}: {e}")
                continue

        # Sort by score/popularity
        all_trends.sort(key=lambda x: x.get('score', 0), reverse=True)

        return all_trends[:limit]

    def _get_google_trends(self) -> List[Dict[str, any]]:
        """Fetch trending topics from Google Trends RSS feed"""
        trends = []

        try:
            feed = feedparser.parse(self.trending_sources["google_trends"])

            for entry in feed.entries[:20]:
                trend = {
                    "title": entry.title,
                    "description": entry.get("description", ""),
                    "source": "google_trends",
                    "url": entry.link,
                    "published": entry.get("published", ""),
                    "score": 100  # Default score for Google Trends
                }
                trends.append(trend)

        except Exception as e:
            print(f"Error fetching Google Trends: {e}")

        return trends

    def _get_reddit_trends(self, category: Optional[str] = None) -> List[Dict[str, any]]:
        """Fetch trending posts from Reddit"""
        trends = []

        try:
            subreddit = category if category else "all"
            url = f"https://www.reddit.com/r/{subreddit}/hot.json?limit=25"

            headers = {'User-Agent': 'TrendingBot/1.0'}
            response = requests.get(url, headers=headers)

            if response.status_code == 200:
                data = response.json()

                for post in data['data']['children']:
                    post_data = post['data']

                    trend = {
                        "title": post_data['title'],
                        "description": post_data.get('selftext', '')[:200],
                        "source": "reddit",
                        "url": f"https://reddit.com{post_data['permalink']}",
                        "subreddit": post_data['subreddit'],
                        "score": post_data['score'],
                        "comments": post_data['num_comments'],
                        "category": post_data.get('link_flair_text', '')
                    }
                    trends.append(trend)

        except Exception as e:
            print(f"Error fetching Reddit trends: {e}")

        return trends

    def _get_youtube_trends(self) -> List[Dict[str, any]]:
        """
        Fetch trending videos from YouTube
        Note: This is a simplified version. In production, use YouTube Data API
        """
        trends = []

        # For full implementation, use YouTube Data API with proper authentication
        # This would require API key from self.api_keys['youtube']

        print("YouTube API integration requires API key. Using placeholder data.")

        # Placeholder trending topics
        placeholder_trends = [
            {"title": "AI Revolution 2024", "score": 95},
            {"title": "Top 10 Tech Gadgets", "score": 90},
            {"title": "Productivity Hacks", "score": 85},
            {"title": "Crypto Market Analysis", "score": 80},
            {"title": "Fitness Transformation", "score": 75}
        ]

        for trend in placeholder_trends:
            trends.append({
                "title": trend["title"],
                "source": "youtube",
                "score": trend["score"]
            })

        return trends

    def _get_twitter_trends(self) -> List[Dict[str, any]]:
        """
        Fetch trending topics from Twitter
        Requires Twitter API key
        """
        trends = []

        if "twitter" not in self.api_keys:
            print("Twitter API key not found. Skipping Twitter trends.")
            return trends

        # Twitter API implementation would go here
        # This requires Twitter API v2 authentication

        return trends

    def analyze_topic_potential(self, topic: str) -> Dict[str, any]:
        """
        Analyze the viral potential of a topic

        Args:
            topic: The topic to analyze

        Returns:
            Dictionary with analysis results
        """
        analysis = {
            "topic": topic,
            "viral_score": 0,
            "recommended_platforms": [],
            "keywords": [],
            "best_posting_time": "12:00 PM - 3:00 PM EST",
            "content_suggestions": []
        }

        # Simplified scoring based on keywords
        viral_keywords = [
            "ai", "technology", "trending", "viral", "breaking", "amazing",
            "shocking", "unbelievable", "must watch", "top", "best"
        ]

        topic_lower = topic.lower()

        # Calculate viral score
        keyword_matches = sum(1 for keyword in viral_keywords if keyword in topic_lower)
        analysis["viral_score"] = min(keyword_matches * 15, 100)

        # Recommend platforms
        if "tech" in topic_lower or "ai" in topic_lower:
            analysis["recommended_platforms"] = ["youtube", "twitter", "linkedin"]
        elif "entertainment" in topic_lower or "fun" in topic_lower:
            analysis["recommended_platforms"] = ["tiktok", "instagram", "youtube"]
        else:
            analysis["recommended_platforms"] = ["youtube", "instagram", "twitter"]

        # Extract keywords
        words = topic_lower.split()
        analysis["keywords"] = [w for w in words if len(w) > 3][:5]

        # Content suggestions
        analysis["content_suggestions"] = [
            f"Create a quick tutorial about {topic}",
            f"Share latest news/updates on {topic}",
            f"Make a comparison video about {topic}",
            f"Interview experts about {topic}",
            f"Show real-world examples of {topic}"
        ]

        return analysis

    def generate_content_ideas(
        self,
        trending_topics: List[Dict[str, any]],
        num_ideas: int = 5
    ) -> List[Dict[str, any]]:
        """
        Generate content ideas based on trending topics

        Args:
            trending_topics: List of trending topics
            num_ideas: Number of content ideas to generate

        Returns:
            List of content ideas with metadata
        """
        content_ideas = []

        for i, topic in enumerate(trending_topics[:num_ideas]):
            title = topic.get("title", "")

            idea = {
                "title": f"Everything You Need to Know About {title}",
                "description": f"A comprehensive guide covering {title}",
                "topic": title,
                "platforms": ["youtube", "instagram"],
                "style": "informative",
                "duration": 60,
                "tags": self._generate_hashtags(title)
            }

            content_ideas.append(idea)

        return content_ideas

    def _generate_hashtags(self, topic: str, count: int = 10) -> List[str]:
        """Generate relevant hashtags for a topic"""
        words = topic.lower().replace('-', ' ').replace('_', ' ').split()

        hashtags = [f"#{word}" for word in words if len(word) > 3]

        # Add common viral hashtags
        common_hashtags = [
            "#viral", "#trending", "#fyp", "#foryou",
            "#explore", "#instagood", "#reels", "#shorts"
        ]

        hashtags.extend(common_hashtags)

        return list(set(hashtags))[:count]

    def get_optimal_posting_schedule(self) -> Dict[str, List[str]]:
        """
        Get optimal posting times for each platform

        Returns:
            Dictionary with platform-specific optimal posting times
        """
        schedule = {
            "youtube": [
                "Monday: 2-4 PM",
                "Wednesday: 12-3 PM",
                "Friday: 12-3 PM",
                "Saturday: 9-11 AM"
            ],
            "instagram": [
                "Monday: 11 AM, 1 PM",
                "Wednesday: 11 AM, 1 PM",
                "Thursday: 11 AM, 1 PM",
                "Friday: 11 AM"
            ],
            "tiktok": [
                "Tuesday: 2-9 PM",
                "Wednesday: 2-9 PM",
                "Thursday: 2-9 PM"
            ],
            "twitter": [
                "Monday-Friday: 9 AM, 12 PM, 5 PM",
                "Weekend: 10-11 AM"
            ]
        }

        return schedule


if __name__ == "__main__":
    # Test the trending analyzer
    analyzer = TrendingAnalyzer()

    print("Fetching trending topics...")
    trends = analyzer.get_trending_topics(sources=["google_trends", "reddit"], limit=5)

    for i, trend in enumerate(trends, 1):
        print(f"\n{i}. {trend['title']}")
        print(f"   Source: {trend['source']}")
        print(f"   Score: {trend.get('score', 'N/A')}")

    if trends:
        print("\n" + "="*50)
        print("Analyzing first topic...")
        analysis = analyzer.analyze_topic_potential(trends[0]['title'])
        print(f"\nTopic: {analysis['topic']}")
        print(f"Viral Score: {analysis['viral_score']}/100")
        print(f"Recommended Platforms: {', '.join(analysis['recommended_platforms'])}")

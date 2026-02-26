"""API clients for YouTube, Reddit, and Twitter/X data fetching."""

import logging
import json
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
import os

import httpx
from config import settings

logger = logging.getLogger(__name__)


class YouTubeClient:
    """YouTube Data API v3 client."""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or settings.youtube_api_key
        self.base_url = "https://www.googleapis.com/youtube/v3"
        self.client = httpx.AsyncClient(timeout=30)
    
    async def search_videos(self, query: str, max_results: int = 5) -> List[Dict[str, Any]]:
        """Search for videos on YouTube."""
        logger.info(f"YouTube search: {query}")
        
        if not self.api_key:
            logger.warning("YouTube API key not configured")
            return []
        
        try:
            params = {
                "q": query,
                "type": "video",
                "part": "snippet",
                "maxResults": min(max_results, 50),
                "order": "relevance",
                "key": self.api_key,
                "relevanceLanguage": "en",
                "regionCode": "IN"
            }
            
            response = await self.client.get(f"{self.base_url}/search", params=params)
            response.raise_for_status()
            
            data = response.json()
            videos = []
            
            for item in data.get("items", []):
                if item["id"]["kind"] == "youtube#video":
                    video_id = item["id"]["videoId"]
                    snippet = item["snippet"]
                    
                    videos.append({
                        "video_id": video_id,
                        "title": snippet.get("title", ""),
                        "channel": snippet.get("channelTitle", ""),
                        "description": snippet.get("description", ""),
                        "thumbnail": snippet.get("thumbnails", {}).get("default", {}).get("url", ""),
                        "published_at": snippet.get("publishedAt", ""),
                        "url": f"https://www.youtube.com/watch?v={video_id}"
                    })
            
            logger.info(f"Found {len(videos)} YouTube videos")
            return videos
            
        except Exception as e:
            logger.error(f"YouTube search error: {e}")
            return []
    
    async def get_video_stats(self, video_id: str) -> Dict[str, Any]:
        """Get view count and engagement metrics for a video."""
        if not self.api_key:
            return {}
        
        try:
            params = {
                "id": video_id,
                "part": "statistics",
                "key": self.api_key
            }
            
            response = await self.client.get(f"{self.base_url}/videos", params=params)
            response.raise_for_status()
            
            data = response.json()
            stats = data.get("items", [{}])[0].get("statistics", {})
            
            return {
                "view_count": int(stats.get("viewCount", 0)),
                "like_count": int(stats.get("likeCount", 0)),
                "comment_count": int(stats.get("commentCount", 0))
            }
        except Exception as e:
            logger.error(f"Error fetching video stats: {e}")
            return {}
    
    async def close(self):
        await self.client.aclose()


class RedditClient:
    """Reddit API client using PRAW."""
    def __init__(self):
        """Initialize Reddit client. Prefer PRAW with credentials; otherwise enable JSON fallback."""
        self.available = False
        self.fallback = False
        user_agent = os.getenv("REDDIT_USER_AGENT", "IndiaCitizenResearch/1.0")

        try:
            import praw

            client_id = os.getenv("REDDIT_CLIENT_ID")
            client_secret = os.getenv("REDDIT_CLIENT_SECRET")

            if client_id and client_secret:
                try:
                    self.reddit = praw.Reddit(
                        client_id=client_id,
                        client_secret=client_secret,
                        user_agent=user_agent
                    )
                    self.available = True
                except Exception as e:
                    logger.warning(f"PRAW init failed: {e}")
                    self.reddit = None
                    self.available = False
            else:
                logger.info("Reddit credentials missing; enabling JSON fallback")
                self.reddit = None
                self.available = False
        except ImportError:
            logger.info("PRAW not installed; enabling JSON fallback")
            self.reddit = None
            self.available = False

        # JSON fallback using public reddit endpoints (rate-limited, unauthenticated)
        self.client = httpx.AsyncClient(timeout=20, headers={"User-Agent": user_agent})
        self.fallback = True

        # Simple in-memory cache for fallback results to reduce public requests
        # TTL can be configured via REDDIT_CACHE_TTL (seconds)
        try:
            self.cache_ttl = int(os.getenv("REDDIT_CACHE_TTL", "3600"))
        except Exception:
            self.cache_ttl = 3600
        self._cache: Dict[str, Dict[str, Any]] = {}
    
    async def search_discussions(self, query: str, subreddit: str = "india", limit: int = 5) -> List[Dict[str, Any]]:
        """Search Reddit for discussions on a topic."""
        logger.info(f"Reddit search: {query} in r/{subreddit}")

        # Prefer PRAW if available with credentials
        if self.available and self.reddit:
            try:
                sub = self.reddit.subreddit(subreddit)
                results = []

                for submission in sub.search(query, sort="relevance", time_filter="all", limit=limit):
                    results.append({
                        "title": submission.title,
                        "author": str(submission.author),
                        "subreddit": submission.subreddit.display_name,
                        "score": submission.score,
                        "num_comments": submission.num_comments,
                        "url": f"https://reddit.com{submission.permalink}",
                        "body": submission.selftext[:500],
                        "created_utc": submission.created_utc
                    })

                logger.info(f"Found {len(results)} Reddit discussions (PRAW)")
                return results
            except Exception as e:
                logger.error(f"Reddit search error (PRAW): {e}")

        # Fallback: use public reddit JSON search (no auth)
        try:
            # Check cache first
            cache_key = f"search:{subreddit}:{query}:{limit}"
            cached = self._cache.get(cache_key)
            if cached and cached.get("expires", 0) > time.time():
                logger.info(f"Returning cached Reddit results for {cache_key}")
                return cached.get("value", [])

            query_param = httpx.QueryParams({"q": query, "restrict_sr": "true", "sort": "relevance", "limit": str(limit)})
            url = f"https://www.reddit.com/r/{subreddit}/search.json"
            resp = await self.client.get(url, params=query_param)
            resp.raise_for_status()
            data = resp.json()

            results = []
            for item in data.get("data", {}).get("children", []):
                post = item.get("data", {})
                results.append({
                    "title": post.get("title", ""),
                    "author": post.get("author", ""),
                    "subreddit": post.get("subreddit", subreddit),
                    "score": post.get("score", 0),
                    "num_comments": post.get("num_comments", 0),
                    "url": f"https://reddit.com{post.get('permalink', '')}",
                    "body": (post.get("selftext", "") or "")[:500],
                    "created_utc": post.get("created_utc", 0)
                })

            logger.info(f"Found {len(results)} Reddit discussions (JSON fallback)")
            # Store in cache
            try:
                self._cache[cache_key] = {"expires": time.time() + self.cache_ttl, "value": results}
            except Exception:
                pass
            return results
        except Exception as e:
            logger.error(f"Reddit JSON fallback error: {e}")
            return []
    
    async def get_top_comments(self, post_url: str, limit: int = 5) -> List[Dict[str, Any]]:
        """Get top comments from a Reddit post."""
        # If PRAW available, use it
        if self.available and self.reddit:
            try:
                submission = self.reddit.submission(url=post_url)
                submission.comments.list()
                top_comments = []

                for comment in submission.comments[:limit]:
                    if hasattr(comment, "body"):
                        top_comments.append({
                            "author": str(comment.author),
                            "score": comment.score,
                            "text": comment.body[:300],
                            "created_utc": comment.created_utc
                        })

                return top_comments
            except Exception as e:
                logger.error(f"Error fetching Reddit comments (PRAW): {e}")

        # Fallback: fetch post JSON and parse comments (limited)
        try:
            # Reddit provides JSON view by appending .json to post URL
            json_url = post_url.rstrip('/') + ".json"
            resp = await self.client.get(json_url)
            resp.raise_for_status()
            data = resp.json()

            # Comments are in second element
            comments_data = data[1].get("data", {}).get("children", [])
            top_comments = []

            for c in comments_data[:limit]:
                comment = c.get("data", {})
                top_comments.append({
                    "author": comment.get("author", ""),
                    "score": comment.get("score", 0),
                    "text": (comment.get("body", "") or "")[:300],
                    "created_utc": comment.get("created_utc", 0)
                })

            return top_comments
        except Exception as e:
            logger.error(f"Reddit comments JSON fallback error: {e}")
            return []


class TwitterClient:
    """Twitter/X API v2 client."""
    
    def __init__(self, bearer_token: Optional[str] = None):
        self.bearer_token = bearer_token or os.getenv("TWITTER_BEARER_TOKEN")
        self.base_url = "https://api.twitter.com/2"
        self.client = httpx.AsyncClient(timeout=30)
    
    def _get_headers(self) -> Dict[str, str]:
        """Get authorization headers."""
        return {
            "Authorization": f"Bearer {self.bearer_token}"
        }
    
    async def search_tweets(self, query: str, max_results: int = 10) -> List[Dict[str, Any]]:
        """Search for tweets on Twitter/X."""
        logger.info(f"Twitter search: {query}")
        
        if not self.bearer_token:
            logger.warning("Twitter API key not configured")
            return []
        
        try:
            # Add India context and exclude replies
            search_query = f"{query} -is:reply lang:en"
            
            params = {
                "query": search_query,
                "max_results": min(max_results, 100),
                "tweet.fields": "created_at,author_id,public_metrics",
                "expansions": "author_id",
                "user.fields": "verified,username",
            }
            
            response = await self.client.get(
                f"{self.base_url}/tweets/search/recent",
                params=params,
                headers=self._get_headers()
            )
            response.raise_for_status()
            
            data = response.json()
            tweets = []
            
            # Create user lookup
            users = {u["id"]: u for u in data.get("includes", {}).get("users", [])}
            
            for tweet in data.get("data", []):
                author_id = tweet.get("author_id")
                author = users.get(author_id, {})
                
                tweets.append({
                    "id": tweet["id"],
                    "text": tweet["text"],
                    "author": author.get("username", "unknown"),
                    "verified": author.get("verified", False),
                    "created_at": tweet.get("created_at", ""),
                    "likes": tweet.get("public_metrics", {}).get("like_count", 0),
                    "retweets": tweet.get("public_metrics", {}).get("retweet_count", 0),
                    "replies": tweet.get("public_metrics", {}).get("reply_count", 0),
                    "url": f"https://twitter.com/{author.get('username', '')}/status/{tweet['id']}"
                })
            
            logger.info(f"Found {len(tweets)} tweets")
            return tweets
            
        except Exception as e:
            logger.error(f"Twitter search error: {e}")
            return []
    
    async def close(self):
        await self.client.aclose()


# Async context managers
async def create_api_clients() -> tuple:
    """Create and return API client instances."""
    youtube = YouTubeClient()
    reddit = RedditClient()
    twitter = TwitterClient()
    return youtube, reddit, twitter


async def close_api_clients(youtube, reddit, twitter):
    """Close API clients."""
    await youtube.close()
    await twitter.close()


if __name__ == "__main__":
    import asyncio
    
    async def test():
        youtube = YouTubeClient()
        results = await youtube.search_videos("Indian government schemes", max_results=3)
        print(json.dumps(results, indent=2, default=str))
        await youtube.close()
    
    asyncio.run(test())

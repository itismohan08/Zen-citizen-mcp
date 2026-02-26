"""Twitter/X social media research module."""

import logging
from typing import Optional, List, Dict, Any
import urllib.parse

from utils import logger, build_twitter_search_url

logger = logging.getLogger(__name__)


async def search_twitter(query: str) -> Dict[str, Any]:
    """Search Twitter/X for topics and keywords."""
    logger.info(f"Creating Twitter search for: {query}")
    
    search_url = build_twitter_search_url(query)
    
    gov_accounts = [
        ("@GovernmentofIndia", "https://twitter.com/GovernmentofIndia"),
        ("@PIBIndia", "https://twitter.com/PIBIndia"),
        ("@MoHFW_INDIA", "https://twitter.com/MoHFW_INDIA"),
        ("@PMOIndia", "https://twitter.com/PMOIndia")
    ]
    
    news_accounts = [
        ("@ndtvindia", "https://twitter.com/ndtvindia"),
        ("@HTIndian", "https://twitter.com/HTIndian"),
        ("@IndianExpress", "https://twitter.com/IndianExpress"),
        ("@BBCNews", "https://twitter.com/BBCNews")
    ]
    
    gov_formatted = "\n".join([f"• **{name}**: {url}" for name, url in gov_accounts])
    news_formatted = "\n".join([f"• **{name}**: {url}" for name, url in news_accounts])
    
    return {
        "query": query,
        "search_url": search_url,
        "search_instruction": f"**Search on X/Twitter**: {search_url}",
        "steps": [
            "1. Click the link above to open X/Twitter search",
            "2. Filter results by 'Latest' for recent tweets",
            "3. Look for verified accounts (blue checkmark)",
            "4. Read replies to tweets for community insights",
            "5. Click links in tweets to access resources"
        ],
        "government_accounts_section": f"**Government Accounts**:\n{gov_formatted}",
        "news_accounts_section": f"**News Outlets on X**:\n{news_formatted}",
        "advanced_search_tips": [
            "• Search with hashtags: #IndiaPolicy #GovernmentScheme",
            "• From specific account: from:@GovernmentofIndia query",
            "• With links: query has:links",
            "• Recent tweets: query since:2024-01-01",
            "• Verified accounts: query -is:retweet has:verified"
        ]
    }


async def search_reddit_discussions(query: str) -> Dict[str, Any]:
    """Search Reddit for community discussions."""
    logger.info(f"Creating Reddit search for: {query}")
    
    subreddits_list = [
        ("r/india", f"https://www.reddit.com/r/india/search?q={urllib.parse.quote(query)}", "General India discussions"),
        ("r/AskIndia", f"https://www.reddit.com/r/AskIndia/search?q={urllib.parse.quote(query)}", "Questions about India"),
        ("r/Indian_Academia", f"https://www.reddit.com/r/Indian_Academia/search?q={urllib.parse.quote(query)}", "Education discussions"),
        ("r/IndianCulture", f"https://www.reddit.com/r/IndianCulture/search?q={urllib.parse.quote(query)}", "Culture and traditions"),
        ("r/IndianGaming", f"https://www.reddit.com/r/IndianGaming/search?q={urllib.parse.quote(query)}", "Tech and innovation")
    ]
    
    subreddits_formatted = "\n".join([f"• **{name}**: {url}\n  {desc}" for name, url, desc in subreddits_list])
    
    return {
        "query": query,
        "results_prompt": f"Here are Reddit communities to search for '{query}':",
        "subreddits_section": f"**Subreddit Communities**:\n{subreddits_formatted}",
        "steps": [
            "1. Click any subreddit link above",
            "2. Browse discussion threads related to your query",
            "3. Read top comments for valuable insights",
            "4. Check user personal experiences and encounters",
            "5. Note links shared in comments for additional resources"
        ],
        "tips": [
            "• Read multiple perspectives from community members",
            "• Check post dates for current information",
            "• Upvoted comments are usually most helpful",
            "• Look for users with relevant expertise",
            "• Discussion threads often have government links"
        ]
    }


def create_social_media_resource_list() -> Dict[str, Any]:
    """Get list of social media resources for research."""
    
    platforms_info = [
        ("X (Twitter)", "https://twitter.com", "Real-time discussions with verified accounts"),
        ("Reddit", "https://reddit.com", "Community discussions and personal experiences"),
        ("LinkedIn", "https://linkedin.com", "Professional perspectives and industry insights")
    ]
    
    platforms_formatted = "\n".join([f"• **{name}**: {url}\n  {desc}" for name, url, desc in platforms_info])
    
    return {
        "name": "Social Media Research Resources",
        "type": "social_media",
        "description": "Real-time discussions and expert opinions from multiple platforms",
        "platforms_section": f"**Social Media Platforms**:\n{platforms_formatted}",
        "how_to_search": [
            "1. Visit any platform link above",
            "2. Use the search bar with your keywords",
            "3. Filter results by recent date or trending",
            "4. Look for verified accounts (blue checkmark)",
            "5. Read comments and replies for insights"
        ],
        "what_to_extract": [
            "• **Comments**: Click to read full discussions",
            "• **Links**: Note URLs to government/official sources",
            "• **Accounts**: Follow verified experts",
            "• **Hashtags**: Related tags for similar discussions",
            "• **Citations**: User references and sources",
            "• **Public Opinion**: General sentiment about topics"
        ],
        "tips": [
            "Cross-reference information from multiple sources",
            "Check account credibility before trusting information",
            "Look for timestamps to ensure current information",
            "Read both positive and negative comments for balance",
            "Save important discussions or links for reference"
        ]
    }


async def extract_discussion_insights(platform: str, query: str) -> Dict[str, Any]:
    """Extract insights from social media discussions."""
    logger.info(f"Extracting {platform} discussion insights for: {query}")
    
    insights = {
        "query": query,
        "platform": platform,
        "instructions": {
            "read_comments": "Read top comments and replies with most engagement",
            "identify_experts": "Look for comments from verified/expert accounts",
            "extract_links": "Note URLs shared in discussions",
            "sentiment_check": "Gauge public opinion and concerns",
            "follow_threads": "Click 'view more' to see full discussions"
        },
        "key_metrics": {
            "likes": "Indicator of agreement/value",
            "comments": "Shows discussion depth",
            "shares": "Indicates important content",
            "engagement": "Overall community interest"
        }
    }
    
    return insights

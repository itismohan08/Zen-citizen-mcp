"""
MCP Server - Remote FastAPI Bridge
Allows Claude Desktop to connect to the FastAPI research server
"""

import sys
import logging
import httpx
import json
import asyncio
from typing import Any, Optional

from mcp.server.fastmcp import FastMCP

# Configure logging to stderr
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    stream=sys.stderr
)
logger = logging.getLogger(__name__)

# Initialize FastMCP server
mcp = FastMCP("zen-research-mcp")

# Configuration
FASTAPI_URL = "http://localhost:8000"
REQUEST_TIMEOUT = 30.0


# ==================== HELPER FUNCTIONS ====================

async def call_fastapi(endpoint: str, method: str = "GET", params: dict = None) -> dict[str, Any]:
    """Call FastAPI endpoint and return results."""
    try:
        url = f"{FASTAPI_URL}{endpoint}"
        headers = {"Content-Type": "application/json"}
        
        async with httpx.AsyncClient(timeout=REQUEST_TIMEOUT) as client:
            if method == "GET":
                response = await client.get(url, params=params, headers=headers)
            elif method == "POST":
                response = await client.post(url, params=params, headers=headers)
            else:
                return {"error": f"Unsupported method: {method}"}
            
            response.raise_for_status()
            return response.json()
    except Exception as e:
        logger.error(f"Error calling FastAPI: {e}")
        return {"error": str(e), "endpoint": endpoint}


# ==================== YOUTUBE TOOLS ====================

@mcp.tool()
async def youtube_search(query: str, max_results: int = 10) -> dict[str, Any]:
    """Search YouTube for videos related to your query.
    
    Args:
        query: Search query (e.g., 'Indian government schemes')
        max_results: Number of results (1-50)
    
    Returns:
        YouTube search results with video links and extraction tools
    """
    logger.info(f"YouTube search: {query}")
    result = await call_fastapi(
        "/api/youtube/search",
        params={"query": query, "max_results": min(max_results, 50)}
    )
    return result


@mcp.tool()
async def youtube_get_resources() -> dict[str, Any]:
    """Get YouTube research tools and transcript extraction methods.
    
    Returns:
        Available YouTube research tools and resources
    """
    logger.info("Fetching YouTube resources")
    result = await call_fastapi("/api/youtube/resources")
    return result


@mcp.tool()
async def youtube_get_transcript(video_id: str) -> dict[str, Any]:
    """Get transcript from a YouTube video.
    
    Args:
        video_id: YouTube video ID (from URL)
    
    Returns:
        Video transcript and extraction instructions
    """
    logger.info(f"Getting transcript: {video_id}")
    result = await call_fastapi(
        "/api/youtube/transcript",
        params={"video_id": video_id}
    )
    return result


# ==================== SOCIAL MEDIA TOOLS ====================

@mcp.tool()
async def twitter_search(query: str) -> dict[str, Any]:
    """Search Twitter/X for discussions about a topic.
    
    Args:
        query: Search query
    
    Returns:
        Twitter search results and discussion links
    """
    logger.info(f"Twitter search: {query}")
    result = await call_fastapi("/api/twitter/search", params={"query": query})
    return result


@mcp.tool()
async def reddit_search(query: str) -> dict[str, Any]:
    """Search Reddit for community discussions.
    
    Args:
        query: Search query
    
    Returns:
        Reddit discussion links and subreddit recommendations
    """
    logger.info(f"Reddit search: {query}")
    result = await call_fastapi("/api/reddit/search", params={"query": query})
    return result


@mcp.tool()
async def social_media_get_resources() -> dict[str, Any]:
    """Get social media research tools and extraction methods.
    
    Returns:
        Available social media platforms and research techniques
    """
    logger.info("Fetching social media resources")
    result = await call_fastapi("/api/social-media/resources")
    return result


@mcp.tool()
async def social_media_get_insights(platform: str, query: str) -> dict[str, Any]:
    """Get insights from social media discussions.
    
    Args:
        platform: Platform name (twitter, reddit, linkedin)
        query: Search query
    
    Returns:
        Discussion insights and extraction methods
    """
    logger.info(f"Getting {platform} insights for: {query}")
    result = await call_fastapi(
        "/api/social-media/insights",
        params={"platform": platform, "query": query}
    )
    return result


# ==================== GOVERNMENT & NEWS TOOLS ====================

@mcp.tool()
async def search_government_services(query: str, service_type: str = "general") -> dict[str, Any]:
    """Search Indian government services and official portals.
    
    Args:
        query: Search query (e.g., 'passport', 'health services')
        service_type: Service category (general, pension, passport, business, education, health)
    
    Returns:
        Government service information and official portal links
    """
    logger.info(f"Government search: {query} ({service_type})")
    result = await call_fastapi(
        "/api/government/services",
        params={"query": query, "service_type": service_type}
    )
    return result


@mcp.tool()
async def get_government_resources() -> dict[str, Any]:
    """Get list of all Indian government portals and resources.
    
    Returns:
        All government ministries and citizen platforms
    """
    logger.info("Fetching government resources")
    result = await call_fastapi("/api/government/resources")
    return result


@mcp.tool()
async def search_news(query: str) -> dict[str, Any]:
    """Search news articles from major Indian news outlets.
    
    Args:
        query: Search topic
    
    Returns:
        News search results from multiple outlets
    """
    logger.info(f"News search: {query}")
    result = await call_fastapi("/api/news/search", params={"query": query})
    return result


@mcp.tool()
async def get_news_resources() -> dict[str, Any]:
    """Get list of news sources and research resources.
    
    Returns:
        Available news outlets and specialized news categories
    """
    logger.info("Fetching news resources")
    result = await call_fastapi("/api/news/resources")
    return result


# ==================== COMPREHENSIVE RESEARCH ====================

@mcp.tool()
async def comprehensive_research(
    query: str,
    include_videos: bool = True,
    include_news: bool = True,
    include_social: bool = True,
    include_government: bool = True,
    research_depth: str = "standard"
) -> dict[str, Any]:
    """Conduct comprehensive research across all sources.
    
    This tool searches YouTube videos, news articles, social media discussions,
    and government services all in one query.
    
    Args:
        query: Research topic
        include_videos: Include YouTube videos (True/False)
        include_news: Include news articles (True/False)
        include_social: Include Twitter/Reddit discussions (True/False)
        include_government: Include government services (True/False)
        research_depth: Depth level (quick, standard, comprehensive)
    
    Returns:
        Comprehensive research results with resources organized by type
    """
    logger.info(f"Comprehensive research: {query}")
    result = await call_fastapi(
        "/api/research/comprehensive",
        method="POST",
        params={
            "query": query,
            "include_videos": include_videos,
            "include_news": include_news,
            "include_social": include_social,
            "include_government": include_government,
            "research_depth": research_depth
        }
    )
    return result


# ==================== INTELLIGENT RESEARCH (NEW) ====================

@mcp.tool()
async def intelligent_research(
    query: str,
    top_k: int = 3,
    min_credibility: bool = True
) -> dict[str, Any]:
    """
    🧠 Intelligent Research - Advanced analysis with credibility scoring.
    
    Automatic intent extraction, real API data, TF-IDF ranking, credibility scoring.
    
    Args:
        query: Your natural language question
        top_k: Number of top results (1-10, default 3)
        min_credibility: Filter to credible sources only
    
    Returns:
        Ranked results with credibility scores and engagement metrics
    """
    logger.info(f"Intelligent research: {query}")
    result = await call_fastapi(
        "/api/research/intelligent",
        method="POST",
        params={
            "query": query,
            "top_k": top_k,
            "min_credibility": min_credibility
        }
    )
    return result


# ==================== RESOURCES ====================

@mcp.resource("zen://all-resources")
def get_all_resources() -> str:
    """Get complete list of all available research resources."""
    logger.info("Resource: all-resources requested")
    return """
# Zen Research Resources

## Available Research Tools

### YouTube Research
- Search YouTube videos with topics
- Extract video transcripts  
- Get transcript extraction tools
- Find recommended channels

### Social Media Research
- Search Twitter/X discussions
- Find Reddit community insights
- Get platform-specific tools
- Extract engagement metrics

### Government Services
- Search official Indian government services
- Access government portals
- Find ministry websites
- Get citizen engagement platforms

### News Research
- Search major Indian news outlets
- Find specialized news by category
- Cross-reference multiple sources
- Verify publication dates

### Comprehensive Research
- Combine all sources in one query
- Get organized results
- Extract key information
- Create research reports

## How to Use

1. **YouTube**: Use youtube_search to find videos, then use youtube_get_resources for extraction tools
2. **Social Media**: Use twitter_search or reddit_search to find discussions
3. **Government**: Use search_government_services to find official information
4. **News**: Use search_news to find articles
5. **Comprehensive**: Use comprehensive_research to search everything at once

## Quick Start Examples

Ask Claude:
- "Search YouTube for Indian government schemes"
- "Find discussions about digital India on Twitter"
- "What are the official health services in India?"
- "Conduct comprehensive research on startup incentives"
- "Show me news about government policy reforms"
"""


@mcp.resource("zen://research-guide")
def get_research_guide() -> str:
    """Get comprehensive research methodology guide."""
    logger.info("Resource: research-guide requested")
    return """
# Zen Research Methodology Guide

## Step-by-Step Research Process

### 1. Define Your Query
- Be specific: "Indian health insurance schemes" not just "health"
- Include context: "COVID-19 government response" vs "COVID-19"
- Use keywords: "pension scheme", "business registration", etc.

### 2. Search Multiple Sources
- **Videos**: Check YouTube for expert explanations
- **News**: Read multiple news sources for confirmation
- **Social Media**: See public discussions and concerns
- **Government**: Access official portals for truth

### 3. Extract Key Information
- **From Videos**: Use timestamps, transcript search, read comments
- **From News**: Check publication date, verify sources, cross-reference
- **From Social**: Read top comments, follow discussion threads
- **From Government**: Download official documents, bookmark portals

### 4. Synthesize Information
- Compare information across sources
- Identify common themes
- Note any disagreements
- Create comprehensive summary

### 5. Verify Information
- Check government portals for official information
- Cross-reference with multiple news outlets
- Look for recent updates
- Note publication dates

## Source Credibility Ranking

**Most Reliable:**
1. Official government portals
2. Established news outlets (Times of India, BBC, NDTV)
3. Government official accounts on social media

**Moderately Reliable:**
1. Verified social media accounts
2. Reputable news websites
3. Discussion forums with expert contributions

**Reference Only:**
1. General social media posts
2. Video comments
3. Opinion pieces

## Best Practices

### YouTube Research
✓ Enable subtitles (CC button)
✓ Read video description for links
✓ Check comments from verified accounts
✓ Note important timestamps
✓ Watch from official channels when possible

### Social Media Research  
✓ Follow official government accounts
✓ Read replies to understand full discussion
✓ Check engagement (likes, retweets) for credibility
✓ Look for links to official sources
✓ Verify claims against government portals

### News Research
✓ Check publication date
✓ Verify with multiple outlets
✓ Look for official quotes
✓ Check corrections/updates section
✓ Read comments for context

### Government Research
✓ Use official .gov.in domains
✓ Look for official seals/verification
✓ Check for latest updates
✓ Download official documents
✓ Verify with multiple ministries if needed

## Example Research Sessions

### Example 1: Health Services Query
1. Use `search_government_services(query="health", service_type="health")`
2. Use `search_news(query="Indian health services")`
3. Use `comprehensive_research(query="government health schemes")`
4. Cross-check results against each other
5. Create summary with verified information

### Example 2: Business Registration Query
1. Use `search_government_services(query="business registration", service_type="business")`
2. Use `youtube_search(query="how to register business in India")`
3. Use `twitter_search(query="business registration India"`
4. Read official documents from government portals
5. Compile step-by-step guide

### Example 3: Policy Analysis Query
1. Use `comprehensive_research(query="policy topic", research_depth="comprehensive")`
2. Review government portal information (official policy)
3. Check news sources (implementation and impact)
4. Review social media (public reaction and discussion)
5. Watch YouTube videos (expert analysis)
6. Create detailed analysis with proper citations

## Documentation Tips

Always note:
- URL of source
- Date of access
- Author/organization
- Publication date
- Key quotes or statistics
- Any updates or corrections

## Tools Available

- `youtube_search` - Search for video content
- `youtube_get_resources` - Get extraction tools
- `twitter_search` - Find social discussions
- `reddit_search` - Find community insights
- `search_government_services` - Access official services
- `search_news` - Find news articles
- `comprehensive_research` - Search all sources at once

## Getting Help

If a search returns no results:
1. Try different keywords
2. Search more general topics first
3. Use comprehensive_research as fallback
4. Check if FastAPI server is running (http://localhost:8000/health)
"""


# ==================== MAIN ====================

def main():
    """Initialize and run the MCP server."""
    logger.info("Starting Zen Research MCP Server - Remote FastAPI Bridge")
    logger.info(f"Connecting to FastAPI server at: {FASTAPI_URL}")
    try:
        # Test FastAPI connection
        try:
            import requests
            response = requests.get(f"{FASTAPI_URL}/health", timeout=5)
            if response.status_code == 200:
                logger.info("✓ FastAPI server is running and accessible")
            else:
                logger.warning("FastAPI server may not be responding correctly")
        except Exception as e:
            logger.warning(f"Cannot reach FastAPI server: {e}")
            logger.info("MCP server will still start, but FastAPI endpoints won't work")
        
        mcp.run(transport="stdio")
    except KeyboardInterrupt:
        logger.info("Server interrupted by user")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Server error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()

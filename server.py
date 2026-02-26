"""
Zen MCP Server - Indian Government Services & Research Assistant
A Model Context Protocol server built with FastMCP for research on Indian government services, news, tweets, and YouTube content.
"""

import sys
import logging
from typing import Any
import json
import urllib.parse

import httpx
from mcp.server.fastmcp import FastMCP
from bs4 import BeautifulSoup

# Configure logging to write to stderr only (important for STDIO-based servers)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    stream=sys.stderr
)
logger = logging.getLogger(__name__)

# Initialize FastMCP server
mcp = FastMCP("zen-mcp-server")

# Constants for API calls
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
TIMEOUT = 30.0



# ==================== HELPER FUNCTIONS ====================

async def fetch_url(url: str) -> str | None:
    """Safely fetch URL content with error handling."""
    headers = {"User-Agent": USER_AGENT}
    try:
        async with httpx.AsyncClient(timeout=TIMEOUT) as client:
            response = await client.get(url, headers=headers, follow_redirects=True)
            response.raise_for_status()
            return response.text
    except Exception as e:
        logger.error(f"Error fetching {url}: {e}")
        return None


def parse_search_results(html: str, max_results: int = 5) -> list[dict[str, Any]]:
    """Parse search results from HTML."""
    results = []
    try:
        soup = BeautifulSoup(html, 'html.parser')
        # Note: This is a basic parser. Real implementation would use proper search APIs
        links = soup.find_all('a', href=True)
        for link in links[:max_results]:
            results.append({
                "title": link.get_text(strip=True),
                "url": link['href'],
                "type": "web_result"
            })
    except Exception as e:
        logger.error(f"Error parsing HTML: {e}")
    return results


# ==================== TOOLS ====================

@mcp.tool()
async def search_government_services(query: str, service_type: str = "general") -> dict[str, Any]:
    """Search for Indian government services information.
    
    Args:
        query: Search query about Indian government services
        service_type: Type of service (general, pension, passport, business, education, health)
    
    Returns:
        Dictionary with results including links and summaries
    """
    logger.info(f"Searching government services: {query} (type: {service_type})")
    
    # Official Indian government portals
    gov_portals = {
        "general": "https://www.india.gov.in/",
        "pension": "https://pensionersportal.gov.in/",
        "passport": "https://pib.gov.in/PressReleasePage.aspx",
        "business": "https://www.startupindia.gov.in/",
        "education": "https://www.mhrd.gov.in/",
        "health": "https://www.mohfw.gov.in/"
    }
    
    portal_url = gov_portals.get(service_type, gov_portals["general"])
    
    results = {
        "query": query,
        "service_type": service_type,
        "sources": [
            {
                "name": "India Government Portal",
                "url": portal_url,
                "description": f"Official government portal for {service_type} services"
            },
            {
                "name": "Digital India",
                "url": "https://www.digitalindia.gov.in/",
                "description": "Digital services and initiatives by Government of India"
            },
            {
                "name": "National Portal of India",
                "url": "https://www.india.gov.in/",
                "description": "Central portal for all Indian government information"
            }
        ],
        "search_query": f"Search documentation and official websites for '{query}' in Indian government services"
    }
    
    return results


@mcp.tool()
async def search_news_and_tweets(query: str, source: str = "all") -> dict[str, Any]:
    """Search for news and social media content related to query.
    
    Args:
        query: Search query for news and tweets
        source: Source type (all, news, tweets, discussions)
    
    Returns:
        Dictionary with news articles and social media content
    """
    logger.info(f"Searching news and tweets: {query}")
    
    results = {
        "query": query,
        "source": source,
        "results": [
            {
                "type": "news_search",
                "platforms": [
                    "Google News",
                    "The Times of India",
                    "NDTV",
                    "The Hindu",
                    "Deccan Chronicle",
                    "BBC News India",
                    "India Today"
                ],
                "search_url": f"https://news.google.com/search?q={urllib.parse.quote(query)}",
                "description": f"Find latest news about '{query}' from major Indian news outlets"
            },
            {
                "type": "social_media",
                "platforms": [
                    "X (Twitter)",
                    "Reddit",
                    "Facebook",
                    "LinkedIn"
                ],
                "search_suggestion": f"Search #{query} or @mentions related to your topic",
                "description": "Find discussions and expert opinions on social media"
            }
        ],
        "notes": "For real-time data, use official APIs or manual search on these platforms"
    }
    
    return results


@mcp.tool()
async def search_youtube_videos(query: str, max_results: int = 10) -> dict[str, Any]:
    """Search for YouTube videos related to query with links and metadata.
    
    Args:
        query: Search query for YouTube content
        max_results: Maximum number of results (default 10, max 50)
    
    Returns:
        Dictionary with YouTube video links and metadata
    """
    logger.info(f"Searching YouTube: {query}")
    
    max_results = min(max_results, 50)  # Cap at 50
    
    results = {
        "query": query,
        "max_results": max_results,
        "search_url": f"https://www.youtube.com/results?search_query={urllib.parse.quote(query)}",
        "instructions": {
            "step1": "Visit the YouTube search URL above",
            "step2": "Browse videos related to your query",
            "step3": "Click on individual videos to watch and read comments",
            "step4": "Enable CC/Subtitles for better understanding",
            "step5": "Note timestamps for relevant sections"
        },
        "popular_channels_for_research": [
            "Government of India Official",
            "MyGov India",
            "India News",
            "Times Now News",
            "NDTV News",
            "The Wire",
            "Newslaundry"
        ],
        "how_to_extract_summary": {
            "option1": "Watch the video and take notes from key timestamps",
            "option2": "Check video description for links and summary",
            "option3": "Read top comments which often contain insights",
            "option4": "Use YouTube's transcript feature (CC button) to search for specific keywords"
        }
    }
    
    return results


@mcp.tool()
async def research_query(query: str, research_depth: str = "comprehensive") -> dict[str, Any]:
    """Comprehensive research tool combining government services, news, tweets, and YouTube.
    
    Args:
        query: Research query
        research_depth: Level of research (quick, standard, comprehensive)
    
    Returns:
        Comprehensive research results with multiple sources and references
    """
    logger.info(f"Starting comprehensive research: {query}")
    
    # Get data from all sources
    gov_results = await search_government_services(query)
    news_results = await search_news_and_tweets(query)
    youtube_results = await search_youtube_videos(query)
    
    comprehensive_report = {
        "query": query,
        "research_depth": research_depth,
        "research_sections": {
            "government_services": gov_results,
            "news_and_social_media": news_results,
            "video_resources": youtube_results
        },
        "research_methodology": {
            "step1": "Official Government Sources - Check government portals for authoritative information",
            "step2": "News Sources - Read latest news from major Indian publications",
            "step3": "Social Media - Check X, Reddit for expert discussions and public opinion",
            "step4": "Video Content - Watch YouTube videos for visual explanations and expert commentary",
            "step5": "Comments & Discussion - Read comments on videos and tweets for additional insights"
        },
        "how_to_use_results": {
            "cross_reference": "Verify information across multiple sources",
            "extract_links": "Use provided URLs to access original sources",
            "find_videos": "Use YouTube search URL and video extraction guidelines",
            "read_comments": "Check comments sections for community insights",
            "check_credibility": "Prioritize official sources and news outlets"
        },
        "additional_tips": {
            "timestamps": "Note important timestamps in YouTube videos",
            "summaries": "Create your own summaries using transcript features",
            "saveBookmarks": "Bookmark important sources for future reference",
            "cross_check": "Cross-check facts against multiple authoritative sources"
        }
    }
    
    return comprehensive_report


@mcp.tool()
async def extract_youtube_transcript(video_url: str, search_keywords: str = "") -> dict[str, Any]:
    """Extract and search YouTube video transcripts and metadata.
    
    Args:
        video_url: YouTube video URL
        search_keywords: Keywords to search in transcript
    
    Returns:
        Video metadata and transcript search results
    """
    logger.info(f"Processing YouTube video: {video_url}")
    
    # Extract video ID from URL
    video_id = None
    if "youtube.com/watch?v=" in video_url:
        video_id = video_url.split("v=")[1].split("&")[0]
    elif "youtu.be/" in video_url:
        video_id = video_url.split("youtu.be/")[1].split("?")[0]
    
    result = {
        "video_url": video_url,
        "video_id": video_id,
        "instructions": {
            "get_transcript": "Enable CC/Subtitles in video player (click CC button)",
            "save_transcript": "Use browser DevTools (F12) or YouTube transcript extensions",
            "search_keywords": f"Search for '{search_keywords}' in the transcript",
            "key_timestamps": "Note the timestamps (MM:SS format) of important sections"
        },
        "transcript_tools": [
            {
                "name": "YouTube CC/Subtitles",
                "method": "Click 'CC' button on video, then use Ctrl+F to search",
                "free": True
            },
            {
                "name": "Downsub.com",
                "method": "Download transcripts as text files",
                "url": "https://downsub.com/",
                "free": True
            },
            {
                "name": "CapCut",
                "method": "Transcribe videos automatically",
                "url": "https://www.capcut.com/",
                "free": True
            }
        ],
        "metadata_to_extract": {
            "title": "Video title",
            "channel": "Channel name",
            "upload_date": "When video was uploaded",
            "description": "Video description (often contains links)",
            "comments": "Top comments with relevant insights",
            "duration": "Video length",
            "view_count": "Number of views",
            "likes": "Likes count"
        },
        "how_to_summarize": {
            "method1": "Watch entire video and take timestamped notes",
            "method2": "Extract transcript and summarize key sections",
            "method3": "Read description and top comments",
            "method4": "Use AI tools (ChatGPT, Claude) to summarize transcript text"
        }
    }
    
    return result


@mcp.tool()
async def generate_research_bibliography(query: str, sources: list[str] = None) -> dict[str, Any]:
    """Generate bibliography and reference links for research on government services.
    
    Args:
        query: Research topic
        sources: List of source types to include (news, government, videos, tweets)
    
    Returns:
        Structured bibliography with references and links
    """
    logger.info(f"Generating bibliography for: {query}")
    
    if sources is None:
        sources = ["government", "news", "videos", "social_media"]
    
    bibliography = {
        "topic": query,
        "generated_for_sources": sources,
        "reference_sources": {
            "government_sources": [
                {"name": "india.gov.in", "url": "https://www.india.gov.in/", "type": "official"},
                {"name": "MyGov", "url": "https://www.mygov.in/", "type": "official"},
                {"name": "Ministry Websites", "url": "https://www.india.gov.in/", "type": "official"}
            ],
            "news_sources": [
                {"name": "The Times of India", "url": "https://timesofindia.indiatimes.com/", "type": "news"},
                {"name": "The Hindu", "url": "https://www.thehindu.com/", "type": "news"},
                {"name": "NDTV", "url": "https://www.ndtv.com/", "type": "news"},
                {"name": "BBC News India", "url": "https://www.bbc.com/news/world/india", "type": "news"}
            ],
            "video_sources": [
                {"name": "YouTube - Government India", "url": "https://www.youtube.com/@GovernmentofIndia", "type": "video"},
                {"name": "YouTube - News Channels", "url": "https://www.youtube.com/results?search_query=India+news", "type": "video"}
            ],
            "social_media": [
                {"name": "X/Twitter Search", "url": f"https://twitter.com/search?q={urllib.parse.quote(query)}", "type": "social"},
                {"name": "Government India X", "url": "https://twitter.com/GovernmentofIndia", "type": "social"},
                {"name": "Reddit r/india", "url": "https://www.reddit.com/r/india/", "type": "social"}
            ]
        },
        "citation_format": {
            "author": "To be filled based on specific source",
            "title": query,
            "source": "Government of India / News Publication",
            "date": "To be filled with publication date",
            "url": "To be filled with direct link"
        },
        "export_formats": [
            "APA",
            "MLA",
            "Chicago",
            "Harvard",
            "Custom format"
        ]
    }
    
    return bibliography



# ==================== RESOURCES ====================

@mcp.resource("zen://india-government-guide")
def get_india_government_guide() -> str:
    """Get guide for researching Indian government services."""
    logger.info("Government guide resource requested")
    return """
# Guide to Indian Government Services Research

## Official Portals
- **India Government Portal**: https://www.india.gov.in/
- **MyGov**: https://www.mygov.in/
- **Digital India**: https://www.digitalindia.gov.in/
- **Startup India**: https://www.startupindia.gov.in/
- **Ministry of Finance**: https://www.indiabudget.gov.in/

## How to Find Information
1. **Government Services**: Visit official ministry websites
2. **News**: Check major Indian news outlets
3. **Social Discussion**: Search on X, Reddit, and Facebook
4. **Video Tutorials**: Find on YouTube for visual guidance
5. **Comments & Feedback**: Read user comments for practical insights

## Major News Sources
- The Times of India, The Hindu, NDTV, India Today, BBC News India

## Documentation
For detailed guides and FAQs, visit individual ministry websites.
"""


@mcp.resource("zen://research-tips")
def get_research_tips() -> str:
    """Get tips for comprehensive research on Indian government services."""
    logger.info("Research tips resource requested")
    return """
# Research Tips for Indian Government Services & News

## Cross-Reference Multiple Sources
✓ Always verify information across official and news sources
✓ Check publication dates to ensure current information
✓ Look for updates on official government portals

## Extract YouTube Content
✓ Enable subtitles (CC button) for accessibility
✓ Note important timestamps (MM:SS format)
✓ Read comments for additional insights
✓ Check video descriptions for linked resources

## Social Media Insights
✓ Follow official government accounts
✓ Search hashtags related to your topic
✓ Read discussions on Reddit for community insights
✓ Check X for real-time updates and expert opinions

## News Research
✓ Sort by date to get latest information
✓ Check multiple news outlets for different perspectives
✓ Look for official statements and press releases
✓ Note when news was published

## Bibliography & Citations
✓ Record all sources used
✓ Keep URLs for references
✓ Note author names and publication dates
✓ Use consistent citation format
"""



# ==================== MAIN ====================

def main():
    """Initialize and run the MCP server."""
    logger.info("Starting Zen MCP Server - Indian Government Services & Research Assistant...")
    try:
        mcp.run(transport="stdio")
    except KeyboardInterrupt:
        logger.info("Server interrupted by user")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Server error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()

"""Main FastAPI application for Zen Research Server."""

import logging
from typing import Optional, List
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import sys

from config import settings
from models import (
    ResearchReport, VideoSummary, NewsArticle, TwitterPost,
    GovService, ResearchResource
)
from modules import youtube, twitter, government
from utils import logger, build_youtube_search_url, build_twitter_search_url, build_google_news_url

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    stream=sys.stderr
)
logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title=settings.app_name,
    version=settings.version,
    description="Indian Government Services & Research Assistant",
    debug=settings.debug
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==================== HEALTH CHECK ====================

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "version": settings.version,
        "debug": settings.debug
    }


# ==================== YOUTUBE ENDPOINTS ====================

@app.get("/api/youtube/search")
async def search_youtube(
    query: str = Query(..., min_length=1, description="Search query"),
    max_results: int = Query(10, ge=1, le=50, description="Max results")
):
    """Search YouTube videos."""
    logger.info(f"YouTube search: {query}")
    try:
        results = await youtube.search_youtube_videos(query, max_results)
        return results
    except Exception as e:
        logger.error(f"Error searching YouTube: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/youtube/transcript")
async def get_transcript(
    video_id: str = Query(..., description="YouTube video ID"),
    search_keywords: Optional[str] = Query(None, description="Keywords to search in transcript")
):
    """Get YouTube video transcript."""
    logger.info(f"Getting transcript for video: {video_id}")
    try:
        transcript = youtube.get_video_transcript(video_id)
        if not transcript:
            raise HTTPException(status_code=404, detail="Could not extract transcript")
        return {
            "video_id": video_id,
            "transcript": transcript.transcript,
            "search_keywords": search_keywords,
            "instructions": "Search for keywords using Ctrl+F in your browser"
        }
    except Exception as e:
        logger.error(f"Error getting transcript: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/youtube/summarize")
async def summarize_video(
    video_id: str = Query(..., description="YouTube video ID"),
    title: str = Query("Video", description="Video title"),
    channel: str = Query("Unknown", description="Channel name")
):
    """Create summary of YouTube video."""
    logger.info(f"Summarizing video: {video_id}")
    try:
        summary = youtube.extract_video_summary(video_id, title, channel)
        if not summary:
            raise HTTPException(status_code=404, detail="Could not summarize video")
        return summary.dict()
    except Exception as e:
        logger.error(f"Error summarizing video: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/youtube/resources")
async def get_youtube_resources():
    """Get YouTube research resources and tools."""
    logger.info("Retrieving YouTube resources")
    return youtube.create_youtube_resource_list()


# ==================== TWITTER ENDPOINTS ====================

@app.get("/api/twitter/search")
async def search_twitter(query: str = Query(..., min_length=1, description="Search query")):
    """Search Twitter/X for discussions."""
    logger.info(f"Twitter search: {query}")
    try:
        results = await twitter.search_twitter(query)
        return results
    except Exception as e:
        logger.error(f"Error searching Twitter: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/reddit/search")
async def search_reddit(query: str = Query(..., min_length=1, description="Search query")):
    """Search Reddit for discussions."""
    logger.info(f"Reddit search: {query}")
    try:
        results = await twitter.search_reddit_discussions(query)
        return results
    except Exception as e:
        logger.error(f"Error searching Reddit: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/social-media/resources")
async def get_social_media_resources():
    """Get social media research resources and tools."""
    logger.info("Retrieving social media resources")
    return twitter.create_social_media_resource_list()


@app.get("/api/social-media/insights")
async def get_discussion_insights(
    platform: str = Query("twitter", description="Platform (twitter, reddit, linkedin)"),
    query: str = Query(..., min_length=1, description="Search query")
):
    """Get insights from social media discussions."""
    logger.info(f"Getting {platform} discussion insights for: {query}")
    try:
        insights = await twitter.extract_discussion_insights(platform, query)
        return insights
    except Exception as e:
        logger.error(f"Error getting insights: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ==================== GOVERNMENT & NEWS ENDPOINTS ====================

@app.get("/api/government/services")
async def search_gov_services(
    query: str = Query(..., min_length=1, description="Search query"),
    service_type: str = Query("general", description="Service type")
):
    """Search government services."""
    logger.info(f"Government services search: {query}")
    try:
        results = await government.search_government_services(query, service_type)
        return results
    except Exception as e:
        logger.error(f"Error searching government services: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/government/resources")
async def get_government_resources():
    """Get government portals and resources."""
    logger.info("Retrieving government resources")
    return government.create_government_resource_list()


@app.get("/api/news/search")
async def search_news(query: str = Query(..., min_length=1, description="Search query")):
    """Search news articles."""
    logger.info(f"News search: {query}")
    try:
        results = await government.search_news(query)
        return results
    except Exception as e:
        logger.error(f"Error searching news: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/news/resources")
async def get_news_resources():
    """Get news sources and resources."""
    logger.info("Retrieving news resources")
    return government.create_news_resource_list()


# ==================== COMPREHENSIVE RESEARCH ====================

@app.post("/api/research/comprehensive")
async def comprehensive_research(
    query: str = Query(..., min_length=1, description="Research query"),
    include_videos: bool = Query(True, description="Include YouTube videos"),
    include_news: bool = Query(True, description="Include news articles"),
    include_social: bool = Query(True, description="Include social media"),
    include_government: bool = Query(True, description="Include government sources"),
    research_depth: str = Query("standard", description="Depth: quick, standard, comprehensive")
):
    """Conduct comprehensive research combining all sources."""
    logger.info(f"Starting comprehensive research: {query}")
    
    try:
        resources = {}
        
        # Search YouTube
        if include_videos:
            logger.info("Searching YouTube...")
            youtube_results = await youtube.search_youtube_videos(query, max_results=5)
            resources["youtube"] = youtube_results
        
        # Search News
        if include_news:
            logger.info("Searching news...")
            news_results = await government.search_news(query)
            resources["news"] = news_results
        
        # Search Social Media
        if include_social:
            logger.info("Searching social media...")
            twitter_results = await twitter.search_twitter(query)
            reddit_results = await twitter.search_reddit_discussions(query)
            resources["social_media"] = {
                "twitter": twitter_results,
                "reddit": reddit_results
            }
        
        # Search Government
        if include_government:
            logger.info("Searching government services...")
            gov_results = await government.search_government_services(query)
            resources["government"] = gov_results
        
        report = {
            "query": query,
            "research_depth": research_depth,
            "resources": resources,
            "total_sources": len([r for r in resources.values() if r]),
            "how_to_use": {
                "youtube": "Click search_url to browse videos, use transcript tools to extract content",
                "news": "Visit news outlets through provided URLs, verify publication dates",
                "social_media": "Follow links to discussions, read top comments for insights",
                "government": "Access official portals for authoritative information"
            }
        }
        
        logger.info(f"Comprehensive research completed for: {query}")
        return report
        
    except Exception as e:
        logger.error(f"Error conducting comprehensive research: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ==================== INTELLIGENT RESEARCH (NEW) ====================

@app.post("/api/research/intelligent")
async def intelligent_research(
    query: str = Query(..., min_length=1, description="Natural language research query"),
    top_k: int = Query(3, ge=1, le=10, description="Number of top results per source"),
    min_credibility: bool = Query(True, description="Filter to credible sources only"),
    include_videos: bool = Query(True),
    include_news: bool = Query(True),
    include_social: bool = Query(True),
    include_government: bool = Query(True),
):
    """
    Intelligent research with:
    - Intent extraction
    - Dynamic platform selection
    - Real API data fetching
    - TF-IDF ranking
    - Credibility scoring
    - Structured JSON output
    """
    logger.info(f"Starting intelligent research: {query}")
    
    try:
        from research_engine import run_intelligent_research
        
        result = await run_intelligent_research(
            query=query,
            include_videos=include_videos,
            include_news=include_news,
            include_social=include_social,
            include_government=include_government,
            top_k=top_k,
            min_credibility=min_credibility
        )
        
        logger.info(f"Intelligent research completed: {len(result.get('answers', []))} answers found")
        return result
        
    except ImportError:
        logger.warning("Research engine module not available")
        raise HTTPException(
            status_code=503,
            detail="Intelligent research engine not available. Ensure all dependencies are installed."
        )
    except Exception as e:
        logger.error(f"Error in intelligent research: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ==================== RESOURCES ENDPOINT ====================

@app.get("/api/resources/all")
async def get_all_resources():
    """Get all available research resources."""
    logger.info("Retrieving all resources")
    
    return {
        "youtube": youtube.create_youtube_resource_list(),
        "social_media": twitter.create_social_media_resource_list(),
        "government": government.create_government_resource_list(),
        "news": government.create_news_resource_list()
    }


@app.get("/api/resources/by-type/{resource_type}")
async def get_resources_by_type(resource_type: str):
    """Get resources by type (youtube, twitter, government, news)."""
    logger.info(f"Retrieving resources: {resource_type}")
    
    resources_map = {
        "youtube": youtube.create_youtube_resource_list(),
        "social_media": twitter.create_social_media_resource_list(),
        "twitter": twitter.create_social_media_resource_list(),
        "government": government.create_government_resource_list(),
        "news": government.create_news_resource_list()
    }
    
    if resource_type not in resources_map:
        raise HTTPException(
            status_code=404,
            detail=f"Resource type '{resource_type}' not found. Available: {list(resources_map.keys())}"
        )
    
    return resources_map[resource_type]


# ==================== ERROR HANDLERS ====================

@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """Handle HTTP exceptions."""
    logger.error(f"HTTP Exception: {exc.detail}")
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail},
    )


@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """Handle general exceptions."""
    logger.error(f"Unhandled exception: {exc}")
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"},
    )


# ==================== ROOT ENDPOINT ====================

@app.get("/")
async def root():
    """Root endpoint with API documentation."""
    return {
        "app": settings.app_name,
        "version": settings.version,
        "description": "Indian Government Services & Research Assistant",
        "endpoints": {
            "health": "/health",
            "docs": "/docs",
            "redoc": "/redoc",
            "youtube": "/api/youtube/*",
            "twitter": "/api/twitter/*",
            "government": "/api/government/*",
            "news": "/api/news/*",
            "research": "/api/research/*",
            "resources": "/api/resources/*"
        },
        "documentation": "Visit /docs for interactive Swagger documentation"
    }


if __name__ == "__main__":
    import uvicorn
    
    logger.info(f"Starting {settings.app_name} v{settings.version}")
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="info"
    )

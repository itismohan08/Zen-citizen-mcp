"""Data models for research results."""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime


class VideoMetadata(BaseModel):
    """YouTube video metadata."""
    
    video_id: str
    url: str
    title: str
    channel: str
    description: Optional[str] = None
    duration: Optional[int] = None  # in seconds
    view_count: Optional[int] = None
    like_count: Optional[int] = None
    upload_date: Optional[str] = None
    thumbnail_url: Optional[str] = None


class VideoTranscript(BaseModel):
    """Video transcript and extracted content."""
    
    video_id: str
    title: str
    transcript: str
    duration: Optional[int] = None
    language: str = "en"


class VideoSummary(BaseModel):
    """Summary of a single video."""
    
    video_id: str
    title: str
    channel: str
    url: str
    summary: str
    key_points: List[str] = []
    duration: Optional[int] = None
    view_count: Optional[int] = None


class ResearchReport(BaseModel):
    """Comprehensive research report."""
    
    query: str
    timestamp: datetime = Field(default_factory=datetime.now)
    research_depth: str = "standard"
    
    videos: List[VideoSummary] = []
    global_summary: Optional[str] = None
    important_points: List[str] = []
    
    news_sources: List[Dict[str, Any]] = []
    government_sources: List[Dict[str, str]] = []
    social_media: List[Dict[str, Any]] = []
    
    total_videos_analyzed: int = 0
    resources: Dict[str, Any] = {}


class NewsArticle(BaseModel):
    """News article metadata."""
    
    title: str
    url: str
    source: str
    published_date: Optional[str] = None
    summary: Optional[str] = None


class TwitterPost(BaseModel):
    """Twitter/X post data."""
    
    url: str
    author: str
    text: str
    likes: Optional[int] = None
    retweets: Optional[int] = None
    posted_date: Optional[str] = None


class GovService(BaseModel):
    """Government service information."""
    
    name: str
    description: Optional[str] = None
    url: str
    service_type: str
    ministry: Optional[str] = None


class ResearchResource(BaseModel):
    """Research resource with links and metadata."""
    
    name: str
    resource_type: str  # youtube, twitter, government, news
    url: str
    description: Optional[str] = None
    metadata: Dict[str, Any] = {}

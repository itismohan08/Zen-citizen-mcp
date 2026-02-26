"""YouTube research module."""

import logging
from typing import Optional, List, Dict, Any
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api.formatters import TextFormatter
import urllib.parse

from models import VideoMetadata, VideoSummary, VideoTranscript
from utils import logger, extract_video_id, summarize_text, extract_key_phrases, build_youtube_search_url
from config import settings

logger = logging.getLogger(__name__)


async def search_youtube_videos(query: str, max_results: int = 10) -> Dict[str, Any]:
    """Search YouTube videos and return search URL with instructions."""
    max_results = min(max_results, settings.max_results)
    
    logger.info(f"Searching YouTube for: {query}")
    
    search_url = build_youtube_search_url(query)
    
    recommended_channels_formatted = "\n".join([
        f"• **{channel}**" for channel in [
            "Government of India Official",
            "MyGov India",
            "India News",
            "Times Now News",
            "NDTV News",
            "The Wire",
            "Newslaundry"
        ]
    ])
    
    return {
        "query": query,
        "max_results": max_results,
        "search_url": search_url,
        "search_instruction": f"**Watch on YouTube**: {search_url}",
        "steps": [
            "1. Click the link above to search YouTube",
            "2. Browse videos related to your query",
            "3. Click on any video to watch",
            "4. Enable CC (Subtitles) for transcripts - turn on closed captions by clicking CC button",
            "5. Note timestamps for important sections (timestamps appear as [mm:ss] in subtitles)"
        ],
        "recommended_channels": f"**Recommended Channels**:\n{recommended_channels_formatted}",
        "tips": [
            "Look for official government channels for authentic information",
            "Check upload date to ensure information is current",
            "Read comments for additional context and corrections",
            "Use timestamps to jump to relevant sections"
        ]
    }


def get_video_transcript(video_id: str) -> Optional[VideoTranscript]:
    """Extract transcript from YouTube video."""
    try:
        logger.info(f"Extracting transcript for video: {video_id}")
        
        # Get available transcripts
        transcript_list = YouTubeTranscriptApi.list_transcripts(video_id)
        
        # Try to get English transcript, fallback to any available
        try:
            original = transcript_list.find_transcript(['en'])
            transcript = original.fetch()
        except:
            transcript = transcript_list.find_manually_created_transcript(['en']).fetch()
        
        # Format transcript to text
        formatter = TextFormatter()
        full_text = formatter.format_transcript(transcript)
        
        logger.info(f"Successfully extracted transcript for {video_id}")
        
        return VideoTranscript(
            video_id=video_id,
            title="Video",
            transcript=full_text,
            language="en"
        )
    except Exception as e:
        logger.error(f"Error getting transcript for {video_id}: {e}")
        return None


def extract_video_summary(video_id: str, title: str, channel: str = "Unknown") -> Optional[VideoSummary]:
    """Extract and summarize video content."""
    try:
        logger.info(f"Extracting summary for video: {video_id}")
        
        # Get transcript
        transcript_obj = get_video_transcript(video_id)
        if not transcript_obj:
            return None
        
        transcript_text = transcript_obj.transcript
        
        # Generate summary
        summary = summarize_text(transcript_text, max_lines=5)
        
        # Extract key points
        key_points = extract_key_phrases(transcript_text, num_phrases=5)
        
        video_summary = VideoSummary(
            video_id=video_id,
            title=title,
            channel=channel,
            url=f"https://www.youtube.com/watch?v={video_id}",
            summary=summary,
            key_points=key_points
        )
        
        logger.info(f"Successfully created summary for {video_id}")
        return video_summary
        
    except Exception as e:
        logger.error(f"Error extracting summary for {video_id}: {e}")
        return None


def create_global_summary(video_summaries: List[VideoSummary]) -> str:
    """Create a global summary from multiple video summaries."""
    if not video_summaries:
        return "No videos to summarize."
    
    logger.info(f"Creating global summary from {len(video_summaries)} videos")
    
    # Combine all summaries
    combined_text = " ".join([v.summary for v in video_summaries])
    
    # Create global summary
    global_summary = summarize_text(combined_text, max_lines=3)
    
    return global_summary


def get_all_important_points(video_summaries: List[VideoSummary]) -> List[str]:
    """Compile all important points from all videos."""
    all_points = []
    for summary in video_summaries:
        all_points.extend(summary.key_points)
    
    # Remove duplicates while preserving order
    seen = set()
    unique_points = []
    for point in all_points:
        if point not in seen:
            seen.add(point)
            unique_points.append(point)
    
    return unique_points


def create_youtube_resource_list() -> Dict[str, Any]:
    """Get list of YouTube resources for research."""
    
    tools = [
        ("YouTube Built-in Subtitles", "https://www.youtube.com", "Click CC button on video player for instant subtitles"),
        ("DownSub - Download Transcripts", "https://downsub.com/", "Download YouTube transcripts as text files"),
        ("Rev - Professional Transcription", "https://www.rev.com/", "High-quality transcription service"),
        ("Descript - Video to Text", "https://www.descript.com/", "Convert video to editable text format"),
        ("AutoCap - Auto Captions", "https://www.autocap.io/", "Add automatic captions to videos")
    ]
    
    tools_formatted = "\n".join([f"• **{name}**: {url}\n  {desc}" for name, url, desc in tools])
    
    return {
        "name": "YouTube Research Resources",
        "type": "video",
        "description": "Tools and methods for extracting information from YouTube",
        "search_instructions": "**Search on YouTube**: https://www.youtube.com/results?search_query={your-query}",
        "transcript_extraction_tools": f"**Transcript Extraction Tools**:\n{tools_formatted}",
        "how_to_get_captions": [
            "1. Open any YouTube video",
            "2. Click CC button at bottom right of player (if available)",
            "3. Choose language (usually English)",
            "4. Use Ctrl+F to search within subtitles",
            "5. Click timestamps to jump to sections"
        ],
        "info_to_extract": [
            "• Video title and channel name",
            "• Upload date and view count",
            "• Creator/Channel information",
            "• Transcript or subtitles",
            "• Key timestamps",
            "• Related videos",
            "• Comments with important insights"
        ],
        "tips": [
            "Prefer official government channels",
            "Check video length - use timestamps to jump",
            "Read pinned comments for corrections",
            "Sort comments by newest or most liked"
        ]
    }

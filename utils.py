"""Utility functions for research server."""

import logging
import re
import sys
from typing import Optional, List, Dict, Any
import httpx
import urllib.parse
from config import settings

# Configure logging to stderr (important for production servers)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    stream=sys.stderr
)
logger = logging.getLogger(__name__)

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"


async def fetch_url(url: str, timeout: Optional[int] = None) -> Optional[str]:
    """Safely fetch URL content with error handling."""
    if timeout is None:
        timeout = settings.request_timeout
    
    headers = {"User-Agent": USER_AGENT}
    try:
        async with httpx.AsyncClient(timeout=timeout) as client:
            response = await client.get(url, headers=headers, follow_redirects=True)
            response.raise_for_status()
            return response.text
    except Exception as e:
        logger.error(f"Error fetching {url}: {e}")
        return None


def extract_video_id(url: str) -> Optional[str]:
    """Extract YouTube video ID from URL."""
    try:
        if "youtube.com/watch?v=" in url:
            return url.split("v=")[1].split("&")[0]
        elif "youtu.be/" in url:
            return url.split("youtu.be/")[1].split("?")[0]
    except Exception as e:
        logger.error(f"Error extracting video ID: {e}")
    return None


def clean_text(text: str) -> str:
    """Clean and normalize text."""
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    # Remove special characters
    text = re.sub(r'[^\w\s\.\,\!\?\-]', '', text)
    return text


def extract_key_phrases(text: str, num_phrases: int = 5) -> List[str]:
    """Extract key phrases from text."""
    # Simple keyword extraction based on sentence breaks
    sentences = text.split('.')
    key_phrases = []
    
    for sentence in sentences:
        sentence = sentence.strip()
        if len(sentence) > 20 and len(key_phrases) < num_phrases:
            # Remove leading numbers or bullets
            cleaned = re.sub(r'^[\d\.\-\*\s]+', '', sentence).strip()
            if cleaned:
                key_phrases.append(cleaned)
    
    return key_phrases


def summarize_text(text: str, max_lines: int = 5) -> str:
    """Create a simple summary by extracting top sentences."""
    sentences = [s.strip() for s in text.split('.') if s.strip()]
    summary_sentences = sentences[:max_lines]
    return '. '.join(summary_sentences) + '.'


def build_youtube_search_url(query: str) -> str:
    """Build YouTube search URL."""
    return f"https://www.youtube.com/results?search_query={urllib.parse.quote(query)}"


def build_twitter_search_url(query: str) -> str:
    """Build Twitter search URL."""
    return f"https://twitter.com/search?q={urllib.parse.quote(query)}"


def build_google_news_url(query: str) -> str:
    """Build Google News search URL."""
    return f"https://news.google.com/search?q={urllib.parse.quote(query)}"


def get_video_info_dict(video_id: str, title: str, **kwargs) -> Dict[str, Any]:
    """Create a standard video info dictionary."""
    return {
        "video_id": video_id,
        "url": f"https://www.youtube.com/watch?v={video_id}",
        "title": title,
        **kwargs
    }


def paginate_results(results: List[Any], page: int = 1, page_size: int = 10) -> Dict[str, Any]:
    """Paginate list results."""
    total = len(results)
    start_idx = (page - 1) * page_size
    end_idx = start_idx + page_size
    
    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": (total + page_size - 1) // page_size,
        "results": results[start_idx:end_idx]
    }

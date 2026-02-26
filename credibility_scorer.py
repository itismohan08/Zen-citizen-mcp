"""Credibility scoring and source weighting system."""

import logging
from typing import Dict, List, Any
from enum import Enum

logger = logging.getLogger(__name__)


class SourceType(Enum):
    """Source type categories."""
    OFFICIAL_GOVERNMENT = "official_government"
    GOVERNMENT_SOCIAL = "government_social"
    NEWS_MAJOR = "news_major"
    OFFICIAL_CHANNEL = "official_channel"
    UNIVERSITY = "university"
    WIKI = "wiki"
    BLOG = "blog"
    COMMUNITY = "community"
    UNKNOWN = "unknown"


# Credibility weights for different sources
CREDIBILITY_WEIGHTS = {
    SourceType.OFFICIAL_GOVERNMENT: 0.95,
    SourceType.GOVERNMENT_SOCIAL: 0.90,
    SourceType.NEWS_MAJOR: 0.85,
    SourceType.OFFICIAL_CHANNEL: 0.85,
    SourceType.UNIVERSITY: 0.80,
    SourceType.WIKI: 0.70,
    SourceType.BLOG: 0.50,
    SourceType.COMMUNITY: 0.40,
    SourceType.UNKNOWN: 0.30,
}

# Official government domain patterns
OFFICIAL_GOV_DOMAINS = {
    "india.gov.in",
    "mygov.in",
    "startupindia.gov.in",
    "digitalindia.gov.in",
    "passport.gov.in",
    "pensionersportal.gov.in",
    "pib.gov.in",
    "mohfw.gov.in",
    "mhrd.gov.in",
    "labour.gov.in",
    "agricoop.nic.in",
    "uidai.gov.in",
    "indiapost.gov.in",
    "irctc.co.in",
    "sbi.co.in",
    "cbse.gov.in",
    "icse.org",
    "incometax.gov.in"
}

# Major news outlets
MAJOR_NEWS_OUTLETS = {
    "thehindu.com",
    "timesofindia.indiatimes.com",
    "ndtv.com",
    "indiatoday.in",
    "indianexpress.com",
    "hindustantimes.com",
    "deccanherald.com",
    "bbc.com",
    "reuters.com",
    "apnews.com"
}

# Official YouTube channels
OFFICIAL_CHANNELS = {
    "PIBIndia",
    "GovernmentofIndia",
    "MyGovIndia",
    "IndiaGovOfficial",
    "ModiOfficial"
}

# Verified Twitter/X accounts
VERIFIED_ACCOUNTS = {
    "PMOIndia",
    "GovernmentofIndia",
    "PIBIndia",
    "MoHFW_INDIA",
    "IndiaGovIndia"
}


def extract_domain(url: str) -> str:
    """Extract domain from URL."""
    try:
        from urllib.parse import urlparse
        domain = urlparse(url).netloc.lower()
        # Remove www. if present
        if domain.startswith("www."):
            domain = domain[4:]
        return domain
    except:
        return ""


def classify_source(
    url: str,
    channel_name: str = "",
    author: str = "",
    verified: bool = False,
    platform: str = ""
) -> SourceType:
    """Classify source credibility based on multiple factors."""
    
    domain = extract_domain(url)
    channel_lower = channel_name.lower()
    author_lower = author.lower()
    
    # Check official government sources
    if domain in OFFICIAL_GOV_DOMAINS or "gov.in" in domain:
        return SourceType.OFFICIAL_GOVERNMENT
    
    # Check official government social media
    if verified and (author_lower in VERIFIED_ACCOUNTS or author in VERIFIED_ACCOUNTS):
        return SourceType.GOVERNMENT_SOCIAL
    
    if channel_lower in OFFICIAL_CHANNELS or channel_name in OFFICIAL_CHANNELS:
        return SourceType.OFFICIAL_CHANNEL
    
    # Check major news outlets
    if domain in MAJOR_NEWS_OUTLETS:
        return SourceType.NEWS_MAJOR
    
    # Check universities
    if any(uni in domain for uni in [".edu", "university", "iit", "nit", "iiit"]):
        return SourceType.UNIVERSITY
    
    # Check wikis
    if "wiki" in domain:
        return SourceType.WIKI
    
    # Check community sources
    if "reddit" in domain or platform == "reddit":
        return SourceType.COMMUNITY
    
    # Blogs and personal sites
    if any(blog in domain for blog in ["blog", "medium", "substack", "wordpress"]):
        return SourceType.BLOG
    
    return SourceType.UNKNOWN


def calculate_credibility_score(
    url: str,
    channel_name: str = "",
    author: str = "",
    verified: bool = False,
    platform: str = "",
    engagement_metrics: Dict[str, Any] = None
) -> float:
    """Calculate comprehensive credibility score (0-1)."""
    
    if engagement_metrics is None:
        engagement_metrics = {}
    
    # Base score from source type
    source_type = classify_source(url, channel_name, author, verified, platform)
    base_score = CREDIBILITY_WEIGHTS.get(source_type, 0.3)
    
    # Engagement bonus (if available)
    engagement_bonus = 0
    if engagement_metrics:
        views = engagement_metrics.get("view_count", 0) or 0
        likes = engagement_metrics.get("like_count", 0) or 0
        comments = engagement_metrics.get("comment_count", 0) or 0
        
        # Normalize to 0-0.1 bonus
        total_engagement = min(views + likes * 10 + comments * 20, 100000)
        engagement_bonus = (total_engagement / 100000) * 0.1
    
    # Verified account bonus
    verified_bonus = 0.05 if verified else 0
    
    # Combine scores (capped at 1.0)
    final_score = min(base_score + engagement_bonus + verified_bonus, 1.0)
    
    logger.debug(f"Credibility score for {url}: {final_score:.2f} (type={source_type.value})")
    
    return final_score


def add_credibility_scores(results: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Add credibility scores to all results."""
    
    for result in results:
        credibility = calculate_credibility_score(
            url=result.get("url", ""),
            channel_name=result.get("channel", ""),
            author=result.get("author", ""),
            verified=result.get("verified", False),
            platform=result.get("platform", ""),
            engagement_metrics={
                "view_count": result.get("view_count"),
                "like_count": result.get("like_count"),
                "comment_count": result.get("comment_count")
            }
        )
        result["credibility_score"] = credibility
    
    return results


def weight_results_by_credibility(
    results: List[Dict[str, Any]],
    credibility_weight: float = 0.4
) -> List[Dict[str, Any]]:
    """Re-rank results with credibility weighting."""
    
    for result in results:
        if "relevance_score" in result and "credibility_score" in result:
            weighted = (
                result.get("relevance_score", 0) * (1 - credibility_weight) +
                result.get("credibility_score", 0) * credibility_weight
            )
            result["final_score"] = weighted
        elif "credibility_score" in result:
            result["final_score"] = result["credibility_score"]
    
    # Sort by final score
    results.sort(key=lambda x: x.get("final_score", 0), reverse=True)
    
    return results


def label_source_credibility(result: Dict[str, Any]) -> str:
    """Generate human-readable credibility label."""
    score = result.get("credibility_score", 0)
    source_type = extract_domain(result.get("url", ""))
    
    # Classify credibility level
    if score >= 0.85:
        label = "✓ Official/Highly Credible"
    elif score >= 0.70:
        label = "✓ Credible"
    elif score >= 0.50:
        label = "~ Moderately Credible"
    else:
        label = "! Low Credibility (Community Source)"
    
    result["credibility_label"] = label
    result["credibility_source_type"] = classify_source(result.get("url", "")).value
    
    return label


def get_trusted_sources_only(
    results: List[Dict[str, Any]],
    min_credibility: float = 0.70
) -> List[Dict[str, Any]]:
    """Filter to only trusted sources."""
    return [r for r in results if r.get("credibility_score", 0) >= min_credibility]


def create_credibility_report(
    results: List[Dict[str, Any]]
) -> Dict[str, Any]:
    """Create a credibility report for results."""
    
    report = {
        "total_results": len(results),
        "avg_credibility": sum(r.get("credibility_score", 0) for r in results) / len(results) if results else 0,
        "source_breakdown": {},
        "credibility_distribution": {
            "official": 0,
            "credible": 0,
            "moderate": 0,
            "low": 0
        }
    }
    
    for result in results:
        score = result.get("credibility_score", 0)
        source_type = result.get("credibility_source_type", "unknown")
        
        # Count by source type
        report["source_breakdown"][source_type] = report["source_breakdown"].get(source_type, 0) + 1
        
        # Count by credibility level
        if score >= 0.85:
            report["credibility_distribution"]["official"] += 1
        elif score >= 0.70:
            report["credibility_distribution"]["credible"] += 1
        elif score >= 0.50:
            report["credibility_distribution"]["moderate"] += 1
        else:
            report["credibility_distribution"]["low"] += 1
    
    return report


if __name__ == "__main__":
    # Test credibility scoring
    test_sources = [
        {
            "url": "https://www.india.gov.in/official-page",
            "channel": "GovernmentofIndia",
            "author": "Official",
            "verified": True,
            "platform": "youtube"
        },
        {
            "url": "https://reddit.com/r/india/discussion",
            "channel": "",
            "author": "random_user",
            "verified": False,
            "platform": "reddit"
        },
        {
            "url": "https://timesofindia.indiatimes.com/article",
            "title": "News Article",
            "author": "Journalist",
            "verified": False,
            "platform": "news"
        }
    ]
    
    for source in test_sources:
        score = calculate_credibility_score(
            url=source.get("url"),
            channel_name=source.get("channel"),
            author=source.get("author"),
            verified=source.get("verified", False),
            platform=source.get("platform")
        )
        print(f"{source['url']}: {score:.2f}")

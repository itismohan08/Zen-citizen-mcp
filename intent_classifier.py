"""Intent extraction and classification for user queries."""

import logging
import re
from typing import Dict, List, Tuple, Any
from enum import Enum

logger = logging.getLogger(__name__)

# Domain keywords mapping
DOMAIN_KEYWORDS = {
    "passport": ["passport", "travel", "visa", "international", "document", "renewal"],
    "education": ["school", "exam", "10th", "12th", "marks", "certificate", "board", "admission", "scholarship", "college"],
    "tax": ["tax", "income", "gst", "financial", "return", "itr", "deduction", "filing"],
    "health": ["health", "insurance", "medical", "ayushman", "doctor", "hospital", "disease", "vaccine"],
    "driving": ["driving", "license", "vehicle", "transport", "road", "registration", "permit"],
    "pension": ["pension", "retirement", "social security", "benefits", "elderly", "senior"],
    "business": ["startup", "business", "registration", "gst", "license", "enterprise", "company"],
    "aadhaar": ["aadhaar", "uid", "identity", "enrol"],
    "agriculture": ["farming", "agriculture", "crop", "soil", "fertilizer", "subsidy"],
    "employment": ["job", "employment", "labor", "wage", "contract", "work"]
}

# Platform indicators
PLATFORM_INDICATORS = {
    "youtube": ["video", "watch", "tutorial", "channel", "stream", "youtube"],
    "reddit": ["reddit", "forum", "discussion", "community", "ask", "thread"],
    "twitter": ["twitter", "tweet", "x.com", "trending", "discuss"],
    "government": ["official", "gov", "portal", "service", "government", "ministry", "department"],
    "news": ["news", "article", "media", "report", "daily", "morning", "evening"]
}

# Intent types
class QueryIntent(Enum):
    HOW_TO = "how_to"  # How to get/do something
    WHAT_IS = "what_is"  # What is/definition
    WHERE_TO = "where_to"  # Where to go/apply
    WHEN = "when"  # When can I apply/do it
    COST = "cost"  # How much does it cost
    ELIGIBILITY = "eligibility"  # Am I eligible
    STATUS = "status"  # Check status
    DOCUMENT = "document"  # Document related
    GENERAL = "general"  # General inquiry


def classify_domain(query: str) -> str:
    """Classify query into government domain."""
    query_lower = query.lower()
    
    # Count keyword matches per domain
    domain_scores: Dict[str, int] = {domain: 0 for domain in DOMAIN_KEYWORDS.keys()}
    
    for domain, keywords in DOMAIN_KEYWORDS.items():
        for keyword in keywords:
            if keyword in query_lower:
                domain_scores[domain] += 1
    
    # Return domain with highest score, default to general
    best_domain = max(domain_scores, key=domain_scores.get)
    return best_domain if domain_scores[best_domain] > 0 else "general"


def extract_intent(query: str) -> QueryIntent:
    """Extract primary intent from query."""
    query_lower = query.lower()
    
    # Check for specific intent patterns
    if re.search(r"how\s+(do|can|to|to get|to apply)", query_lower):
        return QueryIntent.HOW_TO
    elif re.search(r"what\s+(is|are|does|do)", query_lower):
        return QueryIntent.WHAT_IS
    elif re.search(r"where\s+(to|can)", query_lower):
        return QueryIntent.WHERE_TO
    elif re.search(r"when\s+(can|to)", query_lower):
        return QueryIntent.WHEN
    elif re.search(r"cost|fee|price|how\s+much", query_lower):
        return QueryIntent.COST
    elif re.search(r"eligible|eligibility|qualify|requirements", query_lower):
        return QueryIntent.ELIGIBILITY
    elif re.search(r"status|check|track", query_lower):
        return QueryIntent.STATUS
    elif re.search(r"certificate|mark|document|form|application", query_lower):
        return QueryIntent.DOCUMENT
    else:
        return QueryIntent.GENERAL


def select_platforms(query: str, domain: str) -> List[str]:
    """Dynamically select which platforms to query based on query and domain."""
    query_lower = query.lower()
    selected = []
    
    # Government queries - prioritize official sources
    if "gov" in query_lower or "official" in query_lower or "ministry" in query_lower:
        selected.append("government")
    
    # Check for explicit platform mentions
    for platform, keywords in PLATFORM_INDICATORS.items():
        for keyword in keywords:
            if keyword in query_lower:
                selected.append(platform)
                break
    
    # If no explicit platform mentioned, use domain-based selection
    if not selected:
        # How-to questions often benefit from video/tutorial content
        if "how" in query_lower:
            selected.extend(["government", "youtube", "reddit"])
        # News/current topics
        elif "news" in query_lower or "today" in query_lower:
            selected.extend(["news", "twitter"])
        # General inquiries
        else:
            selected.extend(["government", "reddit", "youtube"])
    
    # Always prioritize official government sources
    if "government" not in selected and domain != "general":
        selected.insert(0, "government")
    
    return list(dict.fromkeys(selected))  # Remove duplicates while preserving order


def extract_keywords(query: str) -> List[str]:
    """Extract key search terms from query."""
    # Remove common words
    stopwords = {"how", "to", "get", "do", "i", "a", "an", "the", "is", "are", "can", "do", "my", "if", "me", "lost"}
    
    # Tokenize by spaces and punctuation
    words = re.findall(r'\b\w+\b', query.lower())
    
    # Filter out stopwords and short words
    keywords = [w for w in words if w not in stopwords and len(w) > 2]
    
    return keywords


def analyze_query(query: str) -> Dict[str, Any]:
    """Complete analysis of user query."""
    logger.info(f"Analyzing query: {query}")
    
    domain = classify_domain(query)
    intent = extract_intent(query)
    platforms = select_platforms(query, domain)
    keywords = extract_keywords(query)
    
    analysis = {
        "original_query": query,
        "domain": domain,
        "intent": intent.value,
        "intent_enum": intent,
        "platforms": platforms,
        "keywords": keywords,
        "search_terms": " ".join(keywords)
    }
    
    logger.info(f"Analysis result: domain={domain}, intent={intent.value}, platforms={platforms}")
    
    return analysis


# Example usage
if __name__ == "__main__":
    test_queries = [
        "How do I recover my 10th board certificate if lost?",
        "What are the benefits of Ayushman Bharat?",
        "Where can I apply for a passport?",
        "How much does it cost to get an Aadhaar?",
        "Find news about digital India schemes",
    ]
    
    for query in test_queries:
        result = analyze_query(query)
        print(f"\nQuery: {query}")
        print(f"  Domain: {result['domain']}")
        print(f"  Intent: {result['intent']}")
        print(f"  Platforms: {result['platforms']}")
        print(f"  Keywords: {result['keywords']}")

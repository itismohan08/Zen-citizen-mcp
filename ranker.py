"""TF-IDF ranking and relevance filtering system."""

import logging
from typing import List, Dict, Any, Tuple
import math
from collections import Counter

logger = logging.getLogger(__name__)


def tokenize(text: str) -> List[str]:
    """Tokenize text into words."""
    import re
    text = text.lower()
    # Remove punctuation and split
    words = re.findall(r'\b\w+\b', text)
    
    # Filter stopwords
    stopwords = {
        "the", "a", "an", "and", "or", "but", "in", "on", "at", "to", "for",
        "of", "is", "are", "was", "were", "be", "been", "being", "have", "has",
        "had", "do", "does", "did", "will", "would", "should", "could", "may",
        "might", "can", "must", "i", "you", "he", "she", "it", "we", "they",
        "my", "your", "his", "her", "its", "our", "their", "this", "that",
        "these", "those", "what", "which", "who", "why", "how", "if", "as"
    }
    
    return [w for w in words if w not in stopwords and len(w) > 2]


def calculate_tf(tokens: List[str], vocabulary: set) -> Dict[str, float]:
    """Calculate term frequency."""
    tf = {}
    total = len(tokens)
    
    if total == 0:
        return tf
    
    counter = Counter(tokens)
    for word, count in counter.items():
        if word in vocabulary:
            tf[word] = count / total
    
    return tf


def calculate_idf(documents: List[List[str]], vocabulary: set) -> Dict[str, float]:
    """Calculate inverse document frequency."""
    idf = {}
    total_docs = len(documents)
    
    if total_docs == 0:
        return idf
    
    for word in vocabulary:
        doc_count = sum(1 for doc in documents if word in doc)
        if doc_count > 0:
            idf[word] = math.log(total_docs / doc_count)
    
    return idf


def calculate_tfidf_similarity(query_tokens: List[str], doc_tokens: List[str]) -> float:
    """Calculate TF-IDF based cosine similarity."""
    if not query_tokens or not doc_tokens:
        return 0.0
    
    # Create vocabulary from both
    vocabulary = set(query_tokens + doc_tokens)
    
    # Calculate TF-IDF vectors
    query_tf = calculate_tf(query_tokens, vocabulary)
    doc_tf = calculate_tf(doc_tokens, vocabulary)
    
    # For query vs document, use simplified IDF
    idf = calculate_idf([doc_tokens], vocabulary)
    
    # Calculate query vector
    query_vector = {}
    for word in vocabulary:
        tf = query_tf.get(word, 0)
        idf_val = idf.get(word, 0)
        query_vector[word] = tf * idf_val
    
    # Calculate document vector
    doc_vector = {}
    for word in vocabulary:
        tf = doc_tf.get(word, 0)
        idf_val = idf.get(word, 0)
        doc_vector[word] = tf * idf_val
    
    # Cosine similarity
    dot_product = sum(query_vector.get(w, 0) * doc_vector.get(w, 0) for w in vocabulary)
    
    query_magnitude = math.sqrt(sum(v**2 for v in query_vector.values()))
    doc_magnitude = math.sqrt(sum(v**2 for v in doc_vector.values()))
    
    if query_magnitude == 0 or doc_magnitude == 0:
        return 0.0
    
    similarity = dot_product / (query_magnitude * doc_magnitude)
    return similarity


def rank_results(
    query: str,
    results: List[Dict[str, Any]],
    text_field: str = "text",
    title_field: str = "title",
    top_k: int = 3
) -> List[Tuple[Dict[str, Any], float]]:
    """Rank results by relevance using TF-IDF similarity."""
    
    query_tokens = tokenize(query)
    
    if not query_tokens:
        logger.warning("No valid tokens in query")
        return [(r, 0.0) for r in results[:top_k]]
    
    logger.info(f"Ranking {len(results)} results for query: {query}")
    
    scored_results = []
    
    for result in results:
        # Combine title and text for ranking
        text_content = result.get(text_field, "")
        title_content = result.get(title_field, "")
        combined_text = f"{title_content} {text_content}"
        
        tokens = tokenize(combined_text)
        
        # Calculate relevance score
        relevance = calculate_tfidf_similarity(query_tokens, tokens)
        
        scored_results.append((result, relevance))
    
    # Sort by relevance (descending)
    scored_results.sort(key=lambda x: x[1], reverse=True)
    
    # Return top K with score > threshold
    threshold = 0.01
    filtered = [(r, s) for r, s in scored_results if s > threshold]
    
    if not filtered:
        # If no results pass threshold, return top matches anyway
        filtered = scored_results[:top_k]
    
    logger.info(f"Top {top_k} results after ranking")
    
    return filtered[:top_k]


def filter_low_relevance(
    results: List[Dict[str, Any]],
    min_score: float = 0.1
) -> List[Dict[str, Any]]:
    """Filter out results with relevance score below threshold."""
    return [r for r in results if r.get("relevance_score", 1.0) >= min_score]


def remove_duplicates(results: List[Dict[str, Any]], key_field: str = "url") -> List[Dict[str, Any]]:
    """Remove duplicate results based on key field."""
    seen = set()
    unique = []
    
    for result in results:
        key = result.get(key_field)
        if key and key not in seen:
            seen.add(key)
            unique.append(result)
    
    return unique


def rank_by_engagement(results: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Rank results by engagement metrics (views, likes, comments)."""
    
    def engagement_score(result: Dict[str, Any]) -> float:
        """Calculate engagement score for a result."""
        views = result.get("view_count", 0) or 0
        likes = result.get("like_count", 0) or 0
        comments = result.get("comment_count", 0) or 0
        score = result.get("score", 0) or 0
        
        # Weighted engagement
        engagement = (views * 0.1 + likes * 1 + comments * 2 + score * 0.5)
        return engagement
    
    results_with_score = [
        (r, engagement_score(r)) for r in results
    ]
    
    results_with_score.sort(key=lambda x: x[1], reverse=True)
    return [r[0] for r in results_with_score]


def combine_rankings(
    relevance_ranked: List[Tuple[Dict[str, Any], float]],
    engagement_ranked: List[Dict[str, Any]],
    relevance_weight: float = 0.7,
    engagement_weight: float = 0.3
) -> List[Dict[str, Any]]:
    """Combine relevance and engagement rankings."""
    
    # Create position-based scoring
    combined_scores: Dict[str, float] = {}
    
    # Relevance scores
    for idx, (result, score) in enumerate(relevance_ranked):
        url = result.get("url", str(idx))
        rel_score = (1 - (idx / len(relevance_ranked))) * relevance_weight
        combined_scores[url] = combined_scores.get(url, 0) + rel_score
    
    # Engagement scores
    for idx, result in enumerate(engagement_ranked):
        url = result.get("url", str(idx))
        eng_score = (1 - (idx / len(engagement_ranked))) * engagement_weight
        combined_scores[url] = combined_scores.get(url, 0) + eng_score
    
    # Reconstruct results with combined score
    results_with_combined = []
    for result in relevance_ranked + engagement_ranked:
        url = result[0].get("url", "") if isinstance(result, tuple) else result.get("url", "")
        if url in combined_scores:
            res = result[0] if isinstance(result, tuple) else result
            res["combined_score"] = combined_scores[url]
            results_with_combined.append(res)
    
    # Remove duplicates and sort
    unique_results = remove_duplicates(results_with_combined)
    unique_results.sort(key=lambda x: x.get("combined_score", 0), reverse=True)
    
    return unique_results


if __name__ == "__main__":
    # Test TF-IDF ranking
    test_query = "how to get passport in india"
    test_results = [
        {
            "title": "How to Apply for Passport in India",
            "text": "Step by step guide to apply for passport online",
            "url": "https://example.com/1"
        },
        {
            "title": "India Travel Guide",
            "text": "Tourism information about India",
            "url": "https://example.com/2"
        },
        {
            "title": "Passport Application Process",
            "text": "Official process to get a passport",
            "url": "https://example.com/3"
        }
    ]
    
    ranked = rank_results(test_query, test_results, text_field="text", title_field="title", top_k=2)
    print(f"\nQuery: {test_query}")
    for result, score in ranked:
        print(f"  {result['title']}: {score:.3f}")

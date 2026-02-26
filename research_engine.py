"""Intelligent research orchestrator - combines all modules."""

import logging
from typing import Dict, List, Any, Optional
import asyncio

from intent_classifier import analyze_query, classify_domain, extract_intent
from api_clients import YouTubeClient, RedditClient, TwitterClient
from ranker import rank_results, remove_duplicates, rank_by_engagement
from credibility_scorer import (
    add_credibility_scores,
    weight_results_by_credibility,
    label_source_credibility,
    get_trusted_sources_only,
    create_credibility_report
)

logger = logging.getLogger(__name__)


class IntelligentResearchEngine:
    """Main orchestrator for intelligent research."""
    
    def __init__(self):
        self.youtube = YouTubeClient()
        self.reddit = RedditClient()
        self.twitter = TwitterClient()
    
    async def research(
        self,
        query: str,
        include_videos: bool = True,
        include_news: bool = True,
        include_social: bool = True,
        include_government: bool = True,
        top_k: int = 3,
        min_credibility: bool = True
    ) -> Dict[str, Any]:
        """
        Conduct comprehensive research on a topic.
        Transparently fetches from all available resources and presents unified answers.
        
        Args:
            query: Natural language research query
            include_videos: Include video content
            include_news: Include news articles
            include_social: Include social media discussions
            include_government: Include official government sources
            top_k: Number of top answers to return
            min_credibility: Filter to credible sources only
        
        Returns:
            Structured research results with unified answers and sources
        """
        
        logger.info(f"Starting intelligent research for: {query}")
        
        # Analyze the query
        analysis = analyze_query(query)
        logger.info(f"Query analysis: domain={analysis['domain']}, intent={analysis['intent']}")
        
        # Fetch results from ALL available sources transparently
        all_results = []
        
        # Fetch from all enabled sources in parallel
        tasks = []
        
        # YouTube videos
        if include_videos:
            logger.info("Searching videos...")
            tasks.append(self._fetch_youtube(query))
        
        # Reddit discussions
        if include_social:
            logger.info("Searching discussions...")
            tasks.append(self._fetch_reddit(query))
        
        # Twitter/Social updates
        if include_social:
            logger.info("Searching updates...")
            tasks.append(self._fetch_twitter(query))
        
        # Execute all fetches in parallel
        results_list = await asyncio.gather(*tasks, return_exceptions=True)
        
        # Combine all results, filtering out errors
        for results in results_list:
            if isinstance(results, Exception):
                logger.warning(f"Fetch error: {results}")
                continue
            if results:
                all_results.extend(results)
        
        # Remove duplicates
        all_results = remove_duplicates(all_results, key_field="url")
        logger.info(f"Total sources found: {len(all_results)}")
        
        # Prepare fields for ranking
        # Normalize field names
        for result in all_results:
            if "text" not in result and "description" in result:
                result["text"] = result["description"]
            if "text" not in result and "body" in result:
                result["text"] = result["body"]
        
        # Rank by relevance using TF-IDF
        ranked_results = rank_results(
            query,
            all_results,
            text_field="text",
            title_field="title",
            top_k=top_k * 3  # Get more to filter by credibility
        )
        
        # Convert rankings to dict format
        results_with_relevance = []
        for result, relevance_score in ranked_results:
            result["relevance_score"] = relevance_score
            results_with_relevance.append(result)
        
        logger.info(f"Top {len(results_with_relevance)} sources after relevance ranking")
        
        # Add credibility scores
        results_with_credibility = add_credibility_scores(results_with_relevance)
        
        # Add credibility labels
        for result in results_with_credibility:
            label_source_credibility(result)
        
        # Filter by credibility if requested
        if min_credibility:
            results_filtered = get_trusted_sources_only(results_with_credibility, min_credibility=0.5)
            logger.info(f"Credible sources after filtering: {len(results_filtered)}")
        else:
            results_filtered = results_with_credibility
        
        # Weight by credibility
        final_results = weight_results_by_credibility(results_filtered, credibility_weight=0.4)
        
        # Take top K
        final_results = final_results[:top_k]
        
        # Create summary report
        report = {
            "query": query,
            "analysis": {
                "domain": analysis["domain"],
                "intent": analysis["intent"],
                "keywords": analysis["keywords"]
            },
            "answers": self._format_as_answers(final_results),
            "credibility_report": create_credibility_report(final_results),
            "total_sources": len(all_results),
            "answers_count": len(final_results)
        }
        
        logger.info(f"Research complete: {report['answers_count']} answers returned")
        
        return report
    
    async def _fetch_youtube(self, query: str) -> List[Dict[str, Any]]:
        """Fetch YouTube videos."""
        try:
            results = await self.youtube.search_videos(query, max_results=10)
            for r in results:
                r["source"] = "Video"
                r["source_type"] = "video"
            return results
        except Exception as e:
            logger.warning(f"YouTube fetch failed: {e}")
            return []
    
    async def _fetch_reddit(self, query: str) -> List[Dict[str, Any]]:
        """Fetch Reddit discussions."""
        try:
            results = await self.reddit.search_discussions(query, limit=10)
            for r in results:
                r["source"] = "Discussion"
                r["source_type"] = "discussion"
            return results
        except Exception as e:
            logger.warning(f"Reddit fetch failed: {e}")
            return []
    
    async def _fetch_twitter(self, query: str) -> List[Dict[str, Any]]:
        """Fetch Twitter/social updates."""
        try:
            results = await self.twitter.search_tweets(query, max_results=10)
            for r in results:
                r["source"] = "Update"
                r["source_type"] = "update"
            return results
        except Exception as e:
            logger.warning(f"Twitter fetch failed: {e}")
            return []
    
    def _format_as_answers(self, results: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Format results as unified answers/solutions."""
        answers = []
        
        for idx, result in enumerate(results, 1):
            answer = {
                "id": idx,
                "answer": self._create_summary(result),
                "source_url": result.get("url", ""),
                "credibility": {
                    "score": round(result.get("credibility_score", 0), 2),
                    "assessment": result.get("credibility_label", "Moderate credibility")
                },
                "relevance_score": round(result.get("relevance_score", 0), 2),
                "additional_info": {
                    "source_title": result.get("title", ""),
                    "author": result.get("author", result.get("channel", "")),
                    "published": result.get("published_at", result.get("created_utc", ""))
                }
            }
            
            # Add engagement if available
            engagement = {}
            if result.get("view_count"):
                engagement["views"] = result.get("view_count")
            if result.get("like_count"):
                engagement["likes"] = result.get("like_count")
            if result.get("comment_count"):
                engagement["comments"] = result.get("comment_count")
            if result.get("score"):
                engagement["score"] = result.get("score")
            
            if engagement:
                answer["engagement"] = engagement
            
            answers.append(answer)
        
        return answers
    
    def _create_summary(self, result: Dict[str, Any]) -> str:
        """Create concise summary from result."""
        
        # Use title + description/text
        title = result.get("title", "")
        text = result.get("text", "") or result.get("description", "") or result.get("body", "")
        
        # Truncate text to 300 chars
        text = text[:300] if text else ""
        
        if title and text:
            return f"{title}. {text}"
        elif title:
            return title
        else:
            return text
    
    async def close(self):
        """Close API connections."""
        await self.youtube.close()
        await self.twitter.close()
        await self.chatgpt.close()


async def run_intelligent_research(
    query: str,
    **kwargs
) -> Dict[str, Any]:
    """Convenience function to run research."""
    engine = IntelligentResearchEngine()
    try:
        result = await engine.research(query, **kwargs)
        return result
    finally:
        await engine.close()


if __name__ == "__main__":
    import asyncio
    import json
    
    async def test():
        result = await run_intelligent_research(
            "How to get a passport in India",
            top_k=3
        )
        print(json.dumps(result, indent=2, default=str))
    
    asyncio.run(test())

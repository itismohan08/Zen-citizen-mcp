"""OpenAI ChatGPT API client for intelligent research."""

import logging
import os
from typing import Dict, List, Any, Optional
from datetime import datetime

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None

logger = logging.getLogger(__name__)


class ChatGPTClient:
    """Client for querying ChatGPT API."""
    
    def __init__(self):
        """Initialize ChatGPT client."""
        self.api_key = os.getenv("OPENAI_API_KEY")
        self.client = None
        self.available = False
        
        if self.api_key:
            try:
                self.client = OpenAI(api_key=self.api_key)
                self.available = True
                logger.info("✓ ChatGPT client initialized")
            except Exception as e:
                logger.warning(f"ChatGPT initialization failed: {e}")
                self.available = False
        else:
            logger.warning("OPENAI_API_KEY not configured")
    
    async def get_answer(
        self,
        query: str,
        domain: str = "general",
        intent: str = "general"
    ) -> Optional[Dict[str, Any]]:
        """
        Get ChatGPT answer to a question.
        
        Args:
            query: Natural language question
            domain: Domain classification (context for better answers)
            intent: Query intent (how_to, what_is, etc.)
        
        Returns:
            Result dict with answer, metadata
        """
        if not self.available or not self.client:
            logger.debug("ChatGPT not available")
            return None
        
        try:
            # Build context-aware prompt
            prompt = self._build_prompt(query, domain, intent)
            
            logger.info(f"Querying ChatGPT: {query[:50]}...")
            
            # Call ChatGPT API
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",  # or "gpt-4" if available
                messages=[
                    {
                        "role": "system",
                        "content": "You are a helpful assistant providing accurate, concise answers to Indian government services and civic questions. Provide clear, structured answers without excessive details unless asked for more information."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7,
                max_tokens=500
            )
            
            # Extract answer
            answer_text = response.choices[0].message.content.strip()
            
            # Format as research result
            result = {
                "title": f"AI-Generated Answer: {query[:50]}",
                "text": answer_text,
                "description": answer_text[:300],
                "url": "https://openai.com/",  # Reference to ChatGPT
                "author": "ChatGPT",
                "channel": "OpenAI",
                "published_at": datetime.now().isoformat(),
                "view_count": 0,  # Not applicable for AI
                "like_count": 0,
                "comment_count": 0,
                "verified": True,  # ChatGPT is verified
                "source_type": "ai_generated",
                "credibility_source": "openai"
            }
            
            logger.info(f"✓ ChatGPT answered: {len(answer_text)} chars")
            return result
            
        except Exception as e:
            logger.error(f"ChatGPT API error: {e}")
            return None
    
    def _build_prompt(self, query: str, domain: str, intent: str) -> str:
        """Build context-aware prompt for ChatGPT."""
        
        # Base prompt
        prompt = f"Question: {query}\n\n"
        
        # Add domain context
        if domain and domain != "general":
            prompt += f"Context: This question is about {domain}.\n"
        
        # Add intent-specific guidance
        if intent == "how_to":
            prompt += "Please provide step-by-step instructions if applicable.\n"
        elif intent == "what_is":
            prompt += "Please provide a clear definition or explanation.\n"
        elif intent == "eligibility":
            prompt += "Please provide eligibility criteria clearly.\n"
        elif intent == "cost":
            prompt += "Please provide pricing/cost information.\n"
        
        prompt += "\nProvide a concise, accurate answer:"
        
        return prompt
    
    async def close(self):
        """Close client connection."""
        # OpenAI client doesn't need explicit closing
        pass


# Convenience function for async context
async def get_chatgpt_answer(query: str, domain: str = "general", intent: str = "general") -> Optional[Dict[str, Any]]:
    """Get ChatGPT answer conveniently."""
    client = ChatGPTClient()
    return await client.get_answer(query, domain, intent)

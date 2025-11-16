"""Gemini API agent using httpx for async requests."""

import httpx
import os
import logging
from typing import Optional
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)


class GeminiAgent:
    """Gemini API agent that makes async HTTP requests to Gemini API (free-tier)."""
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize Gemini API agent.
        
        Args:
            api_key: Gemini API key (defaults to GEMINI_API_KEY env var)
        """
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        # Use models/gemini-pro (legacy, still supported) or try gemini-1.5-pro-latest
        # For v1beta API, we need to use the format without the "models/" prefix
        self.model = "gemini-pro"  # Legacy model, still works on v1beta
        # Use v1beta API
        self.base_url = f"https://generativelanguage.googleapis.com/v1beta/models/{self.model}:generateContent"
        self.timeout = 60.0  # 60 second timeout
        
        if not self.api_key:
            logger.warning("GEMINI_API_KEY not found in environment variables")
    
    async def process(self, prompt: str) -> Optional[str]:
        """
        Process a prompt using Gemini API.
        
        Args:
            prompt: User prompt or subtask prompt
            
        Returns:
            Generated text or None if error occurs
        """
        if not self.api_key:
            logger.error("Gemini API key not available")
            return None
        
        try:
            logger.info(f"Gemini agent processing prompt (length: {len(prompt)})")
            
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                # Use Gemini API endpoint with API key as query parameter
                # Try v1 API first, fallback to v1beta if needed
                url = f"https://generativelanguage.googleapis.com/v1/models/gemini-1.5-flash-latest:generateContent?key={self.api_key}"
                
                payload = {
                    "contents": [{
                        "parts": [{
                            "text": prompt
                        }]
                    }],
                    "generationConfig": {
                        "temperature": 0.7,
                    }
                }
                
                response = await client.post(url, json=payload)
                response.raise_for_status()
                
                result_json = response.json()
                
                # Extract text from Gemini response
                # Gemini API structure: candidates[0].content.parts[0].text
                candidates = result_json.get("candidates", [])
                if not candidates:
                    logger.warning("Gemini API returned no candidates")
                    return None
                
                content = candidates[0].get("content", {})
                parts = content.get("parts", [])
                if not parts:
                    logger.warning("Gemini API returned no content parts")
                    return None
                
                result = parts[0].get("text", "")
                
                if not result:
                    logger.warning("Gemini agent returned empty response")
                    return None
                
                logger.info(f"Gemini agent completed successfully (response length: {len(result)})")
                return result
                
        except httpx.HTTPStatusError as e:
            logger.error(f"Gemini API HTTP error: {e.response.status_code} - {e.response.text}")
            return None
        except httpx.RequestError as e:
            logger.error(f"Gemini API request error: {str(e)}")
            return None
        except Exception as e:
            logger.error(f"Gemini agent error: {str(e)}", exc_info=True)
            return None


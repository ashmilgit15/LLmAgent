"""OpenRouter API agent using httpx for async requests."""

import httpx
import os
import logging
from typing import Optional
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)


class OpenRouterAgent:
    """OpenRouter API agent that makes async HTTP requests to OpenRouter API (free-tier)."""
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize OpenRouter API agent.
        
        Args:
            api_key: OpenRouter API key (defaults to OPENROUTER_API_KEY env var)
        """
        self.api_key = api_key or os.getenv("OPENROUTER_API_KEY")
        self.base_url = "https://openrouter.ai/api/v1/chat/completions"
        # Using a free-tier model - you can change this to any model on OpenRouter
        # Try using meta-llama/llama-3.2-3b-instruct:free (verified free tier model)
        self.model = "meta-llama/llama-3.2-3b-instruct:free"  # Free-tier option
        self.timeout = 60.0  # 60 second timeout
        
        if not self.api_key:
            logger.warning("OPENROUTER_API_KEY not found in environment variables")
    
    async def process(self, prompt: str) -> Optional[str]:
        """
        Process a prompt using OpenRouter API.
        
        Args:
            prompt: User prompt
            
        Returns:
            Generated text or None if error occurs
        """
        if not self.api_key:
            logger.error("OpenRouter API key not available")
            return None
        
        try:
            logger.info(f"OpenRouter agent processing prompt (length: {len(prompt)})")
            
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                headers = {
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json",
                    "HTTP-Referer": "http://localhost:3000",  # Optional: for analytics
                    "X-Title": "Multi-Agent LLM"  # Optional: for analytics
                }
                
                payload = {
                    "model": self.model,
                    "messages": [
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    "temperature": 0.7,
                }
                
                response = await client.post(self.base_url, headers=headers, json=payload)
                response.raise_for_status()
                
                result_json = response.json()
                
                # Extract text from OpenRouter response
                # OpenRouter API structure: choices[0].message.content
                choices = result_json.get("choices", [])
                if not choices:
                    logger.warning("OpenRouter API returned no choices")
                    return None
                
                message = choices[0].get("message", {})
                result = message.get("content", "")
                
                if not result:
                    logger.warning("OpenRouter agent returned empty response")
                    return None
                
                logger.info(f"OpenRouter agent completed successfully (response length: {len(result)})")
                return result
                
        except httpx.HTTPStatusError as e:
            logger.error(f"OpenRouter API HTTP error: {e.response.status_code} - {e.response.text}")
            return None
        except httpx.TimeoutException:
            logger.error("OpenRouter API request timed out")
            return None
        except httpx.RequestError as e:
            logger.error(f"OpenRouter API request error: {str(e)}")
            return None
        except Exception as e:
            logger.error(f"OpenRouter agent error: {str(e)}", exc_info=True)
            return None


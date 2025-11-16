"""Groq API agent using httpx for async requests."""

import httpx
import os
import logging
from typing import Optional
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)


class GroqAgent:
    """Groq API agent that makes async HTTP requests to Groq API (free-tier)."""
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize Groq API agent.
        
        Args:
            api_key: Groq API key (defaults to GROQ_API_KEY env var)
        """
        self.api_key = api_key or os.getenv("GROQ_API_KEY")
        self.base_url = "https://api.groq.com/openai/v1/chat/completions"
        # Updated to llama-3.3-70b-versatile (replacement for decommissioned model)
        self.model = "llama-3.3-70b-versatile"  # Free-tier model
        self.timeout = 60.0  # 60 second timeout
        
        if not self.api_key:
            logger.warning("GROQ_API_KEY not found in environment variables")
    
    async def process(self, prompt: str) -> Optional[str]:
        """
        Process a prompt using Groq API.
        
        Args:
            prompt: User prompt
            
        Returns:
            Generated text or None if error occurs
        """
        if not self.api_key:
            logger.error("Groq API key not available")
            return None
        
        try:
            logger.info(f"Groq agent processing prompt (length: {len(prompt)})")
            
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                headers = {
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json"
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
                
                # Extract text from Groq response
                # Groq API structure: choices[0].message.content
                choices = result_json.get("choices", [])
                if not choices:
                    logger.warning("Groq API returned no choices")
                    return None
                
                message = choices[0].get("message", {})
                result = message.get("content", "")
                
                if not result:
                    logger.warning("Groq agent returned empty response")
                    return None
                
                logger.info(f"Groq agent completed successfully (response length: {len(result)})")
                return result
                
        except httpx.HTTPStatusError as e:
            logger.error(f"Groq API HTTP error: {e.response.status_code} - {e.response.text}")
            return None
        except httpx.TimeoutException:
            logger.error("Groq API request timed out")
            return None
        except httpx.RequestError as e:
            logger.error(f"Groq API request error: {str(e)}")
            return None
        except Exception as e:
            logger.error(f"Groq agent error: {str(e)}", exc_info=True)
            return None


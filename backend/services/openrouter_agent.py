"""
OpenRouter Agent Service
Handles requests to OpenRouter API
"""
import os
import httpx
from fastapi import HTTPException


async def call_openrouter(prompt: str, model: str) -> str:
    """
    Call OpenRouter API
    
    Args:
        prompt: User prompt text
        model: Model identifier (e.g., mistralai/mixtral-8x7b-instruct)
        
    Returns:
        Generated text from OpenRouter
        
    Raises:
        HTTPException: If API key is missing or API call fails
    """
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise HTTPException(
            status_code=500,
            detail="Missing API key or invalid model"
        )
    
    url = "https://openrouter.ai/api/v1/chat/completions"
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": model,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ]
    }
    
    async with httpx.AsyncClient(timeout=None) as client:
        response = await client.post(url, json=payload, headers=headers)
        
        if response.status_code != 200:
            raise HTTPException(
                status_code=response.status_code,
                detail=f"Model request failed: OpenRouter API error - {response.text}"
            )
        
        data = response.json()
        
        # Extract text from OpenAI-compatible response
        if "choices" in data and len(data["choices"]) > 0:
            choice = data["choices"][0]
            if "message" in choice and "content" in choice["message"]:
                return choice["message"]["content"]
        
        raise HTTPException(
            status_code=500,
            detail="Model request failed: Unexpected OpenRouter API response format"
        )

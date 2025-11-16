"""
Gemini Agent Service
Handles requests to Google Gemini API
"""
import os
import httpx
from fastapi import HTTPException


async def call_gemini(prompt: str, model: str) -> str:
    """
    Call Google Gemini API
    
    Args:
        prompt: User prompt text
        model: Model identifier (e.g., gemini-2.0-flash)
        
    Returns:
        Generated text from Gemini
        
    Raises:
        HTTPException: If API key is missing or API call fails
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise HTTPException(
            status_code=500,
            detail="Missing API key or invalid model"
        )
    
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    
    headers = {
        "x-goog-api-key": api_key,
        "Content-Type": "application/json"
    }
    
    payload = {
        "contents": [
            {
                "role": "user",
                "parts": [{"text": prompt}]
            }
        ]
    }
    
    async with httpx.AsyncClient(timeout=None) as client:
        response = await client.post(url, json=payload, headers=headers)
        
        if response.status_code != 200:
            raise HTTPException(
                status_code=response.status_code,
                detail=f"Model request failed: Gemini API error - {response.text}"
            )
        
        data = response.json()
        
        # Extract text from Gemini response
        if "candidates" in data and len(data["candidates"]) > 0:
            candidate = data["candidates"][0]
            if "content" in candidate and "parts" in candidate["content"]:
                parts = candidate["content"]["parts"]
                if len(parts) > 0 and "text" in parts[0]:
                    return parts[0]["text"]
        
        raise HTTPException(
            status_code=500,
            detail="Model request failed: Unexpected Gemini API response format"
        )

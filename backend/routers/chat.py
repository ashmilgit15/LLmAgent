"""
Chat Router
Handles /api/chat endpoint and routes requests to appropriate LLM providers
"""
from fastapi import APIRouter, HTTPException
import logging

from models.request_models import ChatRequest, ChatResponse
from services.gemini_agent import call_gemini
from services.groq_agent import call_groq
from services.openrouter_agent import call_openrouter

router = APIRouter()
logger = logging.getLogger(__name__)


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Process chat request and route to appropriate model provider
    
    Args:
        request: ChatRequest with model and prompt
        
    Returns:
        ChatResponse with model response text
        
    Raises:
        HTTPException: If validation fails or model call fails
    """
    try:
        prompt = request.prompt.strip()
        model = request.model.strip()
        
        if not prompt:
            raise HTTPException(status_code=400, detail="Prompt cannot be empty")
        
        if not model:
            raise HTTPException(status_code=400, detail="Model must be specified")
        
        logger.info(f"Processing chat request for model: {model}")
        
        # Route to correct provider based on exact model match
        if model == "gemini-2.0-flash":
            response_text = await call_gemini(prompt, model)
        elif model == "openai/gpt-oss-120b":
            response_text = await call_groq(prompt, model)
        elif model == "mistralai/mixtral-8x7b-instruct":
            response_text = await call_openrouter(prompt, model)
        else:
            raise HTTPException(
                status_code=400,
                detail="Missing API key or invalid model"
            )
        
        if not response_text:
            raise HTTPException(
                status_code=500,
                detail="Model returned empty response"
            )
        
        logger.info(f"Successfully processed chat request for {model}")
        
        return ChatResponse(response=response_text, model=model)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in chat endpoint: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Model request failed: {str(e)}"
        )
"""
Chat Router
Handles /api/chat endpoint and routes requests to appropriate LLM providers
"""
from fastapi import APIRouter, HTTPException
import logging

from models.request_models import ChatRequest, ChatResponse
from services.gemini_agent import call_gemini
from services.groq_agent import call_groq
from services.openrouter_agent import call_openrouter

router = APIRouter()
logger = logging.getLogger(__name__)


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Process chat request and route to appropriate model provider
    
    Args:
        request: ChatRequest with model and prompt
        
    Returns:
        ChatResponse with model response text
        
    Raises:
        HTTPException: If validation fails or model call fails
    """
    try:
        prompt = request.prompt.strip()
        model = request.model.strip()
        
        if not prompt:
            raise HTTPException(status_code=400, detail="Prompt cannot be empty")
        
        if not model:
            raise HTTPException(status_code=400, detail="Model must be specified")
        
        logger.info(f"Processing chat request for model: {model}")
        
        # Route to correct provider based on exact model match
        if model == "gemini-2.0-flash":
            response_text = await call_gemini(prompt, model)
        elif model == "openai/gpt-oss-120b":
            response_text = await call_groq(prompt, model)
        elif model == "mistralai/mixtral-8x7b-instruct":
            response_text = await call_openrouter(prompt, model)
        else:
            raise HTTPException(
                status_code=400,
                detail="Missing API key or invalid model"
            )
        
        if not response_text:
            raise HTTPException(
                status_code=500,
                detail="Model returned empty response"
            )
        
        logger.info(f"Successfully processed chat request for {model}")
        
        return ChatResponse(response=response_text, model=model)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in chat endpoint: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Model request failed: {str(e)}"
        )

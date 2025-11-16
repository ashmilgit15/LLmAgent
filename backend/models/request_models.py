"""
Request and Response Models
Pydantic models for API request/response validation
"""
from pydantic import BaseModel


class ChatRequest(BaseModel):
    """Request model for chat endpoint"""
    model: str
    prompt: str


class ChatResponse(BaseModel):
    """Response model for chat endpoint"""
    response: str
    model: str


class ErrorResponse(BaseModel):
    """Error response model"""
    error: str

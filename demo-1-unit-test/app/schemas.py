"""
Pydantic Schemas

This module contains the Pydantic models for request validation and response formatting.
"""

from pydantic import BaseModel


class QueryRequest(BaseModel):
    """
    Request model for user questions.
    
    This model validates incoming API requests containing user prompts
    for the AI to process.
    
    Attributes:
        prompt: The user's question or prompt for the AI
    """
    prompt: str


class AnswerResponse(BaseModel):
    """
    Response model for AI answers.
    
    This model formats the API response containing the AI-generated answer
    that will be sent back to the client.
    
    Attributes:
        response: The AI's answer
        model: Which AI model was used
    """
    response: str  # The AI's answer
    model: str     # Which AI model was used


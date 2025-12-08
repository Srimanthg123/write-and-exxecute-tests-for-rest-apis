"""Ask Routes - Non-streaming endpoint for AI questions"""

from fastapi import APIRouter, Request, HTTPException
from openai import OpenAI, RateLimitError
import os
from dotenv import load_dotenv
from slowapi import Limiter
from slowapi.util import get_remote_address
from app.schemas import QueryRequest, AnswerResponse

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
base_url = os.getenv("GEMINI_BASE_URL")
model = os.getenv("GEMINI_MODEL_NAME")
client = OpenAI(api_key=api_key, base_url=base_url)

limiter = Limiter(key_func=get_remote_address)
router = APIRouter()


@router.post("/ask", response_model=AnswerResponse)
@limiter.limit("1/minute")
def ask_ai(request: Request, question: QueryRequest):
    """Ask a question to the AI (Rate limit: 1/minute)"""
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": question.prompt}]
        )
        answer = response.choices[0].message.content
        return AnswerResponse(answer=answer)
    except RateLimitError as e:
        raise HTTPException(
            status_code=429, 
            detail={
                "error": "API rate limit exceeded",
                "message": "The AI provider's rate limit has been reached. Please wait a moment and try again.",
                "type": "api_rate_limit_error"
            }
        )


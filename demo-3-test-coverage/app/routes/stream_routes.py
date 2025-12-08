"""Stream Routes - Streaming endpoint for AI questions"""

from fastapi import APIRouter, Request
from fastapi.responses import StreamingResponse
from openai import OpenAI, RateLimitError
import os
from dotenv import load_dotenv
from slowapi import Limiter
from slowapi.util import get_remote_address
from app.schemas import QueryRequest

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
base_url = os.getenv("GEMINI_BASE_URL")
model = os.getenv("GEMINI_MODEL_NAME")
client = OpenAI(api_key=api_key, base_url=base_url)

limiter = Limiter(key_func=get_remote_address)
router = APIRouter()


@router.post("/ask/stream")
@limiter.limit("1/minute")
def ask_ai_stream(request: Request, question: QueryRequest):
    """Ask a question with streaming response (Rate limit: 1/minute)"""
    def generate_stream():
        try:
            stream = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": question.prompt}],
                stream=True
            )
            for chunk in stream:
                if chunk.choices[0].delta.content is not None:
                    yield chunk.choices[0].delta.content
        except RateLimitError as e:
            yield f"ERROR: API rate limit exceeded. Please wait and try again."
    
    return StreamingResponse(generate_stream(), media_type="text/plain")


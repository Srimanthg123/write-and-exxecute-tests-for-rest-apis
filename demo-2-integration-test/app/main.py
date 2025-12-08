"""Demo 2: Integration Testing FastAPI with Real APIs - SSE Format"""

from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import StreamingResponse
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
app = FastAPI(title="Simple Rate-Limited API")
app.state.limiter = limiter

@app.post("/ask", response_model=AnswerResponse)
@limiter.limit("1/minute")
def ask_ai(request: Request, question: QueryRequest):
    """Ask a question to the AI (Rate limit: 2/minute)"""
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


@app.post("/ask/stream")
@limiter.limit("1/minute")
def ask_ai_stream(request: Request, question: QueryRequest):
    """Ask a question with streaming response in SSE format (Rate limit: 2/minute)"""
    def generate_sse_stream():
        try:
            stream = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": question.prompt}],
                stream=True
            )
            for chunk in stream:
                if chunk.choices[0].delta.content is not None:
                    content = chunk.choices[0].delta.content
                    # SSE format: "data: <content>\n\n"
                    yield f"data: {content}\n\n"
        except RateLimitError as e:
            yield f"data: ERROR: API rate limit exceeded. Please wait and try again.\n\n"
    
    return StreamingResponse(
        generate_sse_stream(), 
        media_type="text/event-stream"  # Changed from text/plain
    )
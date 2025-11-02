"""Demo 3: Test Coverage Analysis with Pytest"""

from fastapi import FastAPI
from slowapi import Limiter
from slowapi.util import get_remote_address
from app.routes.ask_routes import router as ask_router
from app.routes.stream_routes import router as stream_router
import uvicorn

limiter = Limiter(key_func=get_remote_address)
app = FastAPI(
    title="Test Coverage Demo API",
    description="API demonstrating comprehensive test coverage",
    version="1.0.0"
)
app.state.limiter = limiter
app.include_router(ask_router, tags=["Ask"])
app.include_router(stream_router, tags=["Streaming"])


@app.get("/")
def read_root():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "message": "Test Coverage Demo API",
        "endpoints": {
            "ask": "/ask - Non-streaming AI responses",
            "stream": "/ask/stream - Streaming AI responses"
        }
    }


if __name__ == "__main__":  # pragma: no cover
    uvicorn.run(app, host="0.0.0.0", port=8000)


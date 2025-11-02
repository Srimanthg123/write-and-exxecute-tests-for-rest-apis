"""Demo 1: Unit Testing FastAPI with Pytest"""

from fastapi import FastAPI
from app.schemas import QueryRequest, AnswerResponse

app = FastAPI(title="Simple LLM API")


class LLMClient:
    """Simple LLM client class (will be mocked in tests)"""
    
    def generate_response(self, prompt: str) -> dict:
        """Generate AI response (mocked in tests to avoid API costs)"""
        return {
            "response": f"AI response to: {prompt}",
            "model": "gpt-3.5-turbo"
        }


llm_client = LLMClient()


@app.post("/query", response_model=AnswerResponse)
def query_llm(request: QueryRequest):
    """Main endpoint: Send a question, get an AI response"""
    result = llm_client.generate_response(request.prompt)
    return AnswerResponse(
        response=result["response"],
        model=result["model"]
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)


"""Unit Tests for Rate-Limited API (Non-Stream) - uses mocks to avoid real API calls"""

import pytest
from unittest.mock import patch, MagicMock
from openai import RateLimitError


@pytest.mark.unit
def test_root_endpoint(api_client):
    """Test health check endpoint returns correct data"""
    response = api_client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["message"] == "Test Coverage Demo API"
    assert "endpoints" in data
    assert "ask" in data["endpoints"]
    assert "stream" in data["endpoints"]


@pytest.mark.unit
def test_ask_endpoint_handles_rate_limit_error(api_client):
    """Test /ask endpoint handles LLM RateLimitError correctly"""
    with patch('app.routes.ask_routes.client.chat.completions.create') as mock_create:
        mock_create.side_effect = RateLimitError(
            message="Rate limit exceeded",
            response=MagicMock(status_code=429),
            body=None
        )
        
        response = api_client.post("/ask", json={"prompt": "Test prompt"})
        
        assert response.status_code == 429
        error_data = response.json()
        assert "detail" in error_data
        assert "error" in error_data["detail"]
        assert "api_rate_limit_error" in error_data["detail"]["type"]


@pytest.mark.unit
def test_ask_endpoint_success_with_mock(api_client):
    """Test /ask endpoint with mocked successful LLM response"""
    with patch('app.routes.ask_routes.client.chat.completions.create') as mock_create:
        mock_response = MagicMock()
        mock_response.choices = [MagicMock()]
        mock_response.choices[0].message.content = "Test response from AI"
        mock_create.return_value = mock_response
        
        response = api_client.post("/ask", json={"prompt": "Test prompt"})
        
        assert response.status_code == 200
        assert response.json()["answer"] == "Test response from AI"



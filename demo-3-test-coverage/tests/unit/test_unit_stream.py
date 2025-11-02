"""Unit Tests for Rate-Limited API (Stream) - uses mocks to avoid real API calls"""

import pytest
from unittest.mock import patch, MagicMock
from openai import RateLimitError


@pytest.mark.unit
def test_stream_endpoint_handles_rate_limit_error(api_client):
    """Test /ask/stream endpoint handles LLM RateLimitError correctly"""
    with patch('app.routes.stream_routes.client.chat.completions.create') as mock_create:
        mock_create.side_effect = RateLimitError(
            message="Rate limit exceeded",
            response=MagicMock(status_code=429),
            body=None
        )
        
        response = api_client.post("/ask/stream", json={"prompt": "Test prompt"})
        
        assert response.status_code == 200
        content = response.text
        assert "ERROR" in content
        assert "rate limit" in content.lower()


@pytest.mark.unit
def test_stream_endpoint_success_with_mock(api_client):
    """Test /ask/stream endpoint with mocked successful LLM stream"""
    with patch('app.routes.stream_routes.client.chat.completions.create') as mock_create:
        chunk1 = MagicMock()
        chunk1.choices = [MagicMock()]
        chunk1.choices[0].delta.content = "Hello "
        
        chunk2 = MagicMock()
        chunk2.choices = [MagicMock()]
        chunk2.choices[0].delta.content = "World"
        
        chunk3 = MagicMock()
        chunk3.choices = [MagicMock()]
        chunk3.choices[0].delta.content = None
        
        mock_create.return_value = iter([chunk1, chunk2, chunk3])
        response = api_client.post("/ask/stream", json={"prompt": "Test prompt"})
        
        assert response.status_code == 200
        assert "Hello World" in response.text


@pytest.mark.unit
def test_stream_endpoint_handles_none_chunks(api_client):
    """Test /ask/stream endpoint handles None content chunks gracefully"""
    with patch('app.routes.stream_routes.client.chat.completions.create') as mock_create:
        chunk1 = MagicMock()
        chunk1.choices = [MagicMock()]
        chunk1.choices[0].delta.content = None
        
        chunk2 = MagicMock()
        chunk2.choices = [MagicMock()]
        chunk2.choices[0].delta.content = "Content"
        
        mock_create.return_value = iter([chunk1, chunk2])
        response = api_client.post("/ask/stream", json={"prompt": "Test prompt"})
        
        assert response.status_code == 200
        assert "Content" in response.text



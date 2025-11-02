"""Integration Tests for Rate-Limited API (Non-Stream) - makes REAL API calls"""

import time
import pytest
from fastapi.testclient import TestClient
from app.main import app

RATE_LIMIT = 2


@pytest.fixture
def api_client():
    """Test client fixture"""
    return TestClient(app)


def test_ask_endpoint_success_full_integration(api_client):
    """Test complete API flow with REAL API call"""
    request_data = {"prompt": "Say 'Hello' in one word"}
    response = api_client.post("/ask", json=request_data)
    
    assert response.status_code == 200
    response_data = response.json()
    assert "answer" in response_data
    assert response_data["answer"]
    assert isinstance(response_data["answer"], str)


@pytest.mark.slow
def test_ask_rate_limit_exceeded(api_client):
    """Test rate limiting blocks excessive requests (takes ~65s)"""
    time.sleep(65)
    
    for i in range(RATE_LIMIT):
        response = api_client.post("/ask", json={"prompt": f"Test {i+1}"})
        assert response.status_code == 200
    
    response = api_client.post("/ask", json={"prompt": "Should be blocked"})
    assert response.status_code == 429
    assert "detail" in response.json()


def test_ask_endpoint_invalid_request(api_client):
    """Test API rejects missing required fields"""
    time.sleep(65)
    response = api_client.post("/ask", json={})
    assert response.status_code == 422



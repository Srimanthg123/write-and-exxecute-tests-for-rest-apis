"""Integration Tests for Rate-Limited API (Non-Stream) - makes REAL API calls"""

import time
import pytest

RATE_LIMIT = 2


@pytest.mark.integration
def test_ask_endpoint_success_full_integration(api_client):
    """Test complete API flow with REAL API call"""
    time.sleep(65)
    request_data = {"prompt": "Say 'Hello' in one word"}
    response = api_client.post("/ask", json=request_data)
    
    assert response.status_code == 200
    response_data = response.json()
    assert "answer" in response_data
    assert response_data["answer"]
    assert isinstance(response_data["answer"], str)


@pytest.mark.integration
def test_ask_endpoint_invalid_request(api_client):
    """Test API rejects missing required fields"""
    time.sleep(65)
    response = api_client.post("/ask", json={})
    assert response.status_code == 422


@pytest.mark.integration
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


@pytest.mark.integration
def test_ask_endpoint_with_empty_prompt(api_client):
    """Test API handles empty prompt edge case"""
    time.sleep(65)
    response = api_client.post("/ask", json={"prompt": ""})
    assert response.status_code == 200


@pytest.mark.integration
def test_root_endpoint(api_client):
    """Test health check endpoint"""
    response = api_client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "status" in data
    assert data["status"] == "healthy"
    assert "endpoints" in data



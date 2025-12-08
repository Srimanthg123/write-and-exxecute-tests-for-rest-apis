"""Integration Tests for Rate-Limited API (Stream) - makes REAL API calls"""

import time
import pytest

RATE_LIMIT = 1 # This is the rate limit for the streaming endpoint 


@pytest.mark.integration
def test_stream_endpoint_success_full_integration(api_client):
    """Test streaming endpoint with REAL API call"""
    time.sleep(65)
    request_data = {"prompt": "Count to 3"}
    response = api_client.post("/ask/stream", json=request_data)
    
    assert response.status_code == 200
    assert response.headers.get("content-type") == "text/plain; charset=utf-8"
    
    content = response.text
    assert content
    assert isinstance(content, str)
    assert len(content) > 0


@pytest.mark.integration
def test_stream_endpoint_receives_chunks(api_client):
    """Test streaming endpoint actually streams data in chunks"""
    time.sleep(65)
    request_data = {"prompt": "Say hello"}
    
    with api_client.stream("POST", "/ask/stream", json=request_data) as response:
        assert response.status_code == 200
        chunks = []
        for chunk in response.iter_text():
            if chunk:
                chunks.append(chunk)
        full_response = "".join(chunks)
        assert full_response


@pytest.mark.integration
@pytest.mark.slow
def test_stream_rate_limit_exceeded(api_client):
    """Test rate limiting on streaming endpoint (takes ~65s)"""
    time.sleep(65)
    
    for i in range(RATE_LIMIT):
        response = api_client.post("/ask/stream", json={"prompt": f"Test {i+1}"})
        assert response.status_code == 200
    
    response = api_client.post("/ask/stream", json={"prompt": "Should be blocked"})
    assert response.status_code == 429
    assert "detail" in response.json()


@pytest.mark.integration
def test_stream_endpoint_invalid_request(api_client):
    """Test request validation on streaming endpoint"""
    time.sleep(65)
    response = api_client.post("/ask/stream", json={})
    assert response.status_code == 422


@pytest.mark.integration
def test_stream_endpoint_empty_prompt(api_client):
    """Test streaming endpoint with empty prompt edge case"""
    time.sleep(65)
    response = api_client.post("/ask/stream", json={"prompt": ""})
    assert response.status_code == 200



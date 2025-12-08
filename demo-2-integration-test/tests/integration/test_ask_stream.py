"""Integration Tests for SSE Streaming Endpoint"""

import time
import pytest
from fastapi.testclient import TestClient
from app.main import app

RATE_LIMIT = 1 # This is the rate limit for the streaming endpoint 


@pytest.fixture
def api_client():
    """Test client fixture"""
    return TestClient(app)


def test_streaming_endpoint_format(api_client):
    """Test that streaming endpoint follows SSE format"""
    time.sleep(65)  # Avoid rate limit
    
    request_data = {"prompt": "Say hello"}
    
    with api_client.stream("POST", "/ask/stream", json=request_data) as response:
        # Verify response started successfully
        assert response.status_code == 200
        assert response.headers.get("content-type") == "text/event-stream; charset=utf-8"
        
        # Collect and verify SSE format
        lines = []
        for line in response.iter_lines():
            if line:  # Skip empty lines
                lines.append(line)
                # Assert each data line starts with "data: "
                if line.strip():  # Non-empty lines
                    assert line.startswith('data: '), \
                        f"Line should start with 'data: ' but got: {line}"
        
        # Verify we received content
        assert len(lines) > 0, "Should receive at least one data line"
        
        # Verify content (extract data after "data: " prefix)
        full_content = ''.join([line.replace('data: ', '') for line in lines])
        assert len(full_content) > 0, "Should have actual content after 'data: ' prefix"


def test_streaming_endpoint_receives_chunks(api_client):
    """Test streaming endpoint actually streams data in chunks"""
    time.sleep(65)
    
    request_data = {"prompt": "Count to 3"}
    
    with api_client.stream("POST", "/ask/stream", json=request_data) as response:
        assert response.status_code == 200
        
        chunks = []
        for line in response.iter_lines():
            if line:
                if line.startswith('data: '):
                    # Extract content after "data: "
                    content = line.replace('data: ', '')
                    chunks.append(content)
        
        full_response = ''.join(chunks)
        assert full_response, "Should receive content from stream"
        assert len(chunks) > 1, "Expected multiple chunks to confirm streaming"


@pytest.mark.slow
def test_stream_rate_limit_exceeded(api_client):
    """Test rate limiting on streaming endpoint"""
    time.sleep(65)
    
    # Make requests up to the limit
    for i in range(RATE_LIMIT):
        response = api_client.post("/ask/stream", json={"prompt": f"Test {i+1}"})
        assert response.status_code == 200
    
    # Next request should be blocked
    response = api_client.post("/ask/stream", json={"prompt": "Should be blocked"})
    assert response.status_code == 429
    assert "detail" in response.json()
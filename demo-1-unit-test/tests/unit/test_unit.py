"""Unit Testing FastAPI with Pytest - using mocks to avoid real API calls"""

import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch
from app.main import app


@pytest.fixture
def api_client():
    """Pytest fixture for test client - setup once, reuse everywhere"""
    return TestClient(app)


def test_query_with_invalid_input(api_client):
    """Test API rejects invalid input types"""
    bad_data = {"prompt": 12345}  # Should be string, not number
    response = api_client.post("/query", json=bad_data)
    assert response.status_code == 422 


def test_query_missing_required_field(api_client):
    """Test API rejects requests missing required 'prompt' field"""
    response = api_client.post("/query", json={})
    assert response.status_code == 422


@patch("app.main.llm_client.generate_response")
def test_query_with_mocking_explained(mock_generate_response, api_client):
    """Test with mocking - replaces real LLM call with fake data"""
    # Set fake response data
    mock_generate_response.return_value = {
        "response": "Hello! This is a FAKE AI response for testing.",
        "model": "fake-model-for-testing"
    }
    
    # Make request
    valid_request = {"prompt": "Tell me a joke"}
    response = api_client.post("/query", json=valid_request)
    
    # Verify response
    assert response.status_code == 200
    data = response.json()
    assert data["response"] == "Hello! This is a FAKE AI response for testing."
    assert data["model"] == "fake-model-for-testing"
    
    # Verify mock was called correctly
    mock_generate_response.assert_called_once()
    call_arguments = mock_generate_response.call_args
    assert call_arguments.args[0] == "Tell me a joke"
    


@patch("app.main.llm_client.generate_response")
def test_query_simple_example(mock_generate_response, api_client):
    """Simple mocking pattern: set mock, make request, verify response"""
    mock_generate_response.return_value = {
        "response": "Mocked response",
        "model": "test-model"
    }
    
    response = api_client.post("/query", json={"prompt": "Hello"})
    
    assert response.status_code == 200
    assert response.json()["response"] == "Mocked response"
    assert response.json()["model"] == "test-model"


@patch("app.main.llm_client.generate_response")
def test_query_different_prompt(mock_generate_response, api_client):
    """Test different scenarios by changing mock data"""
    mock_generate_response.return_value = {
        "response": "Python is a programming language!",
        "model": "gpt-4"
    }
    
    response = api_client.post("/query", json={"prompt": "What is Python?"})
    
    assert response.status_code == 200
    assert response.json()["response"] == "Python is a programming language!"



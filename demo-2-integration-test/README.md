# Integration Testing FastAPI with Real APIs

A comprehensive tutorial on **integration testing** for FastAPI applications with **real API calls**. Learn when and how to test complete workflows with actual external services.
It is implemented using **uv** for environment management.

---

## Problem Statement

While unit tests validate individual components, they can't catch:
- **API Contract Changes**: External API changes behavior
- **Network Issues**: Timeout, connection errors
- **Authentication Problems**: Invalid API keys
- **Rate Limiting**: Hitting API limits
- **Real-World Edge Cases**: Unexpected responses

**Solution**: **Integration tests** that make real API calls to validate end-to-end functionality.

---

## What is Integration Testing?

**Integration Testing**: Test complete workflows with real external services

```
Unit Test (Mocked):
Your Code → Fake API → Instant Response
Fast, free, but doesn't test real integration

Integration Test (Real):
Your Code → Internet → Real API → Real Response
Validates actual behavior, but slower and costs money
```

---

## Features

* **Real API Testing**: Makes actual calls to Gemini API
* **Complete Workflows**: Tests end-to-end functionality
* **Streaming Tests**: Validates streaming responses
* **Error Handling**: Tests real error scenarios
* **Rate Limit Testing**: Validates rate limiting with real requests
* **TestClient**: FastAPI's testing tool
* **Professional Patterns**: Production-ready testing practices

---

## Project Structure

```bash
demo-2-integration-test/
├── app/                         # Application package
│   ├── __init__.py             # App package marker
│   ├── main.py                 # FastAPI app with rate limiting
│   └── schemas.py              # Pydantic models
├── tests/                       # Test package
│   ├── __init__.py             # Tests package marker
│   ├── conftest.py             # Pytest fixtures
│   └── integration/            # Integration tests
│       ├── test_ask.py          # Non-stream tests (/ask endpoint)
│       └── test_ask_stream.py  # Stream tests (/ask/stream endpoint)
├── .env                         # API credentials (required!)
├── pytest.ini                   # Pytest configuration
├── pyproject.toml              # Dependencies
├── uv.lock                     # Lock file
└── README.md                   # Documentation
```

---

## Setup

### 1. Create and Initialize Project

```bash
uv init demo-2-integration-test
cd demo-2-integration-test
```

---

### 2. Create Virtual Environment

```bash
uv venv
```

Activate the virtual environment:

**Linux/macOS:**

```bash
source .venv/bin/activate
```

**Windows:**

```bash
.venv\Scripts\activate
```

---

### 3. Install Dependencies

```bash
uv add fastapi uvicorn openai python-dotenv slowapi pytest httpx
```

---

### 4. Configure Environment Variables (REQUIRED!)

Change the filename from `.envbackup` to `.env`, and include the appropriate keys within it.


```bash
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai/
GEMINI_MODEL_NAME=gemini-2.5-flash
```
**Note**: The GEMINI_MODEL value can be updated to any supported model. Model names may change over time, so always refer to the latest options in Google’s documentation.

---

## Usage

Run the script using `uv`:

```bash
uv run uvicorn app.main:app --reload --port 8000
```

The server will start at: http://localhost:8000

---

## Running Tests

### Run All Integration Tests

```bash
uv run pytest
```

**Expected Output**:
```
tests/integration/test_ask.py::test_ask_endpoint_success PASSED              [ 20%]
tests/integration/test_ask.py::test_ask_rate_limit_exceeded PASSED           [ 40%]
tests/integration/test_ask.py::test_ask_endpoint_invalid_request PASSED      [ 60%]
tests/integration/test_ask_stream.py::test_stream_endpoint_success PASSED               [ 80%]
tests/integration/test_ask_stream.py::test_stream_endpoint_receives_chunks PASSED       [100%]

============================== 5 passed in 10.45s ==============================
```

**Notice**: Takes several seconds (real API calls!)

---

### Run with Verbose Output

```bash
uv run pytest -v
```

---

### Run Single Test

```bash
uv run pytest tests/integration/test_ask.py::test_ask_endpoint_success
```

### Run Only Non-Stream Tests

```bash
uv run pytest tests/integration/test_ask.py
```

**Tests non-streaming `/ask` endpoint only**

### Run Only Stream Tests

```bash
uv run pytest tests/integration/test_ask_stream.py
```

**Tests streaming `/ask/stream` endpoint only**

---

## Summary

This project demonstrates:

- Integration testing with real APIs
- Testing complete workflows end-to-end
- Validating rate limiting behavior
- Testing streaming responses
- Handling real-world errors
- Best practices for integration tests

Essential for **production-ready APIs that work reliably in the real world**!

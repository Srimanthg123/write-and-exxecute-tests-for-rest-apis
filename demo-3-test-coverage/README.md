# Test Coverage Analysis with Pytest

A guide to **measuring code coverage** in FastAPI applications using **pytest-cov**. Learn how to identify untested code and improve test coverage.
It is implemented using **uv** for environment management.

---

## What is Code Coverage?

**Code Coverage**: Percentage of code executed during tests

**Coverage Report**: Shows which lines are tested and which aren't

---

## Project Structure

```bash
demo-3-test-coverage/
├── app/                         # Application package
│   ├── main.py                 # FastAPI application entry point
│   ├── schemas.py              # Pydantic models
│   └── routes/                 # Route modules
│       ├── ask_routes.py       # /ask endpoint
│       └── stream_routes.py    # /ask/stream endpoint
├── tests/                       # Test package
│   ├── conftest.py             # Shared fixtures
│   ├── unit/                   # Unit tests
│   │   ├── test_unit_ask.py    # Unit tests for /ask endpoint
│   │   └── test_unit_stream.py # Unit tests for /ask/stream endpoint
│   └── integration/            # Integration tests
│       ├── test_integration_ask.py    # Integration tests for /ask endpoint
│       └── test_integration_stream.py # Integration tests for /ask/stream endpoint
├── pytest.ini                   # Pytest configuration
├── pyproject.toml              # Dependencies
└── README.md                   # Documentation
```

---

## Setup

### 1. Create and Initialize Project

```bash
uv init demo-3-test-coverage
cd demo-3-test-coverage
```

### 2. Create Virtual Environment

```bash
uv venv
source .venv/bin/activate  # Linux/macOS
# .venv\Scripts\activate    # Windows
```

### 3. Install Dependencies

```bash
uv add fastapi uvicorn openai python-dotenv slowapi pytest pytest-cov httpx
```

### 4. Configure Environment Variables


Change the filename from `.envbackup` to `.env`, and include the appropriate keys within it.


```bash
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai/
GEMINI_MODEL_NAME=gemini-2.5-flash
```
**Note**: The GEMINI_MODEL value can be updated to any supported model. Model names may change over time, so always refer to the latest options in Google’s documentation.

---
### 5. conftest.py

#### Purpose
Centralized location for shared pytest fixtures and configuration.

#### Key Features
- **Shared Fixtures:** Define fixtures once, use across all test files
- **Auto-Discovery:** Automatically loaded by pytest
- **Scope Control:** Fixtures can have function, module, or session scope
- **No Imports Needed:** Fixtures available in all test files without explicit imports

#### Common Fixtures
```python
@pytest.fixture
def client():
    """Shared TestClient for API testing"""
    return TestClient(app)

@pytest.fixture
def sample_data():
    """Reusable test data"""
    return {"prompt": "What is AI?"}

@pytest.fixture
def mock_llm_response():
    """Mock LLM API responses"""
    return "Mocked AI response"
```

### Benefits
- Eliminates code duplication across test files
- Centralizes test setup and teardown logic
- Improves test maintainability

---
### 6. pytest.ini Configuration

#### Test Markers

Organize and filter tests using custom markers:
```ini
[tool:pytest]
markers =
    unit: Unit tests - test individual functions in isolation
    integration: Integration tests - test full API flow
    slow: Tests that take longer to execute
```

##### Usage

Run specific test categories:
```bash
# Run only unit tests
uv run pytest -m unit

# Run only integration tests
uv run pytest -m integration

# Skip slow tests
uv run pytest -m "not slow"

# Run unit tests excluding slow ones
uv run pytest -m "unit and not slow"
```

#### Marking Tests
```python
import pytest

@pytest.mark.unit
def test_helper_function():
    assert helper() == expected

@pytest.mark.integration
def test_api_endpoint(client):
    response = client.post("/query")
    assert response.status_code == 200

@pytest.mark.slow
def test_load_testing():
    # Time-consuming test
    pass
```

## Usage

Run the application:

```bash
uv run uvicorn app.main:app --reload --port 8000
```

---

## Running Tests

> **Note:** Test cases may take 4-5 minutes to complete depending on your internet connectivity.

### Run All Tests

```bash
uv run pytest
```

### Run Only Unit Tests

```bash
uv run pytest -m unit
```

### Run Only Integration Tests

```bash
uv run pytest -m integration
```

---

## Running Coverage Analysis

### Terminal Report

```bash
uv run pytest --cov=. --cov-report=term-missing
```

### HTML Report (Recommended)

```bash
uv run pytest --cov=. --cov-report=html
```

Then open:
```bash
xdg-open htmlcov/index.html  # Linux
open htmlcov/index.html       # Mac
start htmlcov/index.html      # Windows
```

### Coverage Threshold

Configuration in `pytest.ini`:
- `--cov-fail-under=90`: Fails if coverage < 90%

---

## Summary

This project demonstrates:

- Measuring code coverage with pytest-cov
- Generating terminal and HTML reports
- Identifying untested code paths
- Setting coverage goals and thresholds
- Separated unit and integration tests

Essential for **building well-tested, maintainable applications**!

---



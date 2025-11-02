# Unit Testing FastAPI with Pytest

A **beginner-friendly tutorial** on **unit testing FastAPI applications** with **pytest** and **mocking**. Learn how to test APIs without making real API calls, keeping tests fast, free, and reliable.
It is implemented using **uv** for environment management.

---

## Problem Statement

Testing APIs with real LLM calls is problematic:
- **Slow**: Each test waits for API response (seconds)
- **Expensive**: Tests cost money (API usage fees)
- **Unreliable**: Tests fail if internet is down
- **Unpredictable**: AI responses vary, tests become flaky

**Solution**: **Unit testing with mocks** - replace real API calls with fake ones!

---

## What is Unit Testing?

**Unit Testing**: Test individual components in isolation

```
Real API Call (Slow, Expensive):
Your Code → Internet → OpenAI/Gemini → Wait 2s → Get Response

Unit Test with Mock (Fast, Free):
Your Code → Fake Function → Instant → Get Fake Response
```

---

## Features

* **Simple FastAPI App**: Minimal API for learning
* **Comprehensive Tests**: 4 beginner-friendly examples
* **Mock Testing**: Replace real API with fake data
* **Heavy Documentation**: Every line explained
* **Input Validation Tests**: Test Pydantic validation
* **Best Practices**: Professional testing patterns
* **TestClient**: FastAPI's testing tool

---

## Project Structure

```bash
demo-1-unit-test/
├── app/                         # Application package
│   ├── __init__.py             # App package marker
│   ├── main.py                 # FastAPI application
│   └── schemas.py              # Pydantic models
├── tests/                       # Test package
│   ├── __init__.py             # Tests package marker
│   ├── conftest.py             # Pytest fixtures
│   └── unit/                   # Unit tests
│       └── test_unit.py        # Unit tests
├── pytest.ini                   # Pytest configuration
├── pyproject.toml              # Dependencies
├── uv.lock                     # Lock file
└── README.md                   # Documentation
```

---

## Setup

### 1. Create and Initialize Project

```bash
uv init demo-1-unit-test
cd demo-1-unit-test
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
uv add fastapi uvicorn pytest httpx
```

**Dependencies**:
- `pytest` - Testing framework
- `httpx` - Required for FastAPI TestClient

---

## Usage

Run the script using `uv`:

```bash
uv run uvicorn app.main:app --reload --port 8000
```

The server will start at: http://localhost:8000

---

## Running Tests

### Run All Tests

```bash
uv run pytest
```

**Output**:
```
tests/unit/test_unit.py::test_query_with_invalid_input PASSED        [ 25%]
tests/unit/test_unit.py::test_query_missing_required_field PASSED    [ 50%]
tests/unit/test_unit.py::test_query_with_mocking_explained PASSED    [ 75%]
tests/unit/test_unit.py::test_query_simple_example PASSED            [100%]

============================== 4 passed in 0.23s ==============================
```

**Notice**: All tests run in < 1 second! No real API calls!

---

### Run with Verbose Output

```bash
uv run pytest -v
```

Shows detailed information about each test.

---

### Run Single Test

```bash
uv run pytest tests/unit/test_unit.py::test_query_simple_example
```

### Run Only Unit Tests

```bash
uv run pytest tests/unit/
```

---

## Summary

This project teaches:

- Unit testing FastAPI applications
- Mocking external API calls with @patch
- Testing input validation
- Using TestClient for API testing
- Best practices for unit tests
- Fast, free, reliable testing

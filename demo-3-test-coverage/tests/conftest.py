"""Pytest Configuration and Shared Fixtures"""

import sys
from pathlib import Path
import pytest
from fastapi.testclient import TestClient

# Add project root to Python path so we can import 'app' module
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from app.main import app
from app.routes import ask_routes, stream_routes


@pytest.fixture
def api_client(request):
    """Test client fixture - reusable across all tests
    
    Disables rate limiting for unit tests, keeps it enabled for integration tests
    """
    # Check if the test is marked as 'unit'
    is_unit_test = any(mark.name == 'unit' for mark in request.node.iter_markers())
    
    # Store original limiter states
    original_app_enabled = app.state.limiter.enabled
    original_ask_enabled = ask_routes.limiter.enabled
    original_stream_enabled = stream_routes.limiter.enabled
    
    if is_unit_test:
        # Disable rate limiting for unit tests
        app.state.limiter.enabled = False
        ask_routes.limiter.enabled = False
        stream_routes.limiter.enabled = False
    else:
        # Ensure rate limiting is enabled for integration tests
        app.state.limiter.enabled = True
        ask_routes.limiter.enabled = True
        stream_routes.limiter.enabled = True
    
    yield TestClient(app, raise_server_exceptions=False)
    
    # Restore original limiter states
    app.state.limiter.enabled = original_app_enabled
    ask_routes.limiter.enabled = original_ask_enabled
    stream_routes.limiter.enabled = original_stream_enabled


RATE_LIMIT = 2


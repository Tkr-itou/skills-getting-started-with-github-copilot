"""
Test configuration and fixtures for FastAPI application tests.
"""

import pytest
from fastapi.testclient import TestClient
from copy import deepcopy
from src.app import app, activities


@pytest.fixture
def client():
    """Provide a test client for the FastAPI application."""
    return TestClient(app)


@pytest.fixture(autouse=True)
def reset_activities():
    """
    Reset activities to their initial state before each test.
    This ensures test isolation and prevents side effects between tests.
    Uses autouse=True to automatically apply to all tests.
    """
    # Store the original state
    original_activities = deepcopy(activities)
    
    yield
    
    # Restore the original state after the test
    activities.clear()
    activities.update(original_activities)

"""Shared fixtures for E2E tests."""
import pytest


@pytest.fixture(scope="session")
def base_url():
    """Base URL for the application."""
    return "http://localhost:9200"

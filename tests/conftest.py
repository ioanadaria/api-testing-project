import pytest
from utils.api_client import APIClient

BASE_URL = "https://jsonplaceholder.typicode.com"

@pytest.fixture(scope="session")
def api_client():
    """Provides API client for all tests"""
    return APIClient(BASE_URL)
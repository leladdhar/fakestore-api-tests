from http.client import responses

import pytest
from utils.api_client import get

@pytest.fixture
def all_products():
    response = get("products")
    assert response.status_code == 200
    return response.json()

@pytest.fixture
def valid_product_id(all_products):
    return all_products[0].get("id")



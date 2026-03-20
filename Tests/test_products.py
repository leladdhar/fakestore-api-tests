from utils.api_client import get, post
import pytest
def test_get_all_products():
    response = get("/products")
    assert response.status_code == 200
    products = response.json()
    print(products)
    assert isinstance(products, list)
    assert len(products) > 0
    product = products[0]
    expected_keys = {"id", "title", "price", "category", "image", "rating"}
    assert expected_keys.issubset(product.keys())

def test_get_single_product():
    response = get("/products/1")
    assert response.status_code == 200
    product = response.json()
    print(product)
    assert product["id"] == 1

def test_create_product():
    payload = {
        "title": "Test Product",
        "price": 99.99,
        "description": "Test Description",
        "image": "https://i.pravatar.cc",
        "category": "electronics"
    }
    response = post("/products", payload)
    assert response.status_code in [200, 201]
    data = response.json()
    assert "id" in data
    print(id, data)
    assert data["title"] == payload["title"]

def test_get_categories():
    response = get("/products/categories")
    assert response.status_code == 200
    categories = response.json()
    print(categories)
    assert isinstance(categories, list)
    assert len(categories) > 0


@pytest.mark.parametrize("category", get("/products/categories").json())
def test_get_products_by_category(category):
    response = get(f"/products/category/{category}")
    assert response.status_code == 200
    products = response.json()
    print(products)
    assert all(p["category"] == category for p in products)

def test_get_invalid_product():
    invalid_id = 999999
    response = get(f"/products/{invalid_id}")
    assert response.status_code in [200, 404]
    if response.text.strip() == "":
        data = None
    else:
        data = response.json()
        print(data)
    assert data in (None, {}) or (isinstance(data, dict) and "id" not in data)


"""Тесты Flask-приложения через тестовый клиент (аналог интеграционных тестов)."""

import app


def test_home():
    client = app.app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    body = response.get_json()
    assert body["app"] == "Parts Unlimited (Python)"


def test_products_list():
    client = app.app.test_client()
    response = client.get("/api/products")
    assert response.status_code == 200
    assert isinstance(response.get_json(), list)


def test_products_search():
    client = app.app.test_client()
    response = client.get("/api/products?q=oil")
    assert response.status_code == 200
    body = response.get_json()
    assert len(body) == 1
    assert body[0]["name"] == "Oil Filter"


def test_cart_total_endpoint():
    client = app.app.test_client()
    response = client.post(
        "/api/cart/total",
        json={"items": [{"id": 2, "qty": 4}]},
    )
    assert response.status_code == 200
    assert response.get_json()["total"] == 50.0


def test_cart_total_invalid_product():
    client = app.app.test_client()
    response = client.post("/api/cart/total", json={"items": [{"id": 999, "qty": 1}]})
    assert response.status_code == 400

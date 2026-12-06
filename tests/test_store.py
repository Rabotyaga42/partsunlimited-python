"""Юнит-тесты бизнес-логики магазина (аналог PartsUnlimited.UnitTests)."""

import pytest

import store


def test_find_product_exists():
    p = store.find_product(1)
    assert p is not None
    assert p["name"] == "Car Battery"


def test_find_product_missing():
    assert store.find_product(999) is None


def test_search_products_case_insensitive():
    results = store.search_products("battery")
    assert len(results) == 1
    assert results[0]["id"] == 1


def test_search_products_empty_returns_all():
    assert len(store.search_products("")) == len(store.PRODUCTS)


def test_compute_total():
    total = store.compute_total([{"id": 1, "qty": 2}, {"id": 3, "qty": 1}])
    assert total == round(99.99 * 2 + 45.00, 2)


def test_compute_total_unknown_product_raises():
    with pytest.raises(ValueError):
        store.compute_total([{"id": 1234, "qty": 1}])


def test_cart_add_and_total():
    cart = store.Cart()
    cart.add(1, qty=2)
    cart.add(5)
    assert cart.count == 3
    assert cart.total() == round(99.99 * 2 + 120.00, 2)


def test_cart_add_unknown_product_raises():
    cart = store.Cart()
    with pytest.raises(ValueError):
        cart.add(999)


def test_cart_remove():
    cart = store.Cart()
    cart.add(2)
    cart.remove(2)
    assert cart.count == 0

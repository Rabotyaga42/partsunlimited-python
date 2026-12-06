"""Бизнес-логика магазина Parts Unlimited (Python-версия).

Этот модуль намеренно не зависит от Flask, чтобы его было легко тестировать
юнит-тестами — как в лабораторной (тесты контроллеров/моделей).
"""

PRODUCTS = [
    {"id": 1, "name": "Car Battery", "price": 99.99},
    {"id": 2, "name": "Oil Filter", "price": 12.50},
    {"id": 3, "name": "Brake Pads", "price": 45.00},
    {"id": 4, "name": "Headlight Bulb", "price": 8.75},
    {"id": 5, "name": "Tire", "price": 120.00},
]


def find_product(product_id):
    """Найти товар по id. Возвращает dict или None."""
    for product in PRODUCTS:
        if product["id"] == product_id:
            return product
    return None


def search_products(query):
    """Поиск товаров по подстроке в названии (без учёта регистра)."""
    q = (query or "").strip().lower()
    if not q:
        return list(PRODUCTS)
    return [p for p in PRODUCTS if q in p["name"].lower()]


def compute_total(items):
    """Посчитать итоговую сумму корзины.

    items — список словарей вида {"id": int, "qty": int}.
    """
    total = 0.0
    for item in items:
        product = find_product(item["id"])
        if product is None:
            raise ValueError(f"Unknown product id: {item['id']}")
        qty = item.get("qty", 1)
        if qty <= 0:
            raise ValueError("qty must be positive")
        total += product["price"] * qty
    return round(total, 2)


class Cart:
    """Простая корзина покупок."""

    def __init__(self):
        self._items = {}  # product_id -> qty

    def add(self, product_id, qty=1):
        if find_product(product_id) is None:
            raise ValueError(f"Unknown product id: {product_id}")
        if qty <= 0:
            raise ValueError("qty must be positive")
        self._items[product_id] = self._items.get(product_id, 0) + qty

    def remove(self, product_id):
        self._items.pop(product_id, None)

    @property
    def count(self):
        return sum(self._items.values())

    @property
    def items(self):
        return [
            {"product": find_product(pid), "qty": qty}
            for pid, qty in self._items.items()
        ]

    def total(self):
        return compute_total(
            [{"id": pid, "qty": qty} for pid, qty in self._items.items()]
        )

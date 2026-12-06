"""Веб-приложение Parts Unlimited (Python + Flask).

Аналог ASP.NET-приложения из лабораторной: интернет-магазин автозапчастей.
Использует бизнес-логику из store.py.
"""

from flask import Flask, jsonify, request

import store

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "app": "Parts Unlimited (Python) v2",
        "product_count": len(store.PRODUCTS),
    })


@app.route("/api/products")
def products():
    query = request.args.get("q")
    return jsonify(store.search_products(query))


@app.route("/api/cart/total", methods=["POST"])
def cart_total():
    data = request.get_json(force=True)
    items = data.get("items", [])
    try:
        total = store.compute_total(items)
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400
    return jsonify({"total": total})


if __name__ == "__main__":
    # Запуск: python app.py  (http://127.0.0.1:5000)
    app.run(host="0.0.0.0", port=5000, debug=True)

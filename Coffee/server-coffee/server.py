import sys
from pathlib import Path

from flask import Flask, jsonify, request

COFFEE_DIR = (Path(__file__).resolve().parent / "..").resolve()
sys.path.append(str(COFFEE_DIR))

from coffee import (  # noqa: E402
    calculate_order_total,
    format_receipt,
    generate_wifi_password,
    get_most_expensive_drink,
)

app = Flask(__name__)


def _parse_strict_int(value, field_name):
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{field_name} должно быть целым числом")
    return value


@app.route("/api/order-total", methods=["POST"])
def order_total():
    data = request.get_json(silent=True) or {}
    if "quantity" not in data or "price" not in data:
        return jsonify({"error": "Необходимо передать quantity и price"}), 400

    try:
        quantity = _parse_strict_int(data["quantity"], "quantity")
        price = _parse_strict_int(data["price"], "price")
        total = calculate_order_total(quantity, price)
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400

    return jsonify({"quantity": quantity, "price": price, "total": total})


@app.route("/api/most-expensive", methods=["GET"])
def most_expensive():
    try:
        name, price = get_most_expensive_drink()
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400
    return jsonify({"drink": name, "price": price})


@app.route("/api/wifi-password", methods=["GET"])
def wifi_password():
    raw_length = request.args.get("length", default="8")
    try:
        length = int(raw_length)
        password = generate_wifi_password(length)
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400
    return jsonify({"length": length, "password": password})


@app.route("/api/receipt", methods=["POST"])
def receipt():
    data = request.get_json(silent=True) or {}
    drink_name = data.get("drink_name")
    if "quantity" not in data:
        return jsonify({"error": "Необходимо передать quantity"}), 400

    try:
        quantity = _parse_strict_int(data["quantity"], "quantity")
        text = format_receipt(drink_name, quantity)
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400

    return jsonify({"receipt": text})


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
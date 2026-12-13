import csv
import logging
from pathlib import Path

from flask import Flask, jsonify, request


BASE_DIR = Path(__file__).resolve().parent
ORDERS_FILE = BASE_DIR / "orders.csv"
LOG_DIR = BASE_DIR / "logs"

LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "orders.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

app = Flask(__name__)


def calculate_total(items: list) -> float:
    """Calculate an order total and validate every line item."""
    total = 0

    for item in items:
        if not isinstance(item, dict):
            raise ValueError("Invalid item.")

        quantity = item.get("quantity")
        price = item.get("price")

        if (
            not isinstance(quantity, int)
            or isinstance(quantity, bool)
            or quantity <= 0
        ):
            raise ValueError("Invalid quantity.")

        if (
            not isinstance(price, (int, float))
            or isinstance(price, bool)
            or price < 0
        ):
            raise ValueError("Invalid price.")

        total += quantity * price

    return total


def save_order(order_id: str, customer: str, total: float) -> None:
    """Append an order record to the CSV file."""
    file_exists = ORDERS_FILE.exists()

    with ORDERS_FILE.open("a", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)

        if not file_exists:
            writer.writerow(["Order ID", "Customer", "Total"])

        writer.writerow([order_id, customer, total])


@app.route("/webhook/order", methods=["POST"])
def receive_order():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON payload"}), 400

    order_id = data.get("order_id")
    customer = data.get("customer")
    items = data.get("items")

    if (
        not isinstance(order_id, str)
        or not order_id.strip()
        or not isinstance(customer, str)
        or not customer.strip()
        or not isinstance(items, list)
        or not items
    ):
        return jsonify({"error": "Invalid order information"}), 400

    try:
        total = calculate_total(items)
    except ValueError as error:
        return jsonify({"error": str(error)}), 400

    try:
        save_order(order_id, customer, total)
        logging.info("Order %s recorded successfully.", order_id)
    except OSError:
        logging.exception("Could not save order %s.", order_id)
        return jsonify({"error": "Could not save order"}), 500

    return (
        jsonify(
            {
                "status": "success",
                "order_id": order_id,
                "total": total,
                "currency": "GHS",
            }
        ),
        201,
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)

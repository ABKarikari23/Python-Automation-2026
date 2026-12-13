import csv
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import app


class OrderWebhookTests(unittest.TestCase):
    def setUp(self) -> None:
        self.client = app.app.test_client()

    def test_calculate_total(self) -> None:
        items = [
            {"product": "Laptop", "quantity": 1, "price": 4500},
            {"product": "Mouse", "quantity": 2, "price": 80},
        ]

        self.assertEqual(app.calculate_total(items), 4660)

    def test_calculate_total_rejects_invalid_quantity(self) -> None:
        with self.assertRaisesRegex(ValueError, "Invalid quantity"):
            app.calculate_total([{"quantity": 0, "price": 100}])

    def test_receive_order_returns_created_and_saves_csv(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            orders_file = Path(temporary_directory) / "orders.csv"

            with patch.object(app, "ORDERS_FILE", orders_file):
                response = self.client.post(
                    "/webhook/order",
                    json={
                        "order_id": "ORD-2026-001",
                        "customer": "Abraham",
                        "items": [
                            {"product": "Laptop", "quantity": 1, "price": 4500},
                            {"product": "Mouse", "quantity": 2, "price": 80},
                        ],
                    },
                )

            self.assertEqual(response.status_code, 201)
            self.assertEqual(response.get_json()["total"], 4660)

            with orders_file.open(newline="", encoding="utf-8") as csv_file:
                rows = list(csv.DictReader(csv_file))

        self.assertEqual(
            rows,
            [
                {
                    "Order ID": "ORD-2026-001",
                    "Customer": "Abraham",
                    "Total": "4660",
                }
            ],
        )

    def test_receive_order_rejects_missing_fields(self) -> None:
        response = self.client.post(
            "/webhook/order",
            json={"order_id": "ORD-2026-002", "customer": "Abraham"},
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.get_json(),
            {"error": "Invalid order information"},
        )

    def test_receive_order_rejects_invalid_json(self) -> None:
        response = self.client.post(
            "/webhook/order",
            data="not-json",
            content_type="text/plain",
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.get_json(),
            {"error": "Invalid JSON payload"},
        )


if __name__ == "__main__":
    unittest.main()

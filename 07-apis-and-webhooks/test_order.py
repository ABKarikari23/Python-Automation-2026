import requests


url = "http://127.0.0.1:5000/webhook/order"

order = {
    "order_id": "ORD-2026-001",
    "customer": "Abraham",
    "items": [
        {"product": "Laptop", "quantity": 1, "price": 4500},
        {"product": "Mouse", "quantity": 2, "price": 80},
    ],
}

response = requests.post(url, json=order, timeout=10)

print("Status:", response.status_code)
print("Response:", response.json())

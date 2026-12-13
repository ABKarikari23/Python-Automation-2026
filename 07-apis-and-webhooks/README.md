# APIs and Webhooks

Part 7 demonstrates API communication and event-driven webhook integration
with Python and Flask.

## Setup

From this directory, create and activate a virtual environment on Windows:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Start the webhook receiver

```powershell
python app.py
```

The webhook endpoint is available at:

```text
http://127.0.0.1:5000/webhook/order
```

## Send a test order

Open a second terminal in this directory and run:

```powershell
python test_order.py
```

The application validates the order, calculates the GHS total, and appends the
record to `orders.csv`.

## Test

```powershell
python -m unittest discover -s tests
```

This project is a local integration demonstration. Before production use,
add authentication or provider signature verification, event deduplication,
HTTPS, and appropriate persistent storage.

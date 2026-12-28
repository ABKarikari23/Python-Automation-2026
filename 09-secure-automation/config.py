import os

from pathlib import Path

from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

API_TOKEN = os.getenv("API_ACCESS_TOKEN")

INPUT_DIR = (BASE_DIR / "input").resolve()
OUTPUT_DIR = (BASE_DIR / "output").resolve()
LOG_DIR = (BASE_DIR / "logs").resolve()

INPUT_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)
LOG_DIR.mkdir(exist_ok=True)


def api_token_is_configured() -> bool:
    """Return whether a non-empty API access token is configured."""
    return bool(API_TOKEN and API_TOKEN.strip())

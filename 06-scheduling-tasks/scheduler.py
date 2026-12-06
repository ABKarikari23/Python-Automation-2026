import logging
import subprocess
import sys
import time
from pathlib import Path

import schedule

BASE_DIR = Path(__file__).resolve().parent
REPORT_SCRIPT = BASE_DIR / "generate_report.py"
LOG_DIR = BASE_DIR / "logs"

LOG_DIR.mkdir(exist_ok=True)
logging.basicConfig(
    filename=LOG_DIR / "scheduler.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


def run_report() -> None:
    """Run the report script and record its result."""
    logging.info("Starting scheduled report.")

    try:
        result = subprocess.run(
            [sys.executable, str(REPORT_SCRIPT)],
            check=True,
            capture_output=True,
            text=True,
            timeout=300,
        )
    except subprocess.TimeoutExpired:
        logging.error("Report execution timed out.")
    except subprocess.CalledProcessError as error:
        logging.error("Report failed with exit code %s", error.returncode)
        logging.error("%s", error.stderr)
    else:
        logging.info("Report completed successfully.")
        if result.stdout.strip():
            logging.info("%s", result.stdout.strip())
        if result.stderr.strip():
            logging.warning("%s", result.stderr.strip())


def main() -> None:
    schedule.every().day.at("07:00").do(run_report)
    logging.info("Scheduler started.")
    print("Python reporting scheduler is running...")

    while True:
        schedule.run_pending()
        time.sleep(1)


if __name__ == "__main__":
    main()

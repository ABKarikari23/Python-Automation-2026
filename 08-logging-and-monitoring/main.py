import csv
import logging
import time

from pathlib import Path
from logging.handlers import RotatingFileHandler


BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "sales.csv"
LOG_DIR = BASE_DIR / "logs"

LOG_DIR.mkdir(exist_ok=True)

logger = logging.getLogger("sales_automation")
logger.setLevel(logging.INFO)

if not logger.handlers:
    handler = RotatingFileHandler(
        LOG_DIR / "automation.log",
        maxBytes=1_000_000,
        backupCount=5,
        encoding="utf-8",
    )
    handler.setFormatter(
        logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s"
        )
    )
    logger.addHandler(handler)


def process_sales(input_file: Path = INPUT_FILE) -> dict:
    """Process and validate sales records, while recording execution metrics."""
    start_time = time.perf_counter()
    logger.info("Sales automation started.")

    try:
        if not input_file.is_file():
            raise FileNotFoundError(
                f"Sales CSV file not found: {input_file}"
            )

        required_columns = [
            "Date",
            "Product",
            "Quantity",
            "UnitPrice",
        ]
        total_revenue = 0.0
        processed_records = 0
        rejected_records = 0

        with input_file.open(
            "r",
            newline="",
            encoding="utf-8",
        ) as file:
            reader = csv.DictReader(file)

            if not reader.fieldnames:
                raise ValueError("CSV file has no header.")

            missing = set(required_columns) - set(reader.fieldnames)
            if missing:
                raise ValueError(
                    f"Missing columns: {sorted(missing)}"
                )

            for row_number, row in enumerate(reader, start=2):
                try:
                    quantity = int(row["Quantity"])
                    unit_price = float(row["UnitPrice"])

                    if quantity <= 0:
                        raise ValueError(
                            "Quantity must be positive."
                        )
                    if unit_price < 0:
                        raise ValueError(
                            "Unit price cannot be negative."
                        )

                    total_revenue += quantity * unit_price
                    processed_records += 1

                except (ValueError, TypeError) as error:
                    rejected_records += 1
                    logger.warning(
                        "Rejected row %s: %s",
                        row_number,
                        error,
                    )

        if processed_records == 0:
            raise ValueError(
                "No valid records were processed."
            )

        duration = time.perf_counter() - start_time

        logger.info("Processing completed successfully.")
        logger.info("Records processed: %s", processed_records)
        logger.info("Records rejected: %s", rejected_records)
        logger.info("Total revenue: GHS %.2f", total_revenue)
        logger.info("Execution duration: %.2f seconds", duration)

        return {
            "status": "SUCCESS",
            "records_processed": processed_records,
            "records_rejected": rejected_records,
            "total_revenue": total_revenue,
            "duration": duration,
        }

    except Exception:
        duration = time.perf_counter() - start_time
        logger.exception("Sales automation failed.")
        logger.info("Execution duration: %.2f seconds", duration)
        raise


if __name__ == "__main__":
    try:
        result = process_sales()

        print("\nAUTOMATION SUMMARY")
        print("----------------------------")
        print("Status:", result["status"])
        print("Records:", result["records_processed"])
        print(
            "Rejected:",
            result["records_rejected"],
        )
        print(
            "Revenue: GHS",
            f'{result["total_revenue"]:,.2f}',
        )
        print(
            "Duration:",
            f'{result["duration"]:.2f} seconds',
        )

    except Exception:
        print(
            "Automation failed. "
            "Check the log file for details."
        )

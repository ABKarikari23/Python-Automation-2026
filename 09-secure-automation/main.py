import csv
import logging

from pathlib import Path
from logging.handlers import RotatingFileHandler

from config import (
    BASE_DIR,
    INPUT_DIR,
    OUTPUT_DIR,
    LOG_DIR,
)


logger = logging.getLogger("secure_sales")
logger.setLevel(logging.INFO)

if not logger.handlers:
    handler = RotatingFileHandler(
        LOG_DIR / "sales_automation.log",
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


def safe_path(directory: Path, filename: str) -> Path:
    """Resolve a file path and ensure it remains inside an approved directory."""
    approved_directory = directory.resolve()

    if not isinstance(filename, str) or not filename.strip():
        raise ValueError("A valid filename is required.")

    candidate = (approved_directory / filename).resolve()

    try:
        candidate.relative_to(approved_directory)
    except ValueError:
        raise ValueError(
            "Access outside the approved directory is not allowed."
        )

    return candidate


def process_sales(
    input_dir: Path = INPUT_DIR,
    output_dir: Path = OUTPUT_DIR,
) -> dict:
    """Process approved sales input and generate a secure report."""
    input_file = safe_path(input_dir, "sales.csv")
    output_file = safe_path(output_dir, "sales_report.csv")

    required_columns = [
        "Date",
        "Product",
        "Quantity",
        "UnitPrice",
    ]

    total_revenue = 0.0
    processed_records = 0

    try:
        if not input_file.is_file():
            raise FileNotFoundError(
                "Sales input file is missing."
            )

        with input_file.open(
            "r",
            newline="",
            encoding="utf-8",
        ) as file:
            reader = csv.DictReader(file)

            if not reader.fieldnames:
                raise ValueError("CSV header is missing.")

            missing = set(required_columns) - set(reader.fieldnames)
            if missing:
                raise ValueError(
                    f"Missing columns: {sorted(missing)}"
                )

            for row_number, row in enumerate(reader, start=2):
                try:
                    quantity = int(row["Quantity"])
                    price = float(row["UnitPrice"])

                    if quantity <= 0:
                        raise ValueError("Quantity must be positive.")
                    if price < 0:
                        raise ValueError("Unit price cannot be negative.")

                    total_revenue += quantity * price
                    processed_records += 1

                except (ValueError, TypeError):
                    logger.warning(
                        "Invalid record rejected at row %s.",
                        row_number,
                    )

        if processed_records == 0:
            raise ValueError(
                "No valid sales records found."
            )

        output_dir.mkdir(parents=True, exist_ok=True)

        temporary_output = output_file.with_name(
            f".{output_file.name}.tmp"
        )

        with temporary_output.open(
            "w",
            newline="",
            encoding="utf-8",
        ) as file:
            writer = csv.writer(file)
            writer.writerow(["Metric", "Value"])
            writer.writerow(["Records Processed", processed_records])
            writer.writerow(
                ["Total Revenue (GHS)", f"{total_revenue:.2f}"]
            )

        temporary_output.replace(output_file)

        logger.info("Sales report generated successfully.")
        logger.info("Records processed: %s", processed_records)
        logger.info("Total revenue: GHS %.2f", total_revenue)

        return {
            "status": "SUCCESS",
            "records_processed": processed_records,
            "total_revenue": total_revenue,
            "report_path": output_file,
        }

    except Exception:
        logger.exception("Sales automation failed.")
        raise


if __name__ == "__main__":
    try:
        result = process_sales()

        print("Sales automation completed.")
        print("Records processed:", result["records_processed"])
        print(
            f'Total revenue: GHS {result["total_revenue"]:,.2f}'
        )
        print("Report saved:", result["report_path"])

    except Exception:
        print(
            "Automation failed. "
            "Check the log file for details."
        )

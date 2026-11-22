from __future__ import annotations

import argparse
import csv
import os
import smtplib
from datetime import datetime
from decimal import Decimal, InvalidOperation
from email.message import EmailMessage
from pathlib import Path

from docx import Document

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "output"
REPORT_FILE = OUTPUT_DIR / "weekly_sales_report.docx"
CSV_FILE = BASE_DIR / "sales.csv"


def load_sales_data(file_path: Path) -> list[dict[str, object]]:
    """Read and validate sales records from CSV."""
    records: list[dict[str, object]] = []

    with file_path.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        required_fields = {"Date", "Product", "Quantity", "UnitPrice"}

        if not required_fields.issubset(set(reader.fieldnames or [])):
            raise ValueError("CSV file is missing required columns.")

        for row_number, row in enumerate(reader, start=2):
            try:
                date = datetime.strptime(row["Date"], "%Y-%m-%d").date()
                product = row["Product"].strip()
                quantity = int(row["Quantity"])
                unit_price = Decimal(row["UnitPrice"])

                if not product:
                    raise ValueError("Product name is empty.")
                if quantity <= 0 or unit_price < 0:
                    raise ValueError(
                        "Quantity must be positive and price cannot be negative."
                    )

                records.append(
                    {
                        "date": date,
                        "product": product,
                        "quantity": quantity,
                        "unit_price": unit_price,
                        "total": quantity * unit_price,
                    }
                )
            except (ValueError, InvalidOperation) as error:
                raise ValueError(
                    f"Invalid data on CSV row {row_number}: {error}"
                ) from error

    return records


def calculate_summary(
    records: list[dict[str, object]],
) -> dict[str, object]:
    """Calculate sales summary information."""
    total_sales = sum(
        (record["total"] for record in records),
        Decimal("0"),
    )
    transaction_count = len(records)
    average_sale = (
        total_sales / transaction_count
        if transaction_count
        else Decimal("0")
    )
    highest_sale = max(
        records,
        key=lambda record: record["total"],
        default=None,
    )

    return {
        "total_sales": total_sales,
        "transactions": transaction_count,
        "average_sale": average_sale,
        "highest_sale": highest_sale,
    }


def generate_report(
    records: list[dict[str, object]],
    summary: dict[str, object],
) -> Path:
    """Generate a Word sales report."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    document = Document()

    document.add_heading("Weekly Sales Report", level=1)
    document.add_paragraph(
        f"Generated: {datetime.now():%d %B %Y, %H:%M}"
    )
    document.add_heading("Executive Summary", level=2)
    document.add_paragraph(
        "This report summarises the sales records "
        "provided in the source CSV file."
    )

    summary_table = document.add_table(rows=1, cols=2)
    summary_table.style = "Light Shading Accent 1"
    summary_table.rows[0].cells[0].text = "Metric"
    summary_table.rows[0].cells[1].text = "Value"

    metrics = [
        ("Total Sales", f"GHS {summary['total_sales']:,.2f}"),
        ("Transactions", str(summary["transactions"])),
        ("Average Sale", f"GHS {summary['average_sale']:,.2f}"),
    ]
    for label, value in metrics:
        cells = summary_table.add_row().cells
        cells[0].text = label
        cells[1].text = value

    document.add_heading("Highest-Value Transaction", level=2)
    highest = summary["highest_sale"]
    if highest:
        document.add_paragraph(f"Product: {highest['product']}")
        document.add_paragraph(f"Date: {highest['date']}")
        document.add_paragraph(
            f"Transaction Value: GHS {highest['total']:,.2f}"
        )
    else:
        document.add_paragraph("No sales records were available.")

    document.add_heading("Transaction Details", level=2)
    table = document.add_table(rows=1, cols=5)
    table.style = "Light Shading Accent 1"
    headers = ["Date", "Product", "Quantity", "Unit Price", "Total"]

    for index, header in enumerate(headers):
        table.rows[0].cells[index].text = header

    for record in records:
        cells = table.add_row().cells
        cells[0].text = str(record["date"])
        cells[1].text = str(record["product"])
        cells[2].text = str(record["quantity"])
        cells[3].text = f"GHS {record['unit_price']:,.2f}"
        cells[4].text = f"GHS {record['total']:,.2f}"

    document.add_paragraph(
        "This report was generated automatically using Python."
    )
    document.save(REPORT_FILE)

    print(f"Report generated: {REPORT_FILE}")
    return REPORT_FILE


def send_report(report_path: Path, recipient: str) -> None:
    """Email the generated report as an attachment."""
    email_address = os.getenv("EMAIL_ADDRESS")
    email_password = os.getenv("EMAIL_PASSWORD")
    smtp_host = os.getenv("SMTP_HOST")
    smtp_port = int(os.getenv("SMTP_PORT", "587"))

    if not all([email_address, email_password, smtp_host]):
        raise RuntimeError(
            "Email configuration is incomplete. "
            "Set EMAIL_ADDRESS, EMAIL_PASSWORD, and SMTP_HOST."
        )

    message = EmailMessage()
    message["Subject"] = "Automated Weekly Sales Report"
    message["From"] = email_address
    message["To"] = recipient
    message.set_content(
        "Hello,\n\n"
        "Please find the automated weekly sales report attached.\n\n"
        "Regards,\n"
        "Automated Reporting System"
    )
    message.add_attachment(
        report_path.read_bytes(),
        maintype="application",
        subtype="vnd.openxmlformats-officedocument.wordprocessingml.document",
        filename=report_path.name,
    )

    with smtplib.SMTP(smtp_host, smtp_port, timeout=30) as server:
        server.ehlo()
        server.starttls()
        server.ehlo()
        server.login(email_address, email_password)
        server.send_message(message)

    print(f"Report emailed to {recipient}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Automated Business Reporting System"
    )
    parser.add_argument(
        "--send",
        action="store_true",
        help="Send the generated report by email",
    )
    parser.add_argument(
        "--to",
        help="Email address of the report recipient",
    )
    args = parser.parse_args()

    if args.send and not args.to:
        parser.error("--to is required when using --send.")

    try:
        records = load_sales_data(CSV_FILE)
        summary = calculate_summary(records)

        print("\nSales Summary")
        print("-" * 30)
        print(f"Total Sales: GHS {summary['total_sales']:,.2f}")
        print(f"Transactions: {summary['transactions']}")
        print(f"Average Sale: GHS {summary['average_sale']:,.2f}")

        report = generate_report(records, summary)
        if args.send:
            send_report(report, args.to)
        else:
            print(
                "\nEmail not sent. "
                "Use --send and --to to enable email delivery."
            )
    except (
        OSError,
        ValueError,
        RuntimeError,
        smtplib.SMTPException,
    ) as error:
        print(f"Automation failed: {error}")


if __name__ == "__main__":
    main()

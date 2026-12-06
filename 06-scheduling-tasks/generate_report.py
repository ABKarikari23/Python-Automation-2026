from datetime import datetime
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "sales.csv"
REPORT_DIR = BASE_DIR / "reports"


def generate_report() -> Path:
    """Validate sales data and save a timestamped Excel report."""
    if not INPUT_FILE.is_file():
        raise FileNotFoundError(f"Input file not found: {INPUT_FILE}")

    data = pd.read_csv(INPUT_FILE)
    required_columns = [
        "Date",
        "Product",
        "Quantity",
        "UnitPrice",
        "Region",
    ]
    missing_columns = [
        column for column in required_columns if column not in data.columns
    ]
    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    data["Quantity"] = pd.to_numeric(data["Quantity"], errors="raise")
    data["UnitPrice"] = pd.to_numeric(data["UnitPrice"], errors="raise")
    data["Date"] = pd.to_datetime(data["Date"], errors="raise")

    if (data["Quantity"] < 0).any():
        raise ValueError("Negative quantities found.")
    if (data["UnitPrice"] < 0).any():
        raise ValueError("Negative prices found.")

    data["Revenue"] = data["Quantity"] * data["UnitPrice"]
    total_revenue = data["Revenue"].sum()
    product_sales = (
        data.groupby("Product")["Revenue"].sum().reset_index()
    )

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = REPORT_DIR / f"sales_report_{timestamp}.xlsx"

    with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
        data.to_excel(writer, sheet_name="Sales Data", index=False)
        product_sales.to_excel(
            writer,
            sheet_name="Product Sales",
            index=False,
        )
        pd.DataFrame(
            {
                "Metric": ["Total Revenue", "Transactions"],
                "Value": [total_revenue, len(data)],
            }
        ).to_excel(writer, sheet_name="Summary", index=False)

    print(f"Report generated: {output_file}")
    print(f"Total revenue: GHS {total_revenue:,.2f}")
    return output_file


if __name__ == "__main__":
    generate_report()

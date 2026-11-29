import pandas as pd

from pathlib import Path
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill


BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "sales.csv"
OUTPUT_DIR = BASE_DIR / "output"
REPORT_FILE = OUTPUT_DIR / "business_report.xlsx"
REJECTED_FILE = OUTPUT_DIR / "rejected_records.csv"


def load_data(file_path):
    """Load the CSV file and validate required columns."""
    if not file_path.is_file():
        raise FileNotFoundError(f"Input file not found: {file_path}")

    data = pd.read_csv(
        file_path,
        dtype={"Product": "string", "Region": "string"},
    )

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
        raise ValueError(f"Missing columns: {missing_columns}")

    return data


def clean_data(data):
    """Clean and validate sales records."""
    data = data.copy()
    data["Date"] = pd.to_datetime(data["Date"], errors="coerce")
    data["Quantity"] = pd.to_numeric(data["Quantity"], errors="coerce")
    data["UnitPrice"] = pd.to_numeric(data["UnitPrice"], errors="coerce")
    data["Product"] = data["Product"].astype("string").str.strip()
    data["Region"] = data["Region"].astype("string").str.strip()

    valid = (
        data["Date"].notna()
        & data["Product"].notna()
        & data["Product"].ne("")
        & data["Region"].notna()
        & data["Region"].ne("")
        & data["Quantity"].notna()
        & data["UnitPrice"].notna()
        & data["Quantity"].gt(0)
        & data["UnitPrice"].ge(0)
    )

    return data.loc[valid].copy(), data.loc[~valid].copy()


def analyse_data(data):
    """Calculate business performance metrics."""
    data = data.copy()
    data["Revenue"] = data["Quantity"] * data["UnitPrice"]

    total_revenue = data["Revenue"].sum()
    transaction_count = len(data)
    average_revenue = (
        total_revenue / transaction_count if transaction_count else 0
    )

    product_sales = (
        data.groupby("Product")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )
    regional_sales = (
        data.groupby("Region")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )
    monthly_sales = (
        data.groupby(data["Date"].dt.to_period("M"))["Revenue"]
        .sum()
        .rename_axis("Month")
        .reset_index()
    )
    monthly_sales["Month"] = monthly_sales["Month"].astype(str)

    summary = pd.DataFrame(
        {
            "Metric": [
                "Total Revenue",
                "Transactions",
                "Average Transaction Value",
            ],
            "Value": [total_revenue, transaction_count, average_revenue],
        }
    )

    if not data.empty:
        highest_transaction = data.loc[data["Revenue"].idxmax()]
        highest_summary = pd.DataFrame(
            {
                "Metric": [
                    "Highest-Value Product",
                    "Highest Transaction Revenue",
                ],
                "Value": [
                    highest_transaction["Product"],
                    highest_transaction["Revenue"],
                ],
            }
        )
        summary = pd.concat([summary, highest_summary], ignore_index=True)

    return (
        data,
        summary,
        product_sales,
        regional_sales,
        monthly_sales,
    )


def generate_report(
    data,
    summary,
    product_sales,
    regional_sales,
    monthly_sales,
    rejected,
):
    """Export all analysis results to an Excel workbook."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    with pd.ExcelWriter(REPORT_FILE, engine="openpyxl") as writer:
        summary.to_excel(writer, sheet_name="Summary", index=False)
        data.to_excel(writer, sheet_name="Sales Data", index=False)
        product_sales.to_excel(writer, sheet_name="Product Sales", index=False)
        regional_sales.to_excel(
            writer, sheet_name="Regional Sales", index=False
        )
        monthly_sales.to_excel(writer, sheet_name="Monthly Sales", index=False)
        rejected.to_excel(writer, sheet_name="Rejected Records", index=False)

    workbook = load_workbook(REPORT_FILE)
    for sheet in workbook.worksheets:
        sheet.freeze_panes = "A2"
        sheet.auto_filter.ref = sheet.dimensions
        for cell in sheet[1]:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill(
                fill_type="solid",
                fgColor="1F4E78",
            )
        for column_cells in sheet.columns:
            column_letter = column_cells[0].column_letter
            max_length = max(
                len(str(cell.value)) if cell.value is not None else 0
                for cell in column_cells
            )
            sheet.column_dimensions[column_letter].width = min(
                max_length + 3,
                35,
            )
    workbook.save(REPORT_FILE)

    if not rejected.empty:
        rejected.to_csv(REJECTED_FILE, index=False)

    print(f"Excel report generated:\n{REPORT_FILE}")
    if not rejected.empty:
        print(f"Rejected records saved:\n{REJECTED_FILE}")


def main():
    try:
        raw_data = load_data(INPUT_FILE)
        clean, rejected = clean_data(raw_data)
        if clean.empty:
            print("No valid sales records were found.")
            return

        (
            analysed_data,
            summary,
            product_sales,
            regional_sales,
            monthly_sales,
        ) = analyse_data(clean)

        print("\nBUSINESS SALES SUMMARY")
        print("-" * 35)
        print(
            f"Total Revenue: GHS "
            f"{analysed_data['Revenue'].sum():,.2f}"
        )
        print(f"Transactions: {len(analysed_data)}")
        print(f"Rejected Records: {len(rejected)}")

        generate_report(
            analysed_data,
            summary,
            product_sales,
            regional_sales,
            monthly_sales,
            rejected,
        )
        print("\nAutomation completed successfully.")
    except (FileNotFoundError, ValueError, OSError) as error:
        print(f"Automation failed: {error}")


if __name__ == "__main__":
    main()

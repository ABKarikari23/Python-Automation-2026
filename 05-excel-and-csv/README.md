# Excel and CSV Business Data Automation

Part 5 reads sales records from CSV, validates and cleans them, calculates
business metrics, and generates an Excel reporting workbook.

## Setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run

```powershell
python main.py
```

The sample data produces:

```text
BUSINESS SALES SUMMARY
-----------------------------------
Total Revenue: GHS 49,700.00
Transactions: 10
Rejected Records: 0

Automation completed successfully.
```

The workbook is written to `output/business_report.xlsx` and contains Summary,
Sales Data, Product Sales, Regional Sales, Monthly Sales, and Rejected Records
worksheets.

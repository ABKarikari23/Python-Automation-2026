# Emails and Reports

Part 4 builds an automated weekly sales report. It reads validated sales
records from CSV, calculates a summary, creates a Word document, and can email
the report as an attachment.

## Setup

Create and activate a virtual environment on Windows:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install the dependency:

```powershell
python -m pip install -r requirements.txt
```

## Run

Generate the Word report without sending email:

```powershell
python main.py
```

The report is written to `output/weekly_sales_report.docx`.

The sample data produces:

- Total sales: GHS 20,250.00
- Transactions: 5
- Average sale: GHS 4,050.00
- Highest-value transaction: GHS 9,000.00

## Email delivery

Set the following environment variables before using `--send`:

```powershell
$env:EMAIL_ADDRESS = "sender@example.com"
$env:EMAIL_PASSWORD = "your-password"
$env:SMTP_HOST = "smtp.example.com"
$env:SMTP_PORT = "587"
```

Then run:

```powershell
python main.py --send --to recipient@example.com
```

Email delivery uses SMTP with TLS and requires human approval in advance of
sending. Do not commit email credentials to the repository.

# Secure Automation

Part 9 demonstrates credential separation, approved-directory file access,
path traversal prevention, input validation, secret-free logging, and
rotating log files for Python automation jobs.

## Setup

From this directory, create and activate a virtual environment on Windows:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env` and replace the placeholder value only if you
are integrating a service that requires the token. The local CSV sample does
not require an API call.

## Run the sales automation

```powershell
python main.py
```

The sample CSV contains four valid records and produces a report in
`output/sales_report.csv` with total revenue of GHS 14,150.00.

Operational events are written to `logs/sales_automation.log`. Secret values
and credentials are never logged.

## Test

```powershell
python -m unittest discover -s tests
```

The tests cover the sample report, rejected records, missing files, missing
CSV columns, credential configuration, and path traversal prevention.

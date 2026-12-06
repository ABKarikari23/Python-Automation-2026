# Scheduling Python Tasks

Part 6 builds a scheduled sales reporting workflow. The reporting script
validates the sample CSV and creates a timestamped Excel workbook; the
scheduler runs that script every morning at 7:00 AM and records its results.

## Setup

From this directory, create and activate a virtual environment on Windows:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install the dependencies:

```powershell
python -m pip install -r requirements.txt
```

## Generate a report

Run the report script directly before scheduling it:

```powershell
python generate_report.py
```

The sample data produces total revenue of **GHS 16,500.00**. The report is
saved in `reports/`.

## Start the scheduler

```powershell
python scheduler.py
```

Keep the process and computer running for the in-process scheduler to execute
the report every day at 7:00 AM local time. Execution details are written to
`logs/scheduler.log`. To stop the scheduler, press `Ctrl+C`.

For a quick scheduling test, change the schedule in `scheduler.py` to
`schedule.every(1).minutes.do(run_report)`, run it, and restore the daily
schedule when finished.

## Test

```powershell
python -m unittest discover -s tests
```

This project also demonstrates operating-system schedulers such as cron and
Windows Task Scheduler in the Part 6 article. Use one of those when a Python
process should not need to remain open.

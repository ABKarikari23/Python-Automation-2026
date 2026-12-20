# Logging and Monitoring

Part 8 demonstrates exception handling, rotating file logs, rejected-record
tracking, execution-duration measurement, and failure visibility for Python
automation jobs.

## Run the sales automation

From this directory:

```powershell
python main.py
```

The sample CSV contains four valid sales records. The application processes
them and reports a total revenue of GHS 14,150.00.

Execution events and errors are written to `logs/automation.log`. The log is
rotated when it reaches 1 MB and retains five backup files.

## Test failure handling

Rename `sales.csv` to `sales_backup.csv`, run `python main.py`, and confirm
that the script reports failure and writes a traceback to the log. Restore
the original filename before continuing.

You can also test invalid records by changing quantities or prices. Invalid
rows are counted and logged as warnings while valid rows continue processing.

## Test

```powershell
python -m unittest discover -s tests
```

The tests cover the sample calculation, missing input files, missing CSV
columns, and rejected rows.

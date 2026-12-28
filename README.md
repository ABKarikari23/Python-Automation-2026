# Python Automation 2026

## From Simple Scripts to Real-World Workflows

Python Automation 2026 is a practical learning series about turning repetitive tasks into useful, dependable automation systems.

The series moves from small Python scripts to complete workflows that can work with files, reports, websites, APIs, schedules, logs, credentials, and business data.

## Why Python Automation?

Python is a practical automation tool because it is readable, cross-platform, and supported by a large ecosystem. It can interact with:

- Files and folders
- Spreadsheets and structured data
- Websites and web APIs
- Databases and cloud services
- Operating-system processes
- Email and reporting systems

Automation is not only about making a task faster. Good automation should also be predictable, maintainable, secure, testable, and easy to troubleshoot.

## Series Roadmap

| Part | Topic | Focus |
| --- | --- | --- |
| 1 | Introduction to Python Automation | Automation fundamentals and a practical file organizer |
| 2 | Files and Folders | Creating, searching, copying, moving, and processing files |
| 3 | Web Automation | APIs, forms, and browser workflows |
| 4 | Emails and Reports | Automated business documents, reports, and email workflows |
| 5 | Excel and CSV | Reading, cleaning, transforming, and processing business data |
| 6 | Scheduling Tasks | Recurring jobs and background task execution |
| 7 | APIs and Webhooks | Connecting applications and coordinating data exchange |
| 8 | Logging and Monitoring | Error handling, retries, logs, alerts, and monitoring |
| 9 | Secure Automation | Credentials, permissions, validation, and safe execution |
| 10 | Complete Automation Project | Designing and building an end-to-end automation workflow |

## Repository Structure

```text
Python-Automation-2026/
├── 01-introduction-to-python-automation/
│   ├── ReadMe.md
│   └── file-organizer/
│       ├── organizer.py
│       └── sample_files/
├── 02-files-and-folders/
│   ├── main.py
│   └── README.md
├── 03-web-automation/
│   ├── main.py
│   ├── requirements.txt
│   └── README.md
├── 04-emails-and-reports/
│   ├── main.py
│   ├── sales.csv
│   ├── requirements.txt
│   ├── README.md
│   └── tests/
├── 05-excel-and-csv/
├── 06-scheduling-tasks/
│   ├── generate_report.py
│   ├── scheduler.py
│   ├── sales.csv
│   ├── requirements.txt
│   ├── README.md
│   └── tests/
├── 07-apis-and-webhooks/
│   ├── app.py
│   ├── test_order.py
│   ├── orders.csv
│   ├── requirements.txt
│   ├── README.md
│   └── tests/
├── 08-logging-and-monitoring/
│   ├── main.py
│   ├── sales.csv
│   ├── README.md
│   ├── tests/
│   └── logs/
├── 09-secure-automation/
│   ├── main.py
│   ├── config.py
│   ├── .env.example
│   ├── .gitignore
│   ├── requirements.txt
│   ├── README.md
│   ├── input/
│   ├── output/
│   ├── logs/
│   └── tests/
└── 10-complete-automation-project/
```

## Getting Started

### Prerequisites

- Python 3 installed and available on your PATH
- A code editor such as Visual Studio Code
- Basic familiarity with variables, lists, dictionaries, conditions, loops, functions, modules, and reading error messages

Download Python from [python.org](https://www.python.org/downloads/) and Visual Studio Code from [code.visualstudio.com](https://code.visualstudio.com/).

### Start with Part 1

Open the Part 1 file organizer directory:

```powershell
cd 01-introduction-to-python-automation/file-organizer
python organizer.py
```

The organizer begins in preview mode. It displays the files it would move without changing them. After reviewing the preview, set `DRY_RUN = False` in `organizer.py` and run the script again to perform the moves.

### Continue with Part 2

Open the Part 2 project directory:

```powershell
cd 02-files-and-folders
python main.py "C:\path\to\folder"
```

The file-maintenance assistant generates an inventory, reports large files,
and previews batch renaming. Add `--execute` together with `--rename` only
after reviewing the proposed names.

### Continue with Part 3

Open the Part 3 project directory, install its dependency, and run the web
data collector:

```powershell
cd 03-web-automation
python -m pip install -r requirements.txt
python main.py
```

The collector saves the returned posts to `output/posts_report.csv`.

### Continue with Part 4

Open the Part 4 reporting project directory, install its dependency, and
generate the weekly sales report:

```powershell
cd 04-emails-and-reports
python -m pip install -r requirements.txt
python main.py
```

The project reads `sales.csv` and creates
`output/weekly_sales_report.docx`.

### Continue with Part 5

Open the Part 5 Excel and CSV project directory, install its dependencies,
and generate the business report:

```powershell
cd 05-excel-and-csv
python -m pip install -r requirements.txt
python main.py
```

The project reads `sales.csv`, validates the records, and creates
`output/business_report.xlsx`. The sample data contains ten transactions
with total revenue of GHS 49,700.00.

### Continue with Part 6

Open the Part 6 scheduling project directory, install its dependencies, and
generate a sales report:

```powershell
cd 06-scheduling-tasks
python -m pip install -r requirements.txt
python generate_report.py
```

The sample data produces total revenue of GHS 16,500.00. To run the report
automatically every morning at 7:00 AM, start the in-process scheduler with
`python scheduler.py` and keep it running.

### Continue with Part 7

Open the Part 7 API and webhook project directory, install its dependencies,
and start the local Flask receiver:

```powershell
cd 07-apis-and-webhooks
python -m pip install -r requirements.txt
python app.py
```

In a second terminal, send a test order with `python test_order.py`. The
application calculates a total of GHS 4,660.00 for the sample order and adds
the record to `orders.csv`.

### Continue with Part 8

Open the Part 8 logging and monitoring project directory and process the
sample sales data:

```powershell
cd 08-logging-and-monitoring
python main.py
```

The project validates each CSV record, logs rejected rows and failures,
tracks execution duration, and records a total revenue of GHS 14,150.00.

### Continue with Part 9

Open the Part 9 secure automation project directory and generate the protected
sales report:

```powershell
cd 09-secure-automation
python -m pip install -r requirements.txt
python main.py
```

The project separates configuration from source code, restricts file access
to approved directories, validates input, and writes a total of GHS 14,150.00
without exposing credentials in logs.

## Automation Mindset

Before automating a task, identify:

1. The repeated steps.
2. The decisions that follow clear rules.
3. The input data.
4. The expected result.
5. The possible failures and consequences of a mistake.

A useful automation workflow follows this pattern:

```text
Input -> Processing -> Decision -> Action -> Result
```

Not every task should be fully automated. Processes that change frequently, require sensitive judgment, or have difficult-to-reverse consequences may need human review.

## Learning Goals

By the end of the series, you should be able to:

- Identify good candidates for automation.
- Build practical Python scripts for recurring tasks.
- Work safely with files, data, websites, APIs, and reports.
- Schedule and monitor automated jobs.
- Handle errors and temporary failures deliberately.
- Protect credentials and limit permissions.
- Document, test, and maintain complete automation workflows.

Bring a repetitive task from work, school, or a personal project and use the series to explore how it could be simplified responsibly.

## Related Work

Explore more technology articles and projects at [abkarikari23.tech](https://abkarikari23.tech/).

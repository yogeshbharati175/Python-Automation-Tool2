# CSV Data Automation Tool

A beginner-friendly Python automation project for Swynex Internship Task 2.

## What it does
- Reads student marks from `students.csv`.
- Validates names and marks (0 to 100).
- Calculates total marks and percentage.
- Assigns Pass when all three subject marks are at least 40; otherwise Fail.
- Generates `processed_students.csv`.
- Generates `summary_report.txt` with pass/fail counts and class average.
- Skips invalid rows and displays the reason.

## Requirements
- Python 3.8+
- No extra packages required.

## Project files
```text
CSV_Data_Automation_Tool/
├── main.py
├── students.csv
├── README.md
└── .gitignore
```

## Run in VS Code
Open this folder in VS Code, open Terminal, and run:
```bash
python main.py
```
On Windows, `py main.py` can also be used.

## Input format
The CSV must have these headings:
```csv
name,subject1,subject2,subject3
```
Add or edit student rows in `students.csv`, then run the program again.

## Output
- `processed_students.csv`: original marks plus total, percentage and result.
- `summary_report.txt`: processing date, student count, pass/fail count, class average and individual results.

## How it works
1. Reads the CSV input.
2. Checks required headings and validates each row.
3. Calculates each student's total and percentage.
4. Determines Pass or Fail.
5. Saves transformed data into a new CSV.
6. Creates a text summary report.

## Python concepts
Functions, CSV file handling, dictionaries, lists, loops, conditions, validation, exception handling and file writing.

## Author
Add your name here.

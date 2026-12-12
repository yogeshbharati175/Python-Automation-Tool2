"""CSV Data Automation Tool: calculate student results and generate reports."""
import csv
from pathlib import Path
from datetime import datetime

INPUT_FILE = Path("students.csv")
OUTPUT_FILE = Path("processed_students.csv")
REPORT_FILE = Path("summary_report.txt")
PASS_MARK = 40


def read_students(path):
    if not path.exists():
        raise FileNotFoundError(f"Cannot find {path}. Keep it beside main.py.")

    students = []
    with path.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        required = {"name", "subject1", "subject2", "subject3"}
        if not reader.fieldnames or not required.issubset(reader.fieldnames):
            raise ValueError("CSV headings must be: name, subject1, subject2, subject3.")

        for row_no, row in enumerate(reader, start=2):
            try:
                name = row["name"].strip()
                marks = [float(row[f"subject{i}"]) for i in range(1, 4)]
                if not name:
                    raise ValueError("name is empty")
                if any(mark < 0 or mark > 100 for mark in marks):
                    raise ValueError("marks must be between 0 and 100")

                total = sum(marks)
                percentage = total / 3
                result = "Pass" if all(mark >= PASS_MARK for mark in marks) else "Fail"
                students.append({
                    "name": name,
                    "subject1": marks[0],
                    "subject2": marks[1],
                    "subject3": marks[2],
                    "total": total,
                    "percentage": round(percentage, 2),
                    "result": result,
                })
            except (ValueError, TypeError) as error:
                print(f"Skipping row {row_no}: {error}")
    return students


def save_csv(students, path):
    columns = ["name", "subject1", "subject2", "subject3", "total", "percentage", "result"]
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()
        writer.writerows(students)


def create_report(students, path):
    count = len(students)
    passed = sum(student["result"] == "Pass" for student in students)
    failed = count - passed
    average = sum(s["percentage"] for s in students) / count if count else 0

    lines = [
        "STUDENT MARKS SUMMARY REPORT",
        "=" * 32,
        f"Generated: {datetime.now():%Y-%m-%d %H:%M:%S}",
        f"Total students: {count}",
        f"Passed: {passed}",
        f"Failed: {failed}",
        f"Class average: {average:.2f}%",
        "",
        "INDIVIDUAL RESULTS",
        "-" * 32,
    ]
    for student in students:
        lines.append(f'{student["name"]}: {student["percentage"]:.2f}% - {student["result"]}')
    if not students:
        lines.append("No valid student records.")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    print("=== CSV DATA AUTOMATION TOOL ===")
    try:
        students = read_students(INPUT_FILE)
        save_csv(students, OUTPUT_FILE)
        create_report(students, REPORT_FILE)
        print(f"Processed {len(students)} student record(s).")
        print(f"Created: {OUTPUT_FILE}")
        print(f"Created: {REPORT_FILE}")
    except (FileNotFoundError, ValueError, OSError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()

"""
Student Attendance Analyzer
A beginner-friendly Python CLI project that reads attendance records from CSV,
calculates attendance percentages, and flags students below a chosen threshold.
"""

import csv
from collections import defaultdict
from pathlib import Path

DATA_FILE = Path(__file__).with_name("attendance.csv")


def load_attendance(file_path):
    totals = defaultdict(lambda: {"present": 0, "classes": 0})
    with open(file_path, newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        required = {"student_name", "status"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError("CSV must contain student_name and status columns.")

        for row in reader:
            name = row["student_name"].strip()
            status = row["status"].strip().lower()
            if not name:
                continue
            if status not in {"present", "absent"}:
                raise ValueError(f"Invalid status for {name}: {status}")
            totals[name]["classes"] += 1
            if status == "present":
                totals[name]["present"] += 1
    return totals


def attendance_percentage(present, total):
    return (present / total * 100) if total else 0.0


def display_report(records, minimum=75.0):
    if not records:
        print("No attendance records found.")
        return

    print("\nSTUDENT ATTENDANCE REPORT")
    print("-" * 62)
    print(f"{'Student':<24}{'Present':>9}{'Classes':>10}{'Attendance':>14}")
    print("-" * 62)

    for name, counts in sorted(records.items()):
        pct = attendance_percentage(counts["present"], counts["classes"])
        print(f"{name:<24}{counts['present']:>9}{counts['classes']:>10}{pct:>13.1f}%")

    print("-" * 62)
    below = [
        (name, attendance_percentage(data["present"], data["classes"]))
        for name, data in records.items()
        if attendance_percentage(data["present"], data["classes"]) < minimum
    ]
    if below:
        print(f"\nStudents below the {minimum:.0f}% attendance threshold:")
        for name, pct in sorted(below):
            print(f" - {name}: {pct:.1f}%")
    else:
        print(f"\nAll students meet the {minimum:.0f}% attendance threshold.")


def main():
    print("Student Attendance Analyzer")
    try:
        threshold_text = input("Minimum attendance percentage (default 75): ").strip()
        threshold = float(threshold_text) if threshold_text else 75.0
        if not 0 <= threshold <= 100:
            raise ValueError("Threshold must be between 0 and 100.")
        records = load_attendance(DATA_FILE)
        display_report(records, threshold)
    except FileNotFoundError:
        print(f"Could not find {DATA_FILE.name}. Keep it in the same folder as this script.")
    except (ValueError, csv.Error) as error:
        print(f"Input error: {error}")


if __name__ == "__main__":
    main()

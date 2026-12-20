# Student Attendance Analyser

A small Python command-line project that reads student attendance records from a CSV file, calculates each student's attendance percentage, and flags students below a configurable threshold.

## Features

- Reads `attendance.csv` using Python's built-in `csv` module.
- Validates required columns and attendance status values.
- Aggregates present/absent counts per student.
- Calculates attendance percentages.
- Accepts a threshold from 0 to 100 (defaults to 75%).
- Prints a sorted report and identifies students below the threshold.
- Uses only the Python standard library.

## Requirements

- Python 3.9 or later
- No third-party packages

## Run

From the repository folder:

```bash
python3 attendance_analyzer.py
```

Keep `attendance.csv` beside the Python script. Enter a threshold when prompted, or press Enter to use 75%.

## CSV format

The file must contain these exact column names:

```csv
student_name,status
Aarav,present
Aarav,absent
Diya,present
```

Accepted status values are `present` and `absent` (case-insensitive). Each row represents one recorded class for one student.

## Example interpretation

If a student is marked present for 3 of 4 recorded classes, their attendance is `(3 / 4) * 100 = 75.0%`.

The result is based only on the rows in the supplied CSV; it is not connected to a college attendance system.

## Project structure

```text
student-attendace-analyser-/
├── attendance_analyzer.py
├── attendance.csv
├── test_attendance_analyzer.py
├── README.md
└── 300_word_writeup.txt
```

## Test

```bash
python3 -m unittest -v
```

## Limitations and next steps

- The sample CSV is demonstration data, not an official attendance record.
- The current version is a CLI tool and does not have a GUI or database.
- Possible extensions: export a summary CSV, support class-wise reports, add a database, and build a dashboard.

## What I learned

CSV file handling, dictionaries, loops, functions, validation, exception handling, percentage calculations, and unit testing.

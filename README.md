# Student Attendance Analyser

![Unit test status](https://github.com/HimanshuSharma000/student-attendace-analyser-/actions/workflows/tests.yml/badge.svg)
![Preview generation status](https://github.com/HimanshuSharma000/student-attendace-analyser-/actions/workflows/preview.yml/badge.svg)

A small Python command-line project that reads attendance records from CSV, calculates each student's attendance percentage and flags students below a configurable threshold.

## Visual preview

![Screenshot of the student attendance report showing attendance percentages, a 75 percent threshold and a student below the threshold.](docs/screenshots/student-attendance-report.png)

> **Data integrity:** The committed CSV is demonstration data only. It is not connected to a university attendance system and does not represent official student records.

## Features

- Reads `attendance.csv` using Python's built-in `csv` module.
- Validates required columns and attendance status values.
- Aggregates present/absent counts per student.
- Calculates attendance percentages.
- Accepts a threshold from 0 to 100 (defaults to 75%).
- Prints a sorted report and identifies students below the threshold.
- Includes automated unit tests.
- Generates a visual preview from the same sample CSV.

## Requirements

- Python 3.9 or later
- No third-party packages required for the core analyser.
- Matplotlib is only needed to regenerate the optional portfolio preview image.

## Run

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

## Tests

```bash
python3 -m unittest -v
```

## Regenerate the visual preview

```bash
python3 -m pip install matplotlib
python3 create_preview.py
```

The generated image is saved to `docs/screenshots/student-attendance-report.png`.

## Project structure

```text
student-attendace-analyser-/
├── attendance_analyzer.py
├── attendance.csv
├── test_attendance_analyzer.py
├── create_preview.py
├── docs/
│   └── screenshots/
│       └── student-attendance-report.png
└── README.md
```

## What this demonstrates

CSV ingestion, dictionaries, aggregation, percentage calculations, validation, exception handling, modular functions and unit testing.

## Limitations

- The sample CSV is not official attendance data.
- The current application is a CLI tool; it has no GUI, database, login or university-system integration.
- Possible extensions include summary CSV exports, class-wise reports, a database and a dashboard.

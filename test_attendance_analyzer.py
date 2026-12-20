"""Unit tests for the Student Attendance Analyser."""
import csv
import tempfile
import unittest
from pathlib import Path

from attendance_analyzer import attendance_percentage, load_attendance


class AttendancePercentageTests(unittest.TestCase):
    def test_percentage(self):
        self.assertEqual(attendance_percentage(3, 4), 75.0)

    def test_zero_classes(self):
        self.assertEqual(attendance_percentage(0, 0), 0.0)

    def test_perfect_attendance(self):
        self.assertEqual(attendance_percentage(5, 5), 100.0)


class LoadAttendanceTests(unittest.TestCase):
    def write_csv(self, headers, rows):
        temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(temp_dir.cleanup)
        path = Path(temp_dir.name) / "attendance.csv"
        with path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(headers)
            writer.writerows(rows)
        return path

    def test_aggregates_rows_by_student(self):
        path = self.write_csv(
            ["student_name", "status"],
            [["Aarav", "present"], ["Aarav", "absent"], ["Diya", "PRESENT"]],
        )
        result = load_attendance(path)
        self.assertEqual(result["Aarav"], {"present": 1, "classes": 2})
        self.assertEqual(result["Diya"], {"present": 1, "classes": 1})

    def test_rejects_missing_columns(self):
        path = self.write_csv(["name", "status"], [["Aarav", "present"]])
        with self.assertRaises(ValueError):
            load_attendance(path)

    def test_rejects_unknown_status(self):
        path = self.write_csv(["student_name", "status"], [["Aarav", "late"]])
        with self.assertRaises(ValueError):
            load_attendance(path)

    def test_ignores_blank_student_name(self):
        path = self.write_csv(
            ["student_name", "status"], [[" ", "present"], ["Aarav", "present"]]
        )
        result = load_attendance(path)
        self.assertNotIn("", result)
        self.assertEqual(result["Aarav"]["classes"], 1)


if __name__ == "__main__":
    unittest.main()

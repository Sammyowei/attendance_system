# tests/test_report.py
from attendance.report import get_attendance_report
from database.add_student import add_student

def test_report_returns_list():
    student, _ = add_student("Dora", "Explorer", "MAT4", "GEO101")
    r = get_attendance_report(student_id=student.student_id)
    assert isinstance(r, list)

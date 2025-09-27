# tests/test_attendance_record.py
from attendance.record import mark_attendance
from database.add_student import add_student
from database.db_utils import get_attendance_for_student

def test_record_attendance():
    student, _ = add_student("Charlie", "Chap", "MAT3", "ART101")
    mark_attendance(student.student_id, "ART101")
    records = get_attendance_for_student(student.student_id)
    assert len(records) >= 1
    assert records[-1].course_code == "ART101"

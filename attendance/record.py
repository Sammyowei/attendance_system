# attendance/record.py
from database.db_utils import get_student, record_attendance

def mark_attendance(student_id, course_code=""):
    student = get_student(student_id)
    if not student:
        print(f"Student {student_id} not found.")
        return None
    return record_attendance(student_id, course_code=course_code, status="Present")

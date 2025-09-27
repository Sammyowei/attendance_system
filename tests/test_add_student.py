# tests/test_add_student.py
from database.add_student import add_student

def test_add_student_generates_qr(tmp_path):
    student, qr = add_student("Bob", "Builder", "MAT2", "ENG101")
    assert student is not None
    assert student.student_id.endswith("-MAT2")
    assert qr is not None

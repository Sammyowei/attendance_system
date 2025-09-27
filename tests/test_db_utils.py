# tests/test_db_utils.py
from database.db_utils import add_student_record, get_student, find_student_by_matric

def test_add_and_find_student():
    s = add_student_record("TST1-MAT1", "Alice", "Test", "MAT1", "CS101")
    assert s is not None
    fetched = find_student_by_matric("MAT1")
    assert fetched is not None
    assert fetched.first_name == "Alice"

# tests/test_scanner_utils.py
from scanner.scanner_utils import validate_student_id

def test_validate_student_id():
    assert validate_student_id("A-B") is True
    assert validate_student_id("") is False
    assert validate_student_id(None) is False

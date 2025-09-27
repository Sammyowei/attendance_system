# scanner/scanner_utils.py
def validate_student_id(student_id: str) -> bool:
    if not student_id:
        return False
    return len(student_id.strip()) >= 3

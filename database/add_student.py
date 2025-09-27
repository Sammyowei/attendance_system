# database/add_student.py
import random, string, time
from .db_utils import add_student_record, get_session_local, find_student_by_matric
from utils.qrcode_gen import generate_qr_code
from database.db_setup import Student

def _generate_random_prefix(length=5):
    chars = string.ascii_uppercase + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

def generate_student_id(matric_no: str, length=5):
    session = get_session_local()
    try:
        attempts = 0
        while True:
            prefix = _generate_random_prefix(length)
            candidate = f"{prefix}-{matric_no}"
            exists = session.query(Student).filter_by(student_id=candidate).first()
            if not exists:
                return candidate
            attempts += 1
            if attempts > 10:
                # fallback to timestamp
                return f"{prefix}-{matric_no}-{int(time.time())}"
    finally:
        session.close()

def add_student(first_name, last_name, matric_no, student_class):
    # ensure matric is unique
    existing = find_student_by_matric(matric_no)
    if existing:
        return existing, None
    student_id = generate_student_id(matric_no)
    student = add_student_record(student_id, first_name, last_name, matric_no, student_class)
    qr_path = generate_qr_code(student_id)
    return student, qr_path

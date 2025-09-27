# database/db_utils.py
from .db_setup import get_session, Student, Attendance
from datetime import datetime

def get_session_local():
    return get_session()

def get_student_by_id(session, student_id: str):
    return session.query(Student).filter_by(student_id=student_id).first()

def get_student(student_id: str):
    session = get_session_local()
    try:
        return get_student_by_id(session, student_id)
    finally:
        session.close()

def add_student_record(student_id, first_name, last_name, matric_no, student_class):
    session = get_session_local()
    try:
        existing = session.query(Student).filter_by(student_id=student_id).first()
        if existing:
            return existing
        s = Student(
            student_id=student_id,
            first_name=first_name,
            last_name=last_name,
            matric_no=matric_no,
            student_class=student_class,
            created_at=datetime.now()
        )
        session.add(s)
        session.commit()
        return s
    finally:
        session.close()

def find_student_by_matric(matric_no: str):
    session = get_session_local()
    try:
        return session.query(Student).filter_by(matric_no=matric_no).first()
    finally:
        session.close()

def record_attendance(student_id, course_code="", status="Present"):
    session = get_session_local()
    try:
        now = datetime.now()
        att = Attendance(
            student_id=student_id,
            date=now.date(),
            time=now.time(),
            course_code=course_code,
            status=status,
            created_at=now
        )
        session.add(att)
        session.commit()
        return att
    finally:
        session.close()

def get_attendance_for_student(student_id, start_date=None, end_date=None):
    session = get_session_local()
    try:
        q = session.query(Attendance).filter_by(student_id=student_id)
        if start_date:
            q = q.filter(Attendance.date >= start_date)
        if end_date:
            q = q.filter(Attendance.date <= end_date)
        return q.all()
    finally:
        session.close()

# attendance/report.py
from database.db_utils import get_session_local
from database.db_setup import Attendance

def get_attendance_report(session=None, student_id=None, start_date=None, end_date=None):
    if session is None:
        session = get_session_local()
    try:
        q = session.query(Attendance)
        if student_id:
            q = q.filter(Attendance.student_id == student_id)
        if start_date:
            q = q.filter(Attendance.date >= start_date)
        if end_date:
            q = q.filter(Attendance.date <= end_date)
        return q.all()
    finally:
        session.close()

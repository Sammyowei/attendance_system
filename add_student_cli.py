# add_student_cli.py
from database.add_student import add_student
from utils.logger import get_logger

logger = get_logger("add_student_cli")

def main():
    print("Add new student")
    first_name = input("First name: ").strip()
    last_name = input("Last name: ").strip()
    matric_no = input("Matric number: ").strip()
    student_class = input("Class: ").strip()
    student, qr = add_student(first_name, last_name, matric_no, student_class)
    print(f"Added: {student.student_id} — QR saved: {qr}")

if __name__ == "__main__":
    main()

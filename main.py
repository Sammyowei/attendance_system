# main.py
from scanner.scanner_utils import validate_student_id
from attendance.record import mark_attendance
from scanner.camera_utils import select_camera
from scanner.usb_scanner import scan_qr_from_usb_scanner
from scanner.qr_reader import scan_qr_camera
from config import config
from utils.logger import get_logger

logger = get_logger("attendance_main")

def choose_scanner_mode():
    choice = input("Use scanner type (camera/usb) [default usb]: ").strip().lower()
    if choice not in ("camera", "usb"):
        choice = "usb"
    if choice == "camera":
        cam_index = select_camera()
        if cam_index is None:
            print("No camera available, falling back to USB scanner.")
            return "usb"
        config.CAMERA_INDEX = cam_index
    return choice

def main():
    mode = choose_scanner_mode()
    print(f"Scanner mode: {mode}")
    try:
        while True:
            if mode == "camera":
                student_id = scan_qr_camera()
            else:
                print("Scan (USB scanner) — or type the student id and press Enter:")
                student_id = scan_qr_from_usb_scanner()

            if not student_id:
                print("No input detected. Try again.")
                continue

            if not validate_student_id(student_id):
                print("Invalid student id scanned.")
                continue

            course_code = input("Enter course code (optional): ").strip()
            mark_attendance(student_id, course_code)
            print("Recorded. Scan next student or Ctrl+C to stop.\n")
    except KeyboardInterrupt:
        print("\nExit.")
    except Exception as e:
        logger.exception("Unhandled exception: %s", e)

if __name__ == "__main__":
    main()

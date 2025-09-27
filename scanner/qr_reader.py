# scanner/qr_reader.py
import cv2
from pyzbar import pyzbar
from config import config

def scan_qr_camera():
    cap = cv2.VideoCapture(config.CAMERA_INDEX)
    if not cap.isOpened():
        print("Cannot open camera index", config.CAMERA_INDEX)
        return None

    print("Camera scanner ready. Point camera at QR code (press 'q' to quit).")
    student_id = None
    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                continue
            decoded = pyzbar.decode(frame)
            for obj in decoded:
                student_id = obj.data.decode('utf-8').strip()
                cap.release()
                cv2.destroyAllWindows()
                return student_id
            cv2.imshow("QR Scanner", frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()
    return student_id

# scanner/camera_utils.py
import cv2
import os

CAMERA_CONFIG_FILE = "camera.cfg"

def list_available_cameras(max_cameras=6):
    available = []
    for i in range(max_cameras):
        cap = cv2.VideoCapture(i)
        if cap.isOpened():
            available.append(i)
            cap.release()
    return available

def save_camera_index(index: int):
    with open(CAMERA_CONFIG_FILE, "w") as f:
        f.write(str(index))

def load_camera_index():
    if os.path.exists(CAMERA_CONFIG_FILE):
        try:
            with open(CAMERA_CONFIG_FILE, "r") as f:
                val = f.read().strip()
                if val.isdigit():
                    return int(val)
        except Exception:
            return None
    return None

def select_camera():
    cameras = list_available_cameras()
    if not cameras:
        return None
    saved = load_camera_index()
    if saved in cameras:
        return saved
    selected = cameras[0]
    save_camera_index(selected)
    return selected

# utils/qrcode_gen.py
import qrcode, os
from config import config

QR_DIR = getattr(config, "QR_SAVE_DIR", "qrcodes")
os.makedirs(QR_DIR, exist_ok=True)

def generate_qr_code(data: str, filename: str = None) -> str:
    if filename is None:
        safe = "".join(c for c in data if c.isalnum() or c in ("-", "_"))
        filename = f"{safe}.png"
    filepath = os.path.join(QR_DIR, filename)
    qr = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_L, box_size=10, border=4)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(filepath)
    return filepath

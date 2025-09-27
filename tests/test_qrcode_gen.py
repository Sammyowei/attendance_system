# tests/test_qrcode_gen.py
import os
from utils.qrcode_gen import generate_qr_code

def test_generate_qr_code_creates_file(tmp_path):
    # generate with explicit filename in tmp path
    f = generate_qr_code("TEST123", filename="test_qr.png")
    assert os.path.exists(f)
    os.remove(f)

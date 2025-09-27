# tests/test_scanner_usb.py
from scanner.usb_scanner import scan_qr_from_usb_scanner

def test_scan_usb_scanner(monkeypatch):
    monkeypatch.setattr('builtins.input', lambda: "SAMPLE-ID\n")
    res = scan_qr_from_usb_scanner()
    assert res == "SAMPLE-ID"

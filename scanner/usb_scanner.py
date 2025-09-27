# scanner/usb_scanner.py
def scan_qr_from_usb_scanner():
    """
    USB barcode scanners usually act as keyboard devices and send ENTER.
    We simply read input() which will receive the scanned string.
    """
    try:
        return input().strip()
    except (EOFError, KeyboardInterrupt):
        return None

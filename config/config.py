# config/config.py
import os
from dotenv import load_dotenv

load_dotenv()


# DB_TYPE: "sqlite", "postgresql", "mysql", or "supabase" (treated like postgresql)
DB_TYPE = os.environ.get("DB_TYPE", "sqlite")
DB_NAME = os.environ.get("DB_NAME", "attendance_db")
DB_USER = os.environ.get("DB_USER", "")
DB_PASSWORD = os.environ.get("DB_PASSWORD", "")
DB_HOST = os.environ.get("DB_HOST", "localhost")
DB_PORT = os.environ.get("DB_PORT", "5432")

# Scanner settings
SCAN_INTERVAL = float(os.environ.get("SCAN_INTERVAL", "1.0"))
CAMERA_INDEX = int(os.environ.get("CAMERA_INDEX", "0"))

# QR directory
QR_SAVE_DIR = os.environ.get("QR_SAVE_DIR", "qrcodes")

# Optional: for Supabase, you can set SUPABASE_DB_URL env var and set DB_TYPE=supabase
SUPABASE_DB_URL = os.environ.get("SUPABASE_DB_URL", "")
 
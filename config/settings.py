import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# URLs
LOGIN_URL = "https://account.kemnaker.go.id/auth/login"
PROFILE_URL = "https://maganghub.kemnaker.go.id/my/profil"
DASHBOARD_URL = "https://monev.maganghub.kemnaker.go.id/dashboard"

# Credentials
KEMNAKER_NIK = os.getenv("KEMNAKER_NIK")
KEMNAKER_PASSWORD = os.getenv("KEMNAKER_PASSWORD")

# Gemini API
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Browser Settings
HEADLESS_MODE = os.getenv("HEADLESS_MODE", "false").lower() == "true"
BROWSER_TIMEOUT = int(os.getenv("BROWSER_TIMEOUT", "30"))

# Absensi Settings
DEFAULT_KEHADIRAN = os.getenv("DEFAULT_KEHADIRAN", "Hadir")

# AI Context
CONTEXT_URAIAN = os.getenv("CONTEXT_URAIAN", "Mengerjakan tugas magang")
CONTEXT_PEMBELAJARAN = os.getenv("CONTEXT_PEMBELAJARAN", "Mempelajari hal baru")
CONTEXT_KENDALA = os.getenv("CONTEXT_KENDALA", "Tidak ada kendala")

# Validation
def validate_config():
    """Validate required configuration"""
    errors = []
    
    if not KEMNAKER_NIK:
        errors.append("KEMNAKER_NIK tidak ditemukan di .env")
    if not KEMNAKER_PASSWORD:
        errors.append("KEMNAKER_PASSWORD tidak ditemukan di .env")
    if not GEMINI_API_KEY:
        errors.append("GEMINI_API_KEY tidak ditemukan di .env")
    
    if errors:
        raise ValueError(f"Konfigurasi tidak lengkap:\n" + "\n".join(f"- {e}" for e in errors))
    
    return True

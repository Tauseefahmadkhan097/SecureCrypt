from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

ASSETS_DIR = BASE_DIR / "assets"
LOG_DIR = BASE_DIR / "logs"
KEY_DIR = BASE_DIR / "keys"
DATABASE_DIR = BASE_DIR / "database"

ENCRYPTED_DIR = BASE_DIR / "encrypted"
DECRYPTED_DIR = BASE_DIR / "decrypted"

APP_NAME = "SecureCrypt"
VERSION = "1.0.0"

for folder in [
    LOG_DIR,
    KEY_DIR,
    DATABASE_DIR,
    ENCRYPTED_DIR,
    DECRYPTED_DIR,
]:
    folder.mkdir(exist_ok=True)

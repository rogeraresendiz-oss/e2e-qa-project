import os

BASE_URL = os.getenv("BASE_URL", "http://127.0.0.1:5000")
HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
TIMEOUT = int(os.getenv("TIMEOUT", "8"))

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "127.0.0.1"),
    "port": int(os.getenv("DB_PORT", "3306")),
    "user": os.getenv("DB_USER", "qa_user"),
    "password": os.getenv("DB_PASSWORD", "qa_pass"),
    "database": os.getenv("DB_NAME", "qa_app"),
}

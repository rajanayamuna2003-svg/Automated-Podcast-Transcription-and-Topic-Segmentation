import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
REPORT_FOLDER = os.path.join(BASE_DIR, "reports")

SECRET_KEY = "podcast_secret_key"

ALLOWED_EXTENSIONS = {
    "mp3",
    "wav",
    "m4a"
}

MAX_CONTENT_LENGTH = 200 * 1024 * 1024

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(REPORT_FOLDER, exist_ok=True)
import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


class Config:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
    GEMINI_MODEL = os.getenv("GEMINI_MODEL", "").strip()
    DATABASE_PATH = BASE_DIR / "instance" / "career.db"
    MODEL_DIR = BASE_DIR / "model"
    MAX_CONTENT_LENGTH = 64 * 1024  # reject request bodies over 64 KB

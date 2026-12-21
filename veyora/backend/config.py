
"""VEYORA backend configuration."""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Load environment variables for local development
_env_path = BASE_DIR / ".env"

if _env_path.exists():
    try:
        with open(_env_path, "r", encoding="utf-8") as _f:
            for _line in _f:
                _line = _line.strip()

                if _line and not _line.startswith("#") and "=" in _line:
                    _k, _v = _line.split("=", 1)
                    _k = _k.strip()
                    _v = _v.strip().strip("'\"")

                    if _k and _k not in os.environ:
                        os.environ[_k] = _v
    except Exception:
        pass


class Config:

    # Secret key
    SECRET_KEY = os.environ.get("VEYORA_SECRET_KEY")

    if not SECRET_KEY:
        SECRET_KEY = "dev-only-insecure-key-do-not-use-in-production"
        SECRET_KEY_IS_DEFAULT = True
    else:
        SECRET_KEY_IS_DEFAULT = False

    # Database configuration
    DB_PATH = os.environ.get(
        "VEYORA_DB_PATH",
        str(BASE_DIR / "veyora.db")
    )

    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "VEYORA_DB_URI",
        f"sqlite:///{DB_PATH}"
    )

    if SQLALCHEMY_DATABASE_URI.startswith("postgres://"):
        SQLALCHEMY_DATABASE_URI = SQLALCHEMY_DATABASE_URI.replace(
            "postgres://", "postgresql://", 1
        )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # SQLite and PostgreSQL compatibility
    if SQLALCHEMY_DATABASE_URI.startswith("sqlite:"):
        SQLALCHEMY_ENGINE_OPTIONS = {
            "connect_args": {"timeout": 15}
        }
    else:
        SQLALCHEMY_ENGINE_OPTIONS = {
            "pool_pre_ping": True
        }

    # Demo mode
    DEMO_MODE = os.environ.get("VEYORA_DEMO_MODE", "0") == "1"

    # Session security
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_NAME = "veyora_session"

    SESSION_COOKIE_SECURE = os.environ.get(
        "VEYORA_SECURE_COOKIES", "0"
    ) == "1"

    PERMANENT_SESSION_LIFETIME = 60 * 60 * 8

    # Booking rules
    BOOKING_HORIZON_DAYS = 30
    BOOKING_LEAD_MINUTES = 60
    REMINDER_WINDOW_DAYS = 7

    # Timezone
    DISPLAY_TIMEZONE = "Asia/Kolkata"

"""
Configuration for Outland DMS.

Reads everything from environment variables so the same code runs locally
(SQLite fallback) and on Railway (PostgreSQL via DATABASE_URL).
"""
import os
from datetime import timedelta


def _normalize_db_url(url: str) -> str:
    """
    Railway / Heroku hand out URLs that start with 'postgres://'.
    SQLAlchemy 2.x requires the 'postgresql://' scheme, and we want the
    psycopg2 driver explicitly.
    """
    if not url:
        return url
    if url.startswith("postgres://"):
        url = url.replace("postgres://", "postgresql://", 1)
    if url.startswith("postgresql://") and "+psycopg2" not in url:
        url = url.replace("postgresql://", "postgresql+psycopg2://", 1)
    return url


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-change-me-in-production")

    # Database --------------------------------------------------------------
    _raw_db = os.environ.get("DATABASE_URL", "")
    if _raw_db:
        SQLALCHEMY_DATABASE_URI = _normalize_db_url(_raw_db)
    else:
        # Local development fallback so the app runs without Postgres installed
        SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(
            os.path.abspath(os.path.dirname(__file__)), "outland_dev.db"
        )

    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {
        "pool_pre_ping": True,   # recycle dead connections (important on Railway)
        "pool_recycle": 280,
    }

    # Session ---------------------------------------------------------------
    PERMANENT_SESSION_LIFETIME = timedelta(days=14)
    REMEMBER_COOKIE_DURATION = timedelta(days=14)
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    # Railway terminates TLS in front of the app, so secure cookies are safe
    SESSION_COOKIE_SECURE = os.environ.get("FLASK_ENV") == "production"

    # First-run admin bootstrap (used by `python manage.py init-db`) ---------
    ADMIN_USERNAME = os.environ.get("ADMIN_USERNAME", "admin")
    ADMIN_EMAIL = os.environ.get("ADMIN_EMAIL", "admin@outlandtrailers.com")
    ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "")  # required to seed admin

    # Whether to load demo records on first init
    SEED_DEMO_DATA = os.environ.get("SEED_DEMO_DATA", "true").lower() == "true"

    # Commission defaults
    DEFAULT_COMMISSION_RATE = float(os.environ.get("DEFAULT_COMMISSION_RATE", "10"))

    # Twilio SMS (all read from env; never hardcode secrets) -----------------
    # Use either an API Key (SID+Secret) with the Account SID, or the Account
    # SID + Auth Token. The messaging code handles whichever is provided.
    TWILIO_ACCOUNT_SID = os.environ.get("TWILIO_ACCOUNT_SID", "")
    TWILIO_API_KEY_SID = os.environ.get("TWILIO_API_KEY_SID", "")
    TWILIO_API_KEY_SECRET = os.environ.get("TWILIO_API_KEY_SECRET", "")
    TWILIO_AUTH_TOKEN = os.environ.get("TWILIO_AUTH_TOKEN", "")
    TWILIO_FROM_NUMBER = os.environ.get("TWILIO_FROM_NUMBER", "")

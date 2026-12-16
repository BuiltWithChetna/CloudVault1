import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


class Config:
    # Development secret; override in production.
    DEFAULT_DEV_SECRET = "cloudvault-local-dev-secret-key-replace-in-production"
    SECRET_KEY = os.environ.get("CLOUDVAULT_SECRET_KEY", DEFAULT_DEV_SECRET)

    # Database and storage paths
    DATABASE_DIR = BASE_DIR / "database"
    DATABASE_PATH = Path(
        os.environ.get("CLOUDVAULT_DB_PATH", str(DATABASE_DIR / "cloudvault.db"))
    )
    UPLOAD_FOLDER = Path(
        os.environ.get("CLOUDVAULT_UPLOAD_DIR", str(BASE_DIR / "uploads"))
    )

    STORAGE_BACKEND = os.environ.get(
        "CLOUDVAULT_STORAGE_BACKEND", "local"
    ).strip().lower()

    # LocalStack S3 configuration
    S3_ENDPOINT_URL = os.environ.get(
        "CLOUDVAULT_S3_ENDPOINT_URL", "http://127.0.0.1:4566"
    )
    S3_BUCKET_NAME = os.environ.get("CLOUDVAULT_S3_BUCKET", "cloudvault-files")
    S3_REGION = os.environ.get("AWS_DEFAULT_REGION", "us-east-1")
    S3_ACCESS_KEY = os.environ.get("AWS_ACCESS_KEY_ID", "test")
    S3_SECRET_KEY = os.environ.get("AWS_SECRET_ACCESS_KEY", "test")
    S3_PRESIGNED_EXPIRY_SECONDS = int(
        os.environ.get("CLOUDVAULT_PRESIGNED_EXPIRY", "300")
    )

    # Upload and storage limits
    MAX_UPLOAD_MB = int(os.environ.get("CLOUDVAULT_MAX_UPLOAD_MB", "16"))
    MAX_CONTENT_LENGTH = MAX_UPLOAD_MB * 1024 * 1024

    STORAGE_QUOTA_MB = int(os.environ.get("CLOUDVAULT_QUOTA_MB", "100"))
    USER_STORAGE_QUOTA = STORAGE_QUOTA_MB * 1024 * 1024

    ALLOWED_EXTENSIONS = {
        "pdf",
        "png",
        "jpg",
        "jpeg",
        "gif",
        "webp",
        "bmp",
        "txt",
        "md",
        "csv",
        "json",
        "xml",
        "log",
        "rtf",
        "doc",
        "docx",
        "xls",
        "xlsx",
        "ppt",
        "pptx",
        "odt",
        "zip",
        "tar",
        "gz",
    }

    # Session security
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = os.environ.get(
        "CLOUDVAULT_COOKIE_SECURE", "false"
    ).lower() == "true"

    # Share link expiry
    SHARE_DEFAULT_HOURS = 24
    SHARE_MAX_HOURS = 168

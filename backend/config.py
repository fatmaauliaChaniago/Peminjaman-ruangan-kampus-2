import os

class Config:
    """Semua nilai yang bisa berubah antar environment diambil dari environment variable."""
    APP_ENV = os.getenv("APP_ENV", "development")
    SECRET_KEY = os.getenv("SECRET_KEY", "")  # wajib diisi di production
    DATA_DIR = os.getenv("DATA_DIR", os.path.join(os.path.dirname(__file__), "data"))
    CORS_ORIGIN = os.getenv("CORS_ORIGIN", "http://localhost:5173")
    PORT = int(os.getenv("PORT", "5000"))

    @classmethod
    def validate(cls):
        if cls.APP_ENV == "production" and not cls.SECRET_KEY:
            raise RuntimeError("SECRET_KEY wajib diisi pada environment production")

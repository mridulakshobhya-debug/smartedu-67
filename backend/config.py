import os
from dotenv import load_dotenv

load_dotenv()

# Determine the instance path
INSTANCE_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'instance')
os.makedirs(INSTANCE_PATH, exist_ok=True)


def get_database_url():
    """
    Get database URL based on environment.
    - Vercel/Production: Use DATABASE_URL from environment (cloud database)
    - Local development: Use SQLite
    """
    env = os.getenv("FLASK_ENV", "development")
    
    # If DATABASE_URL is set (Vercel or production), use it
    if os.getenv("DATABASE_URL"):
        db_url = os.getenv("DATABASE_URL")
        # Handle postgresql URLs that need psycopg2
        if db_url.startswith("postgres://"):
            db_url = db_url.replace("postgres://", "postgresql://", 1)
        return db_url
    
    # Local development: use SQLite
    if env == "development":
        return f"sqlite:///{os.path.join(INSTANCE_PATH, 'smartedu.db')}"
    
    # Fallback: in-memory SQLite for testing/serverless
    return "sqlite:///:memory:"


class Config:
    """Base configuration"""
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-in-production")
    SQLALCHEMY_DATABASE_URI = get_database_url()
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {
        "pool_pre_ping": True,
        "pool_recycle": 300,
    }
    GROQ_API_KEY = os.getenv("GROQ_API_KEY", "").strip()
    FLASK_ENV = os.getenv("FLASK_ENV", "development")
    DEBUG = os.getenv("FLASK_DEBUG", "false").lower() == "true"
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file upload


class DevelopmentConfig(Config):
    """Development configuration - uses SQLite"""
    DEBUG = True
    TESTING = False


class ProductionConfig(Config):
    """Production configuration - uses cloud database"""
    DEBUG = False
    TESTING = False


class TestingConfig(Config):
    """Testing configuration - uses in-memory SQLite"""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"


config_by_name = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
    "testing": TestingConfig,
}
    
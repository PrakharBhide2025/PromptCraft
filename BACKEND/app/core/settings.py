import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    # MongoDB Configuration
    MONGO_URI: str = os.environ["MONGO_URI"]
    MONGO_DB_NAME: str = os.environ["MONGO_DB_NAME"]

    # JWT Config
    SECRET_KEY: str = os.environ["SECRET_KEY"]
    ALGORITHM: str = os.getenv("ALGORITHM", "HS256")  # algorithm is not secret

    # Token Expiry
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.environ["ACCESS_TOKEN_EXPIRE_MINUTES"])
    REFRESH_TOKEN_EXPIRE_MINUTES: int = int(os.environ["REFRESH_TOKEN_EXPIRE_MINUTES"])
    EMAIL_VERIFICATION_TOKEN_EXPIRE_MINUTES: int = int(os.environ["EMAIL_VERIFICATION_TOKEN_EXPIRE_MINUTES"])
    PASSWORD_RESET_TOKEN_EXPIRE_MINUTES: int = int(os.environ["PASSWORD_RESET_TOKEN_EXPIRE_MINUTES"])

    # SMTP Email Settings
    SMTP_SERVER: str = os.environ["SMTP_SERVER"]
    SMTP_PORT: int = int(os.getenv("SMTP_PORT", 587))  # safe default
    SMTP_USERNAME: str = os.environ["SMTP_USERNAME"]
    SMTP_PASSWORD: str = os.environ["SMTP_PASSWORD"]
    SMTP_SENDER_EMAIL: str = os.environ["SMTP_SENDER_EMAIL"]

    # Frontend
    FRONTEND_URL: str = os.environ["FRONTEND_URL"]

    # Redis
    REDIS_URL: str = os.environ["REDIS_URL"]

    # GitHub OAuth
    GH_CLIENT_ID: str = os.environ["GH_CLIENT_ID"]
    GH_CLIENT_SECRET: str = os.environ["GH_CLIENT_SECRET"]

settings = Settings()

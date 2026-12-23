# from pydantic_settings import BaseSettings
# from pydantic import Field, EmailStr

# class Settings(BaseSettings):
#     # --- Security ---
#     SECRET_KEY: str = "supersecret"
#     ALGORITHM: str = "HS256"
#     ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
#     REFRESH_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7
#     EMAIL_VERIFICATION_TOKEN_EXPIRE_MINUTES: int = 60
#     PASSWORD_RESET_TOKEN_EXPIRE_MINUTES: int = 30

#     # --- Database ---
#     MONGO_URI: str = "mongodb://localhost:27017"
#     MONGO_DB_NAME: str = "promptcraft" 
#     # --- Redis ---
#     REDIS_URL: str = "redis://localhost:6379"
#     # --- Email ---
#     SMTP_SERVER: str = "smtp.gmail.com"
#     SMTP_PORT: int = 587
#     SMTP_USERNAME: str = ""
#     SMTP_PASSWORD: str = ""
#     SMTP_SENDER_EMAIL: EmailStr = "noreply@promptcraft.com"

#     # --- GitHub OAuth ---
#     GH_CLIENT_ID: str = ""
#     GH_CLIENT_SECRET: str = ""

#     # --- Frontend ---
#     FRONTEND_URL: str = "http://localhost:5500"
#     hf_token: str
#     hf_endpoint: str
#     openai_api_key: str

#     class Config:
#         env_file = ".env"
#         env_file_encoding = "utf-8"
# settings = Settings()

from pydantic_settings import BaseSettings
from pydantic import Field, EmailStr

class Settings(BaseSettings):
    # --- Security ---
    SECRET_KEY: str = "supersecret"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7
    EMAIL_VERIFICATION_TOKEN_EXPIRE_MINUTES: int = 60
    PASSWORD_RESET_TOKEN_EXPIRE_MINUTES: int = 30

    # --- Database ---
    MONGO_URI: str = "mongodb://localhost:27017"
    MONGO_DB_NAME: str = "promptcraft"

    # --- Redis ---
    REDIS_URL: str = "redis://localhost:6379"

    # --- Email ---
    SMTP_SERVER: str = "smtp.gmail.com"
    SMTP_PORT: int = 587
    SMTP_USERNAME: str = ""
    SMTP_PASSWORD: str = ""
    SMTP_SENDER_EMAIL: EmailStr = "noreply@promptcraft.com"

    # --- GitHub OAuth ---
    GH_CLIENT_ID: str = ""
    GH_CLIENT_SECRET: str = ""

    # --- Frontend ---
    FRONTEND_URL: str = "http://localhost:5500"

    # --- LLM Integration ---
    HF_TOKEN: str = Field(..., env="HF_TOKEN")
    HF_ENDPOINT: str = Field(..., env="HF_ENDPOINT")
    OPENAI_API_KEY: str = Field(..., env="OPENAI_API_KEY")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()


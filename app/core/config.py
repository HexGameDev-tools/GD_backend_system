import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    APP_NAME = "GameBackend"
    SECRET_KEY = os.getenv("SECRET_KEY")
    JWT_ALGORITHM = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES = 30

    DATABASE_URL = os.getenv(
        "DATABASE_URL",
        "sqlite:///./game.db"
    )

settings = Settings()